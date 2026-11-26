---
name: ssrf-and-symlink-filesystem-hardening
description: >-
  Hardening verticale su egress outbound (DNS A+AAAA, blocco IPv4/IPv6 privati e
  IPv4-mapped, socket pinning anti-TOCTOU, no redirect) e filesystem locale
  (lstat/realpath per segmento, no lock in /tmp condiviso) (@geohot).
---

# SSRF & Symlink Filesystem Hardening (@geohot)

## 1. Anti-SSRF Dual-Stack
- Risolvi record `A` e `AAAA` prima della connessione, blocca `127.0.0.0/8`, RFC 1918, link-local `169.254.0.0/16`, CGNAT, `::1`, `fc00::/7`, `fe80::/10` e `::ffff:0:0/96`.
- Effettua socket pinning sull'IP validato (anti-DNS rebinding) e disabilita redirect automatici.

## 2. Anti-Symlink & Path Confinement
- Usa sempre `lstatSync` (`!st.isSymbolicLink()`) + `realpathSync` con prefisso `baseDir + path.sep` (mai `startsWith(baseDir)` senza separatore) su file API, skill e bridge.
- Evita lockfile predicibili in `/tmp` condiviso; preferisci directory private `0700`.

## 3. Verifica
- Esegui test di fuzzing symlink e traversal (`node --test tests/adversarial_fuzzing.test.mjs`).
