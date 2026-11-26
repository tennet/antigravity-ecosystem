---
name: mutation-and-anti-theater-qa
description: >-
  Audit qualitativo delle suite di test per eliminare falsi positivi (test theater),
  imporre verifica tramite mutazione/fault-injection, consolidare helper ed
  evitare gate CI silenziosi o exit code 0 fissi (@carmack).
---

# Mutation & Anti-Theater QA (@carmack)

## 1. Eliminazione Test Theater
- Vieta di testare copie inline anziché importare le funzioni reali di produzione, script di stress con `return 0` fisso o skip silenziosi `if exists()` su suite registrate.
- Sostituisci hash hardcoded fragili nei test con calcolo dinamico deterministico anti-drift.

## 2. Mutation & Fault-Injection Gate
- Verifica periodicamente mutanti critici (inversione `<`/`<=` sui boundary, rimozione check auth/path) per provare che la suite diventi `RED` quando il codice si rompe.
- Isola tutti i test filesystem in `os.tmpdir()` / `tempfile` (mai scrivere file temporanei dentro `scratch/`).

## 3. Verifica
- Esegui `./ecosystem test` e `./ecosystem stress` verificando che ogni fallimento propaghi exit code `!= 0`.
