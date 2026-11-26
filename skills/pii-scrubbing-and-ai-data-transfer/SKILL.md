---
name: pii-scrubbing-and-ai-data-transfer
description: >-
  Sanitizzazione deterministica PII (CF, P.IVA, IBAN, email, telefono, path)
  prima di memorie condivise o bridge AI esterni, governance trasferimenti
  extra-UE (Capo V GDPR, TIA/SCC) e obblighi AI Act (@dpo).
---

# PII Scrubbing & AI Data Transfer (@dpo)

## 1. Sanitizzazione Integrale Pre-Sync & Pre-Bridge
- Applica `scrub_pii` su tutti i campi di record condivisi (non solo `observations`, ma anche `name`, `from`, `to` prima del checksum) per email, Codice Fiscale, IBAN, Bearer token e path `/Users/` / `/home/` / `C:\Users\`.
- Blocca in modo fail-closed l'invio di dati reali o cedolini/clienti verso bridge AI esterni (`aragon_bridge.py`, `qwen_bridge.py`).

## 2. Capo V GDPR & AI Act
- Verifica base di trasferimento extra-UE (TIA, SCC, flag `--no-session-persistence` / zero-retention API) e rispetta gli obblighi AI Act (Allegato III alto rischio per paghe/lavoro Fenice, trasparenza Art. 50 per contenuti Stampa).

## 3. Verifica
- Esegui `python3 -m unittest scripts/hooks/test_hooks.py` verificando mascheramento completo PII e assenza di dati reali in `knowledge_graph_unified.jsonl`.
