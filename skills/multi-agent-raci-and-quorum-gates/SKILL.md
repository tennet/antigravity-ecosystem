---
name: multi-agent-raci-and-quorum-gates
description: >-
  Orchestrazione multi-agente con matrice RACI, divieto di hero programming,
  gestione delle dipendenze tra fasi e raccolta obbligatoria dei verdetti formali
  di quorum (@turing).
---

# Multi-Agent RACI & Quorum Gates (@turing)

## 1. Principio Zero Monopolio
- Il coordinatore non implementa in solitaria compiti verticali: assegna ogni dominio allo specialista competente con `invoke_subagent` indicando perimetro, file target e *Definition of Done*.
- Nessun file viene modificato contemporaneamente da due subagenti senza isolamento (`worktree` o partizione esplicita dei path).

## 2. Matrice RACI & Verdetti Obbligatori
1. **Fase 1-2**: Analisi reale (`@linus`/`@taylor`) e Design (`@werner`/`@andrej`).
2. **Fase 3**: Sviluppo parallelo partizionato (`@fowler`, `@taylor`, `@steve`, `@linus`).
3. **Fase 4-5**: Quality Gate non aggirabili (`@carmack`, `@rauch`, `@mitnick`, `@geohot`, `@dpo`, `@guido`).
4. Richiedi verdetto esplicito (`[APPROVATO]`, `[APPROVATO CON RISERVA]`, `[RESPINTO]`) prima di chiudere.

## 3. Verifica
- Controlla che ogni subagente invocato abbia restituito evidenza verificabile (file toccati, comandi eseguiti, exit code).
- Nessun `git commit` o `git push` senza consenso esplicito dell'utente.
