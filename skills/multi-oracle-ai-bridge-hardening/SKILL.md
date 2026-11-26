---
name: multi-oracle-ai-bridge-hardening
description: >-
  Progettazione e sicurezza operativa di bridge CLI/Desktop verso oracoli AI
  eterogenei (@aragon, @qwen), con DLP pre-egress, isolamento anti-IPI e
  consenso multi-modello osservabile (@andrej / @karpathy).
---

# Multi-Oracle AI Bridge Hardening (@andrej)

## 1. DLP Pre-Egress & Path Confinement
- Prima di inviare qualsiasi contesto a bridge esterni, confina `-f` con `realpath` dentro `REPO_ROOT`, blocca `.env*`/`.pem`/`.key` e applica redazione su token multi-vendor (`sk-proj-`, `sk-ant-`, `AKIA`, `AIza`, `ghp_`, `Bearer`, JWT) e PII.
- Usa delimitatori `<<<UNTRUSTED_WORKSPACE_CONTEXT_START/END>>>` neutralizzando eventuali marker interni nel file.

## 2. Cap Anti-OOM & Osservabilità
- Applica `OUTPUT_CAP_BYTES` in lettura e su stdout/clipboard e restituisci DTO strutturati con `status`, `sanitized_secrets_count` ed exit code non-zero in caso di errore.

## 3. Verifica
- Esegui test avversariali sui bridge (`tests/adversarial_fuzzing.test.mjs`) per confermare blocco di `/etc/passwd`, `.env` e payload > cap.
