---
name: ires-irap-prefiscal-prudence
description: >-
  Stima prudenziale pre-fisco d'esercizio IRES (24%, TUIR) e IRAP, tracciamento
  variazioni fiscali in aumento/diminuzione, interessi passivi art. 96 TUIR e
  accantonamento imposte senza falsa precisione (@pacioli).
---

# IRES & IRAP Pre-Fiscal Prudence (@pacioli)

## 1. Principio di Prudenza Fiscale
- Calcola la base imponibile IRES (24%) e IRAP partendo dal risultato civilistico OIC 12 e applicando separatamente variazioni in aumento (compensi amministratori non pagati, quote indeducibili) e in diminuzione.
- Marca sempre le stime infrannuali come `Provvisorio` fino alla chiusura d'esercizio.

## 2. Scomputi & Crediti
- Scomputa acconti già versati e crediti d'imposta verificati (es. Transizione 4.0) solo in presenza di documentazione tracciata.

## 3. Verifica
- Verifica ogni calcolo con dataset sintetici (mai dati reali non anonimizzati in prompt/test, gate `@dpo`).
