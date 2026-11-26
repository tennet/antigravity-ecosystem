---
name: code-smell-and-coupling-metrics
description: >-
  Analisi statica deterministica Tier 0 (zero LLM) di code smell, duplicazioni
  cross-modulo, complessità ciclomatica, nesting depth, accoppiamento e drift di
  costanti per prevenire il debito tecnico in CI (@fowler).
---

# Code Smell & Coupling Metrics (@fowler)

## 1. Soglie Quantitative & Smell Catalog
- Monitora localmente con analisi statica AST/regex:
  - *Long Function*: funzioni > 80 righe o nesting depth > 4.
  - *Shotgun Surgery*: costanti canoniche (es. `MODEL_PRICING`, `CANONICAL_AGENTS`, helper ANSI) duplicate in >= 2 file.
  - *God Module*: file con responsabilità miste (CLI + I/O + regole dominio).

## 2. Prioritizzazione Basata su Hotspot
- Incrocia frequenza di modifica (`git log`) e complessità per intervenire prima sui file ad alto churn invece di refattorizzare codice stabile senza motivo.

## 3. Verifica
- Esegui controllo statico sui file modificati verificando riduzione di duplicazioni e rispetto delle soglie prima del merge.
