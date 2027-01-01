
- [2026-12-30] `/ha-maj` execute apres backup `14361109` (`232.0 Mo`, DB incluse, `hassio.local` + `cloud.cloud`) : `Meteoalarm Card v2.10.2` (`meteoalarm-card.js` 204 241 o + `.gz` 62 832 o), `Blitzortung v1.9.1`, `Spook v6.2.1`, `Studio Code Server 8.0.0` (backup app inclus). Redemarrage HA lance.

- [2026-12-30] Controle post-redemarrage OK : `TOTAL_ON=0`, `Spook 6.2.1` (`ghosts_found: 0`), `Studio Code Server 8.0.0`, `config_check: valid`, `repairs: 0`, disque `10.9 GB / 97.7 GB`.

- [2026-12-30] `docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Consigne_jour_06h00_21h00/P1_timer_clim_consigne_jour_{salon,bureau,chambre}.yaml` et `P1_Consigne_nuit_21h00_06h00/P1_timer_consigne_nuit_{salon,bureau,chambre}.yaml` : `duration` passee de `00:30:00` a `00:20:00` (commentaires alignes + `annotations_log`). Bak locaux `*.bak_2026_12_30_21h42m09s.yaml`. Pousses vers `H:\timers\` (MD5 verifies OK) + `timer.reload`.

- [2026-12-30] `dashboard-tablette` (live API HA, `L1C2` `views[2].sections[0].cards[2].cards[1].tabs[0..1].card.cards[0].cards[1]`) : ajout `--apexcharts-card-header-state-font-size: 1.7em;` dans `card_mod` des 2 cartes `apexcharts-card` Temperature et Humidite (`v3.3.0-dev.6`, defaut `1.8em`).

- [2026-12-30] `docs/02_docs_dashboard/02_dashboard_docs_YAML/Dashboard_COMPLET/Dashboard_2026_03_16.yaml` : alignement local des 2 blocs `card_mod` (`L1C2` Temperature et Humidite, lignes 10095-10185) sur la prod (`padding-bottom: 4px !important;`, `--apexcharts-card-header-state-font-size: 1.7em;`, masquage `#graph-wrapper, #chart, .apexcharts-canvas`). Bak local `Dashboard_2026_03_16.bak_2026_12_30_21h56m49s.yaml`.

- [2026-12-30] `docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C2_TEMPERATURES/L1C2_TEMPERATURES_02_Page/L1C2_Page_TEMPERATURES.yaml` : ajout `--apexcharts-card-header-state-font-size: 1.7em;` dans les 2 blocs `card_mod` (`tabs[0]` Temperature ligne 802 et `tabs[1]` Humidite ligne 900) aligne sur la prod `dashboard-tablette`.

- [2026-12-30] Restauration de `Dashboard_2026_03_16.yaml` depuis `Dashboard_2026_03_16.bak_2026_12_30_21h56m49s.yaml` (consigne d'Eric : ne pas toucher aux exports `Dashboard_COMPLET`). `Dashboard_2026_12_16.yaml` non modifie.

- [2026-12-30] LOT `/ha-trigul` : rapports ecrits dans `historique/03_RAPPORTS/06_MD5/` (`00_VERIF_FINAL_TRIGUL_ARBRES/trigul_arbres_2026-12-30.{txt,html}`, `01_TRIGUL_PROFOND/trigul_profond_2026-12-30.txt`, `02_CATEGORIES_HA/categories_ha_2026-12-30.txt`, `03_VERIF_EMPLACEMENTS/verif_emplacements_2026-12-30.txt`, `04_JOURNAL_TRIGUL/trigul_journal_2026-12-30.log`, `06_PROD_FONCTIONNELLE/prod_fonctionnelle_2026-12-30.txt`).

- [2026-12-30] `docs/01_docs_config_system/01_config_system_SH_PY_YAML/templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom/P1_01_clim_logique_system_autom.yaml` : `offset_salon` aligne sur la prod (`0.3` -> `0.5`) sur ordre d'Eric (+ ligne `annotations_log`). Bak local `P1_01_clim_logique_system_autom.bak_2026_12_30_22h21m23s.yaml`. Non pousse vers `H:\` (a confirmer).

- [2026-12-30] `automation.p0_histo_linky_quotidien_ecart_j_1` (`1788118118362`, `Histo_linky_quotidien.yaml`) : retours a la ligne en trop retires en prod par API HA (`linky_j1`, `nodon_j1` et les 3 messages `notify`) pour aligner la prod sur le local propre.

- [2026-12-30] `docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/F_SDB_seche_serviettes_decompte_2h_timer/F_SDB_seche_serviettes_decompte_2h_timer.yaml` (`1791401998919`) : `description` alignee sur la prod (ajout `Remplace l'ancienne automation F (delay 2 h), supprimee le 2026-12-29.`) + `annotations_log`. Bak local `F_SDB_seche_serviettes_decompte_2h_timer.bak_2026_12_30_22h23m16s.yaml`.

- [2026-12-30] Alignement `Push_5C.py exec` vers `H:\docs` : `pousses: 23`, `MD5 differents apres push: 0` (copie TEMPO `push_5C_L_vers_P_2026-12-30_22h25m33s` ; 12 `SEUL_EN_PROD` conserves). Pousse `P1_01_clim_logique_system_autom.yaml` vers `H:\templates\P1_clim_chauffage\P1_01_MASTER\P1_01_clim_logique_system_autom\P1_01_clim_logique_system_autom.yaml` (MD5 `EB086D275C919594D264C8402809CDA8` OK).

- [2026-12-30] `/histo-final` : journal `histo_2026-12-30_s1.md`, copie Obsidian (MD5 identique), `histo_2026-12-30.html`, 5 generateurs `sync_index` + `Recap_index.py` (0 lien casse), `Check_qualite_docs` OK, `Copie_reference` OK. Sautes/a revoir : `CLAUDE.md` absent sous `Claude md SAVE\`, `JOURNAL_FUSIONNE_2026-07-15_2026-12-30.md` non ecrit (marqueur RESTE A FAIRE introuvable dans la base), 3 timers nuit prod racine modifies apres push (`Check_prod_fonctionnelle` ECART).
- [2026-12-30] ACTION | PC | arret programme (histo-final)