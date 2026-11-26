---
name: declarative-svg-and-isometric-viz
description: >-
  Progettazione sicura e accessibile di grafici SVG parametrici, mappe isometriche
  2.5D, connettori Bézier e animazioni telemetriche SSE a 60fps con zero innerHTML
  e zero memory leak (@steve).
---

# Declarative SVG & Isometric Viz (@steve)

## 1. Costruzione DOM-Only & Proiezioni 2.5D
- Costruisci ogni nodo SVG esclusivamente via `document.createElementNS` / helper `svgEl` (zero `innerHTML`, zero concatenazione stringhe XML).
- Calcola matematicamente il `viewBox` dalle coordinate proiettate `(u, v, z) -> (x, y)` per prevenire clipping o sovrapposizioni tra postazioni e label.

## 2. Animazioni 60fps & Accessibilità SVG
- Cancella sempre `requestAnimationFrame` e timer allo switch tab/unmount.
- Rispetta `@media (prefers-reduced-motion: reduce)` disattivando animazioni continue e rendendo leggibile lo stato statico.
- Aggiungi `role="img"`, `<title>`, `<desc>` e hit-area `>= 44x44px` navigabili da tastiera sui nodi interattivi.

## 3. Verifica
- Esegui test mock DOM (`node:test`) sul renderer isometrico e verifica zero errori console/CSP nel browser.
