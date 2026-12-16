# MODIFS 2026-12-09 (Claude / Antigravity)

- `TEMPO/ip_bans_2026-12-09/ip_bans.bak_2026_12_09.yaml` + `H:\ip_bans.yaml` : sauvegarde locale puis retrait de `10.32.154.245` (CT 202 banni sur HA) + redemarrage HA.
- CT 202 `/opt/myelectricaldata/data_v2/myelectricaldata.db` : sauvegarde `.bak_20261209_haurl` + correction `ha_url` -> `http://10.32.154.243:8123` + migration PDL `25481620821301` vers `EDF Tarif Bleu HC_HP`.
- HA `energy_sources` : nettoyage et configuration temporaire sur `linky:25481620821301` + `linky:25481620821301_cost` en attendant la synchro `detailed` (HTTP 429 Enedis) et le correctif Issue #251.
- `docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Histo_linky_quotidien/Histo_linky_quotidien.yaml` (+ `.md` + prod HA) : compatibilite MyElectricalData V2 (`yesterday`, fallback `day_1`).
- `docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Rattrapage_linky_ecart/Rattrapage_linky_ecart.yaml` (+ `.md` + prod HA) : compatibilite V2 (`daily` + `dailyweek.split(',')`, 31j max) + execution rattrapage 26/11..07/12.
- `docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Rattrapage_linky_j2_ecart/Rattrapage_linky_j2_ecart.yaml` (+ `Rattrapage_linky_j2.md` + prod HA) : trigger ajuste a `23:59:30`.
- `docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Log_ecart_linky_vs_nodon/Log_ecart_linky_vs_nodon.yaml` (+ `.md` + prod HA) : lecture `yesterday` sur `sensor.linky_25481620821301_consumption`.
- `docs/01_docs_config_system/01_config_system_SH_PY_YAML/templates/P0_energie_total_diag/P0_Linky/P0_MyElectricalData.yaml` (+ `P0_MyElectricalData.md` + prod `H:\` et `H:\docs\`) : parsing chaine V2 (`dailyweek`, `dailyweek_HP`, `dailyweek_HC`, `dailyweek_cost`) pour `sensor.linky_jour_1..7` (L2C1).
- `docs/98_sauvegarde_hors_docs/Infra_Proxmox/docs/proxmox/proxmox_infra.md` : note CT 202 MyElectricalData V2 (`myelectricaldata-v2`, port 5000, nginx CSP iframe).
MODIF | IA_ARBO_DETAIL.md | comptages 2026-12-09 local/prod/GitHub mis a jour + push prod (MD5 ok)
ACTION | PC | arret programme (histo-final)
