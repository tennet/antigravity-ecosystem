# 🧭 Guida Semplice ad Antigravity (Vademecum Pratico v5.1.0)

> **Autore:** [Manuele Francescon](https://github.com/tennet)  
> **Versione:** 5.1.0 (Suite a 14 Specialisti Core + `@turing` Orchestratore + 2 Stanze On-Demand: Stanza Fenice & Stanza Stampa)  
> Questa guida spiega **senza tecnicismi superflui** chi fa cosa nel tuo team Antigravity e cosa scrivere in chat per attivare subito la persona giusta.

---

## 👥 La Tua Squadra Core (14 Specialisti + `@turing` = 15 Ruoli)

| Alias Rapido | Ruolo Canonico | Quando chiamarlo | Esempio in chat |
| :---: | :--- | :--- | :--- |
| **`@turing`** | `project-orchestrator` | Per coordinare un nuovo progetto o una funzione complessa end-to-end. | `@turing coordina lo sviluppo del nuovo modulo` |
| **`@werner`** | `software-architect` | Per decidere l'architettura, i contratti API, i flussi dati e le scelte tecniche. | `@werner disegna l'architettura per questa funzione` |
| **`@fowler`** | `senior-software-engineer` | Per implementare la business logic pura, modularizzare il codice ed eliminare code smell (Clean Code & Refactoring). | `@fowler estrai la business logic in classi modulari pulite` |
| **`@taylor`** | `polyglot-backend-sage` | Per backend Laravel 13, PostgreSQL, MySQL, SQLite WAL, Python o server Node `.mjs`. | `@taylor implementa l'Action backend senza N+1` |
| **`@steve`** | `ui-ux-designer` | Per dashboard Dark Bento o portali Light chiari e stampabili (`@media print`, Tailwind v4). | `@steve progetta la dashboard Light accessibile` |
| **`@linus`** | `devops-infra-sage` | Per Docker, Proxmox/Caddy, hosting StackCP, Laravel Cloud e script Mac/Windows. | `@linus prepara il deploy sicuro con backup e rollback` |
| **`@mitnick`** | `ethical-hacker-redteam` | Con `@linus` e `@geohot`: cerca vulnerabilità reali su porte, webroot, script e login da ethical hacker. | `@mitnick controlla con @linus se ci sono porte o file esposti` |
| **`@andrej`** / **`@karpathy`** | `ai-systems-engineer` | Per integrare l'ecosistema Gemini (Argon, Pro, Flash, Deep Research, NotebookLM, Antigravity, Jules), evitare chiamate sincrone lente e misurare la qualità con eval. | `@andrej orchestra la pipeline Gemini con Deep Research ed eval` |
| **`@dpo`** | `privacy-compliance-counsel` | Prima di usare dati reali: GDPR, DPIA, testi legali e valore probatorio (`E0`–`E3`). | `@dpo verifica compliance GDPR e livello probatorio` |
| **`@carmack`** | `qa-engineer` | Per TDD, test su CSV sporchi, isolation guard HTTP e test di regressione. | `@carmack scrivi test boundary e blocca chiamate reali` |
| **`@rauch`** | `integration-tester` | Per testare flussi E2E, SSE in tempo reale, retry su LLM e scraping sicuro. | `@rauch collauda il flusso SSE e i retry su 429` |
| **`@geohot`** | `security-auditor` | Per audit spietato anti-vulnerabilità (JWKS Cloudflare, XSS LLM, SSRF, segreti). | `@geohot fai un audit avversariale prima del rilascio` |
| **`@guido`** | `documentation-engineer` | Per README, `AGENTS.md`, `DECISION_LOG.md`, changelog e controllo link/comandi (Doctest). | `@guido allinea AGENTS.md ed esegui il doctest` |
| **`@qwen`** | `qwen-code-oracle` | Per un secondo parere algoritmico indipendente, complessità asintotica $O(N)$ o bug cracking critico. | `@qwen analizza la complessità asintotica di questo algoritmo` |
| **`@aragon`** | `gemini-aragon-oracle` | Per un secondo parere sistemico ad altissima astrazione tramite Gemini 4 Aragon. | `@aragon valuta l'impatto sistemico di questa architettura` |

---

## 🏛️ Le Stanze On-Demand (Attivate solo quando chiamate, costo zero a riposo)

Le stanze verticali non consumano contesto durante il lavoro quotidiano:

### 🔥 Stanza Fenice (Amministrazione, Fiscale & Paghe CONFPD)
- **`@pacioli`**: Partita doppia OIC 12, correzione segni contabili e pre-fisco prudenziale IRES/IRAP.
- **`@biagi`**: Consulenza paghe, costo effettivo del lavoro B.9 e scadenze F24/DM10.
- **`@munari`**: Semplificazione del linguaggio commercialese per i clienti e Bento Tesoreria in 10s.

### 📢 Stanza Stampa (Comunicazione, Marketing & Copywriting)
- **`@ogilvy`**: Head of Copywriting, headline killer, landing page e sales letter ad alta conversione.
- **`@godin`**: Posizionamento di mercato, Purple Cow, Value Proposition e strategia di lancio Go-To-Market.
- **`@cialdini`**: Psicologia della conversione (CRO), leve di influenza etica e ottimizzazione call-to-action.
- **`@vaynerchuk`**: Distribuzione multicanale, formati editoriali nativi per LinkedIn, X e newsletter.
- *Nota di garanzia*: Prima della pubblicazione, ogni copy della Stanza Stampa passa dal gate di veridicità e dalla convalida GDPR di `@dpo`.

---

## 🧩 Come Funzionano le Skill On-Demand

Per non sprecare memoria di contesto:
- Le skill trasversali restano sempre pronte (es. workflow a 5 fasi, TDD, security review, Docker, Git).
- Le skill specialistiche vengono attivate **solo quando servono al progetto**: Laravel Boost/Cloud, Tailwind v4 + Blade, AI/LLM integration & security, ETL dati sporchi & scraping, Proxmox/Caddy, StackCP Apache, Cloudflare Zero Trust, Node.js zero-dipendenze, HTML standalone CSP, Doctest & GDPR.
- Le skill Google Cloud Data/BigQuery/Spark restano archiviate nel pack opzionale `gcp-data-pack`.

---

## 🚦 Come si Chiude Ogni Lavoro

1. Nessun agente dichiara "tutto ok" senza test eseguiti.
2. `@geohot`, `@carmack`, `@rauch` e (quando ci sono dati reali) `@dpo` emettono un verdetto esplicito (`[APPROVATO]`, `[APPROVATO CON RISERVA]`, `[APPROVATO SOLO PER AMBIENTE SINTETICO]` o `[RESPINTO]`).
3. Nessun `git commit` o `git push` viene eseguito senza il tuo consenso esplicito.
