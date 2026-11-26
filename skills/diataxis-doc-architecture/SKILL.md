---
name: diataxis-doc-architecture
description: >-
  Progettazione e audit di portali e Markdown secondo i 4 quadranti Diátaxis
  (Tutorials, How-To, Reference, Explanation), alert semantici, diagrammi
  Mermaid validati e leggibilità plain-language (@guido).
---

# Diátaxis Doc Architecture (@guido)

## 1. Separazione dei 4 Quadranti
- **Tutorials** (pratica guidata per imparare) ≠ **How-To Guides** (ricetta pratica per obiettivo) ≠ **Reference** (specifica tecnica esatta) ≠ **Explanation** (perché architetturale). Non mescolare istruzioni step-by-step e tabelle di parametri nello stesso blocco.

## 2. Qualità Editoriale & Mermaid
- Mantieni numerazione sequenziale degli heading senza duplicati (`1, 2, 3...`), usa alert GitHub (`[!NOTE]`, `[!WARNING]`) senza nidificarli, e verifica coerenza assi/nodi nei diagrammi Mermaid.

## 3. Verifica
- Esegui `python3 scripts/doctest_docs.py` per validare tutti i link locali e i blocchi di codice fenced.
