---
name: dialectic-loop-and-anti-sycophancy
description: >-
  Protocollo dialettico ad anello chiuso (Design -> Attack -> Remediation) per
  eliminare il compiacimento acritico tra agenti, con tetto anti-livelock e
  tie-breaking vincolante (@turing).
---

# Dialectic Loop & Anti-Sycophancy (@turing)

## 1. Regola Anti-Compiacimento
- Vieta approvazioni generiche ("ottimo lavoro") prive di evidenza tecnica o controesempi.
- Su modifiche architetturali, sicurezza o contratti dati, attiva almeno un revisore avversariale (`@geohot`, `@carmack`, `@mitnick`) prima dell'implementazione.

## 2. Ciclo Chiuso & Tetto Anti-Livelock
1. **Proposta**: l'autore (`@werner`/`@fowler`/`@taylor`) espone assunzioni, rischi e piano.
2. **Attacco**: i revisori cercano falle concrete (CWE, race condition, O(N^2), drift).
3. **Remediation**: massimo **2-3 iterazioni**; se persistono stalli, `@turing` emette tie-breaking vincolante o convoca `@qwen`/`@aragon`.

## 3. Verifica
- Registra nel riepilogo finale i rilievi sollevati, le correzioni applicate e le eventuali riserve residue.
