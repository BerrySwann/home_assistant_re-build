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
| 📁 **Fichier YAML** | `docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_02_Page/L4C1_Page_MINI_PC.yaml` |
| 🔗 **Accès depuis** | Tap sur vignette L4C1 → `/dashboard-tablette/systeme-mini-pc` |
| 🏗️ **Layout** | `grid` → `vertical-stack` - sections bar-card + ring-tile + mini-graph + 5 pop-ups |
| 📅 **Modifié le** | 2026-06-10 |
| 🏠 **Version HA** | 2025.2+ |

---

# 🖥️ PAGE MINI-PC - SUPERVISION COMPLÈTE

---

## 🎯 VUE D'ENSEMBLE

Page de supervision matérielle du Mini-PC Intel NUC (hôte Proxmox). Affiche photo du NUC, IPs, uptime, puis des sections CPU/RAM/Disk/Réseau/Températures/Conso avec jauges bar-card, ring-tiles et graphes mini-graph 24h. 5 pop-ups bubble-card pour les graphes détaillés apexcharts.

### Cartes HACS utilisées

| Carte | Usage |
|-------|-------|
| `bar-card` | Jauges CPU%, RAM GiB, Disk GiB, Network, T°, Speed, Load, Power |
| `ring-tile-card` | Indicateurs circulaires CPU / T° / Conso / RAM / Disk |
| `mini-graph-card` | Graphes 24h CPU / T° / Conso / RAM / Disk |
| `mushroom-template-card` | Affichage IPs + Uptime |
| `stack-in-card` | Groupement vertical/horizontal sans bordure |
| `bubble-card` | 5 pop-ups graphes détaillés (hash: speed/temp/conso/memory/disk) |
| `apexcharts-card` | Graphes détaillés dans les pop-ups (24h + brush) |
| `streamline-card` | Conso temps réel + mensuel pop-up #conso |

---

## 🏗️ ARCHITECTURE GÉNÉRALE

```
┌────────────────────────────────────────┐
│  🏷️ Mini - P.C.  (heading)             │
│  vertical-stack                         │
│  ├── Photo NUC (/local/images/mini pc.png)
│  ├── IP Int. / Ext. (mushroom × 3)    │
│  ├── Uptime (mushroom × 2)            │ ✅ corrige le 2026-11-03
│  ├── CPU % + CPU Temp (bar-card × 2) │
│  ├── RAM % + Used MB + Free MB (bar×3)│
│  ├── Disk PVE GiB (bar-card)         │
│  ├── Network DL/UL (bar-card × 2)    │
│  ├── [ring-tile CPU] [mini-graph CPU 24h]│
│  ├── CPU Speed (bar-card)            │
│  ├── Load 1m/5m/15m (bar-card × 3)  │
│  ├── [ring-tile T°] [mini-graph T° 24h]│
│  ├── Core 0/1/2/3 T° (bar-card × 4) │
│  ├── Température CPU (bar-card)      │
│  ├── Température Carte Mère (bar-card)│
│  ├── [ring-tile Conso] [mini-graph W 24h]│
│  ├── Power bar-card                  │
│  ├── [ring-tile RAM MB] [mini-graph RAM 24h]│
│  ├── Memory bar-card                 │
│  ├── [ring-tile Disk GiB] [mini-graph Disk 24h]│
│  └── Disk bar-card                   │
├── bubble-card #speed  (apexcharts CPU 24h)
├── bubble-card #temp   (apexcharts T° 24h)
├── bubble-card #conso  (streamline Conso)
├── bubble-card #memory (apexcharts RAM 24h)
└── bubble-card #disk   (apexcharts Disk 24h)
```

---

## ✅ UPTIME - TEMPLATE CORRIGE LE 2026-11-03

