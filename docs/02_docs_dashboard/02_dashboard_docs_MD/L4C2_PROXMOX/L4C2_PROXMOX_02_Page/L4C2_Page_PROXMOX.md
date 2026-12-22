<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifié](https://img.shields.io/badge/MàJ-2026--11--28-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2025.2-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Page-4fc3f7?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| 📁 **Fichier YAML** | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.yaml` |
| 🔗 **Accès depuis** | Tap sur vignette L4C2 → `/dashboard-tablette/systeme-proxmox` |
| 🏗️ **Layout** | `grid` → `stack-in-card` vertical - 5 sections |
| 📅 **Modifié le** | 2026-06-10 |
| 🏠 **Version HA** | 2025.2+ |

---

# 🖥️ PAGE PROXMOX - SUPERVISION COMPLÈTE

> **2026-06-10** : Refonte complète - style PVE web UI. 5 sections (ajout MyElectricalData). Boutons contrôle supprimés. bar-card remplacée par progress bars inline. apexcharts CPU 1h par section.
> **Ajout ultérieur** : 6e section **SearXNG** (LXC 501, `10.32.154.246:8888`) - même structure que les autres (badge, IP, CPU/RAM, uptime).

---

## 🎯 VUE D'ENSEMBLE

Page de supervision de l'infrastructure Proxmox VE. 6 sections indépendantes : nœud PVE, VM HA (QEMU 100), LXC Z2M (200), LXC MariaDB (201), LXC MyElectricalData (202), LXC SearXNG (501). Chaque section : badge statut coloré + CPU/RAM/Disk barres inline + Uptime + graphe CPU 1h.

### Cartes HACS utilisées

| Carte | Usage |
|-------|-------|
| `button-card` | Badge statut + barres CPU/RAM/Disk + Uptime |
| `stack-in-card` | Groupement vertical sans bordure |
| `text-divider-row` | Séparateurs de sections (blanc) |
| `mod-card` | CSS séparateurs (`--text-divider-color: white`) |
| `apexcharts-card` | Graphe CPU sparkline 1h par section |

> ⚠️ **bar-card supprimée** - remplacée par barres HTML inline dans `button-card label`
> ⚠️ **Boutons de contrôle supprimés** - page lecture seule

---

## 🏗️ ARCHITECTURE

```
┌─────────────────────────────────────────────────────┐
│  🏷️ PROXMOX  (heading card)                         │
├─────────────────────────────────────────────────────┤
│  stack-in-card (background: none)                   │
│  ├── ── Proxmox VE ──                              │
│  │   [PROXMOX VE ●online]                          │
│  │   CPU (X vCPU)          XX.X %  ████░░░         │
│  │   RAM                   XX.X%  (X.XX / X GiB)  │
│  │   Disque                XX / XX GiB  (XX%)      │
│  │   [Uptime: Xj Xh]  [Backup: ✓ OK]              │
│  │   ▁▂▃ apexcharts CPU 1h ▃▂▁                    │
│  ├── ── Home Assistant ──                          │
│  │   [HOME ASSISTANT ●running]                     │
│  │   CPU · RAM · Disque · Uptime · apexcharts      │
│  ├── ── ZigBee2MQTT ──                             │
│  │   [ZIGBEE2MQTT ●running]                        │
│  │   CPU · RAM · Disque · Uptime · apexcharts      │
│  ├── ── MariaDB ──                                 │
│  │   [MARIADB ●running]                            │
│  │   CPU · RAM · Disque · Uptime · apexcharts      │
│  ├── ── MyElectricalData ──                        │
│  │   [MYELECTRICALDATA ●running]                   │
│  │   CPU · RAM · Disque · Uptime · apexcharts      │
│  └── ── SearXNG ──                                 │
│      [SEARXNG ●running]                            │
│      CPU · RAM · Uptime · apexcharts               │
└─────────────────────────────────────────────────────┘
```

### Couleurs accent par section

| Section | Couleur |
|---------|---------|
| Proxmox VE | `#0f9d58` (vert) |
| Home Assistant | `#03a9f4` (bleu) |
| ZigBee2MQTT | `#ff9800` (orange) |
| MariaDB | `#f44336` (rouge) |
| MyElectricalData | `#00bcd4` (cyan) |
| SearXNG | `#9c27b0` (violet) |

**Couleur statut badge (universelle) :** `running`/`online` → `rgb(15,157,88)` vert · `stopped`/`offline` → `rgb(244,67,54)` rouge

**Barres inline - seuils réels (relevés dans le YAML) :**

| Métrique | Sections | Seuils |
|:---|:---|:---|
| CPU | PVE, HA | <75% bleu · 75-90% orange · >90% rouge |
| CPU | Z2M, MyElectricalData, SearXNG | <40% bleu · 40-60% orange · >60% rouge |
| CPU | **MariaDB** | **<50% bleu · 50-75% orange · >75% rouge** |
| RAM | PVE | <70% bleu · 70-85% orange · >85% rouge |
| RAM | HA, Z2M, MariaDB, MyElectricalData, SearXNG | <60% bleu · 60-80% orange · >80% rouge |
| Disque | PVE, HA, Z2M, MariaDB, MyElectricalData | <70% bleu · 70-85% orange · >85% rouge |

> SearXNG n'affiche pas de disque. Les seuils RAM de PVE (70/85) sont différents de ceux des autres sections (60/80).

**Uptime :** `parseFloat(sensor_heures) / 24` → jours · `% 24` → heures restantes

---

## 📊 ENTITÉS UTILISÉES - PROVENANCE COMPLÈTE

### 🟢 SECTION PROXMOX VE (nœud)

| Entité | Rôle | Seuils |
|--------|------|--------|
| `sensor.pve_statut` | Badge statut | online/offline |
| `sensor.pve_utilisation_du_processeur` | CPU % | <75 bleu · 75-90 orange · >90 rouge |
| `sensor.pve_max_cpu` | Nb vCPU affiché dans label CPU | - |
| `sensor.pve_utilisation_de_la_memoire` | RAM utilisée GiB | <70% bleu · 70-85 orange · >85 rouge |
| `sensor.pve_utilisation_maximale_de_la_memoire` | RAM max GiB | - |
| `sensor.pve_utilisation_du_disque` | Disque utilisé GiB | <70% bleu · 70-85 orange · >85 rouge |
| `sensor.pve_utilisation_maximale_du_disque` | Disque max GiB | - |
| `sensor.pve_uptime` | Uptime (heures flottantes) | - |
| `binary_sensor.pve_backup_status` | Statut backup | off=✓ OK · on=⚠ ERREUR |

### 🔵 SECTION HOME ASSISTANT (QEMU 100)

| Entité | Rôle | Note |
|--------|------|------|
| `sensor.homeassistant_statut` | Badge statut | running/stopped |
| `sensor.homeassistant_utilisation_du_processeur` | CPU % | - |
| `sensor.homeassistant_max_cpu` | Nb vCPU | - |
| `sensor.homeassistant_utilisation_de_la_memoire` | RAM utilisée GiB | ⚠️ NON UTILISE pour le calcul depuis le 2026-11-08, voir ci-dessous |
| `sensor.homeassistant_utilisation_maximale_de_la_memoire` | RAM max GiB | ⚠️ NON UTILISE pour le calcul depuis le 2026-11-08 |
| `sensor.system_monitor_utilisation_de_la_memoire` | RAM % réel | Source du pourcentage depuis le 2026-11-08 |
| `sensor.system_monitor_memoire_utilisee` / `_libre` | RAM utilisée et libre MiB | Calcul du texte `x / y GiB` |
| `sensor.system_monitor_utilisation_du_disque` | Disque utilisé GiB | ⚠️ Utilise system_monitor (homeassistant_* renvoie 0.0) |
| `sensor.homeassistant_utilisation_maximale_du_disque` | Disque max GiB | - |
| `sensor.homeassistant_uptime` | Uptime (heures) | - |

### 🟠 SECTION ZIGBEE2MQTT (LXC 200)

| Entité | Rôle |
|--------|------|
| `sensor.z2m_statut` | Badge statut |
| `sensor.z2m_utilisation_du_processeur` | CPU % |
| `sensor.z2m_max_cpu` | Nb vCPU |
| `sensor.z2m_utilisation_de_la_memoire` | RAM utilisée GiB |
| `sensor.z2m_utilisation_maximale_de_la_memoire` | RAM max GiB |
| `sensor.z2m_utilisation_du_disque` | Disque utilisé GiB |
| `sensor.z2m_utilisation_maximale_du_disque` | Disque max GiB |
| `sensor.z2m_uptime` | Uptime (heures) |

### 🔴 SECTION MARIADB (LXC 201)

| Entité | Rôle |
|--------|------|
| `sensor.mariadb_statut` | Badge statut |
| `sensor.mariadb_utilisation_du_processeur` | CPU % |
| `sensor.mariadb_max_cpu` | Nb vCPU |
| `sensor.mariadb_utilisation_de_la_memoire` | RAM utilisée GiB |
| `sensor.mariadb_utilisation_maximale_de_la_memoire` | RAM max GiB |
| `sensor.mariadb_utilisation_du_disque` | Disque utilisé GiB |
| `sensor.mariadb_utilisation_maximale_du_disque` | Disque max GiB |
| `sensor.mariadb_uptime` | Uptime (heures) |

### 🩵 SECTION MYELECTRICALDATA (LXC 202)

| Entité | Rôle |
|--------|------|
| `sensor.myelectricaldata_statut` | Badge statut |
| `sensor.myelectricaldata_utilisation_du_processeur` | CPU % |
| `sensor.myelectricaldata_max_cpu` | Nb vCPU |
| `sensor.myelectricaldata_utilisation_de_la_memoire` | RAM utilisée GiB |
| `sensor.myelectricaldata_utilisation_maximale_de_la_memoire` | RAM max GiB |
| `sensor.myelectricaldata_utilisation_du_disque` | Disque utilisé GiB |
| `sensor.myelectricaldata_utilisation_maximale_du_disque` | Disque max GiB |
| `sensor.myelectricaldata_uptime` | Uptime (heures) |

### 🟣 SECTION SEARXNG (LXC 501)

| Entité | Rôle | Note |
|--------|------|------|
| `sensor.searxng_statut` | Badge statut | running/stopped - vert `rgb(15,157,88)` / rouge `rgb(244,67,54)` |
| `sensor.searxng_utilisation_du_processeur` | CPU % | Barre inline, label `CPU (2 vCPU)` - <40 bleu · 40-60 orange · >60 rouge |
| `sensor.searxng_pourcentage_d_utilisation_de_la_memoire` | RAM % | Barre inline - <60 bleu · 60-80 orange · >80 rouge |
| `sensor.searxng_utilisation_maximale_de_la_memoire` | RAM max GiB | Affiché en GiB dans le label |
| `sensor.searxng_temps_de_fonctionnement` | Uptime | ⚠️ Nom en `_temps_de_fonctionnement`, pas `_uptime` comme les autres sections |

> IP affichée : `10.32.154.246:8888` · couleur d'accent `#9c27b0` · pas de disque ni de graphe apexcharts dans cette section.

---

## ⚠️ POINTS D'ATTENTION

| Sujet | Détail |
|-------|--------|
| **RAM HA** | `sensor.homeassistant_utilisation_de_la_memoire` vient de l integration proxmoxve : il lit la memoire de la VM cote hyperviseur, **cache inclus**, d ou un pourcentage faux. Mesure du 2026-11-08 : carte a 95.4 % alors que `free -m` dans HAOS donnait 1.7 Go utilises sur 7.9, soit 21.6 %. Le noyau avait 5.2 Go disponibles. Remplace par `sensor.system_monitor_utilisation_de_la_memoire`, qui vient de l interieur et compte `MemAvailable`. Meme probleme pour `sensor.pve_memory_usage_percentage` sur le noeud. |
| Disque HA | `sensor.homeassistant_utilisation_du_disque` retourne 0.0 GiB → remplacé par `sensor.system_monitor_utilisation_du_disque` |
| **Uptime** | Depuis le 2026-11-08 l integration proxmoxve renvoie une **date ISO de demarrage** (`2026-11-07T16:04:55+00:00`), plus un nombre d heures. `parseFloat` donnait donc **2026**, et les cinq cartes affichaient toutes 84j10h. Corrigees : `Date.parse(entity.state)` puis `(Date.now() - t) / 3600000`. La carte SearXNG avait deja le bon calcul et a servi de modele. Les six uptime sont a 20h, ce qui est normal : tout a demarre le 07/11 a 16h04. |
| stack-in-card fond | Nécessite `card_mod: style: ha-card { background: none !important }` sinon fond gris |
| MyElectricalData badge | Couleur statut = vert `rgb(15,157,88)` universel - PAS le cyan `#00bcd4` de la section |
| SearXNG RAM | Passe par `sensor.searxng_pourcentage_d_utilisation_de_la_memoire` (déjà en %), pas par la paire utilisé/max des autres sections ; seuils plus hauts (60/80) |
| SearXNG uptime | Entité `sensor.searxng_temps_de_fonctionnement` (les autres finissent par `_uptime`) |

---

## 📝 DÉPENDANCES CRITIQUES

| Élément | Type | Statut |
|---------|------|--------|
| `proxmox_ve` | Intégration HA | ✅ Essentiel |
| `button-card` | HACS | ✅ Essentiel |
| `stack-in-card` | HACS | ✅ Essentiel |
| `apexcharts-card` | HACS | ✅ Essentiel |
| `text-divider-row` | HACS | ✅ Essentiel |
| `mod-card` | HACS | ✅ Essentiel |
| `card-mod` | HACS | ✅ Essentiel |
| `phu:proxmox` | Icon pack | ✅ Vignette uniquement |

---

## 🔗 FICHIERS LIÉS

- `docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.yaml`
- `docs/L4C2_PROXMOX/L4C2_Vignette_PROXMOX.md`
- `docs/00_IA/00_IA_DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire/DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md`

---

← Retour : `L4C2_Vignette_PROXMOX.md` | → Suivant : `docs/L4C1_MINI_PC/`
<!-- annotations_log: [2026-11-28] L4C2 : lot 2 verif fiches: chemin YAML cite mis au reel (L4C2_Page_PROXMOX.yaml) [2026-12-22] L4C2 : ajout des cadres externes et internes (style L3C3/L4C1) sur les 6 blocs (Proxmox VE, HA, Z2M, MariaDB, MyElectricalData, SearXNG)
[2026-12-22] L4C2 : echelle Y auto (suppression max 100), tooltip actif et float_precision 2 sur les 6 graphiques CPU
[2026-12-22] L4C2 : ajout color_threshold vert (0-50), orange (50-85), rouge (85-100) sur les 6 graphiques CPU
[2026-12-22] L4C2 : activation header titre CPU (1h) + etat colore sur les 6 graphiques
-->
