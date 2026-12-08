# (C) NOTIFICATION TEMPÉRATURE - JOUR (06H00 → 21H00)

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--08-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.10.4-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

> **Fichier :** `docs/03_docs_automations/03_docs_automations_YAML/P1_01_CLIM_CHAUFFAGE/c_notification_temperature_up_ou_down_7h30_21h00/c_notification_temperature_up_ou_down_7h30_21h00.yaml`
> **Mode HA :** `queued`

---

## 📝 Description

Envoie le message personnalisé de clim (tendance T°, mode, présence) à chaque
changement de température extérieure, en période diurne. Inclut une vérification
de disponibilité des capteurs avant envoi.

---

## ⚡ Déclencheurs

| Type | Entité |
|:---|:---|
| `state` | `sensor.th_balcon_nord_temperature` |
| `time` | 06:00:00 (envoi forcé au réveil) |

---

## 🔒 Conditions

- Plage horaire inline : `after 06:00 before 21:00`

---

## ⚙️ Actions

1. Pause 2s (stabilisation)
2. **Si** capteurs KO → notification d'erreur `[ANJ] Erreur Capteurs`
3. **Sinon** → notification `[Automa. Notif. Jrs]` avec `sensor.message_clim_personnalise_7h30_21h00`

---

## 🔌 DÉPENDANCES

### Entités lues

| Entité | Rôle |
|:---|:---|
| `sensor.th_balcon_nord_temperature` | Déclencheur + vérification dispo |
| `sensor.message_clim_personnalise_7h30_21h00` | Contenu du message à envoyer |
| `sensor.mamour_wi_fi_connection` | Vérification dispo |
| `sensor.eric_wi_fi_connection` | Vérification dispo |

### Notifications

| Titre | Condition |
|:---|:---|
| `[ANJ] Erreur Capteurs` | Capteur indisponible |
| `[Automa. Notif. Jrs]` | Normal - contenu du sensor message |
<!-- annotations_log: [2026-12-08] P1_01_Clim_chauffage : bascule jour/nuit passee de 07h30 a 06h00 (06h00 <-> 21h00) -->
