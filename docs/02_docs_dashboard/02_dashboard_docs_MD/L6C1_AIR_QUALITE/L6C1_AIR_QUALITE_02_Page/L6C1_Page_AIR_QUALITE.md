<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifié](https://img.shields.io/badge/MàJ-2026--12--23-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Page-4fc3f7?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| 📁 **Path** | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.yaml` |
| 🔗 **Accès depuis** | Vignette L6C1 tap → `/dashboard-tablette/air-quality` |
| 🏗️ **Type carte** | `type: grid` (section unique) |
| ✏️ **Prompt** | Eric · BerrySwann |
| 🤖 **Créateur** | Claude · Anthropic |
| 📅 **Modifié le** | 2026-12-17 |
| 🏠 **Version HA** | 2026.12.2 |

---

# 🫧 L6C1 - Page : Qualité de l'Air (Appartement)

---

## 📋 TABLE DES MATIÈRES

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture de la page](#architecture-de-la-page)
3. [Structure par pièce](#structure-par-pièce)
4. [Pop-ups graphiques (bubble-card)](#pop-ups-graphiques-bubble-card)
5. [Streamline templates requis](#streamline-templates-requis)
6. [Entités utilisées](#entités-utilisées)
7. [Dépannage](#dépannage)

---

## 🎯 VUE D'ENSEMBLE

Page détaillée de qualité de l'air pour 3 pièces : Salon, Bureau, Chambre. Chaque pièce dispose de deux `custom:vertical-stack-in-card` avec `custom:mushroom-entity-card` (PM2.5 et tCOV) + graphe `mini-graph-card`, ouvrant au clic les **pop-ups graphiques** via `bubble-card` (`tap_action: navigate`).

**Principe :**
- **mushroom-entity-card** : valeur instantanée, icone native du capteur (`--icon-symbol-size: 32px`), `tap_action: navigate` vers le pop-up graphique, `hold_action: more-info`
- **pop-up bubble-card** → affiche le graphique historique détaillé (streamline template `pm25` / `cov`)
- **3 sections identiques** : Salon → Bureau → Chambre

### Intégrations requises

- ✅ **IKEA Vindstyrka** (Zigbee/Matter) - PM2.5 + VOC index natifs
- ✅ **Templates** - `sensor.tcov_*_ppb` (device_class ppb)
- ✅ **Sensors statistics** - `sensor.pm2_5_*_moy_24h`, `sensor.tcov_*_moy_24h`

### Cartes HACS

| Carte | Usage |
|-------|-------|
| `custom:bubble-card` | Séparateurs sections + pop-ups graphiques |
| `custom:streamline-card` | Graphiques détaillés dans les pop-ups (`pm25`, `cov`) |
| `custom:mushroom-entity-card` | Cartes principales PM2.5 et tCOV avec `tap_action: navigate` |

---

## 🏗️ ARCHITECTURE DE LA PAGE

```
┌──────────────────────────────────────────────────────────┐
│  AIR QUALITY (heading)                     tap → /0      │
├──────────────────────────────────────────────────────────┤
│  ══ SALON ══════════════════════════════════════════     │  ← bubble-card separator
│  [ mushroom PM2.5 Salon ]  [ mushroom tCOV Salon ]       │  ← 2 × vertical-stack-in-card
│  [ PM2.5 ring-tile   col:6 ]  [ tCOV ring-tile  col:6 ] │  ← 2 × streamline ring-tile
│  [ Graph. PM2.5 Salon ↗  ]   [ Graph. tCOV Salon ↗  ]  │  ← 2 × bubble-card button
│  [pop-up #spm25 - streamline pm25   (hidden)]            │
│  [pop-up #scov  - streamline cov    (hidden)]            │
├──────────────────────────────────────────────────────────┤
│  ══ BUREAU ═════════════════════════════════════════     │
│  [ mushroom PM2.5 Bureau ] [ mushroom tCOV Bureau ]      │
│  [ PM2.5 ring-tile   col:6 ]  [ tCOV ring-tile  col:6 ] │
│  [ Graph. PM2.5 Bureau ↗ ]   [ Graph. tCOV Bureau ↗ ]  │
│  [pop-up #bpm25 - streamline pm25   (hidden)]            │
│  [pop-up #bcov  - streamline cov    (hidden)]            │
├──────────────────────────────────────────────────────────┤
│  ══ CHAMBRE ════════════════════════════════════════     │
│  [ mushroom PM2.5 Chambre] [ mushroom tCOV Chambre]      │
│  [ PM2.5 ring-tile   col:6 ]  [ tCOV ring-tile  col:6 ] │
│  [ Graph. PM2.5 Chambre ↗]   [ Graph. tCOV Chambre ↗]  │
│  [pop-up #cpm25 - streamline pm25   (hidden)]            │
│  [pop-up #ccov  - streamline cov    (hidden)]            │
└──────────────────────────────────────────────────────────┘
```

### Hashes pop-up utilisés

| Hash | Contenu | Déclencheur |
|:-----|:--------|:------------|
| `#spm25` | Graphique PM2.5 Salon | carte mushroom PM2.5 Salon (`tap_action: navigate`) |
| `#scov` | Graphique tCOV Salon | carte mushroom tCOV Salon (`tap_action: navigate`) |
| `#bpm25` | Graphique PM2.5 Bureau | carte mushroom PM2.5 Bureau (`tap_action: navigate`) |
| `#bcov` | Graphique tCOV Bureau | carte mushroom tCOV Bureau (`tap_action: navigate`) |
| `#cpm25` | Graphique PM2.5 Chambre | carte mushroom PM2.5 Chambre (`tap_action: navigate`) |
| `#ccov` | Graphique tCOV Chambre | carte mushroom tCOV Chambre (`tap_action: navigate`) |

---

## 📐 STRUCTURE PAR PIÈCE

Chaque section (Salon / Bureau / Chambre) est identique dans sa structure. Exemple pour **Salon** :

### 1. Séparateur de section

```yaml
type: custom:bubble-card
card_type: separator
name: SALON
icon: mdi:sofa        # mdi:desktop-tower-monitor (Bureau) / mdi:bed (Chambre)
rows: 2
styles: |-
  .bubble-line {
    background: var(--primary-text-color);
    opacity: 1;
  }
```

### 2. Cartes mushroom PM2.5 et tCOV (vertical-stack-in-card)

Les 6 `ring-tile` et 6 boutons `Graph.` ont ete supprimes le 2026-12-16. Les 6 `custom:mushroom-entity-card` portent desormais :
- icone native du capteur (retrait de `icon: mdi:air-filter`), taille `--icon-symbol-size: 32px` via `card_mod`
- `tap_action: { action: navigate, navigation_path: "#spm25" }` (ou `#scov`, `#bpm25`, `#bcov`, `#cpm25`, `#ccov`)
- `hold_action: { action: more-info }`

### 3. Pop-up PM2.5 (vertical-stack)

```yaml
type: vertical-stack
cards:
  - type: custom:bubble-card
    card_type: pop-up
    hash: "#spm25"
    name: Air Quality SALON
    icon: mdi:air-filter
    bg_opacity: "0"
    close_on_click: false
  - type: custom:streamline-card
    template: pm25
    variables:
      entity_sensor: sensor.qualite_air_salon_ikea_pm25
      mean_24h_entity: sensor.pm2_5_salon_moy_24h
```

### 4. Pop-up tCOV (vertical-stack)

```yaml
type: vertical-stack
cards:
  - type: custom:bubble-card
    card_type: pop-up
    hash: "#scov"
    name: Air Quality SALON
    icon: mdi:air-filter
    bg_opacity: "0"
    close_on_click: false
  - type: custom:streamline-card
    template: cov
    variables:
      entity_sensor: sensor.qualite_air_salon_ikea_voc_index
      mean_24h_entity: sensor.tcov_salon_moy_24h
```

> **Note :** Le pop-up tCOV lit `sensor.qualite_air_salon_ikea_voc_index` (VOC index brut) comme `entity_sensor`, tandis que le ring-tile lit `sensor.tcov_salon_ppb`. Les deux templates graphiques (`pm25`, `cov`) utilisent les entités natives pour l'historique.

---

## 🪟 POP-UPS GRAPHIQUES (BUBBLE-CARD)

Les pop-ups sont déclarés dans des `vertical-stack` afin que la `bubble-card pop-up` et la `streamline-card` graphique soient liés. Le pop-up s'ouvre via navigation vers son `hash`.

**Paramètres communs des pop-ups :**

| Paramètre | Valeur | Effet |
|:----------|:-------|:------|
| `bg_opacity: "0"` | Fond transparent | Pop-up flottant sans fond opaque |
| `close_on_click: false` | Non | Ne se ferme pas au clic à l'extérieur |
| `hide_backdrop: false` | Non | Backdrop visible derrière le pop-up |

---

## 📋 STREAMLINE TEMPLATES REQUIS

Cette page nécessite **4 templates Streamline** à déclarer dans la configuration Streamline :

| Template | Variables | Usage |
|:---------|:----------|:------|
| `pm25_ring-tile` | `card_name`, `entity`, `marker2` | Ring-tile PM2.5 avec marqueur 24h |
| `cov_ring-tile` | `card_name`, `entity`, `marker2` | Ring-tile tCOV avec marqueur 24h |
| `pm25` | `entity_sensor`, `mean_24h_entity` | Graphique historique PM2.5 (dans pop-up) |
| `cov` | `entity_sensor`, `mean_24h_entity` | Graphique historique tCOV (dans pop-up) |

---

## 📊 ENTITÉS UTILISÉES - PROVENANCE COMPLÈTE

### Entités natives IKEA Vindstyrka (source primaire)

| Entité | Pièce | Mesure | Intégration |
|:-------|:------|:-------|:------------|
| `sensor.qualite_air_salon_ikea_pm25` | Salon | PM2.5 µg/m³ | IKEA / Zigbee [NAT] |
| `sensor.qualite_air_salon_ikea_voc_index` | Salon | VOC index | IKEA / Zigbee [NAT] |
| `sensor.qualite_air_bureau_ikea_pm25` | Bureau | PM2.5 µg/m³ | IKEA / Zigbee [NAT] |
| `sensor.qualite_air_bureau_ikea_voc_index` | Bureau | VOC index | IKEA / Zigbee [NAT] |
| `sensor.qualite_air_chambre_ikea_pm25` | Chambre | PM2.5 µg/m³ | IKEA / Zigbee [NAT] |
| `sensor.qualite_air_chambre_ikea_voc_index` | Chambre | VOC index | IKEA / Zigbee [NAT] |

### Sensors statistics 24h

Source : `TREE_CORRIGE/sensors/Air_Quality/A_01_AIR_QUALITY.yaml` - `platform: statistics`, `state_characteristic: mean`, `max_age: 24h`

| Entité | unique_id | Source → |
|:-------|:----------|:---------|
| `sensor.pm2_5_salon_moy_24h` | `pm25_salon_mean_24h` | `*_salon_ikea_pm25` |
| `sensor.tcov_salon_moy_24h` | `tcov_salon_mean_24h` | `*_salon_ikea_voc_index` |
| `sensor.pm2_5_bureau_moy_24h` | `pm25_bureau_mean_24h` | `*_bureau_ikea_pm25` |
| `sensor.tcov_bureau_moy_24h` | `tcov_bureau_mean_24h` | `*_bureau_ikea_voc_index` |
| `sensor.pm2_5_chambre_moy_24h` | `pm25_chambre_mean_24h` | `*_chambre_ikea_pm25` |
| `sensor.tcov_chambre_moy_24h` | `tcov_chambre_mean_24h` | `*_chambre_ikea_voc_index` |

### Templates ppb

Source : `TREE_CORRIGE/templates/Air_Quality/A_01_AIR_QUALITY.yaml` - `device_class: volatile_organic_compounds_parts`, `unit: ppb`

| Entité | unique_id | Source → |
|:-------|:----------|:---------|
| `sensor.tcov_salon_ppb` | `tcov_salon_ppb` | `*_salon_ikea_voc_index` |
| `sensor.tcov_bureau_ppb` | `tcov_bureau_ppb` | `*_bureau_ikea_voc_index` |
| `sensor.tcov_chambre_ppb` | `tcov_chambre_ppb` | `*_chambre_ikea_voc_index` |

---

## 🐛 DÉPANNAGE

### Les ring-tiles affichent "unavailable"
→ Vérifier que les capteurs IKEA sont disponibles. Si `sensor.tcov_*_ppb` = unavailable, vérifier que le template `TREE_CORRIGE/templates/Air_Quality/A_01_AIR_QUALITY.yaml` est chargé.

### Le marqueur moy 24h n'apparaît pas sur le ring-tile
→ Les sensors `platform: statistics` ont besoin de 24h de données pour calculer la moyenne. Attendre si les capteurs viennent d'être ajoutés.

### Le pop-up ne s'ouvre pas au clic sur le bouton
→ Vérifier que le `hash` du pop-up (`#spm25`, etc.) correspond exactement à la `navigation_path` du bouton. Un espace ou caractère différent empêche l'ouverture.

### Le pop-up s'ouvre mais le graphique est vide
→ Les templates Streamline `pm25` et `cov` doivent être configurés dans la config Streamline globale. Vérifier leur déclaration.

---

## 📝 DÉPENDANCES CRITIQUES

| Élément | Type | Statut |
|---------|------|--------|
| `custom:bubble-card` | HACS | ✅ Essentiel |
| `custom:streamline-card` | HACS | ✅ Essentiel |
| Templates Streamline : `pm25_ring-tile`, `cov_ring-tile`, `pm25`, `cov` | Streamline config | ✅ Requis × 4 |
| IKEA Vindstyrka × 3 | Zigbee/Matter [NAT] | ✅ Essentiel |
| `sensor.pm2_5_*_moy_24h` × 3 | `platform: statistics` | ✅ Requis |
| `sensor.tcov_*_ppb` × 3 | Template ppb | ✅ Requis |
| `sensor.tcov_*_moy_24h` × 3 | `platform: statistics` | ✅ Requis |

---

## 🔗 FICHIERS LIÉS

| Rôle | Chemin |
|------|--------|
| Vignette L6C1 | `docs/L6C1_AIR_QUALITE/L6C1_Vignette_AIR_QUALITE.md` |
| Page YAML | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.yaml` |
| Sensors statistics | `TREE_CORRIGE/sensors/Air_Quality/A_01_AIR_QUALITY.yaml` |
| Templates ppb | `TREE_CORRIGE/templates/Air_Quality/A_01_AIR_QUALITY.yaml` |
| Carte PM Bureau | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_03_Carte_PM_Bureau/L6C1_Carte_PM_BUREAU.yaml` |
| Carte VOC Bureau | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_04_Carte_VOC_Bureau/L6C1_Carte_VOC_BUREAU.yaml` |
| Carte PM Chambre | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_05_Carte_PM_Chambre/L6C1_Carte_PM_CHAMBRE.yaml` |
| Carte VOC Chambre | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_06_Carte_VOC_Chambre/L6C1_Carte_VOC_CHAMBRE.yaml` |

---

← Retour : `docs/L6C1_AIR_QUALITE/L6C1_Vignette_AIR_QUALITE.md` | → Suivant : `docs/L6C2_*/`


<!-- obsidian-wikilinks -->
---
*Liens : [[DEPENDANCES_GLOBALES]]  [[L6C1_Vignette_AIR_QUALITE]]*

<!-- annotations_log:
[2026-11-22] DEPLOYE en prod : les 4 cartes mushroom Bureau et Chambre ajoutees dans dashboard-tablette, vue air-quality (cartes 11-12 sous BUREAU, 20-21 sous CHAMBRE ; separateurs maintenant aux index 1, 10, 19 ; 28 cartes). Hash dashboard fa09dad1f0f5a828. Cartes Salon inchangees.
[2026-11-22] YAML local de la page : 6 cartes mushroom (vertical-stack-in-card) inserees juste sous les separateurs SALON, BUREAU, CHAMBRE (28 cartes). Salon = copie exacte de la prod du 07/11 ; Bureau et Chambre = cartes L6C1_AIR_QUALITE_03 a 06. Controle : page moins les 4 cartes nouvelles == prod du 07/11. Non deploye en prod (le dashboard live n a pas ete modifie).
[2026-11-22] 4 cartes mushroom (PM2.5 et tCOV, Bureau et Chambre) ajoutees au dossier L6C1 : voir les lignes Carte du tableau des fichiers lies. -->
<!-- annotations_log: [2026-11-28] L6C1 : lot 2 verif fiches: chemin YAML cite mis au reel (L6C1_Page_AIR_QUALITE.yaml) -->
<!-- annotations_log: [2026-12-17] L6C1 : mise a jour doc suite au retrait des 6 ring-tile et 6 boutons Graph., tap_action navigate sur les 6 mushroom-entity-card, icones natives et --icon-symbol-size 32px -->
<!-- annotations_log: [2026-12-23] L6C1 : alignement prod HA + ajout cadre externe et 3 cadres internes (SALON, BUREAU, CHAMBRE - bordure 0.40, padding 6px, gap 6px) ; 6 pop-ups hors cadre -->
