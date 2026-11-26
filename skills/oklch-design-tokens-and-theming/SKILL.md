---
name: oklch-design-tokens-and-theming
description: >-
  Ingegneria dei Design Token percettivi in spazio OKLCH (W3C DTCG), calcolo
  matematico dei contrasti WCAG/APCA, multi-tema Light/Dark/High-Contrast e
  governo dell'Appearance Ledger anti-monocultura (@steve).
---

# OKLCH Design Tokens & Theming (@steve)

## 1. Scale OKLCH & Architettura a 3 Livelli
- Definisci palette 60/30/10 in coordinate reali `oklch(L C H)` organizzate in Primitive -> Semantic -> Component tokens.
- Supporta sempre modalità `light`, `dark`, `@media (prefers-contrast: more)` e `@media (forced-colors: active)` senza perdere bordi o focus ring.

## 2. Contrasto & Alpha Compositing Reale
- Calcola il contrasto compositando le superfici semitrasparenti sul background reale del tema (mai su bianco fisso in dark mode).
- Target minimi: `>= 4.5:1` testo normale, `>= 7.0:1` KPI critici, `>= 3.0:1` bordi UI e testo grande.

## 3. Appearance Ledger
- Registra archetipo, pairing tipografico e token OKLCH usati per evitare di ripetere lo stesso look su deliverable consecutivi.

## 4. Verifica
- Esegui `python3 scripts/taste_checker.py <target> --min-score 95` e verifica manuale su entrambi i temi.
