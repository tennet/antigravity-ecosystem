---
name: local-daemon-and-script-hardening-audit
description: >-
  Audit Red Team cross-platform (macOS, Linux, Windows 11) su script launcher/sync,
  demoni (launchd, systemd, ScheduledTask), socket bind di default e
  permessi/symlink su filesystem (@mitnick).
---

# Local Daemon & Script Hardening Audit (@mitnick)

## 1. Superficie Locale di Script & Demoni
- Verifica che i server locali facciano bind di default su `127.0.0.1` (mai `0.0.0.0` senza flag esplicito `--lan` + token).
- Controlla che gli script launcher non terminino PID altrui senza `--force` esplicito e non ereditino `HOST` permissivi dall'ambiente.
- Verifica assenza di token stampati in log `/tmp/`, costrutti non portabili (`date +%N` su macOS) o wrapper insicuri (`cmd /c`, `shell=True`).

## 2. Permessi & Symlink
- Controlla permessi `o+w` su `.venv`/hook (macOS e Linux) e ACL restrittive su Windows; verifica difese `lstat`/`realpath` contro symlink pre-creati in directory di runtime.

## 3. Verifica
- Esegui audit statico sugli script modificati e test di regressione sui confini CLI prima del rilascio.
