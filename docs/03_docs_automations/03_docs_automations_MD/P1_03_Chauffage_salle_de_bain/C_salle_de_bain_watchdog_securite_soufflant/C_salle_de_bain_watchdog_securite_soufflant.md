# C - SALLE DE BAIN : WATCHDOG SÉCURITÉ SOUFFLANT

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MaJ](https://img.shields.io/badge/MaJ-2026--12--29-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.4-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Automation-4fc3f7?style=flat-square)](.)

</div>

> **Catégorie :** P1_03_Chauffage_salle_de_bain
> **Alias HA :** `C - SALLE DE BAIN : WATCHDOG SÉCURITÉ SOUFFLANT`
> **ID HA :** `1775331166275`
> **Fichier :** `P1_03_Chauffage_salle_de_bain/C_salle_de_bain_watchdog_securite_soufflant/C_salle_de_bain_watchdog_securite_soufflant.yaml`
> **Empreinte relevée le 2026-12-29 :** MD5 `c7a4d708`, 2119 octets

---

## Description

Reset physique si T > 25°C, uniquement si la prise est alimentée

## Déclencheurs

- `state` entity_id=sensor.th_salle_de_bain_temperature

## Conditions

L'automation ne se declenche que si les 4 conditions sont vraies en meme temps :

- `switch.prise_soufflant_salle_de_bain_nous` est `on` (la prise est alimentee).
- `input_boolean.inter_soufflant_salle_de_bain` est `on` (demande interne active).
- `sensor.th_salle_de_bain_temperature` est strictement superieure a `25 C`.
- Derive thermique rapide : la nouvelle temperature est superieure ou egale a la precedente + `1.5 C` (`trigger.from_state.state | float + 1.5`).

## Fonctionnement et pourquoi +1.5 C

A chaque changement de `sensor.th_salle_de_bain_temperature`, le watchdog compare la nouvelle valeur a la precedente. Si la piece est deja au-dessus de `25 C` et que le saut atteint ou depasse `+1.5 C` en une seule mise a jour (derive anormale), il attend `1 min`, envoie la commande IR `on_off` (`remote.soufflant_sdb`), repasse `input_boolean.inter_soufflant_salle_de_bain` a `off`, attend encore `1 min`, coupe la prise physique et envoie une notification mobile.

Pourquoi `+1.5 C` et plus `+0.4 C` (decision du 2026-12-29) :

- L'ancien seuil `+0.4 C` avait ete pense en supposant un pas capteur constant de `0.2 C`.
- Releve du `2026-12-28` (`ha_get_history`) : au repos le capteur descend par pas de `0.2` ou `0.4 C`, mais en chauffe rapide il envoie des sauts reguliers de `+1.0 C` (`20.1 -> 21.1 -> 22.1 -> 23.1 -> 24.1 -> 25.1 -> 26.1 -> 27.1 -> 28.1`).
- Avec `+0.4 C`, une chauffe normale aurait coupe des `25.1 C` (au bout d'environ `11 min` le `2026-12-28`, au lieu de `38 min 31 s`).
- Passer le seuil a `+1.5 C` laisse passer les pas normaux de `+1.0 C` en chauffe, tout en gardant la coupure de securite en cas de bond anormal `>= +1.5 C` au-dessus de `25 C`.

## Actions

- ACTION : ATTENTE STABILISATION (1 MIN) · `delay`
- ACTION : ENVOI COMMANDE IR RESET · `action`
- ETAT : PASSAGE DU BOOLEAN SUR OFF (SÉCURITÉ) · `action`
- ACTION : ATTENTE AVANT COUPURE (1 MIN) SÉCURITÉ · `delay`
- MATÉRIEL : COUPURE PHYSIQUE DE LA PRISE · `action`
- NOTIFIER : ALERTE MOBILE DÉRIVE THERMIQUE · `action`

## Entités citées

- `input_boolean.inter_soufflant_salle_de_bain`
- `input_boolean.turn_off`
- `notify.mobile_app_eric`
- `sensor.th_salle_de_bain_temperature`
- `switch.prise_soufflant_salle_de_bain_nous`
- `switch.turn_off`

## Points d'attention

Fiche produite le 2026-11-04 à partir du YAML local, pour combler l absence de fiche signalée par R63.4. Completee le 2026-12-29 avec le fonctionnement des 4 conditions et la justification du seuil `+1.5 C` (R145).

Point ouvert (R145 [2]) : risque de double commande IR `on_off` si C appelle le reset IR alors que `input_boolean.turn_off` declenche aussi `B -> script.sdb_soufflant_arreter`.

<!-- annotations_log:
[2026-12-29] Seuil derive passe de +0.4 C a +1.5 C (P1_03, R145), ajout explication du fonctionnement et justification (sauts capteur +1.0 C en chauffe le 2026-12-28). Badges et empreinte YAML mis a jour.
-->
