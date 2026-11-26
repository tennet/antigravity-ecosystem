---
name: oic12-double-entry-ledger
description: >-
  Riclassificazione civilistica OIC 12 (Stato Patrimoniale art. 2424 c.c. e Conto
  Economico art. 2425 c.c.), normalizzazione segni fisiologici Dare/Avere su
  mastri, quadratura al centesimo e ponte Utile vs Cassa (@pacioli).
---

# OIC 12 Double-Entry Ledger (@pacioli)

## 1. Quadratura & Segni Fisiologici
- Usa esclusivamente aritmetica decimale esatta (`Decimal` / centesimi interi, mai `float`).
- Verifica che la somma algebrica Dare/Avere quadri al centesimo e preserva i segni fisiologici (ricavi, costi, rettifiche).

## 2. Ponte Utile vs Cassa
- Distingui sempre il risultato economico di competenza dalla liquidità reale disponibile sul conto corrente, spiegando gli scostamenti per crediti/debiti, IVA e investimenti.

## 3. Verifica
- Esegui test di quadratura automatica su mastri positivi, negativi e a saldo zero senza tolleranze silenziose.
