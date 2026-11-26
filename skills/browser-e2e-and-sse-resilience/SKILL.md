---
name: browser-e2e-and-sse-resilience
description: >-
  Collaudo E2E su socket reali e browser headless su flussi autenticati
  (Cookie HttpOnly + EventSource), allineamento timing heartbeat SSE vs watchdog
  client e backpressure TCP reale (@rauch).
---

# Browser E2E & SSE Resilience (@rauch)

## 1. Wire-Over-Mock & Timing SSE
- Affianca ai test in-memory (`dispatchRequest`) chiamate HTTP/SSE reali su `127.0.0.1:0` per verificare timeout socket, `Last-Event-ID`, `MAX_SSE_GLOBAL`/`MAX_SSE_PER_IP` e decremento `perIp` su disconnessione.
- Garantisci che il watchdog browser (`> 20s`) sia sempre maggiore dell'heartbeat server (`10-15s`) per evitare polling spuri.

## 2. No-Fake-UI-Telemetry
- Nessun pulsante interattivo in dashboard può essere approvato se scrive risultati statici nel DOM senza roundtrip API/bridge reale o stato `is_degraded` esplicito.

## 3. Verifica
- Esegui `node --test server/server.test.mjs server/studio_server.test.mjs` e `./scripts/check_mission_control.sh`.
