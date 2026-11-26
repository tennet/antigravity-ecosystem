---
name: costo-lavoro-b9-e-kpi-marginalita
description: >-
  Scomposizione analitica del costo effettivo del personale (Voce B.9 OIC 12),
  calcolo deterministico dei ratei differiti (13a, 14a, ferie, ROL, TFR) e
  controllo KPI di marginalita' (Labor Cost Ratio 30-36%, Prime Cost <68%) (@biagi).
---

# Costo Lavoro B.9 & KPI Marginalità (@biagi)

## 1. Scomposizione Voce B.9 (OIC 12)
- Mappa separatamente B.9a (salari/stipendi), B.9b (oneri sociali INPS/INAIL), B.9c (TFR), B.9d (fondi/quiescenza) e B.9e (altri costi).
- Calcola i ratei differiti (13ª, 14ª, ferie, ROL) con aritmetica decimale esatta (`Decimal`/centesimi), mai `float`.

## 2. KPI di Marginalità Operativa
- Monitora **Labor Cost Ratio** (target 30-36% sui ricavi) e **Prime Cost** (< 68% sommato al food/material cost) segnalando derive per sede.

## 3. Verifica
- Esegui test su mesi da 28/30/31 giorni e chiusura di fine anno con `@carmack`.
