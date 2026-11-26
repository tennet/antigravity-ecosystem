/**
 * server/lib/core_server.mjs — Antigravity Engineering Core Server Micro-Kernel
 * Part of Master Blueprint v5.1 (@werner & @rauch)
 *
 * Provides shared, hardened, zero-dependency primitives for Mission Control servers:
 *   - RFC 7807 / RFC 9457 Problem Details (application/problem+json)
 *   - Timing-safe authentication & HMAC session cookie management
 *   - Anti-DNS rebinding Loopback Host Header validation
 *   - Sliding-window IP rate limiting & brute-force auth protection
 *   - Memory-bounded SSE Hub with heartbeat and backpressure monitoring
 *   - Hardened CSP header extractor
 */

import crypto from 'node:crypto';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';

export const CORE_LIMITS = {
  MAX_SSE_GLOBAL: 20,
  MAX_SSE_PER_IP: 4,
  MAX_SSE_BUFFER_BYTES: 262_144, // 256 KB
  RATE_WINDOW_MS: 10_000,
  RATE_LIMIT_MAX: 150,
  AUTH_FAIL_WINDOW_MS: 60_000,
  AUTH_FAIL_MAX: 6,
  AUTH_COOKIE_TTL_MS: 12 * 60 * 60 * 1000, // 12h
  SSE_HEARTBEAT_MS: 15_000,
  LIVE_POLL_MS: 450,
};

/**
 * Verifica se l'host di binding è loopback (127.0.0.1, ::1, localhost).
 */
export function isLoopbackHost(host) {
  const h = String(host || '').trim().toLowerCase();
  return h === '127.0.0.1' || h === '::1' || h === 'localhost';
}

/**
 * Difesa Anti-DNS Rebinding: convalida rigorosa dell'header Host su socket loopback.
 */
export function isAllowedLoopbackHostHeader(hostHeader) {
  if (!hostHeader || typeof hostHeader !== 'string') return true;
  const raw = hostHeader.trim().toLowerCase();
  if (!raw) return true;
  if (raw.startsWith('[')) {
    const end = raw.indexOf(']');
    if (end === -1) return false;
    const inside = raw.slice(1, end);
    return inside === '::1';
  }
  const colonIdx = raw.indexOf(':');
  const hostname = colonIdx === -1 ? raw : raw.slice(0, colonIdx);
  return hostname === '127.0.0.1' || hostname === 'localhost';
}

/**
 * Confronto in tempo costante per prevenire timing attacks su token e firme.
 */
export function constantTimeEquals(a, b) {
  const bufA = Buffer.from(String(a || ''), 'utf8');
  const bufB = Buffer.from(String(b || ''), 'utf8');
  if (bufA.length === 0 || bufA.length !== bufB.length) return false;
  return crypto.timingSafeEqual(bufA, bufB);
}

/**
 * Parser difensivo per header Cookie (senza prototype pollution).
 */
export function parseCookies(cookieHeader) {
  const out = Object.create(null);
  if (!cookieHeader || typeof cookieHeader !== 'string') return out;
  for (const part of cookieHeader.split(';')) {
    const eq = part.indexOf('=');
    if (eq <= 0) continue;
    const k = part.slice(0, eq).trim();
    const v = part.slice(eq + 1).trim();
    if (k && Object.prototype.hasOwnProperty.call(out, k) === false) {
      out[k] = v;
    }
  }
  return out;
}

/**
 * Estrae la direttiva CSP dal meta-tag HTML garantendo frame-ancestors 'none'.
 */
export function extractHtmlCsp(htmlContent) {
  const m = htmlContent.match(/<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]+)"/i);
  const base = m
    ? m[1]
    : "default-src 'none'; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none';";
  return base.includes('frame-ancestors') ? base : `${base.replace(/;?\s*$/, ';')} frame-ancestors 'none';`;
}

/**
 * Risposta standard RFC 7807 / RFC 9457 Problem Details per HTTP errors.
 */
export function sendProblem(res, status, title, detail, headers = {}) {
  const body = JSON.stringify({
    type: `https://httpstatuses.com/${status}`,
    title,
    status,
    detail
  });
  res.writeHead(status, {
    'Content-Type': 'application/problem+json; charset=utf-8',
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'no-referrer',
    ...headers
  });
  res.end(body);
}

/**
 * Rileva gli indirizzi IPv4 locali assegnati alle interfacce di rete (LAN).
 */
export function getLocalLanAddresses() {
  const nets = os.networkInterfaces();
  const ips = [];
  for (const [iface, list] of Object.entries(nets)) {
    if (!Array.isArray(list)) continue;
    for (const addr of list) {
      if (addr.family === 'IPv4' && !addr.internal && !addr.address.startsWith('169.254.')) {
        ips.push({ iface, address: addr.address });
      }
    }
  }
  return ips;
}

