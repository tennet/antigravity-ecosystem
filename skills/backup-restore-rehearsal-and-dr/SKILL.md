---
name: backup-restore-rehearsal-and-dr
description: >-
  Progettazione e collaudo automatizzato di backup atomici, cifratura snapshot
  per sync cloud, retention/pruning e restore rehearsal periodici per certificare
  RTO e RPO reali su DB e volumi applicativi (@linus).
---

# Backup, Restore Rehearsal & DR (@linus)

## 1. Backup Atomici & Retention
- Scrivi sempre su directory di staging temporanea (`0700` POSIX / ACL NTFS ristretta su Windows), genera manifest JSON con SHA-256, poi promuovi atomicamente (`mv`).
- Applica policy di retention/pruning automatico (es. max N snapshot o TTL giorni) su `config_backup_*` e `.trash_*`.
- Cifra i backup destinati a cloud drive (`age`/KMS) prima del sync.

## 2. Restore Rehearsal Periodico
- Un backup mai testato in ripristino non è un backup: automatizza il restore su istanza/directory effimera isolata verificando integrità referenziale, row count e tempi reali di RTO/RPO.

## 3. Verifica
- Esegui dry-run di restore, verifica permessi restrittivi sugli archivi e controlla l'idempotenza dello script di pruning.
