import test from 'node:test';
import assert from 'node:assert/strict';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';
import { EventEmitter } from 'node:events';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

import { createMissionControlStudioServer } from '../server/mission_control_studio_server.mjs';
import { createMissionControlServer } from '../server/mission_control_server.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, '..');

function safeParse(str) {
  try { return JSON.parse(str); } catch { return null; }
}

function dispatchRequest(srv, reqPath, options = {}) {
  return new Promise((resolve) => {
    const req = new EventEmitter();
    req.url = reqPath;
    req.method = options.method || 'GET';
    req.headers = Object.fromEntries(
      Object.entries(options.headers || {}).map(([k, v]) => [k.toLowerCase(), v])
    );
    req.socket = {
      remoteAddress: options.remoteAddress || '127.0.0.1',
      setTimeout() {}
    };

    const res = new EventEmitter();
    res.statusCode = 200;
    const hdrs = {};
    const chunks = [];
    res.writeHead = (status, h = {}) => {
      res.statusCode = status;
      for (const [k, v] of Object.entries(h)) {
        hdrs[k.toLowerCase()] = v;
      }
    };
    res.write = (chunk) => {
      const str = Buffer.isBuffer(chunk) ? chunk.toString('utf8') : String(chunk);
      chunks.push(str);
      return true;
    };
    res.end = (chunk = '') => {
      if (chunk) chunks.push(Buffer.isBuffer(chunk) ? chunk.toString('utf8') : String(chunk));
      const body = chunks.join('');
      resolve({ status: res.statusCode, headers: hdrs, body, json: safeParse(body) });
    };

    srv.dispatch(req, res);

    if (options.body) {
      const payload = typeof options.body === 'object' ? JSON.stringify(options.body) : String(options.body);
      req.emit('data', Buffer.from(payload, 'utf8'));
    }
    req.emit('end');
  });
}

test('GEOHOT AUDIT: POST /api/triage rejects oversized payload with 413 Payload Too Large', async () => {
  const srv = createMissionControlStudioServer({
    rootDir: REPO_ROOT,
    host: '127.0.0.1',
    port: 0
  });

  const oversizedData = JSON.stringify({ request: 'A'.repeat(8192) });
  const res = await dispatchRequest(srv, '/api/triage', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Content-Length': Buffer.byteLength(oversizedData),
      'X-Requested-With': 'Antigravity-MissionControl'
    },
    body: oversizedData
  });

  assert.equal(res.status, 413, 'Payload > 4KB deve restituire 413 Payload Too Large');
});

test('GEOHOT AUDIT: POST /api/triage rejects malformed JSON with 400 Bad Request', async () => {
  const srv = createMissionControlStudioServer({
    rootDir: REPO_ROOT,
    host: '127.0.0.1',
    port: 0
  });

  const malformedData = '{"request": "unclosed_string';
  const res = await dispatchRequest(srv, '/api/triage', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Content-Length': Buffer.byteLength(malformedData),
      'X-Requested-With': 'Antigravity-MissionControl'
    },
    body: malformedData
  });

  assert.equal(res.status, 400, 'JSON malformato deve restituire 400 Bad Request');
});

test('GEOHOT AUDIT: /api/qwen/audit blocks symlink traversal', async () => {
  const scratchDir = path.join(REPO_ROOT, 'scratch');
  fs.mkdirSync(scratchDir, { recursive: true });
  const symlinkPath = path.join(scratchDir, 'qwen_master_audit_output.txt');

  try { fs.unlinkSync(symlinkPath); } catch {}

  try {
    fs.symlinkSync('/etc/passwd', symlinkPath);
  } catch {
    return;
  }

  const srv = createMissionControlServer({
    rootDir: REPO_ROOT,
    host: '127.0.0.1',
    port: 0
  });

  const res = await dispatchRequest(srv, '/api/qwen/audit');

  try { fs.unlinkSync(symlinkPath); } catch {}

  assert.ok(!res.body.includes('root:'), 'La lettura del symlink non deve restituire il contenuto di /etc/passwd');
});

test('GEOHOT AUDIT: qwen_bridge.py blocks arbitrary file outside repo root', () => {
  const qwenBridge = path.join(REPO_ROOT, 'scripts', 'qwen_bridge.py');
  const res = spawnSync('python3', [qwenBridge, '-f', '/etc/passwd'], {
    encoding: 'utf8'
  });

  assert.notEqual(res.status, 0, 'qwen_bridge.py deve fallire se si passa un file esterno alla root');
  assert.ok(res.stderr.includes('esterno alla root del repository'), 'Deve emettere security error Geohot');
});
