---
name: python-modern-and-stdlib-backend
description: >-
  Sviluppo di microservizi, worker e bridge CLI Python 3.10+ sia moderni
  (FastAPI, Pydantic v2, SQLAlchemy 2) sia stdlib zero-dipendenze (http.server,
  sqlite3 WAL, file lock cross-platform e subprocess sicuri) (@taylor).
---

# Python Modern & Stdlib Backend (@taylor)

## 1. Concorrenza & File Lock Cross-Platform
- Centralizza `CrossPlatformFileLock` (`fcntl.flock` su POSIX, `msvcrt.locking` con `self.fd.seek(0)` obbligatorio su Windows e apertura `"a+"` non distruttiva).
- Su `sqlite3` locale imposta `PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000;` e serializza le scritture.

## 2. Parsing Strict & Subprocess Sicuri
- Usa `from __future__ import annotations`, type hints verificabili e `json.loads(..., parse_constant=...)` / controlli anti-`NaN`/`INF`.
- Esegui `subprocess.run([...], shell=False, timeout=...)` con path confinati (`os.path.realpath` dentro root), cap su input/output e redazione centralizzata segreti/PII.

## 3. Verifica
- Esegui `unittest` su contesa lock multi-worker, path traversal, cap payload e typing statico.
