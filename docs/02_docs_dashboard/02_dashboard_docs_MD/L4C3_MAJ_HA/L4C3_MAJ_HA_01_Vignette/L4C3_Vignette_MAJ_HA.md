<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifié](https://img.shields.io/badge/MàJ-2026--12--18-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.11.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Vignette-4fc3f7?style=flat-square)](.)

</div>

> **Ancienne mention "DOC VERROUILLÉE - VERSION FINALE" retirée le 2026-10-30** sur ordre d'Eric (TODO R31.3) : aucun motif d'interdiction écrit retrouvé.
>
> ⚠️ **2 bugs esthétiques connus (à traiter ultérieurement) :**
> 1. Icône HA dans la vignette - positionnement à revoir (alignement vertical résiduel à peaufiner)
> 2. Page MAJ - mise en page des grilles à affiner sur petit écran (espacement entre Grille 1 et Grille 2)

| Champ | Valeur |
|:------|:-------|
| 📁 **Path** | `dashboard-tablette` → vignette L4 Ligne 4 Col 3 |
| 🔗 **Accès depuis** | Vignette cliquable → `/dashboard-tablette/maj` |
| 🏗️ **Layout** | `custom:button-card` |
| ✏️ **Prompt** | Eric · BerrySwann |
| 🤖 **Créateur** | Claude · Anthropic |
| 📅 **Modifié le** | 2026-10-11 |
| 🏠 **Version HA** | 2026.3 |

---

# 🔄 L4C3 - MISES À JOUR HOME ASSISTANT

---

## 📋 TABLE DES MATIÈRES

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture](#architecture)
3. [Vignette L4C3](#-vignette-l4c3--button-card)
4. [Entités utilisées](#-entités-utilisées--provenance-complète)
5. [Dépannage](#-dépannage)

---

## 🎯 VUE D'ENSEMBLE

La vignette L4C3 affiche le **nombre total de mises à jour disponibles** dans Home Assistant (Core, Supervisor, HACS, add-ons, intégrations). Elle sert de point d'entrée vers la page dédiée `/dashboard-tablette/maj` qui détaille chaque mise à jour par catégorie.

- **État normal (0 MAJ)** : texte et bordure blancs, icône HA bleue (`lightblue`).
- **État alerte (≥1 MAJ)** : texte et icône orange.
- **Clic** : navigation vers la page `/dashboard-tablette/maj`.

### Intégrations requises

- ✅ Domaine `update` natif HA (Core ≥ 2021.12 - pas d'installation requise)
- ✅ HACS (pour les mises à jour HACS custom)
- ✅ Supervisor / Add-ons (si HA OS ou Supervised)

### Cartes HACS utilisées

| Carte | Usage |
|-------|-------|
| `custom:button-card` | Vignette L4C3 - affichage compteur + icône HA |
| `custom:mushroom-update-card` | Page MAJ - carte individuelle par composant |
| `custom:mushroom-template-card` | Page MAJ - versions texte |
| `custom:auto-entities` | Page MAJ - liste dynamique des mises à jour disponibles |
| `custom:mushroom-title-card` | Page MAJ - titres de sections |

---

## 🏗️ ARCHITECTURE

```
┌─────────────────────────────────────────────────────┐
│  VIGNETTE L4C3 (button-card)                        │
│  entity: sensor.available_updates                   │
│  → Navigation : /dashboard-tablette/maj             │
└─────────────────────────────────────────────────────┘
                        ↓ clic
         → voir PAGE_MAJ_GAUCHE.md et PAGE_MAJ_DROITE.md pour le YAML complet
```

---

## 📍 VIGNETTE L4C3 - button-card

### Code (copie de `vignette_L4C3_maj_ha.yaml`, le YAML fait foi)

```yaml
type: custom:button-card
entity: sensor.available_updates
icon: mdi:home-assistant
name: Software | modules
tap_action:
  action: navigate
  navigation_path: /dashboard-tablette/maj
styles:
  card:
    - aspect-ratio: 1/1.1
    - border-radius: 10px
    - background: transparent
    - border-width: 3px
    - border-color: white
    - border-style: double
    - color: |
        [[[
          if (entity.state == '0') return 'white';
          else return 'orange';
        ]]]
    - font-size: 11px
    - line-height: 1.2
    - font-weight: bold
  grid:
    - grid-template-areas: "'icon n' 'updates updates'"
    - grid-template-columns: auto 1fr
    - grid-template-rows: 1fr min-content
  name:
    - font-weight: bold
    - color: white
    - align-self: start
    - justify-self: center
    - margin-right: 50px
  custom_fields:
    icon:
      - width: 40px
      - height: 40px
      - margin-top: 0%
      - margin-left: 250%
      - justify-self: center
      - color: |
          [[[
            if (entity.state == '0') return 'lightblue';
            else return 'orange';
          ]]]
    updates:
      - align-self: start
      - justify-self: center
custom_fields:
  icon: |
    [[[
      return '<ha-icon icon="mdi:home-assistant" style="width: 40px; height: 40px; color: ' +
        (entity.state == '0' ? 'lightblue' : 'orange') + ';"></ha-icon>';
    ]]]
  updates: |
    [[[
      if (entity.state == '0') return 'Tout est à jour';
      else if (entity.state == '1') return '1 mise à jour';
      else return entity.state + ' mises à jour';
    ]]]
```

### Rôle

Affiche sur une seule vignette carrée : l'icône HA (colorisée selon l'état), le nom `Software | modules`, et le résumé textuel du nombre de mises à jour en attente. La couleur passe en orange dès qu'au moins 1 MAJ est disponible.

### Entités

- `sensor.available_updates` [TPL] - compteur template calculé depuis `update.*` (state == 'on')

---

> 📄 **Page complète :** [`PAGE_MAJ_GAUCHE.md`](../02_page_gauche/PAGE_MAJ_GAUCHE.md) (H.A. SERVER) et [`PAGE_MAJ_DROITE.md`](../03_page_droite/PAGE_MAJ_DROITE.md) (H.A. UPDATE)

---

## 📊 ENTITÉS UTILISÉES - PROVENANCE COMPLÈTE

> Chaque entité est listée avec son **fichier source exact** dans le repo ReBuild.

---

### 🌐 Intégrations natives HA (UI - aucun fichier YAML à créer)

| Entité | Intégration | Configuré via |
|--------|-------------|---------------|
| `update.home_assistant_core_update` | Natif HA | Automatique |
| `update.home_assistant_operating_system_update` | Natif HA | Automatique |
| `update.home_assistant_supervisor_update` | Natif HA | Automatique |
| `update.*` (Marketplace, add-ons, Z2M, etc.) | Natif HA / intégrations | Automatique |

---

### 📁 `templates/utilitaires/Mise_a_jour_home_assistant.yaml`
> Calcule le nombre total de mises à jour disponibles (domaine `update`, state == 'on').

| Entité | unique_id | Rôle |
|--------|-----------|------|
| `sensor.available_updates` | `available_updates` | Compteur - alimente la vignette L4C3 |

---

## 🐛 DÉPANNAGE

### Icône HA bleue invisible dans la vignette

**Cause :** `margin-left: 250%` dans `styles.custom_fields.icon` pousse l'icône hors de la zone visible de la carte.

**Fix :**
1. Dans le dashboard, éditer la vignette L4C3.
2. Dans `styles → custom_fields → icon`, supprimer les lignes `margin-left: 250%` et `margin-top: 0%`.
3. Vérifier que `justify-self: center` et `align-self: center` sont présents.
4. Sauvegarder - l'icône HA bleue doit apparaître en haut à gauche de la vignette.

### sensor.available_updates indisponible

**Cause :** Le fichier `Mise_a_jour_home_assistant.yaml` absent ou non référencé dans `configuration.yaml`.

**Fix :**
1. Vérifier que `templates/utilitaires/Mise_a_jour_home_assistant.yaml` est présent dans `/config/`.
2. Vérifier que `configuration.yaml` inclut bien `!include_dir_merge_list templates/`.
3. Recharger les templates via HA : Outils développeur > YAML > Recharger les modèles.

### auto-entities ne liste rien

**Cause :** Aucune entité `update.*` en état `on` = tout est à jour. Comportement normal.
Vérifier dans Outils développeur > États : filtrer `update.` et regarder si `state == on`.

---

## 📝 DÉPENDANCES CRITIQUES

| Élément | Type | Statut |
|---------|------|--------|
| `sensor.available_updates` | Template | ✅ Essentiel |
| Domaine `update.*` natif HA | Natif | ✅ Essentiel |
| `custom:button-card` | HACS | ✅ Essentiel |
| `custom:mushroom-update-card` | HACS | ✅ Essentiel (page MAJ) |
| `custom:auto-entities` | HACS | ✅ Essentiel (page MAJ) |
| `custom:mushroom-template-card` | Marketplace | ⚠️ Optionnel (versions texte) |
| Marketplace | Natif HA (2026.11+) | ⚠️ Remplace HACS |

---

## 🔗 FICHIERS LIÉS

### Configuration YAML (sources HA - ReBuild)

- `docs/01_docs_config_system/01_config_system_SH_PY_YAML/templates/utilitaires/Mise_a_jour_home_assistant.yaml`

### Documentation

- [`PAGE_MAJ_GAUCHE.md`](../02_page_gauche/PAGE_MAJ_GAUCHE.md) - page `/dashboard-tablette/maj`, grille H.A. SERVER
- [`PAGE_MAJ_DROITE.md`](../03_page_droite/PAGE_MAJ_DROITE.md) - page `/dashboard-tablette/maj`, grille H.A. UPDATE
- [`PAGE_HOME.md`](../../L0C0_PAGE_Home/02_page/PAGE_HOME.md) - page d'accueil
- [`DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md`](../../../../00_IA/) - chaîne de dépendances L4C3

---

← Retour : [`PAGE_HOME.md`](../../L0C0_PAGE_Home/02_page/PAGE_HOME.md) | → Suite : [`PAGE_MAJ_GAUCHE.md`](../02_page_gauche/PAGE_MAJ_GAUCHE.md)


<!-- obsidian-wikilinks -->
---
*Liens : [[DEPENDANCES_GLOBALES]]  [[PAGE_MAJ_GAUCHE]]  [[PAGE_MAJ_DROITE]]  [[L4C1_VIGNETTE_empty]]  [[L4C2_VIGNETTE_MINI_PC]]*
<!-- annotations_log:
[2026-11-28] L4C3 : lot 1 verif fiches: suppression de 3 lignes d entites absentes (current_version, processor_use, memory_use_percent)
[2026-12-18] L4C3 : passage styles.card aspect-ratio 1/1.1 (remplace aspect_ratio 1/1)
-->
<!-- annotations_log: [2026-12-12] L4C3 (R112) : update.hacs_update et HACS remplaces par Marketplace (integre au Core) -->
