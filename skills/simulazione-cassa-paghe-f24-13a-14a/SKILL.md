---
name: simulazione-cassa-paghe-f24-13a-14a
description: >-
  Proiezione dei flussi di tesoreria del personale (SimulateCashFlowAction):
  sdoppiamento netto giorno 27 vs F24 DM10/1001 giorno 16 M+1, picchi di
  13a/14a, fondi bilaterali e tracciabilita' dispositiva E2 (@biagi).
---

# Simulazione Cassa Paghe, F24 & 13ª/14ª (@biagi)

## 1. Competenza vs Uscita Finanziaria
- Separa il rateo di competenza B.9 dalle uscite reali di cassa:
  - **Giorno 27 (mese M)**: pagamento stipendi netti.
  - **Giorno 16 (mese M+1)**: versamento F24 (INPS DM10, ritenute IRPEF cod. 1001, addizionali, fondi bilaterali, con slittamento al 1° lavorativo se festivo).

## 2. Stress Test Picchi 13ª / 14ª
- Simula l'impatto cassa di giugno/luglio (14ª), dicembre (13ª + stipendi) e autoliquidazione INAIL, emettendo riepilogo E2 (`@dpo`) e sintesi `@munari`.

## 3. Verifica
- Verifica quadratura cassa su finestra mobile 30/60/90 giorni.
