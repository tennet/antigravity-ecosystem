---
name: selective-context-and-room-routing
description: >-
  Attivazione selettiva di specialisti, Skill Pack e Stanze On-Demand (Fenice e
  Stampa) a costo zero a riposo mediante triage deterministico (@turing).
---

# Selective Context & Room Routing (@turing)

## 1. Economia di Contesto a 3 Livelli
1. **Core Team**: attiva solo i ruoli strettamente necessari al task corrente (evita di convocare UI per refactoring DB o DevOps per copywriting).
2. **Skill Packs On-Demand**: carica solo le skill pertinenti allo stack reale rilevato nei manifest del repository.
3. **Stanze On-Demand**: mantieni dormienti **Stanza Fenice** (`@pacioli`, `@biagi`, `@munari`) e **Stanza Stampa** (`@ogilvy`, `@godin`, `@cialdini`, `@vaynerchuk`) finché non compaiono segnali di dominio.

## 2. Triage Deterministico
- Esegui `python3 scripts/team_triage.py "<richiesta>" --json` per identificare specialista primario, secondari e skill correlate prima di lanciare subagenti.
- Se si attiva Stanza Fenice o Stanza Stampa, aggancia automaticamente il gate `@dpo`.

## 3. Verifica
- Controlla che nessuna stanza o skill estranea al dominio venga iniettata nei prompt dei subagenti.
