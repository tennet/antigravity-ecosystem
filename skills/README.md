# 🧩 Catalogo Skill Operative — Antigravity Ecosystem (v4.1.0)

Questo catalogo centralizza le **14 Skill reali** emerse dall'evoluzione dei progetti (`antigravity-ecosystem`, `fenice confpd`, `osservatorio-francescon`, `visability`) per evitare di sovraccaricare il contesto globale degli agenti.

## 1. Architettura a 3 Livelli

1. **Global Core Skills**: solo le skill trasversali sempre utili (`sviluppo-completo`, `automated-tdd-workflow`, `security-and-code-review`, `docker-ops`, `github-workflow`, `accidental-data-loss-prevention`, `managing-python-dependencies`).
2. **Tech Skill Packs On-Demand** *(questa directory)*: caricate dal contesto quando il progetto utilizza il relativo stack.
3. **Pack Opzionali Archiviati (`gcp-data-pack`)**: le ~18 skill Google Cloud Data Platform (`bigquery-*`, `gcp-spark*`, `gcp-dataflow`, `dbt-bigquery`, `dataform-bigquery`, `notebook-guidance`, ecc.) vanno spostate in `~/.gemini/config/skills-packs/gcp-data-pack/` per liberare token nei progetti locali non-GCP.

## 2. Mappa delle 14 Skill

| Skill | Dominio | Quando attivarla |
| :--- | :--- | :--- |
| [`creative-ui-art-direction`](creative-ui-art-direction/SKILL.md) | UI/UX & Art Direction | `@steve`, direzione artistica multi-stile, tipografia, OKLCH, SVG/Motion, `image-generator` & `browser` |
| [`laravel-boost-and-best-practices`](laravel-boost-and-best-practices/SKILL.md) | Backend Laravel | Laravel 11–13, PHP 8.4, Postgres 16 / SQLite WAL, Boost MCP (`boost.json`) |
| [`laravel-blade-tailwind-v4`](laravel-blade-tailwind-v4/SKILL.md) | Frontend Blade | Blade + Tailwind v4 (`@tailwindcss/vite`), Vite 8, Light/Dark, PWA, `@media print` |
| [`laravel-testing-standards`](laravel-testing-standards/SKILL.md) | QA & Testing | PHPUnit/Pest (`preventStrayRequests`), `node:test` SSE, `unittest`/`pytest` |
| [`laravel-cloud-ops`](laravel-cloud-ops/SKILL.md) | Cloud PaaS | Deploy su Laravel Cloud, filesystem effimero, dual-bucket Cloudflare R2 |
| [`ai-llm-integration-evals-and-security`](ai-llm-integration-evals-and-security/SKILL.md) | AI / LLM | Adapter multi-provider, code asincrone, fallback espliciti, evals & OWASP LLM |
| [`dirty-data-etl-and-scraping`](dirty-data-etl-and-scraping/SKILL.md) | ETL & Scraping | CSV/XLSX `cp1252`, `Decimal`, `source_hash`, scraping anti-SSRF & code `flock` |
| [`proxmox-caddy-vm`](proxmox-caddy-vm/SKILL.md) | Infra VM | Proxmox KVM Debian 12 dual-disk UUID, `ufw`/`fail2ban`, Caddy 2 HTTP/3 |
| [`stackcp-shared-hosting`](stackcp-shared-hosting/SKILL.md) | Hosting Condiviso | StackCP Apache `.htaccess` SEC-01, `/usr/bin/php84`, 1-SSH, SCP con rollback |
| [`zero-trust-edge-auth`](zero-trust-edge-auth/SKILL.md) | Edge Security | Cloudflare Access JWT/JWKS, Origin Pulls, middleware fail-closed |
| [`standalone-interactive-html`](standalone-interactive-html/SKILL.md) | UI Standalone | HTML single-file 2.5D/showcase offline, CSP SHA-256, `data-action`, plain-language |
| [`nodejs-zero-dep-server`](nodejs-zero-dep-server/SKILL.md) | Node Runtime | Server ESM `.mjs` zero-dipendenze, SSE cap/heartbeat, `timingSafeEqual` |
| [`docs-doctest-and-context-sync`](docs-doctest-and-context-sync/SKILL.md) | Documentazione | Doctest runner, sync `AGENTS.md` ↔ `CLAUDE.md`, ADR 2-livelli, `unify_memory.py` |
| [`gdpr-evidence-compliance`](gdpr-evidence-compliance/SKILL.md) | Legal / GDPR | DPIA operativa, retention, minimizzazione, livelli probatori eIDAS/CAD E0–E3 |

