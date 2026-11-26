---
name: safe-legacy-refactoring
description: >-
  Refactoring incrementale a comportamento invariante su codebase legacy o
  monolitiche (PHP/Laravel, Node ESM, Python) tramite Seam Points, Characterization
  Tests, Strangler Fig e micro-trasformazioni Fowler (@fowler).
---

# Safe Legacy Refactoring (@fowler)

## 1. Rete di Salvataggio Obbligatoria
- Prima di toccare funzioni monolitiche o moduli accoppiati, individua un *Seam* e scrivi *Characterization Tests* che fissino il comportamento osservabile attuale (`Green` prima di iniziare).
- Vieta riscritture Big-Bang: procedi per micro-passi atomici e reversibili (*Extract Function*, *Split Phase*, *Introduce Parameter Object*).

## 2. Decomposizione Incrementale
1. Separa I/O e parsing dalla logica di trasformazione pura.
2. Sostituisci catene `if/elif` ripetitive con tabelle dichiarative o polimorfismo/Strategy.
3. Riesegui la suite di test dopo ogni singola trasformazione.

## 3. Verifica
- Confronta snapshot JSON / Golden Master pre e post refactoring (diff strutturale == 0) e verifica che tutti i test `@carmack` restino verdi.
