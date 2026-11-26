---
name: redos-safe-parsers-and-llm-guardrails
description: >-
  Progettazione di parser deterministici e regex immuni da Catastrophic
  Backtracking (ReDoS), redazione single-pass su payload multi-MB e
  delimitazione anti-delimiter-hijacking per bridge e tool LLM (@qwen).
---

# ReDoS-Safe Parsers & LLM Guardrails (@qwen)

## 1. Regex Sicure & Single-Pass
- Evita quantificatori annidati ambigui `(a+)+`; tronca l'input al cap massimo (`2048` / `OUTPUT_CAP_BYTES`) *prima* di eseguire regex pesanti su stringhe multi-MB.
- Usa `re.subn()` in singola passata invece di `re.findall()` + `re.sub()` separati.

## 2. Parser & Delimitatori Sicuri
- Nei parser HTML/YAML traccia uno stack reale di profondità per tag (`_ignore_tag_stack`) invece di contatori sbilanciati.
- Neutralizza sempre eventuali marker sentinella (`<<<UNTRUSTED_...>>>`) presenti dentro file letti prima di passarli ai modelli.

## 3. Verifica
- Testa stringhe da 10MB in `< 50ms` (`tests/stress_test_suite.mjs`) e fuzzing breakout dei delimitatori.