## 3. Le 66 Nuove Skill Premio del Team (v5.1.0 — 3 per ciascuno dei 22 Ruoli)

| Specialista | Skill 1 | Skill 2 | Skill 3 |
| :--- | :--- | :--- | :--- |
| **`@turing`** | [`multi-agent-raci-and-quorum-gates`](multi-agent-raci-and-quorum-gates/SKILL.md) | [`dialectic-loop-and-anti-sycophancy`](dialectic-loop-and-anti-sycophancy/SKILL.md) | [`selective-context-and-room-routing`](selective-context-and-room-routing/SKILL.md) |
| **`@werner`** | [`api-contract-and-rfc9457-design`](api-contract-and-rfc9457-design/SKILL.md) | [`distributed-outbox-and-resilience-patterns`](distributed-outbox-and-resilience-patterns/SKILL.md) | [`architecture-fitness-and-adr-governance`](architecture-fitness-and-adr-governance/SKILL.md) |
| **`@fowler`** | [`safe-legacy-refactoring`](safe-legacy-refactoring/SKILL.md) | [`clean-architecture-and-ddd-patterns`](clean-architecture-and-ddd-patterns/SKILL.md) | [`code-smell-and-coupling-metrics`](code-smell-and-coupling-metrics/SKILL.md) |
| **`@taylor`** | [`db-concurrency-and-transactional-outbox`](db-concurrency-and-transactional-outbox/SKILL.md) | [`api-contracts-rfc9457-and-bola`](api-contracts-rfc9457-and-bola/SKILL.md) | [`python-modern-and-stdlib-backend`](python-modern-and-stdlib-backend/SKILL.md) |
| **`@steve`** | [`oklch-design-tokens-and-theming`](oklch-design-tokens-and-theming/SKILL.md) | [`wcag-a11y-and-layout-geometry-qa`](wcag-a11y-and-layout-geometry-qa/SKILL.md) | [`declarative-svg-and-isometric-viz`](declarative-svg-and-isometric-viz/SKILL.md) |
| **`@linus`** | [`cross-platform-parity-and-packaging`](cross-platform-parity-and-packaging/SKILL.md) | [`backup-restore-rehearsal-and-dr`](backup-restore-rehearsal-and-dr/SKILL.md) | [`ci-supply-chain-and-observability-hardening`](ci-supply-chain-and-observability-hardening/SKILL.md) |
| **`@mitnick`** | [`webroot-and-proxy-redteam-probing`](webroot-and-proxy-redteam-probing/SKILL.md) | [`local-daemon-and-script-hardening-audit`](local-daemon-and-script-hardening-audit/SKILL.md) | [`supply-chain-and-agent-surface-redteam`](supply-chain-and-agent-surface-redteam/SKILL.md) |
| **`@andrej`** | [`gemini-context-caching-and-token-economics`](gemini-context-caching-and-token-economics/SKILL.md) | [`llm-structured-output-and-drift-testing`](llm-structured-output-and-drift-testing/SKILL.md) | [`multi-oracle-ai-bridge-hardening`](multi-oracle-ai-bridge-hardening/SKILL.md) |
| **`@dpo`** | [`pii-scrubbing-and-ai-data-transfer`](pii-scrubbing-and-ai-data-transfer/SKILL.md) | [`data-retention-erasure-and-log-hygiene`](data-retention-erasure-and-log-hygiene/SKILL.md) | [`marketing-consent-and-epd-copy-gate`](marketing-consent-and-epd-copy-gate/SKILL.md) |
| **`@carmack`** | [`mutation-and-anti-theater-qa`](mutation-and-anti-theater-qa/SKILL.md) | [`cross-platform-cli-and-lock-testing`](cross-platform-cli-and-lock-testing/SKILL.md) | [`ai-schema-drift-and-bridge-qa`](ai-schema-drift-and-bridge-qa/SKILL.md) |
| **`@rauch`** | [`browser-e2e-and-sse-resilience`](browser-e2e-and-sse-resilience/SKILL.md) | [`circuit-breaker-chaos-and-fault-injection`](circuit-breaker-chaos-and-fault-injection/SKILL.md) | [`cross-runtime-ipc-and-contract-parity`](cross-runtime-ipc-and-contract-parity/SKILL.md) |
| **`@geohot`** | [`ssrf-and-symlink-filesystem-hardening`](ssrf-and-symlink-filesystem-hardening/SKILL.md) | [`ai-bridge-and-agent-supply-chain-security`](ai-bridge-and-agent-supply-chain-security/SKILL.md) | [`localhost-cockpit-and-csp-hardening`](localhost-cockpit-and-csp-hardening/SKILL.md) |
| **`@guido`** | [`diataxis-doc-architecture`](diataxis-doc-architecture/SKILL.md) | [`semver-changelog-and-deprecation`](semver-changelog-and-deprecation/SKILL.md) | [`cli-api-contract-doc-parity`](cli-api-contract-doc-parity/SKILL.md) |
| **`@qwen`** | [`algorithmic-complexity-and-bottleneck-audit`](algorithmic-complexity-and-bottleneck-audit/SKILL.md) | [`concurrency-deadlock-and-bug-cracking`](concurrency-deadlock-and-bug-cracking/SKILL.md) | [`redos-safe-parsers-and-llm-guardrails`](redos-safe-parsers-and-llm-guardrails/SKILL.md) |
| **`@aragon`** | [`multi-oracle-triangulation`](multi-oracle-triangulation/SKILL.md) | [`cross-platform-parity-and-sync`](cross-platform-parity-and-sync/SKILL.md) | [`systemic-blast-radius-and-contracts`](systemic-blast-radius-and-contracts/SKILL.md) |
| **`@pacioli`** *(Fenice)* | [`oic12-double-entry-ledger`](oic12-double-entry-ledger/SKILL.md) | [`ires-irap-prefiscal-prudence`](ires-irap-prefiscal-prudence/SKILL.md) | [`credit-notes-and-f24-reconciliation`](credit-notes-and-f24-reconciliation/SKILL.md) |
| **`@biagi`** *(Fenice)* | [`costo-lavoro-b9-e-kpi-marginalita`](costo-lavoro-b9-e-kpi-marginalita/SKILL.md) | [`ccnl-paghe-terziario-fipe-e-sgravi`](ccnl-paghe-terziario-fipe-e-sgravi/SKILL.md) | [`simulazione-cassa-paghe-f24-13a-14a`](simulazione-cassa-paghe-f24-13a-14a/SKILL.md) |
| **`@munari`** *(Fenice)* | [`plain-language-fiscale-pmi`](plain-language-fiscale-pmi/SKILL.md) | [`bento-tesoreria-information-design`](bento-tesoreria-information-design/SKILL.md) | [`sintesi-operativa-e-script-60s`](sintesi-operativa-e-script-60s/SKILL.md) |
| **`@ogilvy`** *(Stampa)* | [`scientific-copywriting-and-headlines`](scientific-copywriting-and-headlines/SKILL.md) | [`brand-tone-of-voice-and-messaging`](brand-tone-of-voice-and-messaging/SKILL.md) | [`copy-fact-checking-and-anti-hallucination`](copy-fact-checking-and-anti-hallucination/SKILL.md) |
| **`@godin`** *(Stampa)* | [`purple-cow-positioning`](purple-cow-positioning/SKILL.md) | [`go-to-market-launch-playbook`](go-to-market-launch-playbook/SKILL.md) | [`permission-marketing-and-tribes`](permission-marketing-and-tribes/SKILL.md) |
| **`@cialdini`** *(Stampa)* | [`ethical-cro-and-friction-audit`](ethical-cro-and-friction-audit/SKILL.md) | [`pre-suasion-and-7-principles-copy`](pre-suasion-and-7-principles-copy/SKILL.md) | [`anti-dark-pattern-persuasion-gate`](anti-dark-pattern-persuasion-gate/SKILL.md) |
| **`@vaynerchuk`** *(Stampa)* | [`native-multichannel-social-distribution`](native-multichannel-social-distribution/SKILL.md) | [`document-dont-create-dev-storytelling`](document-dont-create-dev-storytelling/SKILL.md) | [`technical-content-repurposing-pyramid`](technical-content-repurposing-pyramid/SKILL.md) |
