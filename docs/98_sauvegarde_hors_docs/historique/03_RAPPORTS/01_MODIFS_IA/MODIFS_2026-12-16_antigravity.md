# Journal des modifications - 2026-12-16 (Antigravity)

- 20:43 | SAUVEGARDE | Home Assistant | backup_id=686e9895 (258,8 Mo, database_included=True) avant MAJ
- 20:43 | MAJ | update.cartes_linky_energie_update | v0.5.4 -> v0.5.8 | verifie post-restart
- 20:43 | MAJ | update.custom_brand_icons_update | 2026.12.0 -> 2026.12.1 | verifie post-restart
- 20:43 | MAJ | update.washdata_update | v0.6.2 -> v0.6.3 | verifie post-restart (nouveau bouton annuler_le_cycle)
- 20:43 | MAJ | update.tailscale_mise_a_jour | 0.32.0 -> 0.32.1 | verifie post-restart
- 20:43 | RESTART | Home Assistant Core | ha_restart + check_config OK + health healthy=True

- 20:59 | MAJ | Proxmox pve (10.32.154.240) | 11 paquets mis a jour (proxmox-kernel-7.0.14-34, cloudflared 2026.12.1, libpve-*, ...) | reboot-required

- 21:07 | MAJ | Proxmox CT 200/201/202/501 | Z2M (3 paquets), mariadb (2), myelectricaldata (2), searxng (3) mis a jour
- 21:07 | CLEANUP | Proxmox pve | apt autoremove (6 anciens noyaux supprimes, 79 Go libres)
- 21:07 | REBOOT | Proxmox pve | redemarre sur noyau 7.0.14-34-pve, VM 100 et 4 CT running

- 21:22 | MODIFIE | dashboard-tablette (Lovelace API) | carte linky-facture-card (vue Energie HOME) : mois et annee passes sur sensor.myelectricaldata_linky_25481620821301_consumption_this_month/this_year_hc/hp | avant=1ae50c69bc08fd19 apres=de9e9eb2e9348ebd

- 21:26 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | ajout carte Facture (custom:linky-facture-card, jour=genelec, mois/annee=myelectricaldata) | avant=d93ab2dc apres=c34df235 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h26m04s.yaml
- 21:26 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=c34df235
- 21:26 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.md | documentation carte Facture (custom:linky-facture-card) + badge MaJ 2026-12-16 | avant=1f5b5111 apres=0e5cbe18 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h26m04s.md
- 21:26 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.md | synchro prod MD5=0e5cbe18

- 21:29 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | ajout card_mod fond transparent sur carte Facture | avant=c34df235 apres=e0b92c00 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h29m11s.yaml
- 21:29 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=e0b92c00
- 21:29 | MODIFIE | dashboard-tablette (Lovelace API) | card_mod transparent sur carte Facture | avant=de9e9eb2e9348ebd

- 21:31 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | carte Facture encapsulee dans custom:mod-card (fond transparent) | avant=e0b92c00 apres=70800c23 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h31m13s.yaml
- 21:31 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=70800c23
- 21:31 | MODIFIE | dashboard-tablette (Lovelace API) | carte Facture -> custom:mod-card transparent | avant=587a17f46274667f

- 21:32 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | carte Facture energy_*_annee repasse sur genelec_appart_hphc_annuel_um_* | avant=70800c23 apres=0eec778e | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h32m15s.yaml
- 21:32 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=0eec778e
- 21:32 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.md | mise a jour source annee carte Facture | avant=0e5cbe18 apres=8c7152e2 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h32m15s.md
- 21:32 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.md | synchro prod MD5=8c7152e2
- 21:32 | MODIFIE | dashboard-tablette (Lovelace API) | carte Facture annee -> genelec_appart_hphc_annuel_um_* | avant=68ffaea58e8eb12b

- 21:33 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | ajout --med-bg et --med-surface transparents sur carte Facture | avant=0eec778e apres=4bbd9e1a | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h33m32s.yaml
- 21:33 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=4bbd9e1a
- 21:33 | MODIFIE | dashboard-tablette (Lovelace API) | carte Facture --med-bg/--med-surface transparents | avant=f1956f495e39509f

- 21:36 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | card_mod shadowRoot linky-facture-card$ (.hero, .tile, ha-card.th-ha transparent) | avant=4bbd9e1a apres=02ba8d39 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h36m00s.yaml
- 21:36 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=02ba8d39
- 21:36 | MODIFIE | dashboard-tablette (Lovelace API) | card_mod linky-facture-card$ transparent | avant=f07488876dcb82d8

- 21:44 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | separateur Facture (custom:bubble-card) + carte Facture alignes sur dashboard-tablette | avant=02ba8d39 apres=af6a1af6 | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h44m38s.yaml
- 21:44 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=af6a1af6
- 21:44 | MODIFIE | dashboard-tablette (Lovelace API) | separateur Facture -> custom:bubble-card | avant=fde6040d8ae63b86 apres=27530515cb027479