`sensor.pve_uptime` ne renvoie **pas** un nombre d'heures : il renvoie un **horodatage**, par exemple
`2026-10-31T17:32:04+00:00` (l'entite porte `device_class: uptime`).

L'ancien template faisait `| float(0)` sur cette chaine. La conversion echoue, `float` rend 0, donc la carte
affichait `00h 00m` en permanence - et a l'ecran les deux zeros colles donnaient le fameux `00000`.
La note precedente de cette fiche, qui declarait ce template "conforme" en croyant a des heures flottantes,
etait fausse.

Le template actuel calcule la duree depuis la date de demarrage :

```yaml
{% set s = states('sensor.pve_uptime') %}
{% set d = (now().timestamp() - as_timestamp(s)) | int(0) %}
{% set jours = (d // 86400) | int(0) %}
{% set heures = ((d % 86400) // 3600) | int(0) %}
{% set minutes = ((d % 3600) // 60) | int(0) %}
```

> Rendu verifie par l'API `/api/template` le 2026-11-03 : ancien template `00h 00m`, nouveau `3d 01h 00m`
> (l'hote a demarre le 2026-10-31 a 17h32). Le dashboard live et le YAML des docs portent le meme template.
> Si le capteur passe a `unknown` ou `unavailable`, la carte affiche "heure de demarrage inconnue"
> au lieu d'un zero trompeur.

---

## 📊 ENTITÉS UTILISÉES - PROVENANCE COMPLÈTE

### Image & Réseau
| Entité | Source | Rôle |
|--------|--------|------|
| `/local/images/mini pc.png` | Fichier local HA | Photo du NUC |
| `sensor.local_ip` | Intégration System Monitor | IP interne |
| `sensor.ip_externe_wan` | command_line (api.ipify.org) | IP externe WAN |

### Uptime
| Entité | Source | Note |
|--------|--------|------|
| `sensor.pve_uptime` | Intégration `proxmoxve` | Horodatage (`device_class: uptime`) - la duree se calcule par `as_timestamp`, pas par `float` |

### CPU
| Entité | Source | Seuils bar-card |
|--------|--------|-----------------|
| `sensor.pve_utilisation_du_processeur` | `proxmox_ve` | <75% bleu · 75-90 orange · >90 rouge (max 100) |
| `sensor.cpu_speed` | System Monitor | <2.9 GHz vert · 3-3.3 orange · >3.4 rouge (max 4 GHz) |
| `sensor.system_monitor_charge_1m` | System Monitor | <2 vert · 2-3 orange · >3 rouge |
| `sensor.system_monitor_charge_5m` | System Monitor | idem |
| `sensor.system_monitor_charge_15m` | System Monitor | idem |

### Températures
| Entité | Source | Seuils |
|--------|--------|--------|
| `sensor.proxmox_cpu_package` | `proxmox_ve` | <65°C vert · 65-74 orange · >75 rouge (max 100) |
| `sensor.proxmox_carte_mere` | `proxmox_ve` | idem |
| `sensor.proxmox_core_0` | `proxmox_ve` | idem |
| `sensor.proxmox_core_1` | `proxmox_ve` | idem |
| `sensor.proxmox_core_2` | `proxmox_ve` | idem |
| `sensor.proxmox_core_3` | `proxmox_ve` | idem |

### RAM
| Entité | Source | Seuils / Max |
|--------|--------|--------------|
| `sensor.pve_memory_usage_percentage` | `proxmox_ve` | <75% vert · 75-79 orange · >80 rouge (max 100%) |
| `sensor.system_monitor_memoire_utilisee` | System Monitor | max 16384 MB · target 7500 |
| `sensor.system_monitor_memoire_libre` | System Monitor | max 16384 MB · target 7500 |

### Disk
| Entité | Source | Seuils |
|--------|--------|--------|
| `sensor.pve_utilisation_du_disque` | `proxmox_ve` | <358 GiB vert · 358-404 orange · >405 rouge (max 477 GiB) |

### Réseau
| Entité | Source | Max |
|--------|--------|-----|
| `sensor.system_monitor_debit_du_reseau_entrant_via_enp6s18` | System Monitor | 130 MiB/s |
| `sensor.system_monitor_debit_du_reseau_sortant_via_enp6s18` | System Monitor | 130 MiB/s |

### Consommation électrique
| Entité | Source | Seuils |
|--------|--------|--------|
| `sensor.prise_mini_pc_ikea_power` | Z2M prise IKEA | <14W vert · 14-18 orange · >19 rouge (max 25W) |
| `sensor.prise_mini_pc_ikea_current` | Z2M prise IKEA | Pop-up #conso |
| `sensor.mini_pc_avg_watts_quotidien` | Template AVG P2 | Pop-up #conso |
| `sensor.prise_mini_pc_ikea_quotidien_um` | Utility Meter P2 | Pop-up #conso |
| `sensor.prise_mini_pc_ikea_energy` | Z2M prise IKEA | Pop-up #conso |
| `sensor.mini_pc_avg_watts_mensuel` | Template AVG P2 | Pop-up #conso |
| `sensor.prise_mini_pc_ikea_mensuel_um` | Utility Meter P2 | Pop-up #conso |

---

## 🫧 POP-UPS BUBBLE-CARD

| Hash | Titre | Contenu |
|------|-------|---------|
| `#speed` | Utilisation du CPU | apexcharts 24h - `pve_utilisation_du_processeur` × 4 series (instant ×2, moy. 24h, moy. mois) |
| `#temp` | Températures processeur | apexcharts 24h - `proxmox_cpu_package` + `proxmox_carte_mere` (color_threshold) |
| `#conso` | Consommation Mini-PC | streamline-card temps réel + mensuel - `prise_mini_pc_ikea_power` |
| `#memory` | Mémoire RAM | apexcharts 24h - `pve_memory_usage_percentage` × 3 series |
| `#disk` | Espace disque - PVE VM | apexcharts 24h + brush - `pve_utilisation_du_disque` (max 477 GiB) |

---

## 📝 DÉPENDANCES CRITIQUES

| Élément | Type | Statut |
|---------|------|--------|
| `proxmox_ve` | Intégration HA | ✅ Essentiel |
| System Monitor | Intégration HA | ✅ Essentiel |
| Z2M - prise IKEA Mini-PC | Zigbee2MQTT | ✅ Essentiel |
| `bar-card` | HACS | ✅ Essentiel |
| `ring-tile-card` | HACS | ✅ Essentiel |
| `mini-graph-card` | HACS | ✅ Essentiel |
| `mushroom-template-card` | HACS | ✅ Essentiel |
| `stack-in-card` | HACS | ✅ Essentiel |
| `bubble-card` | HACS | ✅ Essentiel |
| `apexcharts-card` | HACS | ✅ Essentiel |
| `streamline-card` | HACS | ✅ Essentiel |
| `card-mod` | HACS | ✅ Essentiel |
| `/local/images/mini pc.png` | Fichier local HA | ✅ Essentiel |
| `phu:intel-nuc` | Icon pack | ✅ Vignette uniquement |

---

## 🔗 FICHIERS LIÉS

- `docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_02_Page/L4C1_Page_MINI_PC.yaml`
- `docs/L4C1_MINI_PC/L4C1_Vignette_MINI_PC.md`
- `docs/00_IA/00_IA_DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire/DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md`

---

← Retour : `L4C1_Vignette_MINI_PC.md` | → Suivant : `docs/L4C3_MAJ_HA/`
<!-- annotations_log: [2026-11-28] L4C1 : lot 2 verif fiches: chemin YAML cite mis au reel (L4C1_Page_MINI_PC.yaml) [2026-12-22] L4C1 : ajout cadre externe + 6 cadres internes (style L2C3/L3C3, padding 6px, --stack-card-gap 6px)
[2026-12-22] L4C1 : ajout 2 sous-cadres dans Cadre 1 (IP/Uptime + 4 lignes barres CPU/Mem/Disque/Reseau)
-->
