---
name: localhost-cockpit-and-csp-hardening
description: >-
  Protezione di cockpit locali, dashboard single-file ed endpoint HTTP loopback/LAN:
  divieto bypass auth su loopback dietro proxy, difesa DNS rebinding, CSRF
  fail-closed, rate-limit uniforme e CSP strict SHA-256 (@geohot).
---

# Localhost Cockpit & CSP Hardening (@geohot)

## 1. Auth Fail-Closed & Anti-Proxy Bypass
- Imposta bind default `127.0.0.1` e non bypassare mai `isAuthorized()` per IP loopback quando `authEnabled === true` (un reverse proxy locale inoltrerebbe traffico esterno come `127.0.0.1`).
- Valida `Host` contro DNS rebinding e applica `isAuthBlocked`/`recordAuthFailure` uniformemente su tutte le rotte `/api/*`.

## 2. CSRF & CSP Strict
- Sui `POST`, valida token reale (non `startsWith('Bearer ')`) o header `X-Requested-With` + `Origin`/`Referer` coerenti.
- Usa `script-src 'sha256-...'`, `frame-ancestors 'none'`, zero `innerHTML` e aggiungi flag `Secure` sui cookie dietro HTTPS.

## 3. Verifica
- Testa su socket reali bypass loopback, CSRF con Bearer falso e hash CSP (`server/server.test.mjs`).
