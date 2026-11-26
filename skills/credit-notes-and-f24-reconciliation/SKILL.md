---
name: credit-notes-and-f24-reconciliation
description: >-
  Riconciliazione note di credito attive/passive (variazioni IVA art. 26 DPR
  633/72, storni ricavi/costi in ReconcileBalanceAction), scomputo acconti e
  compensazioni crediti in delega F24 (@pacioli).
---

# Credit Notes & F24 Reconciliation (@pacioli)

## 1. Note di Credito & Segni in Riconciliazione
- Non applicare mai `abs()` cieco sulle note di credito: preserva il segno negativo nei controlli di quadratura di `ReconcileBalanceAction` e distingue rettifiche imponibili da variazioni IVA art. 26 DPR 633/72.

## 2. Delega F24 & Compensazioni
- Controlla codici tributo, capienza crediti, limiti di compensazione orizzontale/verticale e scadenza giorno 16.
- Le conferme dispositive F24 richiedono livello probatorio **E2** (`@dpo`).

## 3. Verifica
- Testa fixture CSV/XLSX con note di credito a destra (`10,50-`), parentesi `(1.234,56)` e scomputi F24.
