<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifié](https://img.shields.io/badge/MàJ-2026--12--12-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.2-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-TUTO-ffeb3b?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| **Fichiers produits** | `command_line/Meteo/carte_meteo_france.yaml`, `scripts/mf_vigilance_images.sh` |
| **Utilise dans** | `/dashboard-tablette/meteo` (pop-up `#alert`, 1re rangee) |
| **Methode** | `command_line` sensor + script bash (cookie `mfsession` ROT13) + `camera: local_file` (UI) |
| **Prompt** | Eric / BerrySwann |
| **Createur** | Claude |
| **Modifie le** | 2026-12-12 |
| **Version HA** | 2026.12.2 |

---

# TUTO - IMAGES DE VIGILANCE METEO FRANCE (L1C1)

> Recuperer et afficher les **cartes nationales de vigilance Meteo France** (aujourd'hui J0 et demain J1)
> directement dans Home Assistant via l'API interne de `vigilance.meteofrance.fr`.
>
> Note historique : l'ancienne methode via l'API officielle `portail-api.meteofrance.fr` (`DPVigilance`, `mf_api_key` dans `secrets.yaml`, fallback `nodata.png`) a ete abandonnee le 2026-10-01 suite au passage de l'API en HTTP 403 (`Resource forbidden`). Aucune cle API ni compte Meteo France n'est plus necessaire.

---

## 1. Principe de fonctionnement

```text
  vigilance.meteofrance.fr/fr
           |  cookie mfsession (valide 1h) -> ROT13 = Bearer token
           v
  rwg.meteofrance.com/wsft/v3/warning/thumbnail
  ?domain=FRA&resolution=large&warning_type=vigilance&echeance=J0|J1
           |  mf_vigilance_images.sh (controle header PNG)
           v
  /config/www/weather/
  ├── meteo_france_alerte_today.png
  └── meteo_france_alerte_tomorrow.png
           |  camera: local_file (creee via l'UI)
           v
  camera.mf_alerte_today
  camera.mf_alerte_tomorrow
           |  pop-up #alert (custom:bubble-card + custom:button-card)
           v
  Dashboard Tablette -> Page Meteo (/dashboard-tablette/meteo)
```

Cycle de mise a jour :
- Toutes les **4h** (`scan_interval: 14400` sur les deux capteurs `command_line`).
- Refresh force par automation (ID `1771872569647`) au demarrage de HA, a **06h32** et **16h32**, et toutes les **5 min** si un des capteurs devient `unavailable`.

---

## 2. Pre-requis

- Home Assistant avec `command_line: !include_dir_merge_list command_line/` dans `configuration.yaml`
- `curl`, `awk`, `tr`, `head` disponibles dans le conteneur HA (natif sur HAOS)
- Dossier `/config/www/weather/` accessible en ecriture (cree automatiquement par le script si absent)

---

## 3. Script de telechargement (`scripts/mf_vigilance_images.sh`)

Le script pose un cookie `mfsession` en interrogeant `https://vigilance.meteofrance.fr/fr`, le convertit en ROT13 pour former le header `Authorization: Bearer`, telecharge les PNG J0/J1 (`resolution=large`, 500x500, environ 55 ko) et verifie l'en-tete `PNG` avant d'afficher une ligne horodatee `YYYY-MM-DDTHH:MM:SS maj ok`.

Usage :
```bash
sh /config/scripts/mf_vigilance_images.sh /config/www/weather J0
sh /config/scripts/mf_vigilance_images.sh /config/www/weather J1
```

Piege critique : un capteur `command_line` qui n'ecrit rien sur stdout reste `unavailable` a vie, meme si le fichier PNG est bien telecharge (ce qui declenche en boucle l'automation de rattrapage toutes les 5 min). Le script doit toujours terminer par `date +"%Y-%m-%dT%H:%M:%S maj ok"`.

---

## 4. Capteurs command_line (`command_line/Meteo/carte_meteo_france.yaml`)

Les deux capteurs (`unique_id`: `meteo_france_alertes_image_today` et `meteo_france_alertes_image_tomorrow`) appellent `mf_vigilance_images.sh` avec `J0` et `J1`, `scan_interval: 14400` et `value_template: "{{ value }}"`.

Ne jamais figer le token Bearer dans ce YAML : `mfsession` expire au bout d'une heure, il est rederive a chaque execution par le script.

---

## 5. Cameras `local_file` (UI Home Assistant)

Depuis HA 2024+, les cameras `local_file` se declarent via l'interface (Parametres -> Appareils et services -> Ajouter une integration -> Local File), pas en YAML :
- `camera.mf_alerte_today` -> `/config/www/weather/meteo_france_alerte_today.png`
- `camera.mf_alerte_tomorrow` -> `/config/www/weather/meteo_france_alerte_tomorrow.png`

---

## 6. Affichage dans le dashboard (`/dashboard-tablette/meteo`, pop-up `#alert`)

Dans la pop-up `#alert` (`custom:bubble-card`), les deux cartes sont affichees cote a cote dans un `horizontal-stack` via `custom:button-card` (`entity: camera.mf_alerte_today` et `camera.mf_alerte_tomorrow`, `show_entity_picture: true`, `show_icon: false`, `aspect_ratio: 1/1`), au-dessus des alertes textuelles (`M_01_meteo_alertes_card.yaml` / `meteoalarm-card`).

---

## 7. Verification et depannage

1. Verifier les fichiers sur `/config/www/weather/` : ils doivent peser environ 55 ko et commencer par l'en-tete `PNG` (et ne pas etre tous les deux identiques a une vieille image de fallback).
2. Verifier l'etat des deux capteurs `command_line` : ils doivent afficher une date recente suivie de `maj ok` (jamais `unavailable`).
3. En cas d'erreur dans les journaux HA : filtrer par `command_line` ou tester directement `sh /config/scripts/mf_vigilance_images.sh /config/www/weather J0` en terminal HAOS.

---

## 8. Fichiers lies

- Config YAML : `docs/01_docs_config_system/01_config_system_SH_PY_YAML/command_line/Meteo/carte_meteo_france.yaml`
- Script bash : `docs/04_docs_scripts/04_docs_scripts_SH/mf_vigilance_images/mf_vigilance_images.sh`
- Template alertes : `docs/01_docs_config_system/01_config_system_SH_PY_YAML/templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml`
- Vignette L1C1 : `docs/02_docs_dashboard/02_dashboard_docs_MD/L1C1_METEO/L1C1_Vignette_METEO/L1C1_Vignette_METEO.md`
- Source historique : [Forum HACF - Alerte meteo](https://forum.hacf.fr/t/alerte-meteo/23930)

<!-- annotations_log:
[2026-12-12] R123 : reecriture complete sur la methode reelle actuelle (mf_vigilance_images.sh + cookie mfsession ROT13 + local_file UI + pop-up #alert), abandon API DPVigilance note
-->
