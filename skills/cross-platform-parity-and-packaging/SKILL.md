---
name: cross-platform-parity-and-packaging
description: >-
  Standard operativi per automazioni bivalenti macOS/Linux/Windows 11 (bash + pwsh
  7+), gestione EOL/symlink/junction senza cmd.exe, packaging portabile
  deterministico e rilevazione drift tra sorgente e config locale (@linus).
---

# Cross-Platform Parity & Packaging (@linus)

## 1. Script Bivalenti & Portabilità OS
- Mantieni coppie simmetriche `.sh` (POSIX/BSD+GNU compatible, zero `date +%N`) e `.ps1` (PowerShell 7+, `SupportsShouldProcess` reale su `-WhatIf`, mutex `Local\`).
- Vieta `cmd /c` e `-ExecutionPolicy Bypass` negli orchestratori; usa `.gitattributes` con `eol=lf` per shell/Python/Node.

## 2. Packaging Pulito & Anti-Drift
- Prima di copiare in `dist/`, pulisci la destinazione per evitare annidamenti ricorsivi (`dist/skills/skills`), includi sempre `rules/` e `hooks/`, quota i path con spazi (`Il mio Drive` / `My Drive`).
- Confronta regolarmente checksum/versioni tra `portable/` e `~/.gemini/config/plugins/`.

## 3. Verifica
- Esegui `bash -n` sugli script shell, verifica l'archivio generato (`tar -tzf`) e controlla permessi `+x` / LF tramite `./ecosystem doctor`.
