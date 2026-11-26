# 🚀 Engineering Team Subagents for Antigravity AI (v5.1.0)

[![Plugin Version](https://img.shields.io/badge/version-5.1.0-blue.svg)](plugin.json)
[![Antigravity Compatible](https://img.shields.io/badge/Antigravity-Plugin-emerald.svg)](https://deepmind.google)
[![Architecture](https://img.shields.io/badge/Protocol-Closed--Loop%20Dialectic-purple.svg)](#-il-protocollo-dialettico-ad-anello-chiuso)
[![Author](https://img.shields.io/badge/Author-Manuele%20Francescon-orange.svg)](https://github.com/tennet)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Suite evoluta di **14 Specialisti Core + `@turing` Orchestratore (15 Ruoli Core)** per l'ingegneria del software e **2 Stanze On-Demand dedicate (Stanza Fenice e Stanza Stampa)** in **Google Antigravity AI**, ideata da **Manuele Francescon** ([@tennet](https://github.com/tennet)).

La **v5.1.0** consolida i 14 Specialisti Core (`@fowler`, `@qwen`, `@aragon`, `@mitnick`, `@andrej`/`@karpathy`, `@dpo` inclusi), il Motore Dual-Oracle e le due Stanze On-Demand a costo zero a riposo.

---

## 🧭 Guide & Documentazione Pratica
- 📖 **[VADEMECUM.md](VADEMECUM.md)**: Guida pratica in linguaggio semplice con il prontuario delle frasi per tutti i ruoli Core e le Stanze.
- 📚 **[references/INDEX.md](references/INDEX.md)**: **Il Tomo della Saggezza Ingegneristica** — i 12 volumi canonici (`01`–`12`).

---

## 👥 La Squadra Core (14 Specialisti + `@turing` = 15 Ruoli)

| Agente Canonico | Alias Rapido | Ruolo Specializzato | Responsabilità Chiave |
| :--- | :---: | :--- | :--- |
| **[`project-orchestrator`](agents/project-orchestrator.md)** | **[`@turing`](agents/turing.md)** | **Tech Lead & Coordinatore** | Governa il flusso a 5 fasi, l'architettura a 3 livelli (Core / Skill Packs / Stanze On-Demand), il Tie-Breaking Quorum e i quality gate. |
| **[`software-architect`](agents/software-architect.md)** | **[`@werner`](agents/werner.md)** | **System Architect** | Disegna moduli disaccoppiati, contratti OpenAPI/RFC 7807, Edge Zero Trust, Dual-Stack, ETL Raw Staging e streaming SSE. |
| **[`senior-software-engineer`](agents/senior-software-engineer.md)** | **[`@fowler`](agents/fowler.md)** | **Senior Software Engineer** | Implementazione logica pura, Clean Code, SOLID e refactoring chirurgico a comportamento invariante. |
| **[`polyglot-backend-sage`](agents/polyglot-backend-sage.md)** | **[`@taylor`](agents/taylor.md)** | **Saggio Backend & DB Master** | Rileva deterministicamente Laravel 11–13 (anche in sottocartelle/Boost), PHP 8.4, MySQL 8.4, PostgreSQL 16, SQLite WAL, Node ESM e Python stdlib. |
| **[`ui-ux-designer`](agents/ui-ux-designer.md)** | **[`@steve`](agents/steve.md)** | **Senior Frontend Design Engineer** | Dual-Theme (**Dark Tech** + **Light Istituzionale PMI**), Blade + Tailwind v4 + Vite 8, HTML Standalone con CSP SHA-256 e `@media print`. |
| **[`devops-infra-sage`](agents/devops-infra-sage.md)** | **[`@linus`](agents/linus.md)** | **DevOps & Infrastructure Sage** | Docker multi-arch, **Proxmox/Caddy**, **Shared Hosting StackCP Apache**, **Laravel Cloud / R2**, daemon Node.js e sync macOS/Windows. |
| **[`ethical-hacker-redteam`](agents/ethical-hacker-redteam.md)** | **[`@mitnick`](agents/mitnick.md)** | **Ethical Hacker & Red Team** | Tandem operativo con `@linus` e `@geohot`: sonde non distruttive su porte, webroot, auth bypass, SSRF e vettori social. |
| **[`ai-systems-engineer`](agents/ai-systems-engineer.md)** | **[`@andrej`](agents/andrej.md)** / **[`@karpathy`](agents/karpathy.md)** | **AI Systems & Evals Architect** | Adapter multi-provider LLM, Ecosistema Google Gemini (Argon, Pro, Flash, Deep Research, NotebookLM, Antigravity, Jules), fallback espliciti (`is_degraded`), detection schema drift, budget token e eval offline. |
| **[`privacy-compliance-counsel`](agents/privacy-compliance-counsel.md)** | **[`@dpo`](agents/dpo.md)** | **Privacy, GDPR & Compliance** | Separazione sintetico/reale, DPIA, retention, minimizzazione comunicazioni e livelli probatori eIDAS/CAD/AgID (`E0`–`E3`). |
| **[`qa-engineer`](agents/qa-engineer.md)** | **[`@carmack`](agents/carmack.md)** | **Lead QA & Reliability Engineer** | TDD rigoroso, fuzzing ingestion CSV/XLSX, isolation guard (`Http::preventStrayRequests()`), `node:test` su SSE, benchmark gate e Doctest. |
| **[`integration-tester`](agents/integration-tester.md)** | **[`@rauch`](agents/rauch.md)** | **Collaudatore E2E & Rete** | Resilienza LLM (`429`/timeout), streaming SSE sotto proxy, scraping difensivo, idempotenza ETL `source_hash`, spoof-resistance Edge Auth. |
| **[`security-auditor`](agents/security-auditor.md)** | **[`@geohot`](agents/geohot.md)** | **Adversarial Security Engineer** | STRIDE, OWASP Web & LLM Top 10 (`LLM01/05/10`), verifica JWT/JWKS Cloudflare Access, SSRF IPv4/IPv6, upload magic-bytes, **Diritto di Veto**. |
| **[`documentation-engineer`](agents/documentation-engineer.md)** | **[`@guido`](agents/guido.md)** | **Ingegnere Documentale** | Docs-as-Code veritiero, Diátaxis, Single Source `AGENTS.md`/`CLAUDE.md`, ADR a 2 livelli, Doctest Gate e governance memoria persistente. |
| **[`qwen-code-oracle`](agents/qwen-code-oracle.md)** | **[`@qwen`](agents/qwen.md)** | **Oracle Algoritmico** | Secondo parere indipendente su complessità asintotica $O(N)$, bottleneck e bug cracking. |
| **[`gemini-aragon-oracle`](agents/gemini-aragon-oracle.md)** | **[`@aragon`](agents/aragon.md)** | **Oracle Sistemico Supremo** | Visione sistemica e validazione architetturale multi-dominio tramite Gemini 4 Aragon. |

## 🏛️ Stanze On-Demand (Costo Zero a Riposo)
- **🔥 Stanza Fenice (Fiscale, Paghe & Semplificazione)**: [`@pacioli`](agents/pacioli.md), [`@biagi`](agents/biagi.md), [`@munari`](agents/munari.md) (con gate `@dpo` ed evidenza `E2`).
- **📢 Stanza Stampa (Comunicazione, Marketing & CRO)**: [`@ogilvy`](agents/ogilvy.md), [`@godin`](agents/godin.md), [`@cialdini`](agents/cialdini.md), [`@vaynerchuk`](agents/vaynerchuk.md) (con gate veridicità e GDPR `@dpo`).

---

## 🔄 Il Protocollo Dialettico ad Anello Chiuso (5 Fasi v4.1.0)

```mermaid
flowchart TD
    User["Richiesta Utente"] --> PO["@turing (Project Orchestrator)"]

    subgraph F1["Fase 1: Ispezione Reale & Skill Selection"]
        PO --> D1["@linus (Host / VM / StackCP / Cloud)"]
        PO --> B1["@taylor (Runtime / DB / Manifest)"]
    end

    subgraph F2["Fase 2: Design, AI & Contraddittorio"]
        D1 & B1 --> SA["@werner (Architettura) + @andrej/@karpathy (AI/LLM)"]
        SA --> SEC["@geohot (Security Veto) + @mitnick (Red Team)"]
        SA --> DPO["@dpo (GDPR & E0-E3)"]
        SA --> QA["@carmack (Boundary & Evals)"]
        SEC & DPO & QA -- "RESPINTO (max 3 round)" --> SA
    end

    subgraph F3["Fase 3: Implementazione Parallela"]
        SA -- "APPROVATO" --> PBS["@taylor (Backend & Persistence)"]
        SA -- "APPROVATO" --> UI["@steve (Blade/Tailwind v4/HTML)"]
        SA -- "APPROVATO" --> DIS["@linus (Infra & Deploy)"]
    end

    subgraph F4["Fase 4: Collaudo a Quality Gate"]
        PBS & UI & DIS --> QG1["@carmack (QA, Ingestion, Zero-Net)"]
        PBS & UI & DIS --> QG2["@rauch (E2E, SSE, LLM Resilience)"]
        PBS & UI & DIS --> QG3["@geohot + @mitnick (SAST, Red Team Probe vs @linus)"]
        PBS & UI & DIS --> QG4["@dpo (Compliance Pre-Produzione)"]
    end

    subgraph F5["Fase 5: Doctest, Documentazione & Chiusura"]
        QG1 & QG2 & QG3 & QG4 --> DOC["@guido (Docs-as-Code & Doctest Gate)"]
        DOC --> Delivery["Report Verificabile & OK Utente per Commit/Push"]
    end
```

---

## 🚦 Standard dei Quality Gate & Verdetti

- `[APPROVATO]`: rispetta sicurezza, resilienza, testabilità, compliance e doctest.
- `[APPROVATO CON RISERVA]`: rilievi minori tracciati come debito tecnico esplicito.
- `[APPROVATO SOLO PER AMBIENTE SINTETICO]`: idoneo per demo/test con dati fittizi, bloccato per dati reali fino a chiusura gate `@dpo`.
- `[RESPINTO]`: criticità bloccanti; rilascio fermato fino a fix verificato.
