---
name: ci-supply-chain-and-observability-hardening
description: >-
  Hardening della supply chain di container e dipendenze (digest pinning, verifica
  SHA-256, .dockerignore) e gestione sicura di daemon long-lived (systemd, launchd,
  ScheduledTask) con probe /healthz e shutdown pulito (@linus).
---

# CI Supply Chain & Observability Hardening (@linus)

## 1. Supply Chain & Container Hardening
- Pinna immagini base con digest/tag immutabili e verifica SHA-256 di installer esterni in `Dockerfile` (vieta `/releases/latest/` non verificati).
- Includi sempre `.dockerignore`, `cap_drop: [ALL]`, `read_only: true` dove possibile, `mem_limit` coerente con `innodb_buffer_pool_size` / `innodb_redo_log_capacity`, e bind porte su `127.0.0.1:` dietro reverse proxy.

## 2. Daemon Long-Lived & Telemetria
- Verifica compatibilità tra sandbox OS e runtime (es. Node.js V8 JIT richiede rimozione di `MemoryDenyWriteExecute=true` in systemd o flag `--jitless`).
- Scrivi log daemon in directory private ruotate (`~/Library/Logs/`, mai segreti in `/tmp/`) e gestisci `SIGTERM` con drain pulito.

## 3. Verifica
- Valida `docker compose config`, testa l'avvio del daemon e verifica `/healthz` + shutdown pulito.
