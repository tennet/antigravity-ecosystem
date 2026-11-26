---
name: systemic-blast-radius-and-contracts
description: >-
  Analisi preventiva del raggio d'impatto (blast radius) su modifiche trasversali:
  traccia dipendenze tra DB (@taylor), API/SSE (@werner/@rauch), sicurezza
  (@geohot/@mitnick), GDPR (@dpo) e UI/CSP (@steve) con piano rollback (@aragon).
---

# Systemic Blast Radius & Contracts (@aragon)

## 1. Mappa del Blast Radius Pre-Modifica
- Prima di modificare un contratto condiviso (schema DB, DTO, evento SSE, `CANONICAL_AGENTS`, CSP):
  1. Elenca tutti i producer e consumer cross-runtime (PHP, Python, Node ESM, HTML/JS).
  2. Verifica compatibilità retroattiva e impatti su test, cache SHA-256 e deploy.
  3. Definisci il punto di rollback atomico prima di iniziare le modifiche.

## 2. Verifica Multi-Dominio
- Richiedi check incrociato solo ai guardiani dei domini effettivamente toccati dal raggio d'impatto.
- Esegui la suite unificata `./ecosystem test` dopo l'integrazione finale.
