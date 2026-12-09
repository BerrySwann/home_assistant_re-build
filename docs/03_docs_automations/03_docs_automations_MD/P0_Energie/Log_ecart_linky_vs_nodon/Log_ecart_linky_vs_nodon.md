# Log Écart Linky vs Nodon

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--09-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.10.4-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

**Catégorie :** energie
**Alias HA :** `Log Écart Linky vs Nodon`

## Description

Enregistre chaque soir a 23:59 l'ecart entre Linky (`yesterday` de `sensor.linky_25481620821301_consumption`) et Nodon (`last_period` de `sensor.genelec_appart_quotidien_um`) dans `notify.log_ecart_energie`.

## Déclencheurs

- `time`

## Entités principales

- `sensor.linky_25481620821301_consumption` (attr `yesterday`)
- `sensor.genelec_appart_quotidien_um` (attr `last_period`)
- `notify.log_ecart_energie`

## Fichier source

`docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Log_ecart_linky_vs_nodon/Log_ecart_linky_vs_nodon.yaml`

---
*Doc générée le 2026-05-30*
<!-- annotations_log: [2026-12-09] Log_ecart_linky_vs_nodon : compatibilite MyElectricalData V2 (yesterday au lieu de consumption_history) sur L2C1 -->
