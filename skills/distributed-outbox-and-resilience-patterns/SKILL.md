---
name: distributed-outbox-and-resilience-patterns
description: >-
  Implementazione di pattern architetturali di tolleranza ai guasti: Transactional
  Outbox (MySQL/Postgres/SQLite/file-atomic), Timeout/Deadline Budget propagation,
  Circuit Breaker, Bulkhead e Backpressure (@werner).
---

# Distributed Outbox & Resilience Patterns (@werner)

## 1. Consistenza Atomica Multi-Engine
- Vieta dual-write diretti (DB + broker/rete fuori transazione). Usa Transactional Outbox (`FOR UPDATE SKIP LOCKED` su MySQL 8.4/Postgres 16, WAL su SQLite, oppure `write-temp + fsync + rename` con coda in-process su file JSON).
- Serializza le scritture concorrenti su file condivisi per evitare lost-update race condition.

## 2. Protezione da Guasti a Cascata
- Propaga sempre `deadline` / `AbortSignal` lungo la call-chain con budget decrescente.
- Non eseguire mai I/O sincrono o subprocess bloccanti (`execFileSync`, `writeFileSync` su `GET`) dentro handler HTTP/SSE; proteggi i worker esterni con semaforo (Bulkhead) e Circuit Breaker (`CLOSED`/`OPEN`/`HALF-OPEN`).

## 3. Verifica
- Testa timeout, broker down, filesystem `read_only` e backpressure SSE su buffer pieni (`503`/`429` con `Retry-After`).
