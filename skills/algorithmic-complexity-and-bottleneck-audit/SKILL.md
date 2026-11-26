---
name: algorithmic-complexity-and-bottleneck-audit
description: >-
  Analisi della complessità asintotica O(N) / memoria, individuazione di
  quadraticità nascoste (slice/count in loop, nested lookup, scan ripetuti),
  benchmark worst-case e ottimizzazione con strutture dedicate (@qwen).
---

# Algorithmic Complexity & Bottleneck Audit (@qwen)

## 1. Caccia alle Quadraticità Nascoste $O(N^2)$
- Evita `content[:match.start()].count("\n")` dentro loop (sostituisci con `bisect` su `line_starts` precomputato in $O(N + K \log N)$).
- Sostituisci deduplicazioni `arr.findIndex(...)` su array in crescita con `Set`/`Map` ($O(1)$ lookup) e riduci scansioni multiple su filesystem a un singolo `os.walk` con potatura `SKIP_DIRS`.

## 2. Benchmark Worst-Case
- Non testare solo input puliti a 0 violazioni: genera fixture worst-case ad alta cardinalità (`10_000` elementi con match multipli) per misurare la curvatura reale.

## 3. Verifica
- Esegui `./ecosystem stress` verificando rapporto di curvatura lineare `< 3.0x`.
