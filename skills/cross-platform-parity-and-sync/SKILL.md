---
name: cross-platform-parity-and-sync
description: >-
  Governance sistemica della parità tra nodi eterogenei (macOS Apple Silicon,
  Linux, Windows 11), tra sorgente portable/ e installazione ~/.gemini/config/,
  e tra manifest, CANONICAL_AGENTS, evals e UI (@aragon).
---

# Cross-Platform Parity & Sync (@aragon)

## 1. Coerenza Ecosistema End-to-End
- Ogni aggiunta o modifica di un ruolo/skill deve mantenere parità simultanea su:
  1. `portable/engineering-team/` (manifest, regole, agenti) e `~/.gemini/config/plugins/engineering-team`.
  2. `CANONICAL_AGENTS` in `antigravity_reader.mjs`, `AGENT_CANON_MAP` in Studio Server, `team_triage.py` ed `eval_runner.py`.
  3. `portable/system_context_v5.json` (`./ecosystem cache build`).

## 2. Parità Multi-Nodo (3 Mac + 1 Windows 11)
- Verifica compatibilità script `.sh`/`.ps1`, symlink/junction non distruttivi e scrubbing PII prima del sync su Google Drive.

## 3. Verifica
- Esegui `./ecosystem doctor`, `./ecosystem cache status` e `./ecosystem test` per certificare assenza di drift.
