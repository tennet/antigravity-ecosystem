---
name: semver-changelog-and-deprecation
description: >-
  Governance dei rilasci con Keep a Changelog, derivazione da Conventional
  Commits, SemVer 2.0 multi-artefatto e ciclo di dismissione formale a 3 stadi
  (DEPRECATED -> SUNSET -> REMOVED) (@guido).
---

# SemVer, Changelog & Deprecation (@guido)

## 1. Keep a Changelog & SemVer 2.0
- Mantieni `CHANGELOG.md` aggiornato con sezioni `Added`, `Changed`, `Fixed`, `Security` derivate esclusivamente da modifiche reali verificate.
- Propaga ogni bump di versione in modo atomico tra `plugin.json`, `README.md`, `VADEMECUM.md`, `AGENTS.md`, `INDEX.md` ed `ecosystem.py`.

## 2. Sunset Policy a 3 Stadi
- Prima di rimuovere o sostituire directory/endpoint/script legacy, marca `DEPRECATED` con `[!WARNING]`, fissa data/versione `SUNSET`, poi esegui `REMOVED` solo a migrazione completata.

## 3. Verifica
- Controlla parità versioni e assenza di riferimenti misti obsoleti tramite `doctest_docs.py`.
