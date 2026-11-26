---
name: concurrency-deadlock-and-bug-cracking
description: >-
  Diagnostica eziologica di race condition, deadlock, lock file inter-processo
  cross-platform (flock/msvcrt), starvation, contention SQLite WAL/InnoDB e
  riproduzione deterministica tramite chaos harness (@qwen).
---

# Concurrency, Deadlock & Bug Cracking (@qwen)

## 1. Lock File & Race Condition
- Verifica che ogni lock cross-platform usi apertura `"a+"` non distruttiva e `self.fd.seek(0)` su Windows prima di `msvcrt.locking`.
- Evita lock globali unici in `/tmp` condiviso: usa lock scoped per repository/risorsa e gestione stale-PID.

## 2. Analisi Eziologica di Stallo
- Quando un test fallisce in modo intermittente, riproduci il difetto con stress concorrente multi-worker prima di proporre patch, distinguendo deadlock DB (`1213`/`40P01`), lost-update su JSON e saturazione event-loop.

## 3. Verifica
- Esegui `python3 scripts/chaos_sync_test.py` e test di concorrenza verificando 0 record corrotti.