/**
 * Gestore sliding window per rate-limiting e brute-force mitigation per IP.
 */
export class IpSecurityTracker {
  constructor(options = {}) {
    this.rateWindowMs = options.rateWindowMs || CORE_LIMITS.RATE_WINDOW_MS;
    this.rateLimitMax = options.rateLimitMax || CORE_LIMITS.RATE_LIMIT_MAX;
    this.authFailWindowMs = options.authFailWindowMs || CORE_LIMITS.AUTH_FAIL_WINDOW_MS;
    this.authFailMax = options.authFailMax || CORE_LIMITS.AUTH_FAIL_MAX;

    this.rateBuckets = new Map();
    this.authFailBuckets = new Map();
  }

  isRateLimited(ip) {
    const now = Date.now();
    let b = this.rateBuckets.get(ip);
    if (!b || now > b.resetAt) {
      b = { count: 0, resetAt: now + this.rateWindowMs };
      this.rateBuckets.set(ip, b);
    }
    b.count += 1;
    if (this.rateBuckets.size > 1000) {
      this.cleanup();
    }
    return b.count > this.rateLimitMax;
  }

  isAuthBlocked(ip) {
    const now = Date.now();
    const f = this.authFailBuckets.get(ip);
    if (!f) return false;
    if (now > f.resetAt) {
      this.authFailBuckets.delete(ip);
      return false;
    }
    return f.count >= this.authFailMax;
  }

  recordAuthFailure(ip) {
    const now = Date.now();
    let f = this.authFailBuckets.get(ip);
    if (!f || now > f.resetAt) {
      f = { count: 0, resetAt: now + this.authFailWindowMs };
      this.authFailBuckets.set(ip, f);
    }
    f.count += 1;
    if (this.authFailBuckets.size > 1000) {
      this.cleanup();
    }
  }

  clearAuthFailure(ip) {
    this.authFailBuckets.delete(ip);
  }

  cleanup() {
    const now = Date.now();
    for (const [ip, b] of this.rateBuckets.entries()) {
      if (now > b.resetAt) this.rateBuckets.delete(ip);
    }
    for (const [ip, f] of this.authFailBuckets.entries()) {
      if (now > f.resetAt) this.authFailBuckets.delete(ip);
    }
  }
}

/**
 * Gestore centralizzato per hub di connessioni SSE con heartbeat e backpressure.
 */
export class SseHub {
  constructor(options = {}) {
    this.maxGlobal = options.maxGlobal || CORE_LIMITS.MAX_SSE_GLOBAL;
    this.maxPerIp = options.maxPerIp || CORE_LIMITS.MAX_SSE_PER_IP;
    this.maxBufferBytes = options.maxBufferBytes || CORE_LIMITS.MAX_SSE_BUFFER_BYTES;

    this.clients = new Set();
    this.perIp = new Map();
  }

  canAccept(ip) {
    if (this.clients.size >= this.maxGlobal) {
      return { allowed: false, reason: 'global_limit' };
    }
    const current = this.perIp.get(ip) || 0;
    if (current >= this.maxPerIp) {
      return { allowed: false, reason: 'ip_limit' };
    }
    return { allowed: true };
  }

  addClient(ip, res) {
    this.clients.add(res);
    this.clientIps = this.clientIps || new Map();
    this.clientIps.set(res, ip);
    this.perIp.set(ip, (this.perIp.get(ip) || 0) + 1);
  }

  removeClient(ip, res) {
    this.clients.delete(res);
    const resolvedIp = ip || this.clientIps?.get(res);
    this.clientIps?.delete(res);
    if (!resolvedIp) return;
    const count = this.perIp.get(resolvedIp) || 1;
    if (count <= 1) {
      this.perIp.delete(resolvedIp);
    } else {
      this.perIp.set(resolvedIp, count - 1);
    }
  }

  broadcast(eventName, data) {
    const payload = typeof data === 'string' ? data : JSON.stringify(data);
    const frame = `event: ${eventName}\ndata: ${payload}\n\n`;

    for (const client of this.clients) {
      try {
        if (client.writableEnded || client.destroyed) {
          this.removeClient(null, client);
          continue;
        }
        if (client.writableLength > this.maxBufferBytes) {
          client.end();
          this.removeClient(null, client);
          continue;
        }
        client.write(frame);
      } catch {
        this.removeClient(null, client);
      }
    }
  }

  heartbeat() {
    for (const client of this.clients) {
      try {
        if (!client.writableEnded && !client.destroyed) {
          client.write(': ping\n\n');
        } else {
          this.removeClient(null, client);
        }
      } catch {
        this.removeClient(null, client);
      }
    }
  }

  get activeCount() {
    return this.clients.size;
  }

  closeAll() {
    for (const client of this.clients) {
      try {
        client.end();
      } catch {}
    }
    this.clients.clear();
    this.perIp.clear();
  }
}
