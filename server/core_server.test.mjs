import test from 'node:test';
import assert from 'node:assert/strict';
import {
  isLoopbackHost,
  isAllowedLoopbackHostHeader,
  constantTimeEquals,
  parseCookies,
  extractHtmlCsp,
  sendProblem,
  getLocalLanAddresses,
  IpSecurityTracker,
  SseHub
} from './lib/core_server.mjs';

test('core_server: isLoopbackHost validates loopback addresses', () => {
  assert.equal(isLoopbackHost('127.0.0.1'), true);
  assert.equal(isLoopbackHost('localhost'), true);
  assert.equal(isLoopbackHost('::1'), true);
  assert.equal(isLoopbackHost('192.168.1.10'), false);
  assert.equal(isLoopbackHost('0.0.0.0'), false);
});

test('core_server: isAllowedLoopbackHostHeader prevents DNS rebinding', () => {
  assert.equal(isAllowedLoopbackHostHeader('127.0.0.1:8787'), true);
  assert.equal(isAllowedLoopbackHostHeader('localhost:8787'), true);
  assert.equal(isAllowedLoopbackHostHeader('[::1]:8787'), true);
  assert.equal(isAllowedLoopbackHostHeader('evil-rebinding.com:8787'), false);
  assert.equal(isAllowedLoopbackHostHeader('attacker.xyz'), false);
});

test('core_server: constantTimeEquals validates equality timing-safely', () => {
  assert.equal(constantTimeEquals('secret-token-1234', 'secret-token-1234'), true);
  assert.equal(constantTimeEquals('secret-token-1234', 'secret-token-5678'), false);
  assert.equal(constantTimeEquals('', ''), false);
  assert.equal(constantTimeEquals('a', 'aa'), false);
});

test('core_server: parseCookies parses cookie string securely', () => {
  const parsed = parseCookies('mc_auth=cookie123; session=xyz; theme=dark');
  assert.equal(parsed.mc_auth, 'cookie123');
  assert.equal(parsed.session, 'xyz');
  assert.equal(parsed.theme, 'dark');
  assert.equal(parseCookies(null).test, undefined);
});

test('core_server: extractHtmlCsp ensures frame-ancestors none', () => {
  const html = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\';">';
  const csp = extractHtmlCsp(html);
  assert.match(csp, /frame-ancestors 'none'/);
});

test('core_server: IpSecurityTracker enforces rate-limit and brute-force lockouts', () => {
  const tracker = new IpSecurityTracker({
    rateLimitMax: 5,
    authFailMax: 3
  });

  const ip = '192.168.1.200';
  for (let i = 0; i < 5; i++) {
    assert.equal(tracker.isRateLimited(ip), false);
  }
  assert.equal(tracker.isRateLimited(ip), true);

  assert.equal(tracker.isAuthBlocked(ip), false);
  tracker.recordAuthFailure(ip);
  tracker.recordAuthFailure(ip);
  assert.equal(tracker.isAuthBlocked(ip), false);
  tracker.recordAuthFailure(ip);
  assert.equal(tracker.isAuthBlocked(ip), true);

  tracker.clearAuthFailure(ip);
  assert.equal(tracker.isAuthBlocked(ip), false);
});

test('core_server: SseHub manages clients and respects connection caps', () => {
  const hub = new SseHub({ maxGlobal: 2, maxPerIp: 1 });
  const ip1 = '127.0.0.1';
  const ip2 = '192.168.1.50';

  assert.equal(hub.canAccept(ip1).allowed, true);
  const fakeRes1 = {
    writableLength: 0,
    write() {},
    end() {}
  };
  hub.addClient(ip1, fakeRes1);
  assert.equal(hub.activeCount, 1);

  // Per-IP limit
  assert.equal(hub.canAccept(ip1).allowed, false);
  assert.equal(hub.canAccept(ip1).reason, 'ip_limit');

  // Second client from different IP allowed
  assert.equal(hub.canAccept(ip2).allowed, true);
  const fakeRes2 = {
    writableLength: 0,
    write() {},
    end() {}
  };
  hub.addClient(ip2, fakeRes2);
  assert.equal(hub.activeCount, 2);

  // Global limit reached
  const ip3 = '10.0.0.1';
  assert.equal(hub.canAccept(ip3).allowed, false);
  assert.equal(hub.canAccept(ip3).reason, 'global_limit');

  // Client removal
  hub.removeClient(ip1, fakeRes1);
  assert.equal(hub.activeCount, 1);
  assert.equal(hub.canAccept(ip1).allowed, true);

  hub.closeAll();
  assert.equal(hub.activeCount, 0);
});
