---
name: cross-platform-cli-and-lock-testing
description: >-
  Testing rigoroso di CLI, script POSIX/PowerShell e lock inter-processo tra
  macOS, Linux e Windows 11: contesa multi-processo, crash recovery atomico,
  limiti argv/32KB e symlink/junction (@carmack).
---

# Cross-Platform CLI & Lock Testing (@carmack)

## 1. Lock Inter-Processo & Atomicità
- Collauda `fcntl.flock` e `msvcrt.locking` (verificando `seek(0)` obbligatorio in `acquire` con modalità `"a+"`) sotto burst concorrenti multi-processo (`0` righe JSONL corrotte).
- Verifica scritture atomiche (`tmp -> fsync -> replace`), cleanup di file temporanei e assenza di collisioni BSD `date +%N` su macOS.

## 2. Boundary CLI & Path Confinement
- Testa payload > `OUTPUT_CAP_BYTES` / 10MB, path traversal verso file di sistema esterni alla root, symlink fuori root, null byte `\0` e propagazione exit code su timeout (`TimeoutExpired`) o errore (`auth_required`).

## 3. Verifica
- Esegui `python3 scripts/chaos_sync_test.py` e test CLI cross-OS con mock binari.
