---
name: clean-architecture-and-ddd-patterns
description: >-
  Isolamento della business logic pura da framework HTTP, CLI e persistenza tramite
  Value Objects, DTO, Action/Service Pattern, Port/Adapter (DIP) e Specification/Strategy
  in PHP 8.4+, Node ESM e Python (@fowler).
---

# Clean Architecture & DDD Patterns (@fowler)

## 1. Confini Netti & Rimozione Primitive Obsession
- Mantieni il flusso unidirezionale: `Transport (HTTP/CLI) -> DTO/Value Object -> Pure Domain/Action -> Persistence`.
- Sostituisci primitive fragili (stringhe non validate, `float` per valuta, array annidati grezzi) con Value Objects/Enum tipizzati e invarianti validati in costruzione.
- Applica composizione su ereditarietà e la *Rule of Three* contro astrazioni premature.

## 2. Disaccoppiamento dai Framework
- I moduli di dominio puro non devono importare direttamente `node:http`, ORM o SDK esterni; inietta interfacce/Port leggere.

## 3. Verifica
- Esegui test unitari puri in-memory in `< 50ms` senza database né rete, verificando l'assenza di import infrastrutturali nei moduli di dominio.
