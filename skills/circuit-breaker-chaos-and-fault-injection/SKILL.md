---
name: circuit-breaker-chaos-and-fault-injection
description: >-
  Harness locale di fault-injection e chaos testing per verificare Circuit
  Breaker (CLOSED/OPEN/HALF-OPEN), bulkhead, deadline propagation e trasparenza
  del degrado (is_degraded) sotto reti latenti (@rauch).
---

# Circuit Breaker Chaos & Fault Injection (@rauch)

## 1. Fault-Injection Controllata
- Simula latenze con jitter (`100ms–1500ms`), burst `429 Retry-After`, `5xx`, connection reset e frame JSON/SSE troncati a metà stream.
- Verifica che nessun endpoint ritorni `200 OK` opaco su guasto a valle senza `is_degraded: true` (preferendo `503` RFC 7807 quando fail-closed).

## 2. Transizioni Circuit Breaker & Bulkhead
- Collauda apertura circuito su soglia errori, blocco rapido (`fail-fast`) in stato `OPEN`, sonda singola in `HALF-OPEN` e isolamento code subprocess (semaforo max worker).

## 3. Verifica
- Esegui test di caos e saturazione socket (`node --test tests/stress_test_suite.mjs`) verificando zero crash ed errori 500 = 0.