- 21:45 | MODIFIE | L2C1_Page_ENERGIE_GENERALE_principale.yaml | remplacement des 14 separateurs text-divider-row par custom:bubble-card separator | avant=af6a1af6 apres=7d23c33e | bak=L2C1_Page_ENERGIE_GENERALE_principale.bak_2026_12_16_21h45m44s.yaml
- 21:45 | POUSSE | H:\docs\...\L2C1_Page_ENERGIE_GENERALE_principale.yaml | synchro prod MD5=7d23c33e
- 21:45 | MODIFIE | dashboard-tablette (Lovelace API) | 14 separateurs L2C1 -> custom:bubble-card | avant=27530515cb027479 apres=023b602728a002f0

- 21:59 | MODIFIE | dashboard-tablette (Lovelace API) | 37 separateurs text-divider-row (7 vues) -> custom:bubble-card | avant=023b602728a002f0 apres=e06eb451d43c51e5
- 21:59 | MODIFIE | L2C2_Page_ENERGIE_CLIM.yaml | 11 separateurs -> custom:bubble-card | avant=49a9f4d4 apres=7aebf547 | bak=L2C2_Page_ENERGIE_CLIM.bak_2026_12_16_21h59m17s.yaml
- 21:59 | POUSSE | H:\docs\...\L2C2_Page_ENERGIE_CLIM.yaml | synchro prod MD5=7aebf547
- 21:59 | MODIFIE | L4C2_Page_PROXMOX.yaml | 6 separateurs -> custom:bubble-card | avant=af852ed7 apres=ecbce1e5 | bak=L4C2_Page_PROXMOX.bak_2026_12_16_21h59m17s.yaml
- 21:59 | POUSSE | H:\docs\...\L4C2_Page_PROXMOX.yaml | synchro prod MD5=ecbce1e5
- 21:59 | MODIFIE | L6C2_Page_POLLUTION_POLLEN.yaml | 2 separateurs -> custom:bubble-card | avant=db16752f apres=cb623c0a | bak=L6C2_Page_POLLUTION_POLLEN.bak_2026_12_16_21h59m17s.yaml
- 21:59 | POUSSE | H:\docs\...\L6C2_Page_POLLUTION_POLLEN.yaml | synchro prod MD5=cb623c0a
- 21:59 | MODIFIE | L6C3_Page_VIGIEAU.yaml | 1 separateurs -> custom:bubble-card | avant=0b87a4fd apres=b58a73a3 | bak=L6C3_Page_VIGIEAU.bak_2026_12_16_21h59m17s.yaml
- 21:59 | POUSSE | H:\docs\...\L6C3_Page_VIGIEAU.yaml | synchro prod MD5=b58a73a3

- 22:07 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | tap_action 6 mushroom-entity-card -> navigate pop-ups + hold_action more-info | avant=5cf54b23 apres=5626519c | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h07m50s.yaml
- 22:07 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=5626519c

- 22:10 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | suppression des 6 ring-tiles et 6 boutons Graph. | avant=5626519c apres=12ff4286 | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h10m05s.yaml
- 22:10 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=12ff4286
- 22:10 | MODIFIE | dashboard-tablette (Lovelace API) | vue Air Quality : 6 ring-tiles + 6 boutons Graph. supprimes | avant=b0fbe05d7bb25592

- 22:12 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | retrait icon: mdi:air-filter (retour icones natives par capteur) | avant=12ff4286 apres=17205f93 | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h12m49s.yaml
- 22:12 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=17205f93
- 22:12 | MODIFIE | dashboard-tablette (Lovelace API) | vue Air Quality : 6 icon: mdi:air-filter supprimes | avant=18648b29c30fd1db

- 22:14 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | ajout --icon-symbol-size: 26px sur les 6 mushroom-entity-card | avant=17205f93 apres=be859a69 | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h14m49s.yaml
- 22:14 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=be859a69
- 22:14 | MODIFIE | dashboard-tablette (Lovelace API) | vue Air Quality : --icon-symbol-size: 26px | avant=9f95f5ad91039c0d

- 22:16 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | --icon-symbol-size: 26px -> 29px | avant=be859a69 apres=9a56dd5a | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h16m35s.yaml
- 22:16 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=9a56dd5a
- 22:16 | MODIFIE | dashboard-tablette (Lovelace API) | vue Air Quality : --icon-symbol-size: 29px | avant=5775cb0b1df3c644

- 22:17 | MODIFIE | L6C1_Page_AIR_QUALITE.yaml | --icon-symbol-size: 26px -> 29px | avant=9a56dd5a apres=ae0f9382 | bak=L6C1_Page_AIR_QUALITE.bak_2026_12_16_22h17m02s.yaml
- 22:17 | POUSSE | H:\docs\...\L6C1_Page_AIR_QUALITE.yaml | synchro prod MD5=ae0f9382
- 22:17 | MODIFIE | dashboard-tablette (Lovelace API) | vue Air Quality : --icon-symbol-size: 29px | avant=5775cb0b1df3c644

