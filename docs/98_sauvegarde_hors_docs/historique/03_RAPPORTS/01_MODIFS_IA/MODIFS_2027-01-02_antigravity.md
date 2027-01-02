# MODIFS 2027-01-02 - antigravity

- [2027-01-02] `/ha-maj` 4 MAJ Marketplace/HACS installees apres backup manuel complet `Avant_maj_2027-01-02` (`25f0ba3d`, `223.0 Mo`, `with_automatic_settings: false`, DB incluse, `ssl/media/share`, 8 apps, `hassio.local` + `cloud.cloud`, 19 s) :
  - `update.custom_brand_icons_update` `2026.12.2 -> 2027.01.0` (72 fichiers dans `H:\www\community\custom-brand-icons\`).
  - `update.text_divider_row_update` `2.0.1 -> 2.0.2` (2 fichiers dans `H:\www\community\text-divider-row\`).
  - `update.entity_progress_card_update` `1.6.4 -> 1.6.5` (45 fichiers dans `H:\www\community\lovelace-entity-progress-card\`).
  - `update.powercalc_update` `v1.28.0 -> v1.29.0` (`manifest.json` `v1.29.0`, migration `core.config_entries` : 19 entrees en v10, 1 en v9 `Radiateur elec. Cuisine - MQTT`, 19 en v7).
  - Redemarrage HA (`ha_restart`, retour HTTP 200 a 27 s, MCP a 45 s). Controles post-install : `config_check: valid`, `repairs: 0`, `Spook 6.2.2` (`ghosts_found: 0`, `ghosts_ignored: 0`, `helpers_linked: 7 of 7`), `disk_used: 11.6 GB / 97.7 GB`. Backups manuels : 3 (plafond 5).
  - Nouvelle MAJ detectee apres restart (`TOTAL_ON=1`) : `update.ha_mcp_custom_component_update_2` (`v10.0.1 -> v10.1.0`).
- [2027-01-02] `/ha-maj` `update.ha_mcp_custom_component_update_2` `v10.0.1 -> v10.1.0` installee (sans nouvelle sauvegarde sur ordre d'Eric, backup `25f0ba3d` pris a `09:37`). Redemarrage HA (`ha_restart`, retour HTTP 200 a 27 s, MCP a 42 s). `manifest.json` `10.1.0`, `ha_mcp_update.current: 10.1.0`, `TOTAL_ON=0`, `config_check: valid`, `repairs: 0`, `Spook 6.2.2` (`ghosts_found: 0`, `helpers_linked: 7 of 7`).
- [2027-01-02] `dashboard-tablette` vue 24 (`pollen-pollution`, API HA `ha_config_set_dashboard` patch, `config_hash: 083a329919b26692 -> 5a17e0da5967ff94`) : 2 cartes `Qualite Pollens` (`sensor.qualite_globale_pollen_vence`) et `Qualite Air` (`sensor.qualite_globale_vence`) passees de `custom:entity-progress-card` a `custom:entity-progress-card-template` pour interpreter les templates Jinja (`percent`, `secondary`, `bar_color`, `color`).
- [2027-01-02] `dashboard-tablette` vue 25 (`vigieau`, API HA `ha_config_set_dashboard` patch, `config_hash: 5a17e0da5967ff94 -> c66e51adfeb0cbbf`) : bloc `mod-card` + `button-card` + `bar-card` remplace par `custom:entity-progress-card-template` (`sensor.alert_level_in_vence_numeric` sur 4, libelle `sensor.alert_level_in_vence`, couleur `#e8edff`, icone `mdi:water-check`) pour uniformiser avec `POLLEN - POLLUTION`.
- [2027-01-02] Creation P2 Mini PC GEEKOM (`prise_mini_pc_geekom_nous_a7z_energy`), modeles identiques a `MINI_PC` (`controle_caracteres` OK, `yaml.safe_load` OK, pousses `H:\` + `H:\docs\`, MD5 identiques) :
  - `docs/01_docs_config_system/01_config_system_SH_PY_YAML/utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC_GEEKOM.yaml` (MD5 `D4899065BEC540697D4D3495D4ECCB82`) : 4 UM `sensor.prise_mini_pc_geekom_{annuel,mensuel,hebdomadaire,quotidien}_um`.
  - `docs/01_docs_config_system/01_config_system_SH_PY_YAML/templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC_GEEKOM.yaml` (MD5 `47764265E3B1B99A3ACD1E9D3B409A75`) : 4 AVG `sensor.mini_pc_geekom_avg_watts_{annuel,mensuel,hebdomadaire,quotidien}` (`state_class: measurement`).
  - Redemarrage HA (`ha_restart`, retour HTTP 200 + MCP a 27 s) : 8 entites live confirmees, `config_check: valid`, `repairs: 0`.
- [2027-01-02] Indexation GEEKOM et sync prod : `DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md` (bak `2027_01_02_10h46m58s`, date `2027-01-02 10h47`), `GLOBAL_INDEX_REPO.md` (bak `2027_01_02_10h46m58s`, 2 blocs +8 entites, MD5 L=PR=PM `68DE5B0169BF20FD27478146F3017C02`), `Recap_index.py` (`682 -> 690` entites), `Push_5C exec` (13 pousses, 0 MD5 diff). Controles : `check_global_index: index=8 liens=1057 casses=0 ecarts=0`, `Check_DEPENDANCES: ecarts=0 | OK`.
- [2027-01-02] `/ha-trigul` LOT rapports (`trigul_run.py` code 0, `palier1=OK palier2=OK images=OK derive=0`, `68/68` automations, `9/9` scripts, `118/119` emplacements SYNC, 15 categories automation / 0 script) dans `historique\03_RAPPORTS\06_MD5\`.






