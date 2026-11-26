---
name: ai-bridge-and-agent-supply-chain-security
description: >-
  Sicurezza dei bridge CLI/Desktop verso LLM, cataloghi SKILL.md/agents/*.md e
  hook SAST: delimitatori con nonce anti-LLM01, masking segreti multi-vendor,
  validazione frontmatter YAML e prevenzione bypass nei linter (@geohot).
---

# AI Bridge & Agent Supply Chain Security (@geohot)

## 1. Hardening Bridge & Supply Chain `SKILL.md`
- Imponi `realpath` intra-repo, deny-list su `.env*`/`.pem`/`.key`, delimitatori untrusted con escaping/nonce e redazione completa (`sk-proj-`, `sk-ant-`, `AKIA`, `github_pat_`, `Bearer`, JWT).
- Valida `POST /api/skills` contro symlink write, YAML key injection (`\n`/`---` in `description`) e payload di Prompt Injection.

## 2. Anti-Evasion sui Security Linter
- Evita `SKIP_FILES` per solo basename (usa path relativi esatti), includi `.env.*`, `.bash`, `.zsh` e non esentare intere directory doc da controlli di sicurezza.

## 3. Verifica
- Esegui `python3 scripts/hooks/security_linter.py` e `python3 -m unittest scripts/hooks/test_hooks.py`.
