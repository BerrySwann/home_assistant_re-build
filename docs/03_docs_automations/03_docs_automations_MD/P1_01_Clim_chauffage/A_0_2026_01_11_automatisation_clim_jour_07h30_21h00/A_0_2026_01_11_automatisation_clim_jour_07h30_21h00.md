# (A-0) AUTOMATISATION CLIM JOUR (06H00 ↔ 21H00)

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--08-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.11.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

> **Fichier :** `docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00.yaml`
> **Mode HA :** `queued` - max: 5 - `max_exceeded: silent`
> **Dernière mise à jour :** 2026-11-28 (chemin du YAML corrigé en casse, contenu relu contre le YAML) ; 2026-11-23 (ajout du déclencheur CONSIGNE JOUR) ; 2026-09-20 (ajout `max_exceeded: silent` - fin des messages « Maximum number of runs exceeded » au démarrage)

---

## 📝 Description

Automation wrapper diurne (06h00–21h00). Surveille tous les événements pertinents
et délègue **intégralement** la logique à `script.p1_master_gestion_clim` avec
`periode: "jour"`. Plus de logique inline - tout est centralisé dans le script.

---

## ⚡ Déclencheurs

| ID trigger | Type | Entité / Horaire |
|:---|:---|:---|
| `ha_restart` | `homeassistant` | Démarrage HA |
| `force_run` | `time` | 06:00:00 |
| `force_run` | `state` | `sensor.mamour_network_type`, `sensor.eric_network_type` |
| `force_run` | `state` | `switch.clim_salon_nous`, `switch.clim_bureau_nous`, `switch.clim_chambre_nous` |
| `window_open` | `state` | 4 capteurs fenêtres → `off` → `on` |
| `window_close` | `state` | 4 capteurs fenêtres → `on` → `off` |
| `sensor_update` | `state` | `sensor.groupe` *(ajouté)*, `sensor.th_balcon_nord_temperature`, `sensor.temperature_confort_jour` |
| `sensor_update` | `state` | `sensor.temperature_corrige_salon`, `sensor.temperature_corrige_bureau`, `sensor.temperature_corrige_chambre` (décalage anti-dérive jour, ajouté 2026-11-23) |
| `force_run` | `state` | `sensor.mode_ete_hiver` (changement de saison, redémarrage forcé) |

> ⚠️ `sensor.groupe` a été **ajouté** au trigger `sensor_update` lors du refactoring (2026-06).
> L'ancienne version ne déclenchait pas sur un changement de présence direct.

---

## 🔒 Conditions globales

- Plage horaire : `after 06:00 before 21:00`

---

## ⚙️ Actions

Une seule action :

```yaml
- action: script.p1_master_gestion_clim
  data:
    periode: "jour"
    trigger_id: "{{ trigger.id if trigger is defined else '' }}"
    trigger_entity_id: "{{ trigger.entity_id if trigger is defined ... else '' }}"
```

→ Toute la logique est dans `script.p1_master_gestion_clim` - voir `docs_scripts/docs/P1_MASTER_GESTION_CLIM.md`

---

## 🔌 DÉPENDANCES

### Entités lues (triggers / conditions)

| Entité | Rôle |
|:---|:---|
| `sensor.mamour_network_type` | Présence réseau Mamour |
| `sensor.eric_network_type` | Présence réseau Eric |
| `sensor.groupe` | Groupe de présence (trigger sensor_update) |
| `sensor.th_balcon_nord_temperature` | T° extérieure |
| `sensor.mode_ete_hiver` | Mode saison |
| `sensor.temperature_confort_jour` | T° confort jour |
| 4× `binary_sensor.contact_fenetre_*` | Capteurs fenêtres |
| 3× `switch.clim_*_nous` | Prises clim (sécurité) |

### Script appelé

| Script | Paramètres | Doc |
|:---|:---|:---|
| `script.p1_master_gestion_clim` | `periode:"jour"`, `trigger_id`, `trigger_entity_id` | `docs_scripts/docs/P1_MASTER_GESTION_CLIM.md` |

---

## ⚠️ Points d'attention

- **Refactoring 2026-06** : logique inline (~250 lignes) déplacée dans le script master. L'automation est maintenant un simple wrapper de 30 lignes.
- **SALON groupe_3 JOUR** : Eric seul, le salon recoit `tccj_s` moins `sensor.correction_script_salon` en chauffage ; en clim, `tccj_s` seul. Les groupes 2 et 4 restent a `tccj_s`. Mis a jour le 2026-11-22 (fin de soiree).
- `trigger_id` et `trigger_entity_id` sont passés au script pour que la notification fenêtre reste ciblée.
- Le `sensor_update` ne redémarre **pas** une clim déjà en `off` (protection maintenue dans le script).
- **2026-09-20** : ajout de `max_exceeded: silent` (mode `queued`/max 5 conservés). Au démarrage de HA, les déclencheurs d'état se déclenchent en rafale et saturent la file ; l'avertissement « Maximum number of runs exceeded » est désormais silencieux, les runs en trop restent ignorés (sans conséquence : recalcul idempotent via le script master).

<!-- annotations_log:
[2026-11-22] note SALON groupe_3 JOUR : salon g3 = tccj_s - correction_script_salon (heat) / tccj_s (cool).
[2026-11-22] declencheurs realignes sur la prod : ajout du declencheur SAISON (sensor.mode_ete_hiver, id force_run) ; sensor.mode_ete_hiver retire du declencheur ENVIRONNEMENT.
[2026-11-23] ajout du declencheur CONSIGNE JOUR (sensor.temperature_corrige_salon/bureau/chambre, id sensor_update) : symetrique du declencheur CONSIGNE NUIT de B_0 ; pousse en prod (hash 9dc24b95753d556a -> 0618d1589aa1ff01). -->
<!-- annotations_log: [2026-11-28] A_0_2026_01_11_automatisation_clim_jour_ : lot 3 verif fiches: chemin du YAML corrige en casse, ligne Derniere mise a jour completee (declencheur CONSIGNE JOUR 2026-11-23) -->
<!-- annotations_log: [2026-12-08] P1_01_Clim_chauffage : bascule jour/nuit passee de 07h30 a 06h00 (06h00 <-> 21h00) -->
