---
name: api-contract-and-rfc9457-design
description: >-
  Progettazione e validazione formale di contratti API (OpenAPI 3.1, JSON Schema
  strict, errori RFC 9457 application/problem+json, Idempotency-Key e contract
  parity tra endpoint e client) (@werner).
---

# API Contract & RFC 9457 Design (@werner)

## 1. Contratti Tipizzati & Errori RFC 9457
- Specifica ogni endpoint con OpenAPI 3.1 / JSON Schema strict (vietati `any` o `object` privi di `properties`).
- Tutte le risposte `4xx`/`5xx` devono emettere `Content-Type: application/problem+json` con `type`, `title`, `status`, `detail`, `instance`, `code` e zero stack trace; su metodo `HEAD` body sempre vuoto.

## 2. Degradazione Esplicita & Mutazioni Idempotenti
- Vieta risposte `200 OK` opache su errori a valle: se degradato, esponi `is_degraded: true` e `degraded_reason` tipizzato (oppure `503`).
- Richiedi `Idempotency-Key` o controllo concorrenza ottimistica (`ETag`/`If-Match`) sulle rotte di mutazione.

## 3. Verifica
- Verifica contract parity tra server paralleli (es. Live vs Studio `/healthz`, `/api/live`, `/api/stream`) e validazione schema automatica nei test.
