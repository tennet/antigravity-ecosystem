---
name: architecture-fitness-and-adr-governance
description: >-
  Definizione ed esecuzione di Fitness Functions architetturali per prevenire
  dead kernel, duplicazioni di primitive critiche, drift topologico e governance
  formale degli ADR in DECISION_LOG.md (@werner).
---

# Architecture Fitness & ADR Governance (@werner)

## 1. Fitness Functions Anti-Drift
- **Zero Dead-Kernel**: ogni modulo condiviso (es. `server/lib/core_server.mjs`) deve essere realmente importato dagli entrypoint invece di duplicare primitive critiche (`sendProblem`, `constantTimeEquals`, `SseHub`).
- **Topology & Bind Parity**: porte default, bind `HOST` fail-closed (`127.0.0.1`) ed entrypoint devono coincidere tra codice server, Docker, systemd, launchd e script CLI.
- **Plugin & Roster Parity**: verifica che sorgente (`portable/`) e runtime (`~/.gemini/config/plugins/`) siano allineati.

## 2. Governance ADR
- Ogni cambio di topologia, contratto API o modulo condiviso deve aggiungere una riga in `DECISION_LOG.md` (Contesto, Decisione, Stato, Conseguenze).

## 3. Verifica
- Esegui controlli automatici di import e parità porte/versioni prima di approvare Fase 2 e Fase 5.
