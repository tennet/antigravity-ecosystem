---
name: webroot-and-proxy-redteam-probing
description: >-
  Verifica attiva non distruttiva di webroot, configurazioni Nginx/Caddy/Apache,
  ereditarietà header di sicurezza, precedenza regex vs prefisso e bypass
  autenticazione dietro reverse proxy (@mitnick).
---

# Webroot & Proxy Red Team Probing (@mitnick)

## 1. Audit Statico Proxy & Precedenza Regex
- Controlla che nessuna `location` con `add_header Cache-Control` azzeri l'ereditarietà dei security header del blocco `server`.
- Verifica che regex statiche (`.svg`, `.js`) non bypassino protezioni su `/storage/` esponendo SVG inline senza `nosniff` e `CSP sandbox`.
- Blocca estensioni sensibili (`.env*`, `.git`, `.sqlite`, `.db`, `.bak`, `.tar`, `.zip`).

## 2. Sonde Non Distruttive & Anti-Spoofing
- Testa `Host: localhost` e `X-Forwarded-Proto`/`X-Forwarded-For` su ambienti di test per verificare che il backend non accetti bypass auth su IP loopback quando dietro proxy.
- Controlla flag `HttpOnly`, `SameSite=Strict`, `Secure` sui cookie e rimozione header `Server`.

## 3. Verifica
- Classifica ogni rilievo come `[EXPLOITABLE - RUNTIME]`, `[STATICALLY INFERRED]` o `[NOT TESTED]` e allega probe riproducibile.
