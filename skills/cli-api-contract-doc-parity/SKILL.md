---
name: cli-api-contract-doc-parity
description: >-
  Verifica Docs-as-Code della parità stretta tra superfici eseguibili reali
  (CLI, route HTTP/SSE, /healthz, registry agenti/skill, bundle cache) e
  documentazione Reference, bloccando path locali e invenzioni (@guido).
---

# CLI & API Contract Doc Parity (@guido)

## 1. Principio Zero Invenzioni
- Documenta esclusivamente flag CLI (`./ecosystem --help`), endpoint/metodi HTTP reali (`GET` vs `POST`), file esistenti e test realmente eseguiti.
- Vieta URL `file:///Users/...` o `C:\Users\...` nei Markdown versionati: usa sempre path relativi al repository.

## 2. Parità Roster, Skill & Cache
- Assicura corrispondenza esatta tra agenti in `portable/engineering-team/agents/`, tabelle in `AGENTS.md`/`README.md`/`VADEMECUM.md`, `skills/README.md` e `portable/system_context_v5.json`.

## 3. Verifica
- Esegui `python3 scripts/doctest_docs.py` e `./ecosystem cache status` prima della chiusura in Fase 5.
