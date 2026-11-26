---
name: cross-runtime-ipc-and-contract-parity
description: >-
  Verifica E2E dei confini IPC tra CLI Python, server Node.js e bridge subprocess,
  e validazione Consumer-Driven Contract / parity tra server paralleli, shared
  kernel e probe shell (@rauch).
---

# Cross-Runtime IPC & Contract Parity (@rauch)

## 1. Confini IPC Python ↔ Node ↔ Shell
- Collauda invocazioni `execFile` asincrone (mai `execFileSync` bloccanti sull'event loop), propagazione exit code, gestione `SIGINT`/`SIGTERM` e file lock cross-OS.
- Verifica che gli script probe (`check_mission_control.sh`, `stress_test.py`) non ritornino `0` silenziosamente quando il target è offline o degradato.

## 2. Cross-Server Contract Parity
- Verifica che `core_server.mjs`, `mission_control_server.mjs` e `mission_control_studio_server.mjs` condividano schemi `/healthz`, RFC 7807, cookie security e chiavi `CANONICAL_AGENTS`/`ALL_STATION_AGENTS` con `team_triage.py` ed `eval_runner.py`.

## 3. Verifica
- Esegui `node --test server/core_server.test.mjs server/server.test.mjs server/studio_server.test.mjs` dopo ogni modifica contrattuale.
