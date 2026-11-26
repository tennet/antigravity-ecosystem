---
name: db-concurrency-and-transactional-outbox
description: >-
  Progettazione di scritture ACID ad alta concorrenza, prevenzione Gap Lock MySQL
  8.4, compatibility layer PostgreSQL 16/SQLite WAL, Online DDL e pattern
  Transactional Outbox con worker SKIP LOCKED e idempotenza (@taylor).
---

# DB Concurrency & Transactional Outbox (@taylor)

## 1. Prevenzione Deadlock & MVCC Trap
- Esegui point-lookup non bloccante, poi `lockForUpdate()` solo sulla PK trovata (evita Gap Lock InnoDB su range inesistenti).
- Su recovery dopo duplicate key (`1062` MySQL / `23505` Postgres), usa `lockForUpdate()->firstOrFail()` per superare il Read View `REPEATABLE READ`, e gestisci `SAVEPOINT` su PostgreSQL (`25P02`).
- Applica retry con exponential backoff + full jitter (`15ms–250ms`) sui codici deadlock (`1213`, `1205`, `40P01`, `database is locked`).

## 2. Outbox Idempotente & Multi-Engine
- Evita di generare `OutboxEvent` duplicati per lo stesso aggregato se esiste già un evento `PENDING`/`PROCESSING`.
- Nei worker usa `FOR UPDATE SKIP LOCKED` e indici compositi ESR `(status, created_at)`.

## 3. Verifica
- Collauda in test di concorrenza/transazione: deduplicazione deterministica, assenza di deadlock e idempotenza Outbox.
