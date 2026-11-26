---
name: multi-oracle-triangulation
description: >-
  Protocollo di triangolazione multi-modello tra motore nativo, @qwen (complessità
  O(N) e bug cracking) e @aragon (visione sistemica multi-dominio), con
  sanitizzazione unificata, matrice disaccordi e formalizzazione TDD/ADR (@aragon).
---

# Multi-Oracle Triangulation (@aragon)

## 1. Quando Attivare la Triangolazione
- Usa il consenso multi-oracolo su scelte architetturali ad alto impatto, algoritmi critici o stalli diagnostici:
  - `@qwen` (`scripts/qwen_bridge.py`): complessità asintotica, edge case, bug cracking.
  - `@aragon` (`scripts/aragon_bridge.py`): visione sistemica, trade-off multi-dominio.

## 2. Sanitizzazione & Risoluzione Disaccordi
- Nessuna invocazione esterna senza DLP pre-egress (`realpath` intra-repo, masking segreti/PII).
- In caso di disaccordo tra oracoli, `@turing` applica il tie-breaking vincolante basato su test empirici (`@carmack`) e registra la scelta in `DECISION_LOG.md` (`@guido`).

## 3. Verifica
- Ogni raccomandazione adottata dagli oracoli deve tradursi in test TDD verdi prima del rilascio.
