---
name: supply-chain-and-agent-surface-redteam
description: >-
  Valutazione avversariale etica su build supply chain (Docker/Composer), gap
  dei linter/eval di sicurezza, bridge locali verso LLM e file di istruzioni/skill
  modificabili a runtime (@mitnick).
---

# Supply Chain & Agent Surface Red Team (@mitnick)

## 1. Superficie d'Attacco Agentica & Bridge
- Testa i bridge LLM (`aragon_bridge.py`, `qwen_bridge.py`) per verificare: path confinement su `-f`, blocco `.env`/`.pem`/`.key`, escaping delimitatori untrusted e copertura redazione segreti.
- Verifica che endpoint runtime (es. `POST /api/skills`, `POST /api/directives`) non consentano YAML injection, symlink write o Prompt Injection persistente in `SKILL.md`.

## 2. Evasion Matrix sui Gate Automatici
- Controlla i security linter per individuare estensioni escluse (`.env.*`, `.bash`, `.zsh`), `SKIP_FILES` aggirabili per basename o esenzioni di intere cartelle.

## 3. Verifica
- Aggiungi ogni bypass scoperto come test deterministico permanente in `tests/adversarial_fuzzing.test.mjs`.
