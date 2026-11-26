---
name: data-retention-erasure-and-log-hygiene
description: >-
  Implementazione tecnica del ciclo di vita dati: rotazione e TTL su log/SSE/daemon,
  pruning backup sync e OutboxEvent, procedure di diritto all'oblio (Art. 15-22
  GDPR) e runbook Data Breach 72h (Art. 33-34) (@dpo).
---

# Data Retention, Erasure & Log Hygiene (@dpo)

## 1. Igiene Log & Pruning Backup
- Evita log non ruotati in `/tmp/` condiviso: usa `~/Library/Logs/` con permessi `0700` o rotazione container (`max-size: 10m`).
- Imposta retention/pruning automatico su `config_backup_*`, `.trash_*` e record `OutboxEvent` `COMPLETED`/`FAILED`; non loggare SQL/stack trace con PII.

## 2. Diritto all'Oblio & Data Breach 72h
- Prevedi procedure di cancellazione/pseudonimizzazione selettiva per tenant o entità preservando i soli log probatori E2/E3 con base legale.
- In caso di incidente, isola l'evidenza immutabile, valuta il rischio e rispetta la finestra di notifica 72h (Art. 33-34 GDPR).

## 3. Verifica
- Controlla permessi `0700`/`0600` su backup/log e testa la cancellazione a cascata su fixture sintetiche.
