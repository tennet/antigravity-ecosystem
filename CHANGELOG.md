# Changelog

Tutte le modifiche rilevanti dell'ecosistema **Antigravity Engineering Team** sono documentate in questo file secondo lo standard [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) e SemVer 2.0.

## [5.1.0] - 2026-11-26

### Added
- Profili canonici e alias per **Stanza Fenice** (`@pacioli`, `@biagi`, `@munari`) e `social-distribution-sage.md` per `@vaynerchuk` in `portable/engineering-team/agents/`.
- **66 nuove skill premio** in `skills/` (3 dedicate per ciascuno dei 22 ruoli: 15 Core + 3 Stanza Fenice + 4 Stanza Stampa).
- `DECISION_LOG.md` (ADR-001..004) e `CHANGELOG.md` nella root del repository.

### Changed
- Riallineata la nomenclatura e versione unica a `v5.1.0` (14 Specialisti Core + `@turing` = 15 Ruoli Core + 2 Stanze On-Demand) in `AGENTS.md`, `README.md`, `portable/engineering-team/`, `VADEMECUM.md`, `ecosystem.py` e `install_ecosystem_local.py`.
- Estesi `team_triage.py`, `eval_runner.py`, `antigravity_reader.mjs` e `mission_control_studio_server.mjs` per coprire `@fowler`, `@qwen`, `@aragon`, Stanza Fenice e Stanza Stampa.
- Aggiornato `tests/token_economics_stress.py` con verifica dinamica del fingerprint SHA-256 via `cache_manager.py`.
- Sincronizzata la Sezione 6 (*Framework Generative UI & Pattern OpenCodeSign*) in `skills/creative-ui-art-direction/SKILL.md`.

### Fixed
- **Security**: `aragon_bridge.py` ora applica path confinement `realpath` a `REPO_ROOT`, blocco file sensibili, delimitatori untrusted e cap dimensionale; `mission_control_studio_server.mjs` usa default bind `127.0.0.1`, rimuove il bypass auth su loopback, aggiunge protezione anti-symlink e sanitizza YAML `description` su `POST /api/skills`.
- **Concurrency & Stability**: aggiunto `seek(0)` in `CrossPlatformFileLock.acquire` per Windows nei bridge; risolto leak `perIp` in `SseHub` (`core_server.mjs`); corretto bug `_ignore_depth` e quadraticità $O(N^2)$ in `taste_checker.py`; corretto exit code di `stress_test.py`; corretto bug `date +%N` su macOS in `sync.sh` e bug nesting `dist/skills/skills` in `bundle_team.sh`.
- **Backend PHP**: corretti `$table->decimal('weight', 8, 4)` e `DB::statement` anti-ciclo in `2026_10_24_000003_create_memory_relations_table.php`, più allineamento `MAX_PROPERTIES_DEPTH` e `lockForUpdate()` in `UpsertMemoryNodeAction.php`.

## [5.0.0] - 2026-11-19
- Master Blueprint v5.0: Token Economics, Gemini Context Caching (`system_context_v5.json`), `ecosystem.py` CLI unificata, Stress Test v5.1.0.