- 22:23 | RESIZE | Proxmox CT 201 (mariadb) | rootfs agrandi +8G (8G -> 16G sur local-lvm)
- 22:23 | MODIFIE | Page_Home.yaml | jauge MARIADB max 4000 -> 6500 MiB (retention 35j) | avant=544dc015 apres=7377b72b | bak=Page_Home.bak_2026_12_16_22h23m36s.yaml
- 22:23 | POUSSE | H:\docs\...\Page_Home.yaml | synchro prod MD5=7377b72b
- 22:23 | MODIFIE | dashboard-tablette (Lovelace API) | jauge MARIADB max=6500 MiB | avant=ac8aba1b3c58a222

- 22:27 | RESIZE | Proxmox CT 201 (mariadb) | rootfs agrandi +8G (8G -> 16G sur local-lvm)
- 22:27 | MODIFIE | Page_Home.yaml | jauge MARIADB max 4000 -> 6500 MiB (retention 35j) | avant=7377b72b apres=d3bef52c | bak=Page_Home.bak_2026_12_16_22h27m41s.yaml
- 22:27 | POUSSE | H:\docs\...\Page_Home.yaml | synchro prod MD5=d3bef52c
- 22:27 | MODIFIE | dashboard-tablette (Lovelace API) | jauge MARIADB max=6500 MiB | avant=ac8aba1b3c58a222

- 22:33 | LOT | rapports /ha-trigul 2026-12-16 | trigul_arbres, trigul_profond, categories_ha (15/0), verif_emplacements, prod_fonctionnelle, trigul_journal

- 22:40 | SUPPRIME | H:\docs\04_docs_scripts\04_docs_scripts_SH\Ha_git_backup\Ha_git_backup.bak_2026_11_28_14h01m13s.sh | copie TEMPO MD5=60c77049 -> corbeille Windows, supprime sur H:

- 22:40 | SUPPRIME | H:\docs\01_docs_config_system\01_config_system_SH_PY_YAML\.scripts\01_scripts.sh\ha_git_backup_sh\ha_git_backup.bak_2026_11_28_14h01m13s.sh | copie TEMPO MD5=60c77049 -> corbeille Windows, supprime sur H:

- 22:40 | SUPPRIME | H:\.scripts\ha_git_backup.bak_2026_11_28_10h58m49s.sh | copie TEMPO MD5=60c77049 -> corbeille Windows, supprime sur H:

- 22:40 | SUPPRIME | H:\.scripts\ha_git_backup.bak_2026_11_28_11h02m54s.sh | copie TEMPO MD5=1709e94c -> corbeille Windows, supprime sur H:

- 22:45 | RENOMME | C:\Users\Berry Swann\Documents\ReBuild\docs\04_docs_scripts\04_docs_scripts_SH\Hermes_audit_md5_trigul_3md\Hermes_audit_md5_trigul_unitaire.py | casse alignee sur prod/GitHub (h -> H)

- 22:46 | SUPPRIME | H:\docs\03_docs_automations\03_docs_automations_YAML\Gestion_des_stores\Gestion_simple_du_store_salon_matin_soir\COPIE_avant_presence_2026_11_05_archive\Gestion_optimisee_du_store_salon_sans_presence_2026_11_05_07h20m33s.yaml (et dossier vide COPIE_avant_presence_2026_11_05_archive) | copie TEMPO MD5=da3a78ba -> corbeille Windows, supprime sur H:

- 22:52 | RAPATRIE | C:\Users\Berry Swann\Documents\ReBuild\docs\00_IA\00_IA_SOUS_CONTEXT_IA\IA_PRISE_eCO\IA_PRISE_eCO.md | copie depuis H:\docs MD5=2b8c133b

- 22:58 | ALIGNE | H:\templates\P1_clim_chauffage\P1_01_MASTER | prod alignee sur local (3 sous-dossiers, MD5 verifies: [('P1_01_clim_logique_system_autom.yaml', 'c8b4afe2'), ('P1_02_automation_message_clim_6h00_21h.yaml', '4d7d7aac'), ('P1_03_automation_message_clim_21h_6h00.yaml', '1e8e27c7')]) + doublon H:\docs supprime (TEMPO + corbeille)

- 22:59 | MODIFIE | TODO.html (local + 98_sauvegarde_hors_docs + H:\docs) | ajout R145.1 TRIGUL-2026-12-16-RESTES | avant=aceb8fc5 apres=d9bc2f3b | bak=TODO.bak_2026_12_16_22h59m50s.html

- 23:06 | ACTION | PC | arret programme (histo-final)
