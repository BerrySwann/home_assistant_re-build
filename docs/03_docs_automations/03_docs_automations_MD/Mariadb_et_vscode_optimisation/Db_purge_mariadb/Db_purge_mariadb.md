# DB PURGE MARIADB + REPACK

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--24-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

> **Fichier :** `docs/03_docs_automations/03_docs_automations_YAML/Mariadb_et_vscode_optimisation/Db_purge_mariadb_repack/Db_purge_mariadb_repack.yaml`
> **Mode HA :** `single`

---

## 📝 Description

Purge et repack MariaDB sur 15 jours avec `apply_filter: true` (supprime aussi l'historique des entites exclues dans `configuration.yaml`). Automation laissee sur `off` depuis le 2026-12-24 pour eviter le repack quotidien SSD (~100 Go/nuit) : declenchee manuellement via le bouton `[DB] Purge MariaDB + Repack` de la vue `MariaDB / GitHub` (la purge auto et le repack bi-mensuel sont geres nativement par `recorder:` dans `configuration.yaml`).

---

## ⚡ Déclencheurs

| Type | Horaire |
|:---|:---|
| `time` | 00:30:00 |

---

## ⚙️ Actions

- `recorder.purge` : `keep_days: 15`, `apply_filter: true`, `repack: true`

---

## 🔌 DÉPENDANCES

Aucune entité externe. Utilise uniquement le service HA natif `recorder.purge`.
<!-- annotations_log: [2026-11-28] Db_purge_mariadb : lot 3 verif fiches: chemin du YAML corrige en casse -->
<!-- annotations_log: [2026-12-17] Db_purge_mariadb : alignement retention 14 -> 20 jours sur la prod H:\automations.yaml -->

<!-- annotations_log: [2026-12-24] Db_purge_mariadb : keep_days 20 -> 15, ajout apply_filter: true, automation laissee off (usage manuel bouton MariaDB / GitHub), badges MaJ 2026-12-24 / HA 2026.12.3 -->
