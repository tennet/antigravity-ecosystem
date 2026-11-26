---
name: llm-structured-output-and-drift-testing
description: >-
  Ingegneria del constrained decoding, versionamento dei JSON Schema, replay
  offline di payload grezzi multi-provider e metriche di consistenza statistica
  per prevenire schema drift (@andrej / @karpathy).
---

# LLM Structured Output & Drift Testing (@andrej)

## 1. JSON Schema Sicuri & Replay Offline
- Definisci schemi chiusi (`enum`, tipi stretti, limiti profondità anti-DoS, zero `NaN`/`INF`).
- Conserva Golden Raw Payload anonimizzati (`candidates`/`groundingMetadata` Gemini, `output`/`annotations` OpenAI) e `drift_samples` negativi per test offline a zero token.

## 2. Tassonomia Differenziale dei Fallimenti
- Distingui `429/5xx` transitorio da `grounding` vuoto lecito, rifiuto semantico e `schema_mismatch` (`is_degraded = True` con `grounding_mode` in `{'synthetic_fallback', 'degraded'}`).

## 3. Verifica
- Esegui `python3 scripts/evals/eval_runner.py` verificando `Schema Compliance = 100%` e stabilità multi-run `Pass^k`.
