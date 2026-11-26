---
name: ai-schema-drift-and-bridge-qa
description: >-
  QA deterministica per bridge CLI/Desktop AI, sanitizzatori di segreti/PII,
  bundle Context Caching e harness di offline evals anti-schema-drift e
  anti-prompt-injection (@carmack).
---

# AI Schema Drift & Bridge QA (@carmack)

## 1. Boundary & Type Safety Numerica
- Rigetta `bool` (`True`/`False`) nei controlli `isinstance(..., int)` in Python e rifiuta `NaN`/`Infinity`/`-Infinity` in tutti i campi numerici (`cost_estimate` incluso).
- Mantieni parità esatta di `MAX_PROPERTIES_DEPTH` tra validatori PHP (`StoreMemoryNodeRequest`/`UpsertMemoryNodeAction`) e Python (`eval_runner.py`).

## 2. Bridge & Prompt Guardrails QA
- Verifica escaping di delimitatori untrusted (`<<<UNTRUSTED_...>>>`), blocco `.env`/`.pem`/`.key`, cap pre-OOM e redazione completa segreti (`sk-proj-`, `AKIA`, `Bearer`, JWT).
- Controlla freshness SHA-256 del bundle `system_context_v5.json` con fallimento esplicito su drift.

## 3. Verifica
- Esegui `./ecosystem eval` e `python3 -m unittest scripts/evals/test_eval_runner.py`.
