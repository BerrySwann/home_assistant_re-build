<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifié](https://img.shields.io/badge/MàJ-2026--12--21-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2025.2-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Page%20Doc-4fc3f7?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| 📁 **Path** | `/dashboard-tablette/temperatures` |
| 🔗 **Accès depuis** | Vignette L1C2 → Dashboard HOME |
| 🏗️ **Layout** | `type: grid` |
| ✏️ **Prompt** | Eric · BerrySwann |
| 🤖 **Créateur** | Claude · Anthropic |
| 📅 **Modifié le** | 2026-09-20 |
| 🏠 **Version HA** | 2025.2.x → 2.0 |

---

# 🌡️ PAGE TEMPÉRATURES - DOCUMENTATION COMPLÈTE

---

## 📋 TABLE DES MATIÈRES

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture de la page](#architecture-de-la-page)
3. [Section HEADER](#section-header)
4. [Section EXTÉRIEUR](#section-extérieur)
5. [Section TENDANCES](#section-tendances)
6. [Section CONSOMMATION](#section-consommation)
7. [Section RÉCAP. TEMPÉRATURES](#section-récap-températures)
8. [Section RÉCAP. HUMIDITÉ](#section-récap-humidité)
9. [Sections par pièce (SALON → CONGÉLATEUR)](#sections-par-pièce)
10. [Pop-ups](#pop-ups)
11. [Entités utilisées](#entités-utilisées--provenance-complète)
12. [Dépannage](#dépannage)

---

## 🎯 VUE D'ENSEMBLE

Page complète de suivi thermique et hygrométrique de l'appartement. Elle regroupe :
- Graphique extérieur temps réel (T° + humidité balcon Nord vs Météo France)
- Tendances avec flèches directionnelles (montée/descente/stable)
- Section consommation clim/radiateurs (données Pôle 1)
- Récapitulatifs graphiques 24h de toutes les températures et humidités
- Fiches détaillées par pièce (carte clim button-card + jauge T°/Humidité)
- 11 pop-ups : delta, extérieur, 7 pièces (dont le Congélateur) + 2 courbes tendances

### Cartes HACS utilisées

| Carte | Usage |
|-------|-------|
| `custom:apexcharts-card` | Graphiques 24h (extérieur, consommation, récap T°, récap H%) |
| `custom:mushroom-template-card` | Flèches de tendance (T° et humidité balcon) |
| `custom:mini-graph-card` | Courbes 24h dans sections tendances |
| `custom:button-card` | Cartes clim par pièce (état, T°, humidité, puissance, barre de progression) - refonte 2026-09-20 |
| `custom:bubble-card` | Pop-ups de la page (delta, pièces, courbes) |
| `custom:mod-card` | Conteneur transparent du bloc Congélateur |
| `custom:streamline-card` | Templates réutilisables (temperature_humidite, carte_des_temperatures, calcule_temp_cible) |
| `custom:vertical-stack-in-card` | Empilement mushroom + mini-graph |
| `custom:temperature-heatmap-card` | Heatmap calendaire T° extérieure (pop-up #exterieur) |
| `custom:mushroom-chips-card` | Chips état clim par pièce (conditionnel) |

---

## 🏗️ ARCHITECTURE DE LA PAGE

```
┌────────────────────────────────────────────────────┐
│  HEADER : TEMPERATURE - HUMIDITÉS                  │
│  Badge: batterie balcon Nord   tap → /0            │
├────────────────────────────────────────────────────┤
│  ApexCharts [Extérieur] 24h                        │
│  humidity balcon (colonnes) + vence_temp + balcon  │
├────────────────────────────────────────────────────┤
│  HEADING : Tendances                               │
│  Badge: sensor.temperature_delta_affichage         │
│  tap → #exterieur                                  │
├────────────────────────────────────────────────────┤
│  horizontal-stack                                  │
│  ┌────────────────────┐  ┌────────────────────┐    │
│  │ Mushroom T° + flèche│  │ Mushroom H% + flèche│   │
│  │ mini-graph T° 24h  │  │ mini-graph H% 24h  │    │
│  │ tap → #tcourbe     │  │ tap → #hcourbe     │    │
│  └────────────────────┘  └────────────────────┘    │
├────────────────────────────────────────────────────┤
│  HEADING : Consommation                            │
│  mushroom-chips-card (chips clim conditionnels)    │
│  ApexCharts [Conso 24h] T° moy + conso clim        │
├────────────────────────────────────────────────────┤
│  HEADING : Récap. Températures                     │
│  ApexCharts 24h - 6 pièces                        │
├────────────────────────────────────────────────────┤
│  HEADING : Récap. Humidité                         │
│  ApexCharts 24h - 6 pièces                        │
├────────────────────────────────────────────────────┤
│  HEADING SALON   + badge clim + badge T° + batterie│
│  button-card clim (clim_salon_rm4_mini)            │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING CELLIER + badge batterie                  │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING CUISINE (RADIATEUR)                       │
│  + badge switch radiateur + badge T° + batterie    │
│  button-card clim (radiateur_cuisine)              │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING BUREAU  + badge clim + badge T° + batterie│
│  button-card clim (clim_bureau_rm4_mini)           │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING SALLE DE BAIN + badge T° + batterie       │
│  button-card clim (soufflant_salle_de_bain)        │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING CHAMBRE + badge clim + badge T° + batterie│
│  button-card clim (clim_chambre_rm4_mini)          │
│  streamline temperature_humidite                   │
├────────────────────────────────────────────────────┤
│  HEADING CONGÉLATEUR + badge batterie              │
│  mod-card transparent : radialBar + bouton + courbe│
│  pop-up #congelateur                               │
├────────────────────────────────────────────────────┤
│  [POP-UPS - vertical-stack cachés]                 │
│  #tendances  #exterieur                            │
│  #salon  #cellier  #cuisine  #bureau               │
│  #salle_de_bain  #chambre  #congelateur            │
│  #tcourbe  #hcourbe                                │
└────────────────────────────────────────────────────┘
```

---

## 📍 SECTION HEADER

```yaml
type: heading
icon: mdi:thermometer
heading: TEMPERATURE - HUMIDITÉS
heading_style: title
badges:
  - type: entity
    entity: sensor.th_balcon_nord_battery
    color: state
tap_action:
  action: navigate
  navigation_path: /dashboard-tablette/0
layout_options:
  grid_columns: full
  grid_rows: 1
```

### Rôle
- Titre principal de la page
- Badge batterie balcon Nord (couleur `state` → rouge si faible)
- Clic → retour au dashboard HOME

### Entités
- `sensor.th_balcon_nord_battery` [Zigbee - UI]

---

## 🌡️ SECTION EXTÉRIEUR

ApexCharts 24h superposant humidité (colonnes) et températures (courbes).

```yaml
yaxis:
  - id: humidity     # axe gauche  - min ~30, max ~70
  - id: temperature  # axe droit   - min ~10, max ~32
series:
  - sensor.th_balcon_nord_humidity  → colonnes bleues  rgb(19,160,255)
  - sensor.vence_temperature        → courbe orange    (Météo France)
  - sensor.th_balcon_nord_temperature → courbe verte
```

### Entités
- `sensor.th_balcon_nord_humidity` [Zigbee - UI]
- `sensor.th_balcon_nord_temperature` [Zigbee - UI]
- `sensor.vence_temperature` [Météo France - UI]

---

## 📈 SECTION TENDANCES

### Heading
- Badge `sensor.temperature_delta_affichage` [templates/P1] → tap → `#tendances`
- Tap heading → `#exterieur`

### horizontal-stack (2 colonnes)

**Colonne gauche - Température**

| Élément | Détail |
|---------|--------|
| `mushroom-template-card` | Flèche ↗ / ↘ / → selon `sensor.th_balcon_nord_temperature_trend` |
| Couleurs flèche | `increasing` → rouge, `decreasing` → bleu, stable → `#df6366` |
| Valeur secondaire | `{{ states('sensor.th_balcon_nord_temperature') }}°C` (19px) |
| `mini-graph-card` | Courbe T° 24h, couleur `#df6366`, hauteur 200px, `fill: fade` |
| tap_action mushroom | Navigue vers `#tcourbe` |

**Colonne droite - Humidité**

| Élément | Détail |
|---------|--------|
| `mushroom-template-card` | Flèche ↗ / ↘ / → selon `sensor.th_balcon_nord_humidity_trend` |
| Couleurs flèche | `increasing` → bleu, `decreasing` → `#ADD8E6`, stable → `#00CED1` |
| Valeur secondaire | `{{ states('sensor.th_balcon_nord_humidity') }}%` (19px) |
| `mini-graph-card` | Courbe H% 24h, couleur `#00CED1`, hauteur 200px, `fill: fade` |
| tap_action mushroom | Navigue vers `#hcourbe` |

### Entités
- `sensor.th_balcon_nord_temperature` [Zigbee - UI]
- `sensor.th_balcon_nord_humidity` [Zigbee - UI]
- `sensor.th_balcon_nord_temperature_trend` [templates/meteo/M_04]
- `sensor.th_balcon_nord_humidity_trend` [templates/meteo/M_04]

---

## ⚡ SECTION CONSOMMATION

### Chips clim (mushroom-chips-card)

Chips **conditionnels** - s'affichent uniquement si `sensor.{piece}_power_status ≠ "off"` :

| Chip | Icône | Entité état | États affichés |
|------|-------|------------|----------------|
| Salon | `mdi:air-conditioner` | `sensor.clim_salon_etat` | Cool / Heat / Fan / Off |
| Cuisine | `mdi:heating-coil` | `sensor.radiateur_cuisine_etat` | Heat / Off |
| Bureau | `mdi:air-conditioner` | `sensor.clim_bureau_etat` | Cool / Heat / Fan / Off |
| SdB soufflant | `mdi:heat-wave` | `sensor.sdb_soufflant_etat` | Heat / Off |
| SdB sèche-serviette | `mdi:heating-coil` | `sensor.sdb_seche_serviette_etat` | Heat / Off |
| Chambre | `mdi:air-conditioner` | `sensor.clim_chambre_etat` | Cool / Heat / Fan / Off |

Couleurs icônes : `Cool` → `#87CEEB`, `Heat` → `#ff6100`, `Fan` → `#40E0D0`, `Off` → `#FF0000`

### Graphique ApexCharts Consommation (400px)

```
Y-axis gauche : temperature (10-32°C)
Y-axis droite : conso_clim (150W-auto)

Series:
  sensor.temperature_moyenne_interieure  → T̄ Appart. (orange, stroke 4)
  sensor.th_balcon_nord_temperature      → T° Bal.Nrd (vert, stroke 4)
  sensor.conso_clim_rad_total            → Conso. Instan. (colonnes bleues, max/1h)
  sensor.conso_clim_rad_total_quotidien  → Conso. Total (kWh, légende seulement)
  sensor.clim_rad_total_avg_watts_quotidien  → Moy. depuis Minuit (ligne rouge, stroke 2)
  sensor.conso_clim_rad_total_mensuel    → Mois en cours (légende seulement)
```

Marqueur `Now` en darkred. `cache: true`, `span: start day`.

### Entités Pôle 1

| Entité | Fichier source | Rôle |
|--------|---------------|------|
| `sensor.salon_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance salon ≠ off |
| `sensor.cuisine_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance cuisine ≠ off |
| `sensor.bureau_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance bureau ≠ off |
| `sensor.sdb_soufflant_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance soufflant SdB |
| `sensor.sdb_seche_serviette_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance sèche-serviette |
| `sensor.chambre_power_status` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | Puissance chambre ≠ off |
| `sensor.clim_salon_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État clim salon |
| `sensor.radiateur_cuisine_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État radiateur cuisine |
| `sensor.clim_bureau_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État clim bureau |
| `sensor.sdb_soufflant_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État soufflant SdB |
| `sensor.sdb_seche_serviette_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État sèche-serviette |
| `sensor.clim_chambre_etat` | `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | État clim chambre |
| `sensor.temperature_moyenne_interieure` | `templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom.yaml` | Moyenne T° appart |
| `sensor.conso_clim_rad_total` | `templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml` | Puissance totale clim+rad (W) |
| `sensor.conso_clim_rad_total_quotidien` | `templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml` | Conso journalière (kWh) |
| `sensor.conso_clim_rad_total_mensuel` | `templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml` | Conso mensuelle (kWh) |
| `sensor.clim_rad_total_avg_watts_quotidien` | `templates/P1_clim_chauffage/P1_AVG/P1_AVG_AMHQ_TOTAL.yaml` | Moyenne watts depuis minuit |
| `sensor.temperature_delta_affichage` | `templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom.yaml` | Delta T° int/ext affiché |

---

## 🌡️ SECTION RÉCAP. TEMPÉRATURES

ApexCharts 24h - 6 pièces intérieures (y-axis droite, 10-32°C, groupé par 1h) :

| Pièce | Couleur | Entité |
|-------|---------|--------|
| Salon | `rgb(202, 135, 135)` | `sensor.th_salon_temperature` |
| Cellier | `skyblue` | `sensor.th_cellier_temperature` |
| Cuisine | `rgb(162, 148, 249)` | `sensor.th_cuisine_temperature` |
| Bureau | `orange` | `sensor.th_bureau_temperature` |
| Salle de bain | *(défaut)* | `sensor.th_salle_de_bain_temperature` |
| Chambre | `rgb(177, 194, 158)` | `sensor.th_chambre_temperature` |

---

## 💧 SECTION RÉCAP. HUMIDITÉ

ApexCharts 24h - 6 pièces intérieures (y-axis droite, 30-75%, groupé par 1h, `update_interval: 1m`) :

| Pièce | Couleur | Entité |
|-------|---------|--------|
| Salon | `rgb(202, 135, 135)` | `sensor.th_salon_humidity` |
| Cellier | `skyblue` | `sensor.th_cellier_humidity` |
| Cuisine | `rgb(162, 148, 249)` | `sensor.th_cuisine_humidity` |
| Bureau | `orange` | `sensor.th_bureau_humidity` |
| Salle de bain | *(défaut)* | `sensor.th_salle_de_bain_humidity` |
| Chambre | `rgb(177, 194, 158)` | `sensor.th_chambre_humidity` |

> ⚠️ **Constaté le 2026-09-20** : dans la version actuelle, `sensor.th_chambre_humidity` porte `yaxis_id: TH` (axe inexistant dans ce graphique → série chambre non tracée). La correction du 2026-03-14 n'est pas présente dans le YAML live - à réappliquer (GO attendu).

---

## 🏠 SECTIONS PAR PIÈCE

Chaque pièce suit le même pattern :

```
HEADING [icône] [NOM PIÈCE]
  badges: [clim réglé à] + [T° pièce] + [batterie sonde]
  tap_action → pop-up #{piece}
↓
button-card clim (si appareil présent - clim / radiateur / soufflant)
↓
streamline-card template: temperature_humidite
  variables: card_title, temperature_entity, humidity_entity, icon
```

### Récapitulatif des pièces

| Pièce | Icône | Clim/Chauf | Entité climate | Badge switch |
|-------|-------|-----------|----------------|-------------|
| **SALON** | `mdi:sofa` | Clim | `climate.clim_salon_rm4_mini` [SmartIR - configuration.yaml] | - |
| **CELLIER** | `mdi:food-variant` | Aucun | - | - |
| **CUISINE** | `mdi:fridge` | Radiateur | `climate.radiateur_cuisine` | `switch.radiateur_elec_cuisine` |
| **BUREAU** | `mdi:desktop-tower-monitor` | Clim | `climate.clim_bureau_rm4_mini` [SmartIR - configuration.yaml] | - |
| **SALLE DE BAIN** | `mdi:bathtub` | Soufflant | `climate.soufflant_salle_de_bain` | - |
| **CHAMBRE** | `mdi:bed` | Clim | `climate.clim_chambre_rm4_mini` [SmartIR - configuration.yaml] | - |
| **CONGÉLATEUR** | `mdi:fridge-industrial` | Aucun | - | - |

### button-card clim (refonte 2026-09-20)

Les 5 anciennes bubble-card climate ont été remplacées par des `custom:button-card` (fond transparent) :

| Pièce | Entité | Capteur puissance | max_power_w |
|-------|--------|-------------------|-------------|
| Salon | `climate.clim_salon_rm4_mini` | `sensor.clim_salon_nous_power` | 1500 |
| Cuisine | `climate.radiateur_cuisine` *(helper generic_thermostat)* | `sensor.radiateur_elec_cuisine_power` | 100 |
| Bureau | `climate.clim_bureau_rm4_mini` | `sensor.clim_bureau_nous_power` | 1500 |
| Salle de Bain | `climate.soufflant_salle_de_bain` *(helper generic_thermostat)* | `sensor.prise_soufflant_salle_de_bain_nous_power` | 100 |
| Chambre | `climate.clim_chambre_rm4_mini` | `sensor.clim_chambre_nous_power` | 1500 |

Chaque carte expose :
- Badge 1 : état (`cool` / `heat` / `fan` / `off`...) + humidité + T° ambiante, couleurs dynamiques par état
- Badge 2 : vitesse ventilateur + puissance instantanée (W)
- Consigne `t1` / `t2` (simple ou double) + barre de progression 3px (`bar_mode: temp` - T° vs consigne)
- Icône animée selon le mode (`frost-orbit` froid, `intense-embers` chaud, `air-ripple` ventilation)
- `tap_action: more-info` ; `sensor_presence` vide (pastille présence désactivée)
- `triggers_update` : climate + T° + humidité + puissance

> Historique : les notes du 2026-03-14 (sous-bouton fan Bureau → `clim_du_bureau`, `entity:` redondant Cuisine) ne s'appliquent plus depuis la refonte.

### streamline-card `temperature_humidite`

Template réutilisable. Variables requises :

```yaml
variables:
  card_title: "Nom de la pièce"
  temperature_entity: sensor.th_{piece}_temperature
  humidity_entity: sensor.th_{piece}_humidity
  icon: mdi:{icone_piece}
  margin_top: "-150"   # optionnel - Salon uniquement
```

---

## 🧊 SECTION CONGÉLATEUR

Bloc ajouté le 2026-09-02 (même contenu que la section 7 de la page HOME).

**Carte appliance Congélateur (fin de page, #42)** : button-card "appliance" (prise NOUS + sonde Tongel + contact porte) ajoutée après l'export du 2026-09-20 ; seuils cooling / super / defrost 26 / 48 / 235 W, label "Porte fermée / Porte Ouverte" (rouge). Pas de condition de visibilité sur cette page (toujours visible). *(constaté à l'export du 2026-09-24)*

### Heading

| Élément | Détail |
|---------|--------|
| Badge | `sensor.tongel_battery` (couleur `state`) |
| tap_action | Navigue vers `#congelateur` |

### mod-card transparent

Enveloppe un `vertical-stack` de 3 cartes (`card_mod` : fond / bordure / ombre annulés) :

1. `apexcharts-card` radialBar : `sensor.tongel_humidity` (max 100) + `sensor.tongel_temperature` (transform `x + 25`, max -26)
2. `button-card` central : icône `mdi:fridge-industrial`, label "Congélateur", affiche T° (`sensor.tongel_temperature`) et humidité (`sensor.tongel_humidity`)
3. `apexcharts-card` 24h : température (ligne orange, `extend_to: now`) + humidité (colonnes), `brush: selection_span: 1h`, `span: offset: +2m`, axes -25/0 °C et 30/70 %

### Entités
- `sensor.tongel_temperature` [Zigbee via Z2M - SONOFF] *(ajouté 2026-09-02)*
- `sensor.tongel_humidity` [Zigbee via Z2M]
- `sensor.tongel_battery` [Zigbee via Z2M]

---

## 🪟 POP-UPS

### `#tendances` - Delta Intérieur / Extérieur

```yaml
hash: "#tendances"
name: CALCUL DU DELTA Intérieur <-> Extérieur
icon: mdi:delta
```
Contenu : `streamline-card template: calcule_temp_cible`

#### Logique interne du template `calcule_temp_cible`

Ce template affiche un résumé textuel des **températures cibles actives** selon deux variables combinées :

**Variable 1 - Période de la journée** (via `templates/utilitaires/jour_nuit.yaml`) :

| Sensor | État | Plage horaire |
|--------|------|---------------|
| `binary_sensor.est_jour_7h30_21h` | `on` | 7h30 → 21h00 |
| `binary_sensor.est_nuit_21h_7h30` | `on` | 21h00 → 7h30 |

**Variable 2 - Groupe de présence** (`sensor.groupe`) :

| Valeur | Signification |
|--------|---------------|
| `groupe_1` | Absent / Éco |
| `groupe_2` | Présent partiel (Salon prioritaire) |
| `groupe_3` | Présent partiel (Bureau prioritaire) |
| `groupe_4` | Présent total (confort max) |

**Combinaison → Affichage** *(corrigé 2026-06-21)* :

```
Jour (7h30-21h) + groupe_1  → éco_hiver_corrige (heat) / éco_ete_corrige (cool) / Fan Only
Jour (7h30-21h) + groupe_2  → Salon: corrige_salon / Bureau: ECO (heat ou cool) / Chambre: corrige_chambre
Jour (7h30-21h) + groupe_3  → Salon+Bureau: corrige_bureau / Chambre: corrige_chambre
Jour (7h30-21h) + groupe_4  → Salon: corrige_salon / Bureau: corrige_bureau / Chambre: corrige_chambre

Nuit (21h-7h30) + groupe_1  → éco_hiver_corrige (heat) / éco_ete_corrige (cool) / Fan Only
Nuit (21h-7h30) + groupe_2/3/4 → confort_nuit (heat + cool, toutes pièces)
```

> Ces entités proviennent de `P1_MASTER_CLIM_TEMPLATES` :
> `sensor.groupe`, `sensor.mode_ete_hiver`,
> `sensor.temperature_eco_hiver_corrige`, `sensor.temperature_eco_ete_corrige`,
> `sensor.temperature_corrige_salon`, `sensor.temperature_corrige_bureau`,
> `sensor.temperature_corrige_chambre`, `sensor.temperature_confort_nuit`.

> ⚠️ **Correction 2026-06-21** : entités obsolètes corrigées (`temperature_confort_jour_jour` → `temperature_confort_jour`, `corrige_*_hivers` → `corrige_*`). Logique cool G1 : `temperature_cible` → `temperature_eco_ete_corrige`. Corrections par pièce selon groupe ajoutées (corrige_mamour/eric/chambre).

### `#exterieur` - Heatmap T° Extérieure

```yaml
hash: "#exterieur"
name: SUIVI DES T° EXTÉRIEUR
icon: mdi:sun-thermometer-outline
```
Contenu : `custom:temperature-heatmap-card`

```yaml
entity: sensor.th_balcon_nord_temperature
forecast_entity: weather.vence
month_label: true
day_label: true
footer: true
day_trend: true
day_forecast: true
```

### `#salon` / `#cellier` / `#cuisine` / `#bureau` / `#salle_de_bain` / `#chambre` / `#congelateur`

Pattern identique pour chaque pièce :
```yaml
hash: "#[piece]"
name: SUIVI DES T° DE [LA/DU] [PIECE]
```
Contenu : `streamline-card template: carte_des_temperatures`

```yaml
variables:
  entity: sensor.th_{piece}_temperature
  card_title: "Carte des T° de/du [PIECE]"
```

### `#congelateur` - Suivi Congélateur

```yaml
hash: "#congelateur"
name: SUIVI DES T° DU CONGÉLATEUR
icon: mdi:snowflake
```
Contenu : `streamline-card template: carte_des_temperatures`

```yaml
variables:
  entity: sensor.tongel_temperature   # exception - capteur Tongel (pas de sensor.th_*)
  card_title: "Carte des T° du CONGÉLATEUR"
```

### `#tcourbe` - Tendance Température (détail)

```yaml
hash: "#tcourbe"
name: Tendance (T°)
icon: mdi:thermometer-check
```
Contenu : mushroom-template-card (flèche T°) + mini-graph-card (300px, 24h, labels + extrema + points)

### `#hcourbe` - Tendance Humidité (détail)

```yaml
hash: "#hcourbe"
name: Tendance (Humidité %)
icon: mdi:water-check
```
Contenu : mushroom-template-card (flèche H%) + mini-graph-card (300px, 24h, labels + extrema + points)

> ⚠️ **Constaté le 2026-09-20** : ces corrections du 2026-03-14 ne sont PAS présentes dans la version actuelle du popup :
> - `secondary` affiche toujours `}}°C` (devrait être `}}%`)
> - la série mini-graph garde `name: Température` (devrait être `name: Humidité`)
> À réappliquer (GO attendu).

---

## 📊 ENTITÉS UTILISÉES - PROVENANCE COMPLÈTE

### 🌿 Zigbee - UI (Sonoff SNZB-02)

| Entité | Pièce |
|--------|-------|
| `sensor.th_balcon_nord_temperature` + `_humidity` + `_battery` | Balcon Nord (ext.) |
| `sensor.th_salon_temperature` + `_humidity` + `_battery` | Salon |
| `sensor.th_cellier_temperature` + `_humidity` + `_battery` | Cellier |
| `sensor.th_cuisine_temperature` + `_humidity` + `_battery` | Cuisine |
| `sensor.th_bureau_temperature` + `_humidity` + `_battery` | Bureau |
| `sensor.th_salle_de_bain_temperature` + `_humidity` + `_battery` | Salle de Bain |
| `sensor.th_chambre_temperature` + `_humidity` + `_battery` | Chambre |
| `sensor.tongel_temperature` + `_humidity` + `_battery` | Congélateur (SONOFF via Z2M - ajouté 2026-09-02) |
| `binary_sensor.porte_congel_contact` | Congélateur - carte appliance (#42, export 2026-09-24) |

### 🔌 Prises NOUS (Z2M) - puissances (cartes clim)

| Entité | Usage |
|--------|-------|
| `sensor.clim_salon_nous_power` | Puissance - Clim Salon |
| `sensor.clim_bureau_nous_power` | Puissance - Clim Bureau |
| `sensor.clim_chambre_nous_power` | Puissance - Clim Chambre |
| `sensor.radiateur_elec_cuisine_power` | Puissance - Radiateur Cuisine |
| `sensor.prise_soufflant_salle_de_bain_nous_power` | Puissance - Soufflant SdB |

### 🌐 Intégrations natives HA (UI)

| Entité | Intégration | Rôle |
|--------|-------------|------|
| `sensor.vence_temperature` | Météo France | T° extérieure officielle (graphique extérieur) |
| `weather.vence` | Météo France | Prévisions (heatmap pop-up #exterieur) |

### ⚙️ SmartIR - configuration.yaml

| Entité | Pièce | Codes IR |
|--------|-------|----------|
| `climate.clim_salon_rm4_mini` | Salon | RM4-Mini, code 1082 |
| `climate.clim_bureau_rm4_mini` | Bureau | RM4-Mini, code 1117 |
| `climate.clim_chambre_rm4_mini` | Chambre | RM4-Mini, code 1117 |
| `switch.radiateur_elec_cuisine` | Cuisine | Zigbee - UI |

### 🎛️ Helpers Climate (UI - generic_thermostat)

| Entité | Pièce | Pile (heater) | Sonde | Plage |
|--------|-------|---------------|-------|-------|
| `climate.radiateur_cuisine` | Cuisine | `switch.radiateur_elec_cuisine` | `sensor.th_cuisine_temperature` | 17-25 °C |
| `climate.soufflant_salle_de_bain` | Salle de Bain | `switch.inter_soufflant_salle_de_bain` | `sensor.th_salle_de_bain_temperature` | 21-27 °C |

> *(vérifié au registre HA le 2026-09-20 - helpers créés le 2026-03-22)*

### 📁 `templates/meteo/M_04_tendances_th_ext_card.yaml`

| Entité | Rôle |
|--------|------|
| `sensor.th_balcon_nord_temperature_trend` | `increasing` / `decreasing` / `stable` |
| `sensor.th_balcon_nord_humidity_trend` | `increasing` / `decreasing` / `stable` |

### 📁 `templates/utilitaires/jour_nuit.yaml`

| Entité | Rôle |
|--------|------|
| `binary_sensor.est_jour_7h30_21h` | `on` entre 7h30 et 21h - conditionne l'affichage dans `#tendances` |
| `binary_sensor.est_nuit_21h_7h30` | `on` entre 21h et 7h30 - conditionne l'affichage dans `#tendances` |

> Ces capteurs sont **indépendants du cycle solaire** (lever/coucher). Ils représentent le rythme d'activité du foyer.

### 📁 `templates/P1_clim_chauffage/`

| Fichier | Entités fournies |
|---------|-----------------|
| `P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` | `sensor.*_power_status`, `sensor.*_etat` (statuts et états clim/rad par pièce) |
| `P1_TOTAL/P1_TOTAL_AMHQ.yaml` | `sensor.conso_clim_rad_total` (W), `sensor.conso_clim_rad_total_quotidien/mensuel` (kWh) |
| `P1_AVG/P1_AVG_AMHQ_TOTAL.yaml` | `sensor.clim_rad_total_avg_watts_quotidien` (W - moy. depuis minuit) |
| `P1_01_MASTER/P1_01_clim_logique_system_autom.yaml` | `sensor.temperature_moyenne_interieure`, `sensor.temperature_delta_affichage`, `sensor.groupe`, `sensor.mode_ete_hiver`, `sensor.temperature_confort/confort_nuit/eco_hiver_corrige` |

---

## 🐛 DÉPANNAGE

### ⚠️ État des bugs signalés (vérifié le 2026-09-20)

| # | Emplacement | Symptôme | État au 2026-09-20 |
|---|-------------|----------|--------------------|
| 1 | Récap. Humidité - `th_chambre_humidity` | Courbe Chambre invisible | ⚠️ Présent (`yaxis_id: TH`) - correction absente du YAML actuel |
| 2 | Popup `#hcourbe` - mushroom secondary | Valeur humidité affichée `°C` | ⚠️ Présent (`}}°C`) |
| 3 | Popup `#hcourbe` - mini-graph-card | Légende "Température" | ⚠️ Présent |
| 4 | Bureau - sous-bouton fan bubble | `climate.clim_du_bureau` inexistante | ✅ Sans objet depuis la refonte button-card (2026-09-20) |
| 5 | Bubble "Radiateur de la Cuisine" (doublon) | Carte climate redondante | ✅ Retirée le 2026-09-20 (page à 41 cartes) |
| 6 | Carte appliance Congélateur (fin de page) | - | ✅ Ajoutée après le 2026-09-20 (page à 42 cartes, export 2026-09-24) |

---

### Les mushroom-template-cards n'affichent pas de flèche
1. Vérifier que `sensor.th_balcon_nord_temperature_trend` existe → `templates/meteo/M_04_tendances_th_ext_card.yaml`
2. Si `unknown` → l'`input_number` de référence n'est pas encore mis à jour par l'automation associée

### Les cartes clim (button-card) ne répondent pas
1. Vérifier que l'entité `climate.*` de la carte est dans un état valide dans `Outils de développement → États` (3 clims SmartIR + 2 helpers generic_thermostat : radiateur cuisine, soufflant SdB)
2. Vérifier que l'appareil piloté (Broadlink RM4-Mini / switch) est joignable

### Les pop-ups de pièces affichent une carte vide
1. Vérifier que le template `streamline-card: carte_des_temperatures` est défini dans la configuration Streamline
2. Les templates Streamline se configurent dans `configuration.yaml` sous `custom_templates:`

### Les chips de consommation ne s'affichent pas
Normal - ils sont `conditional` : ils n'apparaissent que si `sensor.{piece}_power_status ≠ "off"`. Si la clim ne consomme pas (seuil P1 actuel : 2 W), le chip est masqué. Source : `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml`.

### Le graphique de consommation est vide
Vérifier que les entités Pôle 1 sont chargées (`templates/P1_clim_chauffage/`). Si `sensor.conso_clim_rad_total` est `unknown`, recharger la config HA (`Configuration → Vérifier la config` puis `Redémarrer`).

---

## 🔗 FICHIERS LIÉS

### Configuration YAML

- `templates/meteo/M_04_tendances_th_ext_card.yaml` (tendances T° et humidité)
- `templates/utilitaires/jour_nuit.yaml` (binary_sensor jour/nuit - popup `#tendances`)
- `configuration.yaml` (SmartIR : clim salon, bureau, chambre)
- `templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml` (statuts et états clim/rad)
- `templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml` (totaux kWh + puissance W)
- `templates/P1_clim_chauffage/P1_AVG/P1_AVG_AMHQ_TOTAL.yaml` (moyennes watts AMHQ)
- `templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom.yaml` (logique groupe, T° cible, delta)
- `utility_meter/P1_clim_chauffage/P1_UM_AMHQ.yaml` (compteurs kWh clim)
- Helpers UI : `climate.radiateur_cuisine` + `climate.soufflant_salle_de_bain` (generic_thermostat, créés 2026-03-22)

### Documentation

- Vignette d'accès : `docs/L1C2_TEMPERATURES/L1C2_Vignette_TEMPERATURES.md`
- Page (export live) : `docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C2_TEMPERATURES/02_page/page_L1C2_temperatures.yaml` (42 cartes - + carte appliance Congélateur / contact porte, seuils 26/48/235 ; historique 2026-09-20 : 41 cartes)
- Pôle 1 complet : *(doc à créer)*

---

← Retour : `docs/L1C2_TEMPERATURES/L1C2_Vignette_TEMPERATURES.md` | → Suivant : `docs/L1C3_COMMANDES_CLIM/` *(à venir)*


<!-- obsidian-wikilinks -->
---
*Liens : [[DEPENDANCES_GLOBALES]]  [[L1C2_Vignette_TEMPERATURES]]*

---

## Modifications du 2026-11-03

Deux capteurs affiches par cette page ont ete renommes pour sortir les prenoms de l'installation :

| Avant | Apres | Valeur au 2026-11-03 |
|:---|:---|:---|
| `sensor.temperature_corrige_mamour` | `sensor.temperature_corrige_salon` | 20,0 C (confort 19 + delta_1) |
| `sensor.temperature_corrige_eric` | `sensor.temperature_corrige_bureau` | 17,0 C (confort 19 - delta_2) |

Le renommage a ete fait cote Home Assistant, pas seulement dans les cartes : les deux entites ont ete supprimees
puis recreees sous leur nouveau nom, donc l'historique de ces courbes repart de la date du changement. Les anciennes
valeurs restent en base sous les anciens noms et ne s'affichent plus.
<!-- annotations_log:
[2026-11-28] L1C2 : lot 3 verif fiches: noms corriges apres renommage du 2026-11-03 (corrige_mamour/eric -> salon/bureau), temperature_cible retire de la liste du YAML maitre
[2026-12-18] L1C2 : ajout graphe Balcon Sud (sensor.th_balcon_sud_humidity / _temperature + vence_temperature) sous le graphe Exterieur (Balcon Nord)
-->
<!-- annotations_log: [2026-12-21] L1C2 : ajout 13 encadres transparents (0.40, padding 6px) et separateurs bubble-card -->
<!-- annotations_log: [2026-12-21] L1C2 : masquage graphique ApexCharts sur Recap. Temperatures et Recap. Humiditee (chiffres seuls) -->
<!-- annotations_log: [2026-12-21] L1C2 : fusion Recap. Temperature & Humidite en double cadre avec 2 onglets Tempe. et Humidite -->
<!-- annotations_log: [2026-12-21] L1C2 : renommage onglet Tempe. -> Temperature dans Recap. Temperature & Humidite -->
<!-- annotations_log: [2026-12-21] L1C2 : reduction police show_states sur Consommation pour eviter retour a la ligne -->
<!-- annotations_log: [2026-12-21] L1C2 : fusion Balcon Nord et Balcon Sud en double cadre avec 2 onglets (Exterieur) et Balcon Sud en darkgreen -->
<!-- annotations_log: [2026-12-21] L1C2 : passage de Tendances en double cadre avec 2 onglets (Temperature et Humidite) -->
<!-- annotations_log: [2026-12-21] L1C2 : integration des infos des popups #tcourbe et #hcourbe directement dans les onglets Tendances -->
<!-- annotations_log: [2026-12-21] L1C2 : suppression des popups #tcourbe et #hcourbe -->
<!-- annotations_log: [2026-12-21] L1C2 : encadre separe pour les cartes Apex (temperature_humidite) dans les 5 pieces avec commandes clim -->
<!-- annotations_log: [2026-12-21] L1C2 : passage de bar_mode temp -> power sur les 5 cartes clim/radiateur -->
<!-- annotations_log: [2026-12-21] L1C2 : encadre separe pour les 5 button-card clim/radiateur -->
<!-- annotations_log: [2026-12-21] L1C2 : uniformisation margin-top 8px -> 6px sur tous les encadres internes -->
<!-- annotations_log: [2026-12-21] L1C2 : reduction margin-top a 0px sur le second encadre interne (Apex) des 5 pieces clim -->
<!-- annotations_log: [2026-12-21] L1C2 : ajout encadre interne autour des graphiques restants (Consommation, Cellier, Congelateur) -->
<!-- annotations_log: [2026-12-21] L1C2 : reduction supplementaire police show_states sur Consommation (8px + gap 2px 4px) -->
<!-- annotations_log: [2026-12-21] L1C2 : ajout box-sizing border-box, max-width 100%, overflow hidden sur les 11 cadres externes -->
<!-- annotations_log: [2026-12-21] L1C2 : ajout show.in_header: raw sur Conso. Instan. pour affichage temps reel -->
<!-- annotations_log: [2026-12-21] L1C2 : renommage Clim Cuisine -> Radiateur Cuisine -->
<!-- annotations_log: [2026-12-21] L1C2 : ajout sub_button cliquable sur les 9 separateurs bubble-card pour ouvrir les popups -->
<!-- annotations_log: [2026-12-22] L1C2 : deplacement button-card Congelateur dans le cadre CONGELATEUR -->
<!-- annotations_log: [2026-12-22] L1C2 : button-card Congelateur placee sous le graphique dans le cadre CONGELATEUR -->
