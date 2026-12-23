# Journal des modifications - 2026-12-22 (antigravity)

- [2026-12-22] Card_calcul_consignes_clim.yaml + streamline_templates.calcule_temp_cible : Confort par defaut (Hiver) -> consigne + d1, heures 6h00 <-> 21h00 / 21h00 <-> 6h00, texte eco corrige (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L1C2_Page_TEMPERATURES.yaml / .md : deplacement button-card Congelateur dans le cadre CONGELATEUR (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L1C2_Page_TEMPERATURES.yaml / .md : button-card Congelateur placee sous le graphique dans le cadre CONGELATEUR (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C2_Page_ENERGIE_CLIM.yaml / .md : suppression des sub_button programmation (mdi:calendar-clock) sur les 5 separateurs piece (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : alignement sur prod HA (binary_sensor.moniteur_pc) + encadrement complet des 5 pieces (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : suppression bordure interne autour des 5 lignes button-card (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : retablissement des 5 traits blancs button-card (!important) (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : retablissement des 5 cartes heading Q/H/M/A en bas de chaque piece (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : encadrement interne des 5 cartes heading Q/H/M/A (push H:\docs\ + dashboard-tablette)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : margin-top 0px sur les 5 cadres Q/H/M/A (push H:\docs\ + dashboard-tablette)
- [2026-12-22] P3_TPL_AMHQ_2_ZONE.yaml : ajout availability stricte sur 24 sensors multi-sources (push PR + PM, MD5 a04f3ab4)
- [2026-12-22] P3_TPL_AMHQ_3_TOTAL.yaml : ajout availability stricte sur 4 sensors multi-sources (push PR + PM, MD5 02a1d265)
- [2026-12-22] P3_TPL_AMHQ_2_ZONE.yaml / 3_TOTAL.yaml : availability chambre_4 et total_unit assouplie (> 0) car hue_color_candle_chambre_gege unavailable (push PR+PM)
- [2026-12-22] L2C3_Page_ENERGIE_ECLAIRAGE.yaml / .md : icone Q/H/M/A de BUREAU mdi:sofa -> mdi:desktop-tower-monitor (push H:\docs\ + dashboard-tablette)

- [2026-12-22] L2C3 : police uniforme reduite sur onglet MOIS des 5 pieces (L2C3_Page_ENERGIE_ECLAIRAGE.yaml MD5 907e3f8f, L2C3_Page_ENERGIE_ECLAIRAGE.md MD5 f64afb43) ; pousse vers H:\docs\ (MD5 egaux).

- [2026-12-22] L2C3 : correction serie `Moy. 1er du mois` sur onglet `30 JOURS` (`group_by: { func: last, duration: 24h }` sur `series[1]` des 5 pieces, `L2C3_Page_ENERGIE_ECLAIRAGE.yaml` MD5 19fb800d, `L2C3_Page_ENERGIE_ECLAIRAGE.md` MD5 1bfcbd5c) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L2C3 : serie `Conso. par jours` onglet `30 JOURS` passee de `*_mensuel_um_kwh_tpl` (diff) a `*_quotidien_um_kwh_tpl` + `group_by: { func: max, duration: 24h }` sur les 5 pieces (`L2C3_Page_ENERGIE_ECLAIRAGE.yaml` MD5 321a2634, `L2C3_Page_ENERGIE_ECLAIRAGE.md` MD5 3ea7c358) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L3C3 : alignement local `L3C3_Page_STORES.yaml` (MD5 ad2a11ca) sur la prod HA (`config_hash: 56b7a7cbff7a2280`, 7 boutons preset Salon/Bureau) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L3C3 : ajout des cadres externes et internes (style L2C3) sur `L3C3_Page_STORES.yaml` (MD5 932a3e56) et `L3C3_Page_STORES.md` (MD5 09218a8b) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L3C3 : correction ecart vertical des cadres internes (`margin-top: 0px !important;` + `--stack-card-gap: 6px;`, `L3C3_Page_STORES.yaml` MD5 545f1b5f, `L3C3_Page_STORES.md` MD5 cdd4b93a) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C1 : ajout cadre externe + 6 cadres internes (style L2C3/L3C3, `L4C1_Page_MINI_PC.yaml` MD5 57c34162, `L4C1_Page_MINI_PC.md` MD5 44deac35) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C1 : ajout 2 sous-cadres dans Cadre 1 (IP/Uptime + 4 lignes barres CPU/Mem/Disque/Reseau, `L4C1_Page_MINI_PC.yaml` MD5 20bc00e3, `L4C1_Page_MINI_PC.md` MD5 b3ba6508) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C1 : alignement icone `Uptime` sur icone `IP Int.` (`margin-left: -100px` -> `-78px`, `L4C1_Page_MINI_PC.yaml` MD5 6068646d) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C1 : recul `IP Int.` (`-22px`) et `IP Ext.` (`-10px`) pour eviter la troncature de l'IP, retour `Uptime` (`-100px`) aligne (`L4C1_Page_MINI_PC.yaml` MD5 ba0ebece) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C1 : recul `IP Ext.` (`-10px` -> `-22px`) pour eviter troncature sur mobile (`L4C1_Page_MINI_PC.yaml` MD5 70097b60) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : alignement local `L4C2_Page_PROXMOX.yaml` (MD5 d41dc7ef) sur la prod HA (`config_hash: 2ae0077553d4f71d`, 6 labels HTML harmonises) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : ajout des cadres externes et internes (style L3C3/L4C1) sur les 6 blocs (`L4C2_Page_PROXMOX.yaml` MD5 354fd128, `L4C2_Page_PROXMOX.md` MD5 8552212f) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : echelle Y auto (`max: 100` retire), `tooltip: true` et `float_precision: 2` sur les 6 graphiques CPU (`L4C2_Page_PROXMOX.yaml` MD5 78139f7d, `L4C2_Page_PROXMOX.md` MD5 68bd010a) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : ajout `color_threshold` (0-50 `#a0e57c`, 50-85 `#ff9800`, 85-100 `#f44336`) sur les 6 graphiques CPU (`L4C2_Page_PROXMOX.yaml` MD5 eee1fefa, `L4C2_Page_PROXMOX.md` MD5 c27d46a0) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : activation header (`title: CPU (1h)`, `show_states: true`, `colorize_states: true`) sur les 6 graphiques (`L4C2_Page_PROXMOX.yaml` MD5 8c1b94db, `L4C2_Page_PROXMOX.md` MD5 1b112273) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C2 : header des 6 graphiques limite au titre `CPU (1h)` (`show_states: false`, `L4C2_Page_PROXMOX.yaml` MD5 4f01a68a) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 gauche : alignement local `L4C3_Page_MAJ_HA_gauche.yaml` (MD5 c4c8acb1) sur la prod HA (vue `reserve`, `config_hash: e76a1203111cb300`) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite : alignement local `L4C3_Page_MAJ_HA_droite.yaml` (MD5 382455a7) sur la prod HA (vue `maj`, `config_hash: e76a1203111cb300`) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 : ajout cadres style L3C3/L4C1/L4C2 sur gauche (`L4C3_Page_MAJ_HA_gauche.yaml` MD5 e87d6760, MD 4fde0537) et droite (`L4C3_Page_MAJ_HA_droite.yaml` MD5 daf8e78e, MD 6029c861) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : passage en 3 colonnes (`H.A. SERVER`, `H.A. UPDATE`, `H.A. ADD-ON`) avec cadres style L3C3/L4C1/L4C2 (`L4C3_Page_MAJ_HA_droite.yaml` MD5 97c67e03, MD 1a413678) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : bordures des 6 cartes `HA Server` / `Version Information` harmonisees sur `1px solid rgba(255, 255, 255, 0.40)` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 b6984716) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : suppression bordure foncee interne (`border: none !important;`, `margin-top: 0px`) sur `Home Assistant Server` et `Marketplace` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 9e47da1c) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : suppression bordure foncee interne et `margin-top: 0px` sur `Addons updates`, `Marketplace updates` et `ZigBee2MQTT` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 838de669) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : bordures `auto-entities` (`H.A. UPDATE`) harmonisees sur `1px solid rgba(255, 255, 255, 0.40)` et `margin-top: 0px` sur `H.A. ADD-ON` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 2dff7eac) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : ajout `visibility` template sur le `markdown` `Restart required` de `Marketplace updates` pour supprimer l'espace vide quand vide (`L4C3_Page_MAJ_HA_droite.yaml` MD5 5db033f8) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : remplacement logo casse `proxmoxve` par `mdi:server` orange (`#E57000`) dans `Addons updates` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 b782a6dc) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] L4C3 droite (`maj`) : logo Proxmox local `/local/proxmox.png` (`H:\www\proxmox.png`, 28 299 o, MD5 `b4881aeb`) pour `update.bureau_pve_software_update` (`L4C3_Page_MAJ_HA_droite.yaml` MD5 e17debfa) ; pousse vers `H:\docs\` (MD5 egaux).

- [2026-12-22] MAJ HA executees apres check_config + backup faacd461 (361 451 520 o, DB+8 apps) : meteofrance_weather_card v2.0.5, mushroom v5.5.0, apexcharts-card v3.3.0-dev.3, Matter Server 9.4.0, Home Assistant Core 2026.12.3 (verifie .HA_VERSION=2026.12.3, healthy=true, ghosts_found=0). Reste : update.bureau_pve_software_update (Proxmox, hors lot HA).

- [2026-12-22] Proxmox pve (SSH) : apt-get full-upgrade termine (exit 0) : proxmox-kernel-7.0.14-36-pve-signed installe, proxmox-kernel-7.0 (7.0.14-36), libpve-access-control (9.2.6), sudo (1.9.16p2-3+deb13u8), spiceterm (3.4.3), vncterm (1.9.3). /var/run/reboot-required present.
