# MODIFS 2026-12-27 - antigravity

- [2026-12-27 14:48] `M_02_meteo_vitesse_vent_vence_kmh_card.yaml` (L1C1, L=PR=PM) : correction double conversion km/h (`* 3.6` uniquement si `wind_speed_unit == 'm/s'` ; `25.9` -> `7.2 km/h`) (`.bak_2026_12_27_14h47m43s`).

- [2026-12-27] `docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/J_P1_Clim_Salon_Consigne_nuit_anti_derive/J_P1_Clim_Salon_Consigne_nuit_anti_derive.yaml` : branche `fin_timer` modifiee pour maintenir `-1` et relancer le timer 10mn tant que `sensor.derive_nuit_salon` est `on` (21h00-06h00, hors `groupe_1`). Bak local `automations.bak_2026_12_27_23h33m33s.yaml` + `.bak_2026_12_27_23h33m33s.yaml`. Pousse en prod par API HA (`ha_config_set_automation`).
- [2026-12-27] `docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/K_P1_Clim_Bureau_Consigne_nuit_anti_derive/K_P1_Clim_Bureau_Consigne_nuit_anti_derive.yaml` : idem pour `bureau` (`sensor.derive_nuit_bureau`). Pousse en prod par API HA.
- [2026-12-27] `docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/L_P1_Clim_Chambre_Consigne_nuit_anti_derive/L_P1_Clim_Chambre_Consigne_nuit_anti_derive.yaml` : idem pour `chambre` (`sensor.derive_nuit_chambre`). Pousse en prod par API HA.
