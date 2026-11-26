import test from 'node:test';
import assert from 'node:assert/strict';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';
import { EventEmitter } from 'node:events';
import { fileURLToPath } from 'node:url';

import { createMissionControlServer } from '../server/mission_control_server.mjs';
import { sanitizeSummary } from '../server/antigravity_reader.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, '..');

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
      const joined = chunks.join('');
      if (options.streamMatch && options.streamMatch(joined)) {
        req.emit('close');
        resolve({ status: res.statusCode, headers: hdrs, body: joined });
      }
      return true;
    };
    res.end = (chunk = '') => {
      if (chunk) chunks.push(Buffer.isBuffer(chunk) ? chunk.toString('utf8') : String(chunk));
      resolve({ status: res.statusCode, headers: hdrs, body: chunks.join('') });
    };

    srv.dispatch(req, res);

    if (options.body) {
      const payload = typeof options.body === 'object' ? JSON.stringify(options.body) : String(options.body);
      req.emit('data', Buffer.from(payload, 'utf8'));
    }
    req.emit('end');
  });
}

test('STRESS: 200 HTTP concurrent requests trigger rate limiting without crash', async () => {
  const srv = createMissionControlServer({
    rootDir: REPO_ROOT,
    host: '127.0.0.1',
    port: 0
  });

  const latencies = [];
  const statusCounts = {};

  const burst = 200;
  const requests = Array.from({ length: burst }, async () => {
    const t0 = performance.now();
    const res = await dispatchRequest(srv, '/healthz');
    const elapsed = performance.now() - t0;
    latencies.push(elapsed);
    statusCounts[res.status] = (statusCounts[res.status] || 0) + 1;
    return res.status;
  });

  await Promise.all(requests);
  await srv.stop();

  // Le prime 150 richieste (RATE_LIMIT_MAX = 150) sono 200 OK, le successive 50 sono 429 Too Many Requests
  assert.equal(statusCounts[200], 150, 'Le prime 150 richieste devono restituire 200 OK');
  assert.equal(statusCounts[429], 50, 'Le richieste oltre la soglia devono restituire 429 Too Many Requests');
  assert.equal(statusCounts[500] || 0, 0, 'Zero errori 500 durante il burst DoS');
});

test('STRESS: SSE client connection limits and backpressure handling', async () => {
  const srv = createMissionControlServer({
    rootDir: REPO_ROOT,
    host: '127.0.0.1',
    port: 0
  });

  const activeEmitters = [];
  const sseStatuses = [];

  // Apri e mantieni aperte 4 connessioni SSE concorrenti sullo stesso IP
  for (let i = 0; i < 4; i++) {
    const res = await new Promise((resolve) => {
      const req = new EventEmitter();
      req.url = '/api/stream';
      req.method = 'GET';
      req.headers = { accept: 'text/event-stream' };
      req.socket = { remoteAddress: '127.0.0.1', setTimeout() {} };

      const resObj = new EventEmitter();
      resObj.statusCode = 200;
      resObj.writeHead = (status) => {
        resObj.statusCode = status;
      };
      resObj.write = (chunk) => {
        // Appena ricevuto il primo chunk SSE, confermiamo 200 OK e teniamo aperta la connessione
        resolve(resObj.statusCode);
        return true;
      };
      resObj.end = () => {
        resolve(resObj.statusCode);
      };

      activeEmitters.push(req);
      srv.dispatch(req, resObj);
      req.emit('end');
    });
    sseStatuses.push(res);
  }

  // La 5a connessione contemporanea deve essere rigettata con 429 Too Many Streams
  const fifthRes = await dispatchRequest(srv, '/api/stream', {
    headers: { Accept: 'text/event-stream' }
  });
  sseStatuses.push(fifthRes.status);

  // Chiudi tutte le connessioni aperte
  for (const emitter of activeEmitters) {
    emitter.emit('close');
  }
  await srv.stop();

  assert.equal(sseStatuses.slice(0, 4).every((s) => s === 200), true, 'Le prime 4 connessioni SSE concorrenti devono essere 200 OK');
  assert.equal(sseStatuses[4], 429, 'La 5a connessione SSE simultanea dallo stesso IP deve restituire 429 Too Many Streams');
});

test('BOUNDARY: sanitizeSummary handles 10MB string with zero ReDoS and zero OOM', () => {
  const giantString = 'A'.repeat(10 * 1024 * 1024) + ' Bearer eyJhbGciOiJIUzI1NiJ9.payload.sig sk-secretkey123456';
  const t0 = performance.now();
  const sanitized = sanitizeSummary(giantString, ['antigravity-ecosystem']);
  const elapsed = performance.now() - t0;

  assert.ok(elapsed < 50.0, `La sanitizzazione di 10MB deve impiegare < 50ms (effettivo: ${elapsed.toFixed(2)}ms)`);
  assert.ok(sanitized.length <= 96, 'Il riassunto finale deve essere troncato sotto i 96 caratteri');
});
