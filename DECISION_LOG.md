# 🧭 Registro delle Decisioni Architetturali (DECISION_LOG)

> Indice canonico delle decisioni permanenti dell'ecosistema **Antigravity Engineering Team (v5.1.0)**.
> Governato da `@werner` (System Architect) e `@guido` (Documentation Engineer).

| ID | Data | Stato | Ambito | Decisione Sintetica |
| :--- | :--- | :--- | :--- | :--- |
| **ADR-001** | 2026-11-26 | `ACCEPTED` | Plugin SSOT | `portable/engineering-team/` è l'unica sorgente canonica del plugin v5.1.0 (14 Specialisti Core + `@turing` + 2 Stanze On-Demand); `./ecosystem sync` collega `~/.gemini/config/plugins/engineering-team` via symlink/junction. |
| **ADR-002** | 2026-11-26 | `ACCEPTED` | Server & Security | Default bind fail-closed `127.0.0.1` su entrambi i server Mission Control (`live` e `studio`), rimozione bypass auth loopback in Studio quando `authEnabled=true`, anti-symlink `lstatSync`+`realpathSync` uniforme. |
| **ADR-003** | 2026-11-26 | `ACCEPTED` | AI Bridges | `aragon_bridge.py` e `qwen_bridge.py` applicano confinamento `realpath` a `REPO_ROOT`, blocco `.env`/`.pem`/`.key`, delimitatori untrusted, cap I/O e `CrossPlatformFileLock` con `seek(0)` su Windows. |
| **ADR-004** | 2026-11-26 | `ACCEPTED` | Skill Catalog | Tutte le 80 skill (14 storiche + 66 premio per i 22 ruoli) risiedono in `skills/<slug>/SKILL.md` con disclosure progressiva; le skill di Stanza Fenice e Stanza Stampa sono marcate on-demand per evitare context bloat. |
