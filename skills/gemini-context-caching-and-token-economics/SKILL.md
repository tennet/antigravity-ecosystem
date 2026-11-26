---
name: gemini-context-caching-and-token-economics
description: >-
  Architettura economica multi-tier (Tier 0-3), ottimizzazione di Google Gemini
  Context Caching (cachedContents), tuning dinamico del thinking_budget e
  riduzione dell'overhead di contesto multi-agente (@andrej / @karpathy).
---

# Gemini Context Caching & Token Economics (@andrej)

## 1. Model Tiering & Thinking Budget
- Instrada ogni compito sul Tier minimo sufficiente: `Tier 0` (AST/Regex 0 token) -> `Tier 1` (Flash) -> `Tier 2` (Pro) -> `Tier 3` (Argon/Oracoli).
- Imposta `thinking_budget = 0` per JSON/triage, `1024-2048` per refactoring/TDD, `4096-8192` per audit complessi.

## 2. Context Caching & Prompt Diet
- Mantieni il bundle canonico sopra la soglia hardware (`>= 32,768` token) con fingerprint SHA-256 (`./ecosystem cache build`).
- Escludi dal contesto statico globale i pack on-demand dormienti (Stanze Fenice/Stampa, pack terzi non usati).

## 3. Verifica
- Esegui `./ecosystem tokens` e `python3 tests/token_economics_stress.py` verificando zero drift del bundle.
