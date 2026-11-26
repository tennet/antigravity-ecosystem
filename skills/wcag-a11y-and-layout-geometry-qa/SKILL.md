---
name: wcag-a11y-and-layout-geometry-qa
description: >-
  Audit ingegneristico e test automatizzati di accessibilità interattiva (WCAG 2.2
  AA/AAA, ARIA APG, keyboard-only) e geometria spaziale anti-collisione (IoU = 0,
  safe buffer >= 16px, touch target >= 44px, input >= 16px) (@steve).
---

# WCAG A11y & Layout Geometry QA (@steve)

## 1. Accessibilità Interattiva & Anti-Daltonismo
- Implementa pattern ARIA APG completi: modali/drawer con `Escape` + focus trap + restore focus, `aria-label` su ogni bottone icona/simbolo, `<label for>` associato agli input e `aria-live="polite"` throttled per feed SSE.
- Non affidare mai uno stato al solo colore: abbina sempre **Icona + Etichetta testuale**.

## 2. Ergonomia Mobile & Geometria `IoU = 0`
- Garantisci touch target `>= 44x44px`, input/select `>= 16px` su mobile (anti auto-zoom iOS) e `scrollWidth <= clientWidth` su `375px`, `768px`, `1280px`, `1440px`.
- Verifica assenza di sovrapposizioni tra bounding box (`IoU = 0`, margine minimo `>= 16px`).

## 3. Verifica
- Esegui navigazione completa da tastiera (`Tab`, `Shift+Tab`, `Frecce`, `Escape`) e `taste_checker.py --strict --min-score 95`.
