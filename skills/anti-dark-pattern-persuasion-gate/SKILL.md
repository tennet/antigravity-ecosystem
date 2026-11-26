---
name: anti-dark-pattern-persuasion-gate
description: >-
  Quality gate pre-rilascio (con @dpo e @geohot) per rilevare ed eliminare dark
  pattern (falsa scarsità/urgenza, confirmshaming, costi nascosti, consenso
  pre-spuntato, social proof sintetico) tutelando fiducia e GDPR (@cialdini).
---

# Anti-Dark-Pattern Persuasion Gate (@cialdini)

## 1. Blacklist Dark Pattern
- Blocca categoricamente: timer o stock finti, *confirmshaming* ("No, preferisco perdere soldi"), checkbox pre-spuntate, costi/vincoli nascosti fino all'ultimo step, recensioni o contatori sintetici non reali.

## 2. Gate Congiunto `@dpo` & `@geohot`
- Verifica conformità a GDPR Art. 7, ePrivacy e DSA Art. 25 prima di approvare qualsiasi flusso di iscrizione o vendita.

## 3. Verifica
- Emetti verdetto esplicito `[APPROVATO]` / `[RESPINTO]` allegando esito della checklist anti-dark-pattern.
