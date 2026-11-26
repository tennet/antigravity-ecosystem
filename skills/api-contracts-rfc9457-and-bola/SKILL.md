---
name: api-contracts-rfc9457-and-bola
description: >-
  Hardening di contratti API Laravel/Node/Python con errori standard RFC 9457,
  isolamento multi-tenant anti-BOLA end-to-end, DTO immutabili e serializzazione
  Eloquent sicura con preventLazyLoading (@taylor).
---

# API Contracts RFC 9457 & Anti-BOLA (@taylor)

## 1. Isolamento Multi-Tenant & Validazione Invarianti
- Applica doppia barriera anti-BOLA/IDOR: scope espliciti su Model/Action (`forTenant($tenantId)`) e foreign key composite DB `(tenant_id, id)` dove possibile.
- Verifica `MAX_PROPERTIES_DEPTH` e divieto `NaN`/`INF` sia nel `FormRequest` sia nel DTO/Action (se invocati da CLI/Job fuori HTTP).

## 2. Coerenza Eager-Load ↔ Resource
- Ogni colonna letta da `JsonResource` deve essere inclusa nel `select()` degli scope eager-loaded (`scopeWithKnowledgeGraph`) per evitare attributi `null` silenziosi o `MissingAttributeException`.
- Usa `cursorPaginate()` deterministico con tie-breaker univoco e `Relation::enforceMorphMap()`.

## 3. Verifica
- Esegui Feature test multi-tenant (cross-tenant rejection), test con `Model::preventLazyLoading()` attivo e test su payload profondi/NaN.
