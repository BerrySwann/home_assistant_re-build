# Rattrapage Linky MANQUANT + Ecart

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--09-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.11.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

**Catégorie :** energie
**Alias HA :** `D - [P0] Rattrapage Linky MANQUANT + Ecart`

## Description

Tourne à 01h00 (après arrivée des données Enedis). Construit un JSON depuis `daily` (liste) et `dailyweek` (chaîne séparée par des virgules en V2 ou liste, convertie en JJ/MM) sur les 31 derniers jours max (valeurs > 0 uniquement) et appelle le script Python `/config/.scripts/correct_linky.py`.

Le script corrige TOUTES les lignes `(MANQUANT)` de `linky_histo.txt` correspondantes :
- Lit `nodon_histo.txt` pour trouver la valeur Nodon de chaque date corrigée
- Calcule l'écart et l'ajoute dans `ecart_histo.txt` avec la mention `(RATTRAPÉ)`
- Si aucune ligne MANQUANT : ne fait rien

Couvre jusqu'à 31 jours de retard Enedis en une seule exécution.

## Déclencheurs

- `time` 01:00:00 (alias : HORAIRE : EXECUTION 01H00)

## Entités principales

- `sensor.linky_25481620821301_consumption` (attrs `daily`, `dailyweek`)
- `shell_command.correct_linky_log` -> `/config/.scripts/correct_linky.py`
  - Lit : `/config/notifs/linky_histo.txt`
  - Lit : `/config/notifs/nodon_histo.txt`
  - Écrit : `/config/notifs/linky_histo.txt` (correction MANQUANT -> RATTRAPÉ)
  - Append : `/config/notifs/ecart_histo.txt`

## Fichier source

`docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Rattrapage_linky_ecart/Rattrapage_linky_ecart.yaml` (l'ancien dossier `energie/` n'existe plus en prod ni en local au 2026-11-28)

## Scripts associés

- `shell_command/P0/P0_correct_linky.yaml` -> `shell_command.correct_linky_log`
- `/config/.scripts/correct_linky.py` (déployé en prod)

---
*Doc créée le 2026-09-01 — Corrections 2026-09-03 : trigger 23:59:30 -> 01:00:00, template data.append() -> ns.namespace (SecurityError fix), energie/ synchro avec P0_energie/*
*Corrections 2026-10-23 : alias HA renomme avec une lettre d ordre d execution (A a D), aligne sur la prod.*
<!-- annotations_log: [2026-11-28] Rattrapage_linky_ecart : lot 2 verif fiches: chemin YAML cite mis au reel (Rattrapage_linky_ecart.yaml) -->
<!-- annotations_log: [2026-11-28] Rattrapage_linky_ecart : lot 2 verif fiches: suppression de la mention du dossier energie/ qui n'existe plus (ni prod ni local au 2026-11-28) -->
<!-- annotations_log: [2026-12-09] Rattrapage_linky_ecart : compatibilite MyElectricalData V2 (daily + dailyweek.split(','), jusqu'a 31j) sur L2C1 -->
