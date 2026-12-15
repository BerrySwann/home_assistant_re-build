# Skill ha-maj - Analyse pre-mise a jour, sauvegarde, installation et controle HA

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifie](https://img.shields.io/badge/MàJ-2026--12--15-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.2-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Hermes-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Skill-ffeb3b?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| Skill | `ha-maj` |
| Appel | /ha-maj (ou "verifie les maj HA") |
| Copie utilisable | `docs/05_docs_skills/05_docs_skills_PURE/skill_ha_maj/ha_maj.md` |
| Skill installe | `.claude/skills/ha-maj/SKILL.md` |
| Source d'origine | `AppData\Local\hermes\skills\smart-home\ha-maj\SKILL.md` |

## A quoi ca sert

Version complete (analyse pre-maj, sauvegarde obligatoire, installation sur GO groupe, redemarrage et controles post-MAJ) du workflow de mise a jour Home Assistant, importee depuis Hermes dans Antigravity et ReBuild. Le skill court en lecture seule sans MCP reste `ha-update-check-cli`.

## References associees

- `references/hacs-carte-maj-manuelle.md` : procedure de mise a jour manuelle d'une carte HACS.
- `references/renommage-entites.md` : gestion des renommages d'entites lors des mises a jour.

<!-- annotations_log: [2026-12-15] Creation de la fiche FR apres import du skill ha-maj d'Hermes dans Antigravity et ReBuild (demande d'Eric) -->
