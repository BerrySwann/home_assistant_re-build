# 🗂️ INDEX GLOBAL - HA ReBuild

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--11--28-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.10.4-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-System-ffeb3b?style=flat-square)](.)

</div>

*Index unique de navigation - YAML, docs, entités, scripts*
*Dernière mise à jour : 2026-11-28 (20h) - entrée controle_caracteres.py ajoutée (section 04 SCRIPTS) : script copié dans ReBuild, règle 11 de CLAUDE.md repointée dessus*
*Dernière mise à jour : 2026-11-28 (19h) - entrée IA_PRISE_eCO.md retirée (fiche mise à la corbeille sur ordre d'Eric)*
*Dernière mise à jour : 2026-11-28 (18h) - entrées ajoutées pour docs/00_IA après la refonte de CLAUDE.md en sous-contextes : DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire, IA_AUDIT_ENERGETIQUE_ET_THERMIQUE, IA_BADGES_FICHES, IA_EQUIPEMENTS_REFERENTIELS, IA_FICHIERS_SAUVEGARDES_ET_ROUTAGE, IA_NOM_DES_REPERTOIRES_ET_FICHIERS, IA_PROTOCOLES_ET_ECHANGES, IA_REGLES_YAML_ET_P3, IA_SKILLS_INVENTAIRE*
*Dernière mise à jour : 2026-11-28 (15h28) - libellés de 10 entrées alignés sur les noms réels des fichiers (les liens étaient déjà corrects), section 05 SKILLS : hermes-aligne ajouté (15 -> 16 skills), nom du script P1_Master_gestion_clim corrigé*
*Dernière mise à jour : 2026-11-17 (07h25) - fiches realignees sur la prod : automatisations J a O (offset_* a la place de offset_nuit_*), eco_prises (filtre unavailable + garde du spy sensor.eco_prises_spy), spy PC/TV durci, master clim (correction 1/2/2). Aucune entree ajoutee ni retiree.*
*Dernière mise à jour : 2026-11-23 (histo-final) - entrées ajoutées : input_number/P1_Consigne_groupe_3/ (decalage groupe 3) et CAHIER_DES_CHARGES_REBUILD_v1.html. Automation Track_Clim (id 1795272726443) : export local YAML et fiche crees le 2026-11-23, entree ajoutee apres (H).*
*Dernière mise à jour : 2026-11-12 (21h, /histo-final) - entrées ajoutées : les 3 automatisations de jour (M, N, O) Consigne jour anti-derive Salon / Bureau / Chambre, les 3 input_number clim_consigne_jour_* et les 3 timers clim_consigne_jour_*_10mn ; budget MAJ : core 2026.11.1 et SmartIR ecartes, wind rose, custom brand et samba installes
*Dernière mise à jour : 2026-11-11 (21h, /histo-final) - entrées ajoutées : les 3 timers de consigne de nuit (timers/P1_Consigne_nuit_21h00_06h00/) et les 3 input_number de consigne de nuit (input_number/P1_Consigne_nuit_anti_derive/) ; dossier input_number/Meteo/ corrigé (previous.temperature_et_humidit -> previous.temperature_et_humidity) ; bloc timers SDB remis sur les dossiers réels P1_Soufflant_SDB et P1_timers_seche_serviette_SDB (l'ancien chemin P1_timers/ n'existe plus)
*Dernière mise à jour : 2026-11-09 (20h45, /histo-final) - entrée ajoutée : IA_PRISE_eCO.md (fiche des prises eCO, docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_PRISE_eCO/)*
*Dernière mise à jour : 2026-10-29 (22h) - lien de la fiche Audit_md5_yaml.md remis sur son dossier (01_scripts.sh_md/Audit_md5_yaml/) après le rangement des fiches de .scripts un dossier par fichier ; aucun fichier ajouté ni supprimé*
*Dernière mise à jour : 2026-10-31 (18h44) - entrées ajoutées : Push_5C.py et Sync_98_sauvegarde.py (scripts python, recompté : 16)*
*Dernière mise à jour : 2026-11-01 (matin) - index des scripts séparés par type : GLOBAL_INDEX_SCRIPTS_SH.md (.sh) et GLOBAL_INDEX_SCRIPTS_PY.md (.py, nouveau), classés comme MOC_SCRIPTS (ce qui tourne dans Home Assistant, puis ce qui n'y tourne pas, par IA Claude et Hermes) ; ancienne fiche Mf_vigilance_images.md de 01_config_system_MD/scripts retirée ; dossiers Audit_md5_md_yaml retirés de la prod. Compteur de l'en-tête non recompté.*

*Dernière mise à jour : 2026-10-31 (23h, /histo-final) - entrées ajoutées : Check_prod_fonctionnelle.py (script python, compteur de l'en-tête non recompté) et Audit_md5_docs_local.sh (ancien Audit_md5_md_yaml, renommé) ; fiche de Mf_vigilance_images.sh liée*

*Dernière mise à jour : 2026-10-25 (21h21) - entrée ajoutée : Check_XX_presents.py (scripts python, recompté : 14) ; contrôle de présence des dossiers XX_ avant chaque push*
*Dernière mise à jour : 2026-10-25 20h28 - sous-dossiers de 00_ à 04_ numérotés et suffixes MD, SH, YAML en majuscules (02_dashboard_docs_MD, 03_docs_automations_YAML, 04_docs_scripts_SH, 00_IA_SOUS_CONTEXT_IA, 01_config_system_MD...) : tous les liens corrigés, 832 liens, 0 cassé*
*Dernière mise à jour : 2026-10-25 (19h40) - règle de nommage des caractères (espace, tiret, &, parenthèses, point -> _) appliquée en local et en prod ; dossiers renommés (docs minuscule, skills, MINI_PC, Tarif_hc_hp, Automations_yaml_original, Backup_ha_GitHub, Mariadb_et_vscode_optimisation, Watchdog_piles_hue_ikea_sonoff) ; pages réserve L5C3 retirées ; liens corrigés (6 -> 0 au contrôle)*
*Dernière mise à jour : 2026-10-23 (22h55, /histo S1) - entrée ajoutée : Verif_integrations_file.py (scripts python, recompté : 13)*
*Dernière mise à jour : 2026-10-20 (soir) - section 05 SKILLS : ha-resync-docs retiré (doublon de ha-trigul), ha-verif-headers ajouté (14 skills) ; section 04 : Verif_headers_yaml.py ajouté*
*Dernière mise à jour : 2026-10-19 (18h12, /histo S1) - entrée ajoutée : histo_trace.py (scripts python, 10 -> 11)*
*Dernière mise à jour : 2026-10-18 (21h55, /histo S2) - entrées ajoutées : hermes_audit_trigul_arbres.py, Hermes_audit_md5_trigul_unitaire.py et trigul_run.py (scripts python, 7 -> 10) ; fiche de Verif_emplacements.py liée*
*Dernière mise à jour : 2026-10-18 (17h30) - resync des liens : 315 liens remis à la casse et aux noms réels (renommages du 17/10, AQ_01_air_quality, S_01_store, P2_eCO_prises, Controle entity Z2M, RASPI_fan_pwm, configuration/configuration.md) ; fichier déplacé par Eric dans 01_config_system_MD/GLOBAL_INDEX_REPO/*
*Dernière mise à jour : 2026-10-18 - dossier de config : config_system_YAML remplacé par 01_config_system_SH_PY_YAML (copie fidèle de /config) ; liens des 4 timers remis sur les sous-dossiers P1_Timer_10mn, P1_Timer_2h et P1_Timer_60mn ; 3 notes citant config_system_YAML mises à jour*
*Dernière mise à jour : 2026-10-15 (soir, /histo-final S1) - repli Meteoalarm retiré du template M_01 : entrée retirée du pop-up #alert (14 -> 13) et des entités natives HA (16 -> 15) ; aucun fichier ajouté, renommé ou supprimé à indexer ici (les fiches CARD_*_HOME ne sont pas indexées)*
*Dernière mise à jour : 2026-10-14 (soir, /histo S1) - 2 entrées périmées de la vignette sdb remplacées par le nom réel, liens cassés corrigés (69 -> 0 au contrôle), noms de batteries et blocs météo M_02 alignés sur les fichiers réels, entité fantôme du dernier impact de foudre (Blitzortung) retirée, bloc Raspberry Pi4 (archivé) déplacé en fin d'index (section 06 SAUVEGARDE RASPI)*
*Dernière mise à jour : 2026-10-13 (soir, /histo S1) - entrées ajoutées pour les index générés IA_GLOBAL_INDEX, GLOBAL_INDEX_VIGNETTES_PAGES, GLOBAL_INDEX_AUTOMATIONS, GLOBAL_INDEX_SCRIPTS_SH et GLOBAL_INDEX_SCRIPTS_YAML et pour 6 scripts python d'index (04_docs_scripts_SH), tous locaux et non poussés en prod ; compteurs existants non modifiés*
*Dernière mise à jour : 2026-10-12 (soir, /histo S1) - 6 scripts HA (audit_md5, audit_md5_md_yaml, j_1_1, j_1_2, j_1_3, j_2_0) et 2 scripts shell (audit_md5_yaml.sh, mf_vigilance_images.sh) copiés de la prod en local, sans fiche Doc ; liens des scripts YAML corriges apres le regroupement en sous-dossiers Climatisation et Soufflant SDB (20h12) ; compteurs scripts recomptés (SH 5, YAML 9) ; description de l'automation G corrigée en prod*
*Dernière mise à jour : 2026-10-11 (soir, /histo S3) - lettres des automations SDB alignees en prod (H:\automations.yaml, A B C D E F G H Z, entity_id inchanges), dossier L0C0_PAGE_Home (PAGE_Home (L0C0) renomme), skills histo-final et ha-push-docs modifies ; les fiches CARD_*_HOME de la page Home ne sont pas indexees ici (la section 02 ne liste que les 18 vignettes)*
*Dernière mise à jour : 2026-10-11 (après-midi) - 02_dashboard_docs_MD et 02_dashboard_docs_YAML : un sous-dossier 01_vignette et 02_page (02_page_nom si plusieurs pages) par dossier LxCy, PAGE_Home et PAGE_RASPI ; 148 fichiers deplaces, 42 liens corriges*
*Dernière mise à jour : 2026-10-11 - lettres des automations SDB decalees (D->C, E->D, F->E, G->F, H->G, I->H), fiches et YAML renommes en local (prod pas encore modifiee)*
*Dernière mise à jour : 2026-10-11 (matin) - section 05 SKILLS : entrées ajoutées pour ha-resync-tree, journal-modifs et update-arbo (13 skills du projet) ; chemins docs_scripts et un dossier par automation corrigés à 06h42 et 07h13*
*Dernière mise à jour : 2026-10-10 (nuit) - automations : fichiers rangés par catégorie HA (YAML et MD), dossier _old_avant_staging supprimé, 6 fiches créées pour P1_03 (A, B, E, F, H, I), YAML a_, b_, g_ renommés selon l'alias HA ; 88+ liens de la section 03 remis sur les emplacements actuels*
*Dernière mise à jour : 2026-10-08 - nouveau dossier docs/05_docs_skills (10 skills du projet), TODO.txt renommé TODO.md, journaux histo en .md*
*Dernière mise à jour : 2026-10-07 (nuit) - timers de durée SDB : domaine timer (timers/P1_timers/, 4 helpers), automations E et F (soufflant), H et I (sèche-serviettes), G = ancienne E (minuterie sèche-serviettes) ; non testé en conditions réelles*
*Dernière mise à jour : 2026-10-07 (soir) - soufflant SDB : thermostat devenu voyant (heater = switch.voyant_thermostat_soufflant_salle_de_bain, switch template neutre + input_boolean.voyant_thermostat_soufflant_salle_de_bain), garde de démarrage 25 degrés remplacée par une garde de saison (sensor.mode_ete_hiver = cool), automation D : dérive +0,4 degré, verrou de démarrage 2 min -> 30 s*
*Dernière mise à jour : 2026-09-29 (soir) - soufflant SDB : garde 25 degrés en première ligne du script de démarrage, affichage du climate en heat à l'allumage et off à l'arrêt, arrêt forcé après 60 minutes de marche dans le script ; watchdog radiateur réactivé mais inopérant (condition de dérive infaisable avec un capteur à pas de 0,2, jamais déclenché) ; prise de la salle de bain réarmée, la puissance remonte de nouveau (1645 W relevés) ; thermostat passé de 21 à 32 degrés de consigne ; copies de doc des scripts et copie config_system_YAML resynchronisées avec la production ; fiches P1_SDB complétées*
*Dernière mise à jour : 2026-09-28 (soir) - soufflant SDB version finale 2026/2027 : 2 automations (routage + bouton Rodret MQTT), 2 scripts (demarrage 2000 W avec verrou 2 min, arret resistances + ventilateur 1 min 30 + prise), verrou input_boolean, exports YAML et fiche de specification ; correction de 3 liens morts (dossier energie devenu P0_energie, faute « dinamique »), entité du bouton salle de bain renommée, renvoi vers la carte des dépendances à jour*
*Dernière mise à jour : 2026-09-24 - HOME PAGE + L1C2 + L5C1 : carte Congélateur (contact porte, seuils 26/48/235), batterie porte_congel (groupe SONOFF à 13)*
*Dernière mise à jour : 2026-09-23 - section P2 Prises (correctif eco + refonte PC/TV + spies)*
*Dernière mise à jour : 2026-07-19 - correction section L1C1 Météo (entités reelles verifiees, voir historique)*
*Dernière mise à jour : 2026-07-16*

---

## 🧠 00 - IA & CONTEXTE

*Fichiers de référence IA - à lire à la demande selon le contexte de la tâche*

---

<details>
<summary><b>IA_CONTEXT_BASE.md</b> &nbsp;|&nbsp; Base de contexte expert HA (résumé principal)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_CONTEXT_BASE/IA_CONTEXT_BASE.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_GLOBAL_INDEX_memoire.md</b> &nbsp;|&nbsp; Index généré des fichiers de docs/00_IA (qui s'en sert, but, quand les lire, MD5 prod) - local, non poussé en prod</summary>
<blockquote>
📄 <a href="docs/00_IA/">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_ia/Gen_GLOBAL_INDEX_ia.py">Générateur</a> (régénéré à chaque /histo, ne pas modifier à la main)
</blockquote>
</details>

<details>
<summary><b>DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md</b> &nbsp;|&nbsp; Chaîne de dépendances du dashboard : vignettes, entités, fichiers et automations par domaine (tenue par Claude via /sync_index et /histo)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire/DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_ARBO_DETAIL.md</b> &nbsp;|&nbsp; Arborescence complète prod + local, URLs GitHub raw</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_ARBO_DETAIL/IA_ARBO_DETAIL.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_AUDIT_ENERGETIQUE_ET_THERMIQUE.md</b> &nbsp;|&nbsp; Prompt expert audit : logement, équipements, méthodes d'analyse, format du rapport de conso et thermique</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_AUDIT_ENERGETIQUE_ET_THERMIQUE/IA_AUDIT_ENERGETIQUE_ET_THERMIQUE.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_AUTOMATIONS_NOTIFS.md</b> &nbsp;|&nbsp; Création/modif automations, messages notify, scripts HA</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_AUTOMATIONS_NOTIFS/IA_AUTOMATIONS_NOTIFS.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_BADGES_FICHES.md</b> &nbsp;|&nbsp; Inventaire des badges des fiches .md : valeurs, couleurs, cas déjà rencontrés</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_BADGES_FICHES/IA_BADGES_FICHES.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_CARTE_EMPLACEMENTS.md</b> &nbsp;|&nbsp; Carte des 5 emplacements d'un fichier (local, prod racine, prod miroir docs, GitHub racine, GitHub docs/) et sens d'écriture</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_CARTE_EMPLACEMENTS/IA_CARTE_EMPLACEMENTS.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_CMD_TERMINAL_HA.md</b> &nbsp;|&nbsp; Commandes tree prod, audit MD5, git backup, chemins /homeassistant/, logs HA</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_CMD_TERMINAL_HA/IA_CMD_TERMINAL_HA.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_EQUIPEMENTS_REFERENTIELS.md</b> &nbsp;|&nbsp; Infra, équipements par pôle, dashboard (18 vignettes), référentiels et logement (extrait de CLAUDE.md le 2026-11-28)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_EQUIPEMENTS_REFERENTIELS/IA_EQUIPEMENTS_REFERENTIELS.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_FICHIERS_SAUVEGARDES_ET_ROUTAGE.md</b> &nbsp;|&nbsp; Source de vérité, sauvegardes .bak, versioning, emplacements et routage des fichiers (extrait de CLAUDE.md le 2026-11-28)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_FICHIERS_SAUVEGARDES_ET_ROUTAGE/IA_FICHIERS_SAUVEGARDES_ET_ROUTAGE.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_INDEX_AUTOMATIONS.md</b> &nbsp;|&nbsp; Régénération INDEX_AUTOMATIONS, mapping alias → docs/03, anomalies</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_INDEX_AUTOMATIONS/IA_INDEX_AUTOMATIONS.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_INDEX_NAVIGATION.md</b> &nbsp;|&nbsp; Régénération INDEX_GLOBAL, ajout vignette/page, mapping entités → fichiers sources</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_INDEX_NAVIGATION/IA_INDEX_NAVIGATION.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_INTEGRATIONS_CARTES.md</b> &nbsp;|&nbsp; YAML dashboard, custom:*, intégrations manquantes, palette couleurs</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_INTEGRATIONS_CARTES/IA_INTEGRATIONS_CARTES.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_NOM_DES_REPERTOIRES_ET_FICHIERS.md</b> &nbsp;|&nbsp; Règles de nommage des dossiers et fichiers de docs, relevé des écarts à renommer (brouillon à valider par Eric)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_NOM_DES_REPERTOIRES_ET_FICHIERS/IA_NOM_DES_REPERTOIRES_ET_FICHIERS.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_P4_PRESENCE.md</b> &nbsp;|&nbsp; sensor.presence, format notif avec présence, logique groupe Wi-Fi</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_P4_PRESENCE/IA_P4_PRESENCE.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_PROTOCOLES_ET_ECHANGES.md</b> &nbsp;|&nbsp; Protocoles de session, trigul, audit MD5, TODO et échanges Claude / Hermes (extrait de CLAUDE.md le 2026-11-28)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_PROTOCOLES_ET_ECHANGES/IA_PROTOCOLES_ET_ECHANGES.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_REGLES_YAML_ET_P3.md</b> &nbsp;|&nbsp; Règles YAML, nommage des fichiers de docs et P3 éclairage (extrait de CLAUDE.md le 2026-11-28)</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_REGLES_YAML_ET_P3/IA_REGLES_YAML_ET_P3.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>IA_SKILLS_INVENTAIRE.md</b> &nbsp;|&nbsp; Inventaire des skills Hermes par sujet, avec les skills communes à Claude</summary>
<blockquote>
📄 <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_SKILLS_INVENTAIRE/IA_SKILLS_INVENTAIRE.md">Doc</a>
</blockquote>
</details>

---

## ⚙️ 01 - CONFIGURATION SYSTÈME

*Fichiers YAML config HA - auto-documentés via headers inline. Seule la doc de configuration générale est ici.*

---

<details>
<summary><b>configuration.md</b> &nbsp;|&nbsp; Structure configuration.yaml, includes, pôles actifs</summary>
<blockquote>
📄 <a href="docs/01_docs_config_system/01_config_system_MD/configuration/configuration.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>timers/P1_Consigne_nuit_21h00_06h00/</b> &nbsp;|&nbsp; Helpers timer de la consigne de nuit (10 mn par pièce, anti-dérive)</summary>
<blockquote>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Consigne_nuit_21h00_06h00/P1_timer_10mn_consigne_nuit_salon.yaml">P1_timer_10mn_consigne_nuit_salon.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Consigne_nuit_21h00_06h00/P1_timer_10mn_consigne_nuit_bureau.yaml">P1_timer_10mn_consigne_nuit_bureau.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Consigne_nuit_21h00_06h00/P1_timer_10mn_consigne_nuit_chambre.yaml">P1_timer_10mn_consigne_nuit_chambre.yaml</a>
</blockquote>
</details>

<details>
<summary><b>timers/P1_Soufflant_SDB/</b> &nbsp;|&nbsp; Helpers timer du soufflant SDB (60 mn / 10 mn)</summary>
<blockquote>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Soufflant_SDB/60mn/P1_timer_60mn_soufflant_SDB.yaml">P1_timer_60mn_soufflant_SDB.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_Soufflant_SDB/10mn/P1_timer_10mn_soufflant_SDB.yaml">P1_timer_10mn_soufflant_SDB.yaml</a>
</blockquote>
</details>

<details>
<summary><b>timers/P1_timers_seche_serviette_SDB/</b> &nbsp;|&nbsp; Helpers timer du sèche-serviettes SDB (2 h / 10 mn)</summary>
<blockquote>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_timers_seche_serviette_SDB/2h/P1_timer_2h_seche_serviettes_SDB.yaml">P1_timer_2h_seche_serviettes_SDB.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/timers/P1_timers_seche_serviette_SDB/10mn/P1_timer_10mn_seche_serviettes_SDB.yaml">P1_timer_10mn_seche_serviettes_SDB.yaml</a><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/P1_XX_Timers_SDB_soufflant_et_seche_serviettes/P1_XX_Timers_SDB_soufflant_et_seche_serviettes.md">Fiche commune timers SDB</a>
</blockquote>
</details>

<details>
<summary><b>input_number/P1_Consigne_nuit_anti_derive/</b> &nbsp;|&nbsp; Consignes de nuit réglables par pièce (-3 à +3, pas 0,5)</summary>
<blockquote>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/input_number/P1_Consigne_nuit_anti_derive/P1_input_number_consigne_nuit_salon.yaml">P1_input_number_consigne_nuit_salon.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/input_number/P1_Consigne_nuit_anti_derive/P1_input_number_consigne_nuit_bureau.yaml">P1_input_number_consigne_nuit_bureau.yaml</a><br>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/input_number/P1_Consigne_nuit_anti_derive/P1_input_number_consigne_nuit_chambre.yaml">P1_input_number_consigne_nuit_chambre.yaml</a>
</blockquote>
</details>

<details>
<summary><b>input_number/Meteo/</b> &nbsp;|&nbsp; Mémorisation température et humidité du balcon (previous)</summary>
<blockquote>
⚙️ <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/input_number/Meteo/previous.temperature_et_humidity.yaml">previous.temperature_et_humidity.yaml</a>
</blockquote>
</details>
<details>
<summary><b>input_number/P1_Consigne_groupe_3/</b> &nbsp;|&nbsp; Decalage reglable du groupe 3 (-5 a +5, pas 0,5), cree le 2026-11-22, inutilise par le script</summary>
<blockquote>
&#9881;&#65039; <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/input_number/P1_Consigne_groupe_3/P1_input_number_decalage_groupe_3.yaml">P1_input_number_decalage_groupe_3.yaml</a>
</blockquote>
</details>

<details>
<summary><b>01_config_system_SH_PY_YAML/ (racine)</b> &nbsp;|&nbsp; Cahier des charges du projet</summary>
<blockquote>
&#9881;&#65039; <a href="docs/01_docs_config_system/01_config_system_SH_PY_YAML/CAHIER_DES_CHARGES_REBUILD_v1.html">CAHIER_DES_CHARGES_REBUILD_v1.html</a> (copie de H:\CAHIER_DES_CHARGES_REBUILD_v1.html)
</blockquote>
</details>



---

## 📊 02 - DASHBOARD (18 vignettes)

*Chemins relatifs depuis la racine du repo GitHub `home_assistant_re-build`*

---

<details>
<summary><b>GLOBAL_INDEX_VIGNETTES_PAGES.md</b> &nbsp;|&nbsp; Index généré des vignettes et des pages du dashboard - local, non poussé en prod</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/GLOBAL_INDEX_VIGNETTES_PAGES.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_vignettes_pages/Gen_GLOBAL_INDEX_vignettes_pages.py">Générateur</a> (régénéré à chaque /histo, ne pas modifier à la main)
</blockquote>
</details>

<details>
<summary><b>L1C1 - MÉTÉO</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~31 entités produites (+17 natives, corrigé 2026-07-19)</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C1_METEO/L1C1_METEO_01_Vignette/L1C1_Vignette_METEO.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C1_METEO/L1C1_METEO_01_Vignette/L1C1_Vignette_METEO.yaml">YAML Vignette</a>

<details>
<summary><b>📂 Fichiers sources</b> <i>- ajouté 2026-07-19, icône/texte dynamiques</i></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>weather.vence</code> - pilote l'icône météo (chemin <code>/local/images/meteocons/{state}.svg</code>, ex: "ciel clair"/"ciel couvert")</li>
<li><code>sensor.vence_original_condition</code> - texte condition affiché sous l'icône</li>
<li><code>sensor.th_balcon_nord_temperature</code> - température affichée (SONOFF Z2M)</li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 3 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C1_METEO/L1C1_METEO_02_Page/L1C1_Page_METEO.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C1_METEO/L1C1_METEO_02_Page/L1C1_Page_METEO.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#foudre</code> - 14 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.blitzortung_lightning_localisation</code> - <a href="sensors/Meteo/M_meteo_sensors_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.timer_foudre</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_timer_foudre_card.yaml">voir fichier</a></li>
<li><code>sensor.eclair_annuel</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_hebdomadaire</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_horaire</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_mensuel</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_quotidien</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.direction_foudre_deg</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_deg_card.yaml">voir fichier</a></li>
<li><code>sensor.direction_foudre_label</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_label_card.yaml">voir fichier</a></li>
<li><code>sensor.distance_foudre_km</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_distance_foudre_km_card.yaml">voir fichier</a></li>
<li><code>sensor.dernier_impact_foudre</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_dernier_impact_foudre_card.yaml">voir fichier</a></li>
<li><code>sensor.maison_lightning_azimuth</code> - <i>Natif HA (Blitzortung)</i></li>
<li><code>sensor.maison_lightning_counter</code> - <i>Natif HA (Blitzortung)</i></li>
<li><code>sensor.maison_lightning_distance</code> - <i>Natif HA (Blitzortung)</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#alert</code> - 13 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.06_weather_alert</code> - <i>Natif HA</i></li>
<li><code>sensor.meteo_france_alertes_image_today</code> - <a href="command_line/Meteo/carte_meteo_france.yaml">voir fichier</a></li>
<li><code>sensor.meteo_france_alertes_image_tomorrow</code> - <a href="command_line/Meteo/carte_meteo_france.yaml">voir fichier</a></li>
<li><code>sensor.alerte_avalanches</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_canicule</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_grand_froid</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_inondation</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_meteo</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_neige_verglas</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_orages</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_pluie_inondation</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_vagues_submersion</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_vent_violent</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#sun</code> - 6 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.duree_du_jour</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_duree_du_jour_card.yaml">voir fichier</a></li>
<li><code>sensor.moon_phase</code> - <i>Natif HA</i></li>
<li><code>sensor.season</code> - <i>Natif HA</i></li>
<li><code>sensor.tendance_duree_jour</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_tendance_duree_jour_card.yaml">voir fichier</a></li>
<li><code>sensor.variation_quotidienne</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_variation_quotidienne_card.yaml">voir fichier</a></li>
<li><code>sun.sun</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>M_01_meteo_alertes_card.yaml</code> - 10 entité(s) - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.alerte_avalanches</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_canicule</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_grand_froid</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_inondation</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_meteo</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_neige_verglas</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_orages</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_pluie_inondation</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_vagues_submersion</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
<li><code>sensor.alerte_vent_violent</code> - <a href="templates/Meteo/M_01_meteo_alerte/M_01_meteo_alertes_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_direction_vent_vence_deg_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_deg_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.direction_vent_vence_deg</code> - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_deg_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_direction_vent_vence_label_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_label_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.direction_vent_vence_label</code> - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_label_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_vitesse_vent_vence_kmh_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_vitesse_vent_vence_kmh_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.vitesse_vent_vence_kmh</code> - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_vitesse_vent_vence_kmh_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_direction_foudre_label_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_label_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.direction_foudre_label</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_label_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_distance_foudre_km_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_distance_foudre_km_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.distance_foudre_km</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_distance_foudre_km_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_direction_foudre_deg_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_deg_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.direction_foudre_deg</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_direction_foudre_deg_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_timer_foudre_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_timer_foudre_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.timer_foudre</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_timer_foudre_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_dernier_impact_foudre_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_dernier_impact_foudre_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.dernier_impact_foudre</code> - <a href="templates/Meteo/M_03_meteo_orage_eclaires/M_03_meteo_dernier_impact_foudre_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_meteo_sensors_blitzortung.yaml</code> - 1 entité(s) - <a href="sensors/Meteo/M_meteo_sensors_blitzortung.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.blitzortung_lightning_localisation</code> - <a href="sensors/Meteo/M_meteo_sensors_blitzortung.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_03_meteo_UM_blitzortung.yaml</code> - 5 entité(s) - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclair_annuel</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_hebdomadaire</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_horaire</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_mensuel</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
<li><code>sensor.eclair_quotidien</code> - <a href="utility_meter/Meteo/M_03_meteo_UM_blitzortung.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_05_meteo_duree_du_jour_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_duree_du_jour_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.duree_du_jour</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_duree_du_jour_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_05_meteo_tendance_duree_jour_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_tendance_duree_jour_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.tendance_duree_jour</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_tendance_duree_jour_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_05_meteo_variation_quotidienne_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_variation_quotidienne_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.variation_quotidienne</code> - <a href="templates/Meteo/M_05_meteo_cycle_solaire/M_05_meteo_variation_quotidienne_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>carte_meteo_france.yaml</code> - 2 entité(s) - <a href="command_line/Meteo/carte_meteo_france.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.meteo_france_alertes_image_today</code> - <a href="command_line/Meteo/carte_meteo_france.yaml">voir fichier</a></li>
<li><code>sensor.meteo_france_alertes_image_tomorrow</code> - <a href="command_line/Meteo/carte_meteo_france.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (16)</i></summary>
<blockquote><ul>
<li><code>input_datetime.dernier_eclair</code></li>
<li><code>input_number.th_balcon_nord_humidity_previous</code></li>
<li><code>input_number.th_balcon_nord_temperature_previous</code></li>
<li><code>sensor.06_weather_alert</code></li>
<li><code>sensor.maison_lightning_azimuth</code></li>
<li><code>sensor.maison_lightning_counter</code></li>
<li><code>sensor.maison_lightning_distance</code></li>
<li><code>sensor.moon_phase</code></li>
<li><code>sensor.season</code></li>
<li><code>sensor.th_balcon_nord_humidity</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
<li><code>sensor.vence_original_condition</code> - texte condition (ex: "ciel clair"), utilisé par la Vignette</li>
<li><code>sun.sun</code></li>
<li><code>weather.vence</code></li>
<li><code>zone.home</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : cette section listait des entités obsolètes/inexistantes
(<code>camera.mf_alerte_today/_tomorrow</code> - n'existent pas, <code>camera:</code> désactivé ;
<code>sensor.eclairs_*</code> au pluriel - le vrai nom est <code>sensor.eclair_*</code> singulier ;
<code>sensor.vence_wind_speed</code> - inexistant, vrai nom <code>vence_wind_speed_kmh</code> ;
<code>sensor.direction_du_vent_vence</code>, <code>sensor.vitesse_du_vent_vence</code> - noms
obsolètes sans correspondance réelle, retirés).
Fichiers <code>M_03_meteo_sensors_blitzortung.yaml</code>, <code>M_03_meteo_UM_blitzortung.yaml</code>
et <code>carte_meteo_france.yaml</code> étaient absents de "Fichiers sources" - ajoutés.
<code>M_04_tendances_th_ext_card.yaml</code> était classé à tort ici - son entête déclare
lui-même <code>AVAL : L1C2 Températures</code>, pas L1C1. Déplacé vers la section L1C2.
Vérifié directement dans le corps de chaque fichier yaml, en cohérence avec
DEPENDANCES_GLOBALES_HERMES_V1.md (carte vivante ; l'ancien DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md a été archivé le 2026-09-28).
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📎 Fichiers complémentaires</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C1_METEO/TUTO_L1C1_images_alertes_meteo_france.md">Tuto Images Alertes Météo France</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C1_METEO/Card_duree_du_jour.yaml">Card Durée du Jour</a><br>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L1C2 - TEMPÉRATURES</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~42 entités (corrigé 2026-07-19)</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C2_TEMPERATURES/L1C2_TEMPERATURES_01_Vignette/L1C2_Vignette_TEMPERATURES.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C2_TEMPERATURES/L1C2_TEMPERATURES_01_Vignette/L1C2_Vignette_TEMPERATURES.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>M_04_tendances_th_est_humidity_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_est_humidity_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_humidity_trend</code> - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_est_humidity_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_04_tendances_th_ext_temperature_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_ext_temperature_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature_trend</code> - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_ext_temperature_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (12)</i></summary>
<blockquote><ul>
<li><code>sensor.th_bureau_humidity</code></li>
<li><code>sensor.th_bureau_temperature</code></li>
<li><code>sensor.th_cellier_humidity</code></li>
<li><code>sensor.th_cellier_temperature</code></li>
<li><code>sensor.th_chambre_humidity</code></li>
<li><code>sensor.th_chambre_temperature</code></li>
<li><code>sensor.th_cuisine_humidity</code></li>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>sensor.th_salle_de_bain_humidity</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>sensor.th_salon_humidity</code></li>
<li><code>sensor.th_salon_temperature</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 10 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C2_TEMPERATURES/L1C2_TEMPERATURES_02_Page/L1C2_Page_TEMPERATURES.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C2_TEMPERATURES/L1C2_TEMPERATURES_02_Page/L1C2_Page_TEMPERATURES.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#tendances</code> - 0 entité(s)</summary>
<blockquote><ul>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#exterieur</code> - 4 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature</code> - <i>Natif HA (SONOFF Z2M)</i></li>
<li><code>sensor.th_balcon_nord_humidity</code> - <i>Natif HA (SONOFF Z2M)</i></li>
<li><code>sensor.th_balcon_nord_temperature_trend</code> - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_ext_temperature_card.yaml">voir fichier</a></li>
<li><code>weather.vence</code> - <i>HACS - MeteoFrance weather card (pas Natif HA core)</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#salon</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_salon_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#cellier</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_cellier_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#cuisine</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_cuisine_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#bureau</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_bureau_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#salle_de_bain</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_salle_de_bain_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#chambre</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_chambre_temperature</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#tcourbe</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature</code> - <i>Natif HA (SONOFF Z2M - historique graphe)</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#hcourbe</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_humidity</code> - <i>Natif HA (SONOFF Z2M - historique graphe)</i></li>
</ul></blockquote>
</details>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>configuration.yaml</code> - 3 entité(s) - <a href="configuration.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>climate.clim_bureau_rm4_mini</code></li>
<li><code>climate.clim_chambre_rm4_mini</code></li>
<li><code>climate.clim_salon_rm4_mini</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_01_clim_logique_system_autom.yaml</code> - 2 entité(s) - <a href="templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom/P1_01_clim_logique_system_autom.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.temperature_delta_affichage</code></li>
<li><code>sensor.temperature_moyenne_interieure</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_AVG_AMHQ_TOTAL.yaml</code> - 1 entité(s) - <a href="templates/P1_clim_chauffage/P1_AVG/P1_AVG_AMHQ_TOTAL.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.clim_rad_total_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_TOTAL_AMHQ.yaml</code> - 3 entité(s) - <a href="templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.conso_clim_rad_total</code></li>
<li><code>sensor.conso_clim_rad_total_mensuel</code></li>
<li><code>sensor.conso_clim_rad_total_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UI_DASHBOARD.yaml</code> - 6 entité(s) - <a href="templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_power_status</code></li>
<li><code>sensor.chambre_power_status</code></li>
<li><code>sensor.cuisine_power_status</code></li>
<li><code>sensor.salon_power_status</code></li>
<li><code>sensor.sdb_seche_serviette_power_status</code></li>
<li><code>sensor.sdb_soufflant_power_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_direction_vent_vence_deg_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_deg_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>weather.vence</code> - <i>HACS - MeteoFrance weather card (pas Natif HA core)</i></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_direction_vent_vence_label_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_direction_vent_vence_label_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>weather.vence</code> - <i>HACS - MeteoFrance weather card (pas Natif HA core)</i></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_02_meteo_vitesse_vent_vence_kmh_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_02_meteo_vent/M_02_meteo_vitesse_vent_vence_kmh_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>weather.vence</code> - <i>HACS - MeteoFrance weather card (pas Natif HA core)</i></li>
</ul></blockquote>
</details>


<details>
<summary><code>M_04_tendances_th_est_humidity_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_est_humidity_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_humidity_trend</code> - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_est_humidity_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>M_04_tendances_th_ext_temperature_card.yaml</code> - 1 entité(s) - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_ext_temperature_card.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature_trend</code> - <a href="templates/Meteo/M_04_meteo_tendances/M_04_tendances_th_ext_temperature_card.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (23)</i></summary>
<blockquote><ul>
<li><code>climate.radiateur_cuisine</code></li>
<li><code>sensor.th_balcon_nord_battery</code></li>
<li><code>sensor.th_balcon_nord_humidity</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
<li><code>sensor.th_bureau_battery</code></li>
<li><code>sensor.th_bureau_humidity</code></li>
<li><code>sensor.th_bureau_temperature</code></li>
<li><code>sensor.th_cellier_battery</code></li>
<li><code>sensor.th_cellier_humidity</code></li>
<li><code>sensor.th_cellier_temperature</code></li>
<li><code>sensor.th_chambre_battery</code></li>
<li><code>sensor.th_chambre_humidity</code></li>
<li><code>sensor.th_chambre_temperature</code></li>
<li><code>sensor.th_cuisine_battery</code></li>
<li><code>sensor.th_cuisine_humidity</code></li>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>sensor.th_salle_de_bain_battery</code></li>
<li><code>sensor.th_salle_de_bain_humidity</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>sensor.th_salon_battery</code></li>
<li><code>sensor.th_salon_humidity</code></li>
<li><code>sensor.th_salon_temperature</code></li>
<li><code>sensor.vence_temperature</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>M_04_tendances_th_ext_card.yaml</code> listait à tort
<code>sensor.th_balcon_nord_temperature</code> / <code>_humidity</code> (valeurs natives brutes)
comme ses propres entités produites - en réalité ce fichier ne produit que les 2 sensors
<code>*_trend</code>, vérifié dans son corps. Les pop-up <code>#tcourbe</code>/<code>#hcourbe</code>
(historique/graphe) reclassés en Natif HA (un graphe historique n'a pas besoin d'un TPL).
<code>P1_UI_DASHBOARD.yaml</code> listait à tort <code>climate.radiateur_cuisine</code> comme
produit par ce fichier - c'est une entité native Meross consommée en source, pas produite
(déplacée vers natives). Bloc <code>P1_UM_AMHQ.yaml - switch.radiateur_elec_cuisine</code>
retiré entièrement - ce fichier utility_meter ne produit que des <code>sensor.*_um</code>
(24 compteurs kWh), aucun <code>switch.*</code>, vérifié dans son corps. Entrée native
<code>climate.clim_du_bureau</code> retirée (nom inexistant, probable coquille de
<code>climate.clim_bureau_rm4_mini</code> déjà listé ailleurs).
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L1C3 - COMMANDES CLIM</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~61 entités (corrigé 2026-07-19)</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C3_CLIM/L1C3_CLIM_01_Vignette/L1C3_Vignette_CLIM.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C3_CLIM/L1C3_CLIM_01_Vignette/L1C3_Vignette_CLIM.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>configuration.yaml</code> - 3 entité(s) - <a href="configuration.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>climate.clim_bureau_rm4_mini</code></li>
<li><code>climate.clim_chambre_rm4_mini</code></li>
<li><code>climate.clim_salon_rm4_mini</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_01_clim_logique_system_autom.yaml</code> - 2 entité(s) - <a href="templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom/P1_01_clim_logique_system_autom.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.delta_ademe_recommande</code></li>
<li><code>sensor.temperature_moyenne_interieure</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UI_DASHBOARD.yaml</code> - 13 entité(s) - <a href="templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_power_status</code></li>
<li><code>sensor.chambre_power_status</code></li>
<li><code>sensor.clim_bureau_etat</code></li>
<li><code>sensor.clim_chambre_etat</code></li>
<li><code>sensor.clim_salon_etat</code></li>
<li><code>sensor.cuisine_power_status</code></li>
<li><code>sensor.mode_ete_hiver_etat</code></li>
<li><code>sensor.radiateur_cuisine_etat</code></li>
<li><code>sensor.salon_power_status</code></li>
<li><code>sensor.sdb_seche_serviette_etat</code></li>
<li><code>sensor.sdb_seche_serviette_power_status</code></li>
<li><code>sensor.sdb_soufflant_etat</code></li>
<li><code>sensor.sdb_soufflant_power_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (1)</i></summary>
<blockquote><ul>
<li><code>climate.radiateur_cuisine</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 1 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L1C3_CLIM/L1C3_CLIM_02_Page/L1C3_Page_CLIM.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L1C3_CLIM/L1C3_CLIM_02_Page/L1C3_Page_CLIM.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#calcul</code> - 0 entité(s)</summary>
<blockquote><ul>
</ul></blockquote>
</details>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>configuration.yaml</code> - 3 entité(s) - <a href="configuration.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>climate.clim_bureau_rm4_mini</code></li>
<li><code>climate.clim_chambre_rm4_mini</code></li>
<li><code>climate.clim_salon_rm4_mini</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_BV_IB_SW_inter_souflant_SDB.yaml</code> - 2 entité(s) - <a href="templates/Inter_BP_Virtuel/P1/P1_BV_IB_SW_inter_souflant_SDB.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>switch.voyant_thermostat_soufflant_salle_de_bain</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_01_clim_logique_system_autom.yaml</code> - 1 entité(s) - <a href="templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom/P1_01_clim_logique_system_autom.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.temperature_delta_affichage</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_TOTAL_AMHQ.yaml</code> - 1 entité(s) - <a href="templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.conso_clim_rad_total</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UI_DASHBOARD.yaml</code> - 11 entité(s) - <a href="templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_power_status</code></li>
<li><code>sensor.bureau_power_status_affichage</code></li>
<li><code>sensor.chambre_power_status</code></li>
<li><code>sensor.chambre_power_status_affichage</code></li>
<li><code>sensor.cuisine_power_status</code></li>
<li><code>sensor.cuisine_power_status_affichage</code></li>
<li><code>sensor.salon_power_status</code></li>
<li><code>sensor.salon_power_status_affichage</code></li>
<li><code>sensor.sdb_power_status_affichage</code></li>
<li><code>sensor.sdb_seche_serviette_power_status</code></li>
<li><code>sensor.sdb_soufflant_power_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (34)</i></summary>
<blockquote><ul>
<li><code>climate.radiateur_cuisine</code></li>
<li><code>remote.clim_bureau</code></li>
<li><code>remote.clim_chambre</code></li>
<li><code>remote.clim_salon</code></li>
<li><code>remote.soufflant_sdb</code></li>
<li><code>switch.radiateur_elec_cuisine</code></li>
<li><code>input_boolean.clim_bureau_arret_securise_en_cours</code></li>
<li><code>input_boolean.clim_chambre_arret_securise_en_cours</code></li>
<li><code>input_boolean.clim_salon_arret_securise_en_cours</code></li>
<li><code>input_select.etat_resistance_soufflant_sdb</code></li>
<li><code>sensor.bureau_power_lock</code></li>
<li><code>sensor.chambre_power_lock</code></li>
<li><code>sensor.clim_bureau_nous_power</code></li>
<li><code>sensor.clim_chambre_nous_power</code></li>
<li><code>sensor.clim_salon_nous_power</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_power</code></li>
<li><code>sensor.radiateur_elec_cuisine_power</code></li>
<li><code>sensor.salon_power_lock</code></li>
<li><code>sensor.sdb_seche_serviette_power_status_affichage</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>switch.clim_bureau_nous</code></li>
<li><code>switch.clim_chambre_nous</code></li>
<li><code>switch.clim_salon_nous</code></li>
<li><code>switch.prise_soufflant_salle_de_bain_nous</code></li>
<li><code>switch.schedule_clim_de_la_chambre_week</code></li>
<li><code>switch.schedule_clim_de_la_chambre_week_end</code></li>
<li><code>switch.schedule_clim_du_bureau_week</code></li>
<li><code>switch.schedule_clim_du_bureau_week_end</code></li>
<li><code>switch.schedule_clim_du_salon_week</code></li>
<li><code>switch.schedule_clim_du_salon_week_end</code></li>
<li><code>switch.schedule_radiateur_cuisine_week</code></li>
<li><code>switch.schedule_radiateur_cuisine_week_end</code></li>
<li><code>switch.schedule_soufflant_salle_de_bain_week</code></li>
<li><code>switch.schedule_soufflant_salle_de_bain_week_end</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>climate.soufflant_salle_de_bain</code> retiré partout -
entité inexistante (le soufflant SDB n'a pas d'entité climate, vérifié : aucune occurrence
dans tout <code>01_config_system_SH_PY_YAML/</code>). <code>climate.radiateur_cuisine</code> déplacé de
"produit par P1_UI_DASHBOARD.yaml" vers natif (c'est une entité Meross consommée, pas produite).
Mise à jour 2026-10-07 : <code>climate.soufflant_salle_de_bain</code> existe en live (helper UI generic_thermostat, devenu voyant, heater = <code>switch.voyant_thermostat_soufflant_salle_de_bain</code>) ; la correction du 2026-07-19 ci-dessus est obsolète.
Bloc <code>P1_UM_AMHQ.yaml - remote.clim_*/switch.radiateur_elec_cuisine</code> retiré
entièrement - un fichier utility_meter ne produit que des <code>sensor.*_um</code> (vérifié :
24 entrées kWh dans son corps, aucun <code>remote.*</code>/<code>switch.*</code>) ; ces 5 entités
déplacées vers natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L2C1 - ÉNERGIE GÉNÉRALE</b> &nbsp;|&nbsp; 3 page(s) &nbsp;|&nbsp; ~197 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_01_Vignette/L2C1_Vignette_ENERGIE_GENERALE.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_01_Vignette/L2C1_Vignette_ENERGIE_GENERALE.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P0_MINI_MAXI_AVG_genelec_appart.yaml</code> - 2 entité(s) - <a href="sensors/P0_energie_total_min_maxi_diag/P0_genelec_appart_mini_maxi/P0_MINI_MAXI_AVG_genelec_appart.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_conso_maxi_24h</code></li>
<li><code>sensor.genelec_appart_conso_mini_24h</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_01_genelec_appart_AMHQ_cost.yaml</code> - 3 entité(s) - <a href="templates/P0_energie_total_diag/P0_Genelec_appart/P0_01_genelec_appart_AMHQ_cost.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_cout_hc_quotidien</code></li>
<li><code>sensor.genelec_appart_cout_hp_quotidien</code></li>
<li><code>sensor.genelec_appart_cout_total_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (1)</i></summary>
<blockquote><ul>
<li><code>sensor.general_electric_appart_power</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page Principale</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_03_Page_principale/L2C1_Page_ENERGIE_GENERALE_principale.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_03_Page_principale/L2C1_Page_ENERGIE_GENERALE_principale.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P0_MINI_MAXI_AVG_genelec_appart.yaml</code> - 2 entité(s) - <a href="sensors/P0_energie_total_min_maxi_diag/P0_genelec_appart_mini_maxi/P0_MINI_MAXI_AVG_genelec_appart.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_conso_maxi_24h</code></li>
<li><code>sensor.genelec_appart_conso_mini_24h</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_diag_conso_hebdomadaire_en_cours.yaml</code> - 7 entité(s) - <a href="templates/P0_energie_total_diag/P0_Diag/P0_diag_conso_hebdomadaire_en_cours.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.diag_poste_autre_hebdomadaire</code></li>
<li><code>sensor.diag_poste_chauffage_hebdomadaire</code></li>
<li><code>sensor.diag_poste_cuisine_hebdomadaire</code></li>
<li><code>sensor.diag_poste_eclairage_hebdomadaire</code></li>
<li><code>sensor.diag_poste_froid_hebdomadaire</code></li>
<li><code>sensor.diag_poste_hygiene_hebdomadaire</code></li>
<li><code>sensor.diag_poste_multimedia_hebdomadaire</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_diag_conso_jour_en_cours.yaml</code> - 7 entité(s) - <a href="templates/P0_energie_total_diag/P0_Diag/P0_diag_conso_jour_en_cours.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.diag_poste_autre_quotidien</code></li>
<li><code>sensor.diag_poste_chauffage_quotidien</code></li>
<li><code>sensor.diag_poste_cuisine_quotidien</code></li>
<li><code>sensor.diag_poste_eclairage_quotidien</code></li>
<li><code>sensor.diag_poste_froid_quotidien</code></li>
<li><code>sensor.diag_poste_hygiene_quotidien</code></li>
<li><code>sensor.diag_poste_multimedia_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_diag_conso_mois_en_cours.yaml</code> - 7 entité(s) - <a href="templates/P0_energie_total_diag/P0_Diag/P0_diag_conso_mois_en_cours.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.diag_poste_autre_mensuel</code></li>
<li><code>sensor.diag_poste_chauffage_mensuel</code></li>
<li><code>sensor.diag_poste_cuisine_mensuel</code></li>
<li><code>sensor.diag_poste_eclairage_mensuel</code></li>
<li><code>sensor.diag_poste_froid_mensuel</code></li>
<li><code>sensor.diag_poste_hygiene_mensuel</code></li>
<li><code>sensor.diag_poste_multimedia_mensuel</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_01_genelec_appart_AMHQ_cost.yaml</code> - 9 entité(s) - <a href="templates/P0_energie_total_diag/P0_Genelec_appart/P0_01_genelec_appart_AMHQ_cost.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_cout_hc_hebdomadaire</code></li>
<li><code>sensor.genelec_appart_cout_hc_mensuel</code></li>
<li><code>sensor.genelec_appart_cout_hc_quotidien</code></li>
<li><code>sensor.genelec_appart_cout_hp_hebdomadaire</code></li>
<li><code>sensor.genelec_appart_cout_hp_mensuel</code></li>
<li><code>sensor.genelec_appart_cout_hp_quotidien</code></li>
<li><code>sensor.genelec_appart_cout_total_hebdomadaire</code></li>
<li><code>sensor.genelec_appart_cout_total_mensuel</code></li>
<li><code>sensor.genelec_appart_cout_total_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_02_ratio_hp_hc.yaml</code> - 3 entité(s) - <a href="templates/P0_energie_total_diag/P0_Genelec_appart/P0_02_ratio_hp_hc.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_ratio_hc_hebdomadaire</code></li>
<li><code>sensor.genelec_appart_ratio_hc_mensuel</code></li>
<li><code>sensor.genelec_appart_ratio_hc_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_03_AVG_genelec_appart.yaml</code> - 2 entité(s) - <a href="templates/P0_energie_total_diag/P0_Genelec_appart/P0_03_AVG_genelec_appart.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_avg_watts_mensuel</code></li>
<li><code>sensor.genelec_appart_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_MyElectricalData.yaml</code> - 8 entité(s) - <a href="templates/P0_energie_total_diag/P0_Linky/P0_MyElectricalData.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.linky_jour_0</code></li>
<li><code>sensor.linky_jour_1</code></li>
<li><code>sensor.linky_jour_2</code></li>
<li><code>sensor.linky_jour_3</code></li>
<li><code>sensor.linky_jour_4</code></li>
<li><code>sensor.linky_jour_5</code></li>
<li><code>sensor.linky_jour_6</code></li>
<li><code>sensor.linky_jour_7</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_UM_AMHQ.yaml</code> - 3 entité(s) - <a href="utility_meter/P0_energie_total/Genelec_appart/P0_UM_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_hebdomadaire_um</code></li>
<li><code>sensor.genelec_appart_mensuel_um</code></li>
<li><code>sensor.genelec_appart_quotidien_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P0_UM_AMHQ_HPHC.yaml</code> - 6 entité(s) - <a href="utility_meter/P0_energie_total/Genelec_appart/P0_UM_AMHQ_HPHC.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.genelec_appart_hphc_hebdomadaire_um_hc</code></li>
<li><code>sensor.genelec_appart_hphc_hebdomadaire_um_hp</code></li>
<li><code>sensor.genelec_appart_hphc_mensuel_um_hc</code></li>
<li><code>sensor.genelec_appart_hphc_mensuel_um_hp</code></li>
<li><code>sensor.genelec_appart_hphc_quotidien_um_hc</code></li>
<li><code>sensor.genelec_appart_hphc_quotidien_um_hp</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>sensor.general_electric_appart_energy</code></li>
<li><code>sensor.general_electric_appart_power</code></li>
<li><code>sensor.linky_25481620821301_consumption</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📄 <b>Page Mensuel</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_04_Page_mensuel/L2C1_Page_ENERGIE_GENERALE_mensuel.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_04_Page_mensuel/L2C1_Page_ENERGIE_GENERALE_mensuel.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P2_AVG_AMHQ_prises.yaml</code> - 17 entité(s) - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.airfryer_avg_watts_mensuel</code></li>
<li><code>sensor.box_internet_avg_watts_mensuel</code></li>
<li><code>sensor.chargeurs_salon_avg_watts_mensuel</code></li>
<li><code>sensor.congelateur_avg_watts_mensuel</code></li>
<li><code>sensor.fer_repasser_avg_watts_mensuel</code></li>
<li><code>sensor.four_mo_avg_watts_mensuel</code></li>
<li><code>sensor.frigo_avg_watts_mensuel</code></li>
<li><code>sensor.horloge_avg_watts_mensuel</code></li>
<li><code>sensor.lave_linge_avg_watts_mensuel</code></li>
<li><code>sensor.lave_vaisselle_avg_watts_mensuel</code></li>
<li><code>sensor.pc_bureau_avg_watts_mensuel</code></li>
<li><code>sensor.pc_gege_avg_watts_mensuel</code></li>
<li><code>sensor.petit_dej_avg_watts_mensuel</code></li>
<li><code>sensor.plaques_cuisson_avg_watts_mensuel</code></li>
<li><code>sensor.tetes_lit_avg_watts_mensuel</code></li>
<li><code>sensor.tv_chambre_avg_watts_mensuel</code></li>
<li><code>sensor.tv_salon_avg_watts_mensuel</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_AVG_AMHQ_veilles.yaml</code> - 1 entité(s) - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_veilles.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.all_standby_avg_watts_mensuel</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_prises.yaml</code> - 17 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.four_et_plaque_de_cuisson_mensuel_um</code></li>
<li><code>sensor.prise_airfryer_ninja_nous_mensuel_um</code></li>
<li><code>sensor.prise_box_internet_ikea_mensuel_um</code></li>
<li><code>sensor.prise_bureau_fer_a_repasser_nous_mensuel_um</code></li>
<li><code>sensor.prise_bureau_pc_ikea_mensuel_um</code></li>
<li><code>sensor.prise_congelateur_cuisine_nous_mensuel_um</code></li>
<li><code>sensor.prise_four_micro_ondes_nous_mensuel_um</code></li>
<li><code>sensor.prise_frigo_cuisine_nous_mensuel_um</code></li>
<li><code>sensor.prise_horloge_ikea_mensuel_um</code></li>
<li><code>sensor.prise_lave_linge_nous_mensuel_um</code></li>
<li><code>sensor.prise_lave_vaisselle_nous_mensuel_um</code></li>
<li><code>sensor.prise_pc_s_gege_ikea_mensuel_um</code></li>
<li><code>sensor.prise_petit_dejeune_nous_mensuel_um</code></li>
<li><code>sensor.prise_salon_chargeur_nous_mensuel_um</code></li>
<li><code>sensor.prise_tete_de_lit_chambre_mensuel_um</code></li>
<li><code>sensor.prise_tv_chambre_nous_mensuel_um</code></li>
<li><code>sensor.prise_tv_salon_ikea_mensuel_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_veilles.yaml</code> - 1 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_veilles.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.all_standby_mensuel_um</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📄 <b>Page Temps Réel</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_02_Page_temps_reel/L2C1_Page_ENERGIE_GENERALE_temps_reel.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_02_Page_temps_reel/L2C1_Page_ENERGIE_GENERALE_temps_reel.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P0_total_pour_les_7_postes.yaml</code> - 6 entité(s) - <a href="templates/P0_energie_total_diag/P0_Total_pour_les_7_postes/P0_total_pour_les_7_postes.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.total_poste_autre_puissance</code></li>
<li><code>sensor.total_poste_chauffage_puissance</code></li>
<li><code>sensor.total_poste_cuisine_puissance</code></li>
<li><code>sensor.total_poste_froid_puissance</code></li>
<li><code>sensor.total_poste_hygiene_puissance</code></li>
<li><code>sensor.total_poste_multimedia_puissance</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_AVG_AMHQ_prises.yaml</code> - 17 entité(s) - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.airfryer_avg_watts_quotidien</code></li>
<li><code>sensor.box_internet_avg_watts_quotidien</code></li>
<li><code>sensor.chargeurs_salon_avg_watts_quotidien</code></li>
<li><code>sensor.congelateur_avg_watts_quotidien</code></li>
<li><code>sensor.fer_repasser_avg_watts_quotidien</code></li>
<li><code>sensor.four_mo_avg_watts_quotidien</code></li>
<li><code>sensor.frigo_avg_watts_quotidien</code></li>
<li><code>sensor.horloge_avg_watts_quotidien</code></li>
<li><code>sensor.lave_linge_avg_watts_quotidien</code></li>
<li><code>sensor.lave_vaisselle_avg_watts_quotidien</code></li>
<li><code>sensor.pc_bureau_avg_watts_quotidien</code></li>
<li><code>sensor.pc_gege_avg_watts_quotidien</code></li>
<li><code>sensor.petit_dej_avg_watts_quotidien</code></li>
<li><code>sensor.plaques_cuisson_avg_watts_quotidien</code></li>
<li><code>sensor.tetes_lit_avg_watts_quotidien</code></li>
<li><code>sensor.tv_chambre_avg_watts_quotidien</code></li>
<li><code>sensor.tv_salon_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_AVG_AMHQ_veilles.yaml</code> - 1 entité(s) - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_veilles.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.all_standby_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_current_all_standby.yaml</code> - 1 entité(s) - <a href="templates/P2_prise/P2_I_all_standby_power/P2_current_all_standby.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.all_standby_current</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P3_POWER_3_TOTAL_ZONE.yaml</code> - 1 entité(s) - <a href="templates/P3_eclairage/P3_POWER_TPL/P3_POWER_3_TOTAL_ZONE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclairage_total_group_puissance_tpl</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_prises.yaml</code> - 17 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.four_et_plaque_de_cuisson_quotidien_um</code></li>
<li><code>sensor.prise_airfryer_ninja_nous_quotidien_um</code></li>
<li><code>sensor.prise_box_internet_ikea_quotidien_um</code></li>
<li><code>sensor.prise_bureau_fer_a_repasser_nous_quotidien_um</code></li>
<li><code>sensor.prise_bureau_pc_ikea_quotidien_um</code></li>
<li><code>sensor.prise_congelateur_cuisine_nous_quotidien_um</code></li>
<li><code>sensor.prise_four_micro_ondes_nous_quotidien_um</code></li>
<li><code>sensor.prise_frigo_cuisine_nous_quotidien_um</code></li>
<li><code>sensor.prise_horloge_ikea_quotidien_um</code></li>
<li><code>sensor.prise_lave_linge_nous_quotidien_um</code></li>
<li><code>sensor.prise_lave_vaisselle_nous_quotidien_um</code></li>
<li><code>sensor.prise_pc_s_gege_ikea_quotidien_um</code></li>
<li><code>sensor.prise_petit_dejeune_nous_quotidien_um</code></li>
<li><code>sensor.prise_salon_chargeur_nous_quotidien_um</code></li>
<li><code>sensor.prise_tete_de_lit_chambre_quotidien_um</code></li>
<li><code>sensor.prise_tv_chambre_nous_quotidien_um</code></li>
<li><code>sensor.prise_tv_salon_ikea_quotidien_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_veilles.yaml</code> - 1 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_veilles.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.all_standby_quotidien_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (61)</i></summary>
<blockquote><ul>
<li><code>sensor.all_standby_power</code></li>
<li><code>sensor.clim_bureau_nous_power</code></li>
<li><code>sensor.clim_chambre_nous_power</code></li>
<li><code>sensor.clim_salon_nous_power</code></li>
<li><code>sensor.four_et_plaque_de_cuisson_current</code></li>
<li><code>sensor.four_et_plaque_de_cuisson_power</code></li>
<li><code>sensor.general_electric_appart_power</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_1_power</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_2_power</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_3_power</code></li>
<li><code>sensor.hue_color_candle_chambre_eric_power</code></li>
<li><code>sensor.hue_color_candle_chambre_gege_power</code></li>
<li><code>sensor.hue_color_candle_salon_1_power</code></li>
<li><code>sensor.hue_play_1_pc_bureau_power</code></li>
<li><code>sensor.hue_play_2_pc_bureau_power</code></li>
<li><code>sensor.hue_play_3_pc_bureau_power</code></li>
<li><code>sensor.hue_white_lamp_bureau_1_power</code></li>
<li><code>sensor.hue_white_lamp_bureau_2_power</code></li>
<li><code>sensor.hue_white_lamp_chambre_1_power</code></li>
<li><code>sensor.hue_white_lamp_chambre_2_power</code></li>
<li><code>sensor.hue_white_lamp_couloir_power</code></li>
<li><code>sensor.hue_white_lamp_cuisine_power</code></li>
<li><code>sensor.hue_white_lamp_entree_power</code></li>
<li><code>sensor.hue_white_lamp_table_power</code></li>
<li><code>sensor.hue_white_lamp_salle_de_bain_power</code></li>
<li><code>sensor.prise_airfryer_ninja_nous_current</code></li>
<li><code>sensor.prise_airfryer_ninja_nous_power</code></li>
<li><code>sensor.prise_box_internet_ikea_current</code></li>
<li><code>sensor.prise_box_internet_ikea_power</code></li>
<li><code>sensor.prise_bureau_fer_a_repasser_nous_current</code></li>
<li><code>sensor.prise_bureau_fer_a_repasser_nous_power</code></li>
<li><code>sensor.prise_bureau_pc_ikea_current</code></li>
<li><code>sensor.prise_bureau_pc_ikea_power</code></li>
<li><code>sensor.prise_congelateur_cuisine_nous_current</code></li>
<li><code>sensor.prise_congelateur_cuisine_nous_power</code></li>
<li><code>sensor.prise_four_micro_ondes_nous_current</code></li>
<li><code>sensor.prise_four_micro_ondes_nous_power</code></li>
<li><code>sensor.prise_frigo_cuisine_nous_current</code></li>
<li><code>sensor.prise_frigo_cuisine_nous_power</code></li>
<li><code>sensor.prise_horloge_ikea_current</code></li>
<li><code>sensor.prise_horloge_ikea_power</code></li>
<li><code>sensor.prise_lave_linge_nous_current</code></li>
<li><code>sensor.prise_lave_linge_nous_power</code></li>
<li><code>sensor.prise_lave_vaisselle_nous_current</code></li>
<li><code>sensor.prise_lave_vaisselle_nous_power</code></li>
<li><code>sensor.prise_pc_s_gege_ikea_current</code></li>
<li><code>sensor.prise_pc_s_gege_ikea_power</code></li>
<li><code>sensor.prise_petit_dejeune_nous_current</code></li>
<li><code>sensor.prise_petit_dejeune_nous_power</code></li>
<li><code>sensor.prise_salon_chargeur_nous_current</code></li>
<li><code>sensor.prise_salon_chargeur_nous_power</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_power</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_power</code></li>
<li><code>sensor.prise_tete_de_lit_chambre_current</code></li>
<li><code>sensor.prise_tete_de_lit_chambre_power</code></li>
<li><code>sensor.prise_tv_chambre_nous_current</code></li>
<li><code>sensor.prise_tv_chambre_nous_power</code></li>
<li><code>sensor.prise_tv_salon_ikea_current</code></li>
<li><code>sensor.prise_tv_salon_ikea_power</code></li>
<li><code>sensor.radiateur_elec_cuisine_power</code></li>
<li><code>sensor.relais_lumiere_sdb_sonoff_power</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📎 Fichiers complémentaires</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/COULEURS_PRISES_PAR_PIECE.md">Couleurs Prises par Pièce</a><br>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L2C2 - ÉNERGIE CLIM</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~97 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_01_Vignette/L2C2_Vignette_ENERGIE_CLIM.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_01_Vignette/L2C2_Vignette_ENERGIE_CLIM.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>configuration.yaml</code> - 3 entité(s) - <a href="configuration.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>climate.clim_bureau_rm4_mini</code></li>
<li><code>climate.clim_chambre_rm4_mini</code></li>
<li><code>climate.clim_salon_rm4_mini</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_TOTAL_AMHQ.yaml</code> - 2 entité(s) - <a href="templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.conso_clim_rad_total_mensuel</code></li>
<li><code>sensor.conso_clim_rad_total_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UI_DASHBOARD.yaml</code> - 6 entité(s) - <a href="templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_power_status</code></li>
<li><code>sensor.chambre_power_status</code></li>
<li><code>sensor.cuisine_power_status</code></li>
<li><code>sensor.salon_power_status</code></li>
<li><code>sensor.sdb_seche_serviette_etat</code></li>
<li><code>sensor.sdb_soufflant_etat</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UM_AMHQ.yaml</code> - 12 entité(s) - <a href="utility_meter/P1_clim_chauffage/P1_UM_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.clim_bureau_mensuel_um</code></li>
<li><code>sensor.clim_bureau_quotidien_um</code></li>
<li><code>sensor.clim_chambre_mensuel_um</code></li>
<li><code>sensor.clim_chambre_quotidien_um</code></li>
<li><code>sensor.clim_salon_mensuel_um</code></li>
<li><code>sensor.clim_salon_quotidien_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_mensuel_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_quotidien_um</code></li>
<li><code>sensor.seche_serviette_sdb_mensuel_um</code></li>
<li><code>sensor.seche_serviette_sdb_quotidien_um</code></li>
<li><code>sensor.soufflant_sdb_mensuel_um</code></li>
<li><code>sensor.soufflant_sdb_quotidien_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (1)</i></summary>
<blockquote><ul>
<li><code>climate.radiateur_cuisine</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 1 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_02_Page/L2C2_Page_ENERGIE_CLIM.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_02_Page/L2C2_Page_ENERGIE_CLIM.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#tendances</code> - 0 entité(s)</summary>
<blockquote><ul>
</ul></blockquote>
</details>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>configuration.yaml</code> - 3 entité(s) - <a href="configuration.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>climate.clim_bureau_rm4_mini</code></li>
<li><code>climate.clim_chambre_rm4_mini</code></li>
<li><code>climate.clim_salon_rm4_mini</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_DUT_clim_chauffage.yaml</code> - 4 entité(s) - <a href="sensors/P1_clim_chauffage/P1_DUT/P1_DUT_clim_chauffage.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.dut_clim_bureau</code></li>
<li><code>sensor.dut_clim_chambre</code></li>
<li><code>sensor.dut_clim_salon</code></li>
<li><code>sensor.dut_radiateur_cuisine</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_01_clim_logique_system_autom.yaml</code> - 2 entité(s) - <a href="templates/P1_clim_chauffage/P1_01_MASTER/P1_01_clim_logique_system_autom/P1_01_clim_logique_system_autom.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.temperature_delta_affichage</code></li>
<li><code>sensor.temperature_moyenne_interieure</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_AVG_AMHQ_UNITE.yaml</code> - 12 entité(s) - <a href="templates/P1_clim_chauffage/P1_AVG/P1_AVG_AMHQ_UNITE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.clim_bureau_avg_watts_mensuel</code></li>
<li><code>sensor.clim_bureau_avg_watts_quotidien</code></li>
<li><code>sensor.clim_chambre_avg_watts_mensuel</code></li>
<li><code>sensor.clim_chambre_avg_watts_quotidien</code></li>
<li><code>sensor.clim_salon_avg_watts_mensuel</code></li>
<li><code>sensor.clim_salon_avg_watts_quotidien</code></li>
<li><code>sensor.radiateur_elec_cuisine_avg_watts_mensuel</code></li>
<li><code>sensor.radiateur_elec_cuisine_avg_watts_quotidien</code></li>
<li><code>sensor.seche_serviette_sdb_avg_watts_mensuel</code></li>
<li><code>sensor.seche_serviette_sdb_avg_watts_quotidien</code></li>
<li><code>sensor.soufflant_sdb_avg_watts_mensuel</code></li>
<li><code>sensor.soufflant_sdb_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_AVG_AMHQ_TOTAL.yaml</code> - 1 entité(s) - <a href="templates/P1_clim_chauffage/P1_AVG/P1_AVG_AMHQ_TOTAL.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.clim_rad_total_avg_watts_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_DUT_TOTAL_SDB.yaml</code> - 1 entité(s) - <a href="templates/P1_clim_chauffage/P1_DUT_TOTAL/P1_DUT_TOTAL_SDB.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.dut_sdb_total</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_TOTAL_AMHQ.yaml</code> - 3 entité(s) - <a href="templates/P1_clim_chauffage/P1_TOTAL/P1_TOTAL_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.conso_clim_rad_total</code></li>
<li><code>sensor.conso_clim_rad_total_mensuel</code></li>
<li><code>sensor.conso_clim_rad_total_quotidien</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UI_DASHBOARD.yaml</code> - 11 entité(s) - <a href="templates/P1_clim_chauffage/P1_UI_DASHBOARD/P1_UI_DASHBOARD.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_power_status</code></li>
<li><code>sensor.bureau_power_status_affichage</code></li>
<li><code>sensor.chambre_power_status</code></li>
<li><code>sensor.chambre_power_status_affichage</code></li>
<li><code>sensor.cuisine_power_status</code></li>
<li><code>sensor.cuisine_power_status_affichage</code></li>
<li><code>sensor.salon_power_status</code></li>
<li><code>sensor.salon_power_status_affichage</code></li>
<li><code>sensor.sdb_power_status_affichage</code></li>
<li><code>sensor.sdb_seche_serviette_power_status</code></li>
<li><code>sensor.sdb_soufflant_power_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P1_UM_AMHQ.yaml</code> - 24 entité(s) - <a href="utility_meter/P1_clim_chauffage/P1_UM_AMHQ.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.clim_bureau_annuel_um</code></li>
<li><code>sensor.clim_bureau_hebdomadaire_um</code></li>
<li><code>sensor.clim_bureau_mensuel_um</code></li>
<li><code>sensor.clim_bureau_quotidien_um</code></li>
<li><code>sensor.clim_chambre_annuel_um</code></li>
<li><code>sensor.clim_chambre_hebdomadaire_um</code></li>
<li><code>sensor.clim_chambre_mensuel_um</code></li>
<li><code>sensor.clim_chambre_quotidien_um</code></li>
<li><code>sensor.clim_salon_annuel_um</code></li>
<li><code>sensor.clim_salon_hebdomadaire_um</code></li>
<li><code>sensor.clim_salon_mensuel_um</code></li>
<li><code>sensor.clim_salon_quotidien_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_annuel_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_hebdomadaire_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_mensuel_um</code></li>
<li><code>sensor.radiateur_elec_cuisine_quotidien_um</code></li>
<li><code>sensor.seche_serviette_sdb_annuel_um</code></li>
<li><code>sensor.seche_serviette_sdb_hebdomadaire_um</code></li>
<li><code>sensor.seche_serviette_sdb_mensuel_um</code></li>
<li><code>sensor.seche_serviette_sdb_quotidien_um</code></li>
<li><code>sensor.soufflant_sdb_annuel_um</code></li>
<li><code>sensor.soufflant_sdb_hebdomadaire_um</code></li>
<li><code>sensor.soufflant_sdb_mensuel_um</code></li>
<li><code>sensor.soufflant_sdb_quotidien_um</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (32)</i></summary>
<blockquote><ul>
<li><code>climate.radiateur_cuisine</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
<li><code>sensor.clim_bureau_nous_current</code></li>
<li><code>sensor.clim_bureau_nous_energy</code></li>
<li><code>sensor.clim_bureau_nous_power</code></li>
<li><code>sensor.clim_bureau_nous_voltage</code></li>
<li><code>sensor.clim_chambre_nous_current</code></li>
<li><code>sensor.clim_chambre_nous_energy</code></li>
<li><code>sensor.clim_chambre_nous_power</code></li>
<li><code>sensor.clim_chambre_nous_voltage</code></li>
<li><code>sensor.clim_salon_nous_current</code></li>
<li><code>sensor.clim_salon_nous_energy</code></li>
<li><code>sensor.clim_salon_nous_power</code></li>
<li><code>sensor.clim_salon_nous_voltage</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_power</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_current</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_energy</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_power</code></li>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_voltage</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_current</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_energy</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_power</code></li>
<li><code>sensor.prise_soufflant_salle_de_bain_nous_voltage</code></li>
<li><code>sensor.radiateur_elec_cuisine_current</code></li>
<li><code>sensor.radiateur_elec_cuisine_energy</code></li>
<li><code>sensor.radiateur_elec_cuisine_power</code></li>
<li><code>sensor.radiateur_elec_cuisine_voltage</code></li>
<li><code>sensor.th_bureau_temperature</code></li>
<li><code>sensor.th_chambre_temperature</code></li>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>sensor.th_salon_temperature</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L2C3 - ÉNERGIE ÉCLAIRAGE</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~85 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_01_Vignette/L2C3_Vignette_ENERGIE_ECLAIRAGE.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_01_Vignette/L2C3_Vignette_ENERGIE_ECLAIRAGE.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P3_TPL_AMHQ_2_ZONE.yaml</code> - 12 entité(s) - <a href="templates/P3_eclairage/P3_ENERGIE_TPL/P3_TPL_AMHQ_2_ZONE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclairage_appart_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_appart_2_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_cuisine_1_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_cuisine_1_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_quotidien_um_kwh_tpl</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P3_TPL_AMHQ_3_TOTAL.yaml</code> - 2 entité(s) - <a href="templates/P3_eclairage/P3_ENERGIE_TPL/P3_TPL_AMHQ_3_TOTAL.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclairage_total_unit_mensuel_kwh_tpl</code></li>
<li><code>sensor.eclairage_total_unit_quotidien_kwh_tpl</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P3_etats_status.yaml</code> - 6 entité(s) - <a href="templates/P3_eclairage/P3_UI_DASHBOARD/P3_etats_status.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.lumiere_appartement_etat</code></li>
<li><code>sensor.lumiere_bureau_etat</code></li>
<li><code>sensor.lumiere_chambre_etat</code></li>
<li><code>sensor.lumiere_cuisine_etat</code></li>
<li><code>sensor.lumiere_salle_de_bain_etat</code></li>
<li><code>sensor.lumiere_salon_etat</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_02_Page/L2C3_Page_ENERGIE_ECLAIRAGE.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_02_Page/L2C3_Page_ENERGIE_ECLAIRAGE.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P3_AVG_AMHQ_2_ZONE.yaml</code> - 5 entité(s) - <a href="templates/P3_eclairage/P3_AVG/P3_AVG_AMHQ_2_ZONE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclairage_appart_3_avg_watts_mensuel</code></li>
<li><code>sensor.eclairage_bureau_5_avg_watts_mensuel</code></li>
<li><code>sensor.eclairage_chambre_4_avg_watts_mensuel</code></li>
<li><code>sensor.eclairage_salon_5_avg_watts_mensuel</code></li>
<li><code>sensor.eclairage_sdb_2_avg_watts_mensuel</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P3_TPL_AMHQ_1_UNITE.yaml</code> - 38 entité(s) - <a href="templates/P3_eclairage/P3_ENERGIE_TPL/P3_TPL_AMHQ_1_UNITE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.hue_ambiance_lamp_salon_1_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_1_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_2_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_3_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_ambiance_lamp_salon_3_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_chambre_eric_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_chambre_eric_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_chambre_gege_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_chambre_gege_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_salon_1_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_color_candle_salon_1_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_1_pc_bureau_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_1_pc_bureau_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_2_pc_bureau_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_2_pc_bureau_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_3_pc_bureau_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_play_3_pc_bureau_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_bureau_1_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_bureau_1_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_bureau_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_bureau_2_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_chambre_1_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_chambre_1_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_chambre_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_chambre_2_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_couloir_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_couloir_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_cuisine_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_cuisine_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_entree_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_entree_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_table_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_table_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_salle_de_bain_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.hue_white_lamp_salle_de_bain_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.relais_lumiere_sdb_sonoff_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.relais_lumiere_sdb_sonoff_quotidien_um_kwh_tpl</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P3_TPL_AMHQ_2_ZONE.yaml</code> - 20 entité(s) - <a href="templates/P3_eclairage/P3_ENERGIE_TPL/P3_TPL_AMHQ_2_ZONE.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.eclairage_appart_3_annuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_appart_3_hebdomadaire_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_appart_3_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_appart_3_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_annuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_hebdomadaire_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_bureau_5_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_annuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_hebdomadaire_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_chambre_4_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_annuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_hebdomadaire_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_salon_5_quotidien_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_annuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_hebdomadaire_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_mensuel_um_kwh_tpl</code></li>
<li><code>sensor.eclairage_sdb_2_quotidien_um_kwh_tpl</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (10)</i></summary>
<blockquote><ul>
<li><code>light.bureau</code></li>
<li><code>light.chambre</code></li>
<li><code>light.couloir</code></li>
<li><code>light.cuisine</code></li>
<li><code>light.entree</code></li>
<li><code>light.lit</code></li>
<li><code>light.salon</code></li>
<li><code>light.table</code></li>
<li><code>light.hue_white_lamp_salle_de_bain</code></li>
<li><code>switch.relais_lumiere_sdb_sonoff</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>light.bureau/chambre/cuisine/salon</code> étaient
attribués à tort à <code>P1_UI_DASHBOARD.yaml</code> (fichier Pôle 1 clim - vérifié dans
son corps, aucune entité <code>light.*</code> nulle part dedans). <code>light.hue_white_lamp_salle_de_bain</code>
et <code>switch.relais_lumiere_sdb_sonoff</code> étaient attribués à tort à
<code>P3_UM_AMHQ_1_UNITE.yaml</code> (fichier utility_meter - vérifié, ne produit que des
<code>sensor.*_um</code>, jamais de <code>light.*</code>/<code>switch.*</code>). Les 6 regroupés en natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📎 Fichiers complémentaires</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/Couleurs_eclairage_par_piece.md">Couleurs Éclairage par Pièce</a><br>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L3C1 - COMMANDES ÉCLAIRAGE</b> &nbsp;|&nbsp; 2 page(s) &nbsp;|&nbsp; ~43 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_01_Vignette/L3C1_Vignette_ECLAIRAGE.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_01_Vignette/L3C1_Vignette_ECLAIRAGE.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P3_etats_status.yaml</code> - 7 entité(s) - <a href="templates/P3_eclairage/P3_UI_DASHBOARD/P3_etats_status.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.bureau_etat</code></li>
<li><code>sensor.chambre_etat</code></li>
<li><code>sensor.lumiere_appartement_etat</code></li>
<li><code>sensor.lumiere_cuisine_etat</code></li>
<li><code>sensor.lumiere_ecran_etat</code></li>
<li><code>sensor.lumiere_salle_de_bain_etat</code></li>
<li><code>sensor.lumiere_salon_etat</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_prises.yaml</code> - 1 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>switch.prise_tete_de_lit_chambre</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (9)</i></summary>
<blockquote><ul>
<li><code>light.chambre</code></li>
<li><code>light.couloir</code></li>
<li><code>light.cuisine</code></li>
<li><code>light.entree</code></li>
<li><code>light.hue_color_candle_chambre_eric</code></li>
<li><code>light.hue_color_candle_chambre_gege</code></li>
<li><code>light.hue_white_lamp_salle_de_bain</code></li>
<li><code>light.salon</code></li>
<li><code>light.table</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : tous les <code>light.*</code> ci-dessus étaient attribués
à tort à <code>P1_UI_DASHBOARD.yaml</code> (fichier Pôle 1 clim) ou <code>P3_UM_AMHQ_1_UNITE.yaml</code>
(fichier utility_meter) - vérifié dans les deux corps, aucun des deux ne produit d'entité
<code>light.*</code>. Ce sont toutes des entités natives Hue Bridge, regroupées en natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page Gauche</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_02_Page_gauche/L3C1_Page_ECLAIRAGE_gauche.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_02_Page_gauche/L3C1_Page_ECLAIRAGE_gauche.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P3_etats_status.yaml</code> - 5 entité(s) - <a href="templates/P3_eclairage/P3_UI_DASHBOARD/P3_etats_status.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.lumiere_couloir_etat</code></li>
<li><code>sensor.lumiere_cuisine_etat</code></li>
<li><code>sensor.lumiere_entree_etat</code></li>
<li><code>sensor.lumiere_salon_etat</code></li>
<li><code>sensor.lumiere_table_etat</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>S_01_store.yaml</code> - 1 entité(s) - <a href="templates/Stores/S_01_store.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>cover.store_salon</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (7)</i></summary>
<blockquote><ul>
<li><code>light.couloir</code></li>
<li><code>light.cuisine</code></li>
<li><code>light.entree</code></li>
<li><code>light.salon</code></li>
<li><code>light.table</code></li>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>sensor.th_salon_temperature</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📄 <b>Page Droite</b> - 3 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_03_Page_droite/L3C1_Page_ECLAIRAGE_droite.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_03_Page_droite/L3C1_Page_ECLAIRAGE_droite.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#tete_de_lit</code> - 2 entité(s)</summary>
<blockquote><ul>
<li><code>light.hue_color_candle_chambre_eric</code> - <i>Natif HA (Hue)</i></li>
<li><code>light.hue_color_candle_chambre_gege</code> - <i>Natif HA (Hue)</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#bureau</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>light.bureau</code> - <i>Natif HA (Hue)</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#ecranpc</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>light.moniteur_pc</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P3_etats_status.yaml</code> - 6 entité(s) - <a href="templates/P3_eclairage/P3_UI_DASHBOARD/P3_etats_status.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.chambre_nb_allumes</code></li>
<li><code>sensor.lumiere_bureau_etat</code></li>
<li><code>sensor.lumiere_chambre_etat</code></li>
<li><code>sensor.lumiere_ecran_etat</code></li>
<li><code>sensor.lumiere_salle_de_bain_etat</code></li>
<li><code>sensor.lumiere_tete_de_lit_etat</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>S_01_store.yaml</code> - 1 entité(s) - <a href="templates/Stores/S_01_store.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>cover.store_bureau</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_prises.yaml</code> - 1 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_prises.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>switch.prise_tete_de_lit_chambre</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (19)</i></summary>
<blockquote><ul>
<li><code>light.bureau</code></li>
<li><code>light.chambre</code></li>
<li><code>light.hue_color_candle_chambre_eric</code></li>
<li><code>light.hue_color_candle_chambre_gege</code></li>
<li><code>light.hue_play_1_pc_bureau</code></li>
<li><code>light.hue_play_2_pc_bureau</code></li>
<li><code>light.hue_play_3_pc_bureau</code></li>
<li><code>light.hue_white_lamp_bureau_1</code></li>
<li><code>light.hue_white_lamp_bureau_2</code></li>
<li><code>light.hue_white_lamp_salle_de_bain</code></li>
<li><code>light.lit</code></li>
<li><code>light.moniteur_pc</code></li>
<li><code>light.zone_eric</code></li>
<li><code>light.zone_gege</code></li>
<li><code>sensor.th_bureau_temperature</code></li>
<li><code>sensor.th_chambre_temperature</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>switch.ecran_p_c_3_play_hue</code></li>
<li><code>switch.relais_lumiere_sdb_sonoff</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>light.bureau/chambre</code> (attribués à tort à
<code>P1_UI_DASHBOARD.yaml</code>) et les 9 <code>light.*</code>/<code>switch.*</code>
(attribués à tort à <code>P3_UM_AMHQ_1_UNITE.yaml</code>, fichier utility_meter qui ne
produit que des <code>sensor.*_um</code>) déplacés vers natives.
</blockquote>

</blockquote>
</details>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L3C2 - COMMANDES PRISES</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~6 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C2_PRISES/L3C2_PRISES_01_Vignette/L3C2_Vignette_PRISES.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C2_PRISES/L3C2_PRISES_01_Vignette/L3C2_Vignette_PRISES.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (6)</i></summary>
<blockquote><ul>
<li><code>light.hue_smart_eco_pc_bureau</code></li>
<li><code>light.hue_smart_eco_salon</code></li>
<li><code>light.hue_smart_eco_tv_chambre</code></li>
<li><code>switch.prise_horloge_ikea</code></li>
<li><code>switch.prise_tete_de_lit_chambre</code></li>
<li><code>switch.prise_tv_salon_ikea</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : les 3 <code>switch.*</code> étaient attribués à tort à
<code>P2_UM_AMHQ_prises.yaml</code> (fichier utility_meter - ne produit que des
<code>sensor.*_um</code>, vérifié). Ce sont des switches natifs Z2M IKEA, déplacés vers natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C2_PRISES/L3C2_PRISES_02_Page/L3C2_Page_PRISES.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C2_PRISES/L3C2_PRISES_02_Page/L3C2_Page_PRISES.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (6)</i></summary>
<blockquote><ul>
<li><code>light.hue_smart_eco_pc_bureau</code></li>
<li><code>light.hue_smart_eco_salon</code></li>
<li><code>light.hue_smart_eco_tv_chambre</code></li>
<li><code>switch.prise_horloge_ikea</code></li>
<li><code>switch.prise_tete_de_lit_chambre</code></li>
<li><code>switch.prise_tv_salon_ikea</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : les 3 <code>switch.*</code> étaient attribués à tort à
<code>P2_UM_AMHQ_prises.yaml</code> (fichier utility_meter - ne produit que des
<code>sensor.*_um</code>, vérifié). Ce sont des switches natifs Z2M IKEA, déplacés vers natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L3C3 - STORES & FENÊTRES</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~15 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C3_STORES/L3C3_STORES_01_Vignette/L3C3_Vignette_STORES.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C3_STORES/L3C3_STORES_01_Vignette/L3C3_Vignette_STORES.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>S_01_store.yaml</code> - 2 entité(s) - <a href="templates/Stores/S_01_store.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.store_bureau_status</code></li>
<li><code>sensor.store_salon_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (4)</i></summary>
<blockquote><ul>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_chambre_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_cuisine_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L3C3_STORES/L3C3_STORES_02_Page/L3C3_Page_STORES.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L3C3_STORES/L3C3_STORES_02_Page/L3C3_Page_STORES.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>S_01_store.yaml</code> - 2 entité(s) - <a href="templates/Stores/S_01_store.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.store_bureau_status</code></li>
<li><code>sensor.store_salon_status</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (11)</i></summary>
<blockquote><ul>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
<li><code>cover.store_bureau</code></li>
<li><code>cover.store_salon</code></li>
<li><code>light.store_bureau_dnd</code></li>
<li><code>light.store_salon_dnd</code></li>
<li><code>sensor.contact_fenetre_bureau_sonoff_battery</code></li>
<li><code>sensor.contact_fenetre_salon_sonoff_battery</code></li>
<li><code>sensor.store_bureau_signal_strength</code></li>
<li><code>sensor.store_salon_signal_strength</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>cover.store_bureau/salon</code> sont des sources
consommées par <code>S_01_STORES.yaml</code> (attributs <code>current_position</code>), pas
des entités produites - vérifié dans le corps du fichier (il ne produit que les 2
<code>*_status</code>). <code>sensor.th_balcon_nord_temperature</code> était attribué à
<code>M_04_tendances_th_ext_card.yaml</code> qui ne produit que le sensor <code>*_trend</code> -
la valeur brute est native. Tout déplacé vers natives.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L4C2 - PROXMOX (PVE)</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~5 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C2_PROXMOX/L4C2_PROXMOX_01_Vignette/L4C2_Vignette_PROXMOX.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_01_Vignette/L4C2_Vignette_PROXMOX.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (5)</i></summary>
<blockquote><ul>
<li><code>binary_sensor.pve_status</code></li>
<li><code>sensor.pve_memory_usage_percentage</code></li>
<li><code>sensor.pve_utilisation_du_processeur</code></li>
<li><code>sensor.storage_local_storage_usage_percentage</code></li>
<li><code>sensor.proxmox_cpu_package</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : <code>sensor.proxmox_cpu_package</code> n'existe dans
aucun fichier <code>01_config_system_SH_PY_YAML/</code> (vérifié) - publié par une source externe via MQTT Discovery (<code>unique_id proxmox_temp_cpu_package</code>, aucun appareil
rattaché - publiée par un script tournant sur le mini-PC, confirmé par Eric 2026-07-19 : "ça remonte la T° du CPU et
d'autres choses"). L'archive <code>#MPC_01_monitor_temp.sh.#</code> conservée pour le Raspberry Pi 4 4 Go ne contient
PAS la partie publication (c'est un afficheur terminal) : publieur exact non identifié au 2026-11-01. Reclassé natif plutôt que "fichier réorganisé" (ambigu).
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page Proxmox</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.yaml">YAML Page</a>


</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L4C1 - MINI PC (NUC)</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~25 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C1_MINI_PC/L4C1_MINI_PC_01_Vignette/L4C1_Vignette_MINI_PC.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_01_Vignette/L4C1_Vignette_MINI_PC.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (5)</i></summary>
<blockquote><ul>
<li><code>sensor.prise_mini_pc_ikea_power</code></li>
<li><code>sensor.system_monitor_utilisation_de_la_memoire</code></li>
<li><code>sensor.system_monitor_utilisation_du_disque</code></li>
<li><code>sensor.system_monitor_utilisation_du_processeur</code></li>
<li><code>sensor.proxmox_cpu_package</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 5 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C1_MINI_PC/L4C1_MINI_PC_02_Page_MINI_PC/L4C1_Page_MINI_PC.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_02_Page/L4C1_Page_MINI_PC.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#speed</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.system_monitor_utilisation_du_processeur</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#temp</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.proxmox_cpu_package</code> - <i>MQTT Discovery externe (unique_id proxmox_temp_cpu_package) - pas l'archive MPC_01, qui ne publie rien</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#conso</code> - 7 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.mini_pc_avg_watts_mensuel</code> - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC.yaml">voir fichier</a></li>
<li><code>sensor.mini_pc_avg_watts_quotidien</code> - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC.yaml">voir fichier</a></li>
<li><code>sensor.prise_mini_pc_ikea_current</code> - <i>Natif HA</i></li>
<li><code>sensor.prise_mini_pc_ikea_energy</code> - <i>Natif HA</i></li>
<li><code>sensor.prise_mini_pc_ikea_mensuel_um</code> - <a href="utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC.yaml">voir fichier</a></li>
<li><code>sensor.prise_mini_pc_ikea_power</code> - <i>Natif HA</i></li>
<li><code>sensor.prise_mini_pc_ikea_quotidien_um</code> - <a href="utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#disk</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.system_monitor_espace_utilise</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#memory</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.system_monitor_memoire_utilisee</code> - <i>Natif HA</i></li>
</ul></blockquote>
</details>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>P2_AVG_AMHQ_MINI_PC.yaml</code> - 2 entité(s) - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.mini_pc_avg_watts_mensuel</code> - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC.yaml">voir fichier</a></li>
<li><code>sensor.mini_pc_avg_watts_quotidien</code> - <a href="templates/P2_prise/P2_AVG/P2_AVG_AMHQ_MINI_PC.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>P2_UM_AMHQ_MINI_PC.yaml</code> - 2 entité(s) - <a href="utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.prise_mini_pc_ikea_mensuel_um</code> - <a href="utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC.yaml">voir fichier</a></li>
<li><code>sensor.prise_mini_pc_ikea_quotidien_um</code> - <a href="utility_meter/P2_prise/P2_UM_AMHQ_MINI_PC.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (21)</i></summary>
<blockquote><ul>
<li><code>sensor.cpu_speed</code></li>
<li><code>sensor.prise_mini_pc_ikea_current</code></li>
<li><code>sensor.prise_mini_pc_ikea_energy</code></li>
<li><code>sensor.prise_mini_pc_ikea_power</code></li>
<li><code>sensor.system_monitor_charge_15m</code></li>
<li><code>sensor.system_monitor_charge_1m</code></li>
<li><code>sensor.system_monitor_charge_5m</code></li>
<li><code>sensor.system_monitor_debit_du_reseau_entrant_via_enp6s18</code></li>
<li><code>sensor.system_monitor_debit_du_reseau_sortant_via_enp6s18</code></li>
<li><code>sensor.system_monitor_espace_utilise</code></li>
<li><code>sensor.system_monitor_memoire_libre</code></li>
<li><code>sensor.system_monitor_memoire_utilisee</code></li>
<li><code>sensor.system_monitor_utilisation_de_la_memoire</code></li>
<li><code>sensor.system_monitor_utilisation_du_disque</code></li>
<li><code>sensor.system_monitor_utilisation_du_processeur</code></li>
<li><code>sensor.proxmox_carte_mere</code></li>
<li><code>sensor.proxmox_core_0</code></li>
<li><code>sensor.proxmox_core_1</code></li>
<li><code>sensor.proxmox_core_2</code></li>
<li><code>sensor.proxmox_core_3</code></li>
<li><code>sensor.proxmox_cpu_package</code></li>
</ul></blockquote>
</details>

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : les 6 <code>sensor.proxmox_*</code> (carte_mere, core_0-3,
cpu_package) n'existent dans aucun fichier <code>01_config_system_SH_PY_YAML/</code> - publiés par une source externe via MQTT Discovery (<code>unique_id proxmox_temp_cpu_package</code> ; confirmé par Eric
2026-07-19 qu'ils remontent bien). L'archive <code>#MPC_01_monitor_temp.sh.#</code> ne publie rien. Reclassés natifs.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📎 Fichiers complémentaires</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C1_MINI_PC/XX_L4C1_MINI_PC_03_Page_RASPI%20(a%20ne%20pas%20jeter)/L4C1_Page_MINI_PC_RASPI.md">Page RPi4 4 Go (archive volontaire, ne pas jeter)</a><br>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L4C3 - MISES À JOUR HA</b> &nbsp;|&nbsp; 2 page(s) &nbsp;|&nbsp; ~9 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_01_Vignette/L4C3_Vignette_MAJ_HA.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_01_Vignette/L4C3_Vignette_MAJ_HA.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>Mise_a_jour_home_assistant.yaml</code> - 1 entité(s) - <a href="templates/utilitaires/Mise_a_jour_home_assistant.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.available_updates</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page Gauche</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_02_Page_gauche/L4C3_Page_MAJ_HA_gauche.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_02_Page_gauche/L4C3_Page_MAJ_HA_gauche.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>update.home_assistant_core_update</code></li>
<li><code>update.home_assistant_operating_system_update</code></li>
<li><code>update.home_assistant_supervisor_update</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📄 <b>Page Droite</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_03_Page_droite/L4C3_Page_MAJ_HA_droite.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_03_Page_droite/L4C3_Page_MAJ_HA_droite.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (2)</i></summary>
<blockquote><ul>
<li><code>update.home_assistant_core_update</code></li>
<li><code>update.home_assistant_supervisor_update</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L5C1 - PILES & BATTERIES</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~35 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_01_Vignette/L5C1_Vignette_PILES_BATTERIES.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_01_Vignette/L5C1_Vignette_PILES_BATTERIES.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>group.hue_devices</code></li>
<li><code>group.ikea_devices</code></li>
<li><code>group.sonoff_devices</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_02_Page/L5C1_Page_PILES_BATTERIES.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_02_Page/L5C1_Page_PILES_BATTERIES.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (32)</i></summary>
<blockquote><ul>
<li><code>sensor.contact_fenetre_bureau_sonoff_battery</code></li>
<li><code>sensor.contact_fenetre_chambre_sonoff_battery</code></li>
<li><code>sensor.contact_fenetre_cuisine_sonoff_battery</code></li>
<li><code>sensor.contact_fenetre_salon_sonoff_battery</code></li>
<li><code>sensor.detecteur_de_fuite_ikea_battery</code></li>
<li><code>sensor.detecteur_ikea_vallhorn_battery</code></li>
<li><code>sensor.hue_smart_button_bureau_batterie</code></li>
<li><code>sensor.hue_smart_button_chambre_batterie</code></li>
<li><code>sensor.hue_smart_button_chambre_eric_batterie</code></li>
<li><code>sensor.hue_smart_button_chambre_gege_batterie</code></li>
<li><code>sensor.hue_smart_button_couloir_batterie</code></li>
<li><code>sensor.hue_smart_button_cuisine_batterie</code></li>
<li><code>sensor.hue_smart_button_eco_batterie</code></li>
<li><code>sensor.hue_smart_button_entree_1_batterie</code></li>
<li><code>sensor.hue_smart_button_entree_2_batterie</code></li>
<li><code>sensor.hue_smart_button_salle_de_bain_batterie</code></li>
<li><code>sensor.hue_smart_button_table_batterie</code></li>
<li><code>sensor.inter_bureau_rodret_battery</code></li>
<li><code>sensor.inter_soufflant_salle_de_bain_ikea_rodret_battery</code></li>
<li><code>sensor.inter_salon_4_ikea_battery</code></li>
<li><code>sensor.inter_somrig_battery</code></li>
<li><code>sensor.porte_congel_battery</code></li>
<li><code>sensor.poussoir_pc_ikea_tradfri_battery</code></li>
<li><code>sensor.poussoir_tv_ikea_tradfri_battery</code></li>
<li><code>sensor.th_balcon_nord_battery</code></li>
<li><code>sensor.th_bureau_battery</code></li>
<li><code>sensor.th_cellier_battery</code></li>
<li><code>sensor.th_chambre_battery</code></li>
<li><code>sensor.th_cuisine_battery</code></li>
<li><code>sensor.th_salle_de_bain_battery</code></li>
<li><code>sensor.th_salon_battery</code></li>
<li><code>sensor.tongel_battery</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---


<details>
<summary><b>L5C2 - BATTERIES PORTABLES</b> &nbsp;|&nbsp; 2 page(s) &nbsp;|&nbsp; ~49 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_01_Vignette/L5C2_Vignette_BATTERIES_PORTABLES.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_01_Vignette/L5C2_Vignette_BATTERIES_PORTABLES.yaml">YAML Vignette</a>

<details>
<summary><b>📂 Fichiers sources</b> <i>- ajouté 2026-07-19, remontée résumé batterie/état</i></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (14)</i></summary>
<blockquote><ul>
<li><code>sensor.eric_battery_level</code></li>
<li><code>sensor.eric_battery_state</code></li>
<li><code>sensor.mamour_battery_level</code></li>
<li><code>sensor.mamour_battery_state</code></li>
<li><code>sensor.ne2213_eric_battery_level</code></li>
<li><code>sensor.ne2213_eric_battery_state</code></li>
<li><code>sensor.ne2213_mamour_battery_level</code></li>
<li><code>sensor.ne2213_mamour_battery_state</code></li>
<li><code>sensor.gm1901_battery_level</code></li>
<li><code>sensor.gm1901_battery_state</code></li>
<li><code>sensor.sm_a530f_battery_level</code></li>
<li><code>sensor.sm_a530f_battery_state</code></li>
<li><code>sensor.tablette_battery_level</code></li>
<li><code>sensor.tablette_battery_state</code></li>
</ul></blockquote>
</details>

<blockquote>
ℹ️ Ces 14 entités (battery_level + battery_state des 7 appareils) sont un sous-ensemble
des entités déjà détaillées dans Page Gauche (eric/ne2213_eric/sm_a530f/tablette) et
Page Droite (gm1901/mamour/ne2213_mamour) - pas de nouvelles entités, pas d'impact sur
le total ~49.
</blockquote>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page Gauche</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_02_Page_gauche/L5C2_Page_BATTERIES_PORTABLES_gauche.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_02_Page_gauche/L5C2_Page_BATTERIES_PORTABLES_gauche.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (28)</i></summary>
<blockquote><ul>
<li><code>sensor.eric_battery_health</code></li>
<li><code>sensor.eric_battery_level</code></li>
<li><code>sensor.eric_battery_state</code></li>
<li><code>sensor.eric_battery_temperature</code></li>
<li><code>sensor.eric_charger_type</code></li>
<li><code>sensor.eric_network_type</code></li>
<li><code>sensor.eric_wi_fi_connection</code></li>
<li><code>sensor.ne2213_eric_battery_health</code></li>
<li><code>sensor.ne2213_eric_battery_level</code></li>
<li><code>sensor.ne2213_eric_battery_state</code></li>
<li><code>sensor.ne2213_eric_battery_temperature</code></li>
<li><code>sensor.ne2213_eric_charger_type</code></li>
<li><code>sensor.ne2213_eric_network_type</code></li>
<li><code>sensor.ne2213_eric_wi_fi_connection</code></li>
<li><code>sensor.sm_a530f_battery_health</code></li>
<li><code>sensor.sm_a530f_battery_level</code></li>
<li><code>sensor.sm_a530f_battery_state</code></li>
<li><code>sensor.sm_a530f_battery_temperature</code></li>
<li><code>sensor.sm_a530f_charger_type</code></li>
<li><code>sensor.sm_a530f_network_type</code></li>
<li><code>sensor.sm_a530f_wi_fi_connection</code></li>
<li><code>sensor.tablette_battery_health</code></li>
<li><code>sensor.tablette_battery_level</code></li>
<li><code>sensor.tablette_battery_state</code></li>
<li><code>sensor.tablette_battery_temperature</code></li>
<li><code>sensor.tablette_charger_type</code></li>
<li><code>sensor.tablette_network_type</code></li>
<li><code>sensor.tablette_wi_fi_connection</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

<details>
<summary>📄 <b>Page Droite</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_03_Page_droite/L5C2_Page_BATTERIES_PORTABLES_droite.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_03_Page_droite/L5C2_Page_BATTERIES_PORTABLES_droite.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (21)</i></summary>
<blockquote><ul>
<li><code>sensor.gm1901_battery_health</code></li>
<li><code>sensor.gm1901_battery_level</code></li>
<li><code>sensor.gm1901_battery_state</code></li>
<li><code>sensor.gm1901_battery_temperature</code></li>
<li><code>sensor.gm1901_charger_type</code></li>
<li><code>sensor.gm1901_network_type</code></li>
<li><code>sensor.gm1901_wi_fi_connection</code></li>
<li><code>sensor.mamour_battery_health</code></li>
<li><code>sensor.mamour_battery_level</code></li>
<li><code>sensor.mamour_battery_state</code></li>
<li><code>sensor.mamour_battery_temperature</code></li>
<li><code>sensor.mamour_charger_type</code></li>
<li><code>sensor.mamour_network_type</code></li>
<li><code>sensor.mamour_wi_fi_connection</code></li>
<li><code>sensor.ne2213_mamour_battery_health</code></li>
<li><code>sensor.ne2213_mamour_battery_level</code></li>
<li><code>sensor.ne2213_mamour_battery_state</code></li>
<li><code>sensor.ne2213_mamour_battery_temperature</code></li>
<li><code>sensor.ne2213_mamour_charger_type</code></li>
<li><code>sensor.ne2213_mamour_network_type</code></li>
<li><code>sensor.ne2213_mamour_wi_fi_connection</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L5C3 - MARIADB</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~5 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C3_MARIADB/L5C3_MARIADB_01_Vignette/L5C3_Vignette_MARIADB.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C3_MARIADB/L5C3_MARIADB_01_Vignette/L5C3_Vignette_MARIADB.yaml">YAML Vignette</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>sql.yaml</code> - 1 entité(s) - <a href="sql.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.taille_db_home_assistant</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L5C3_MARIADB/L5C3_MARIADB_02_Page_mariadb/L5C3_Page_MARIADB_mariadb.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L5C3_MARIADB/L5C3_MARIADB_02_Page_mariadb/L5C3_Page_MARIADB_mariadb.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>GitHub_maintenance.yaml</code> - 3 entité(s) - <a href="command_line/GitHub_maintenance/GitHub_maintenance.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.backup_github_status</code></li>
<li><code>sensor.git_last_weekly_tag</code></li>
<li><code>sensor.github_default_branch</code></li>
</ul></blockquote>
</details>

<details>
<summary><code>sql.yaml</code> - 1 entité(s) - <a href="sql.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.taille_db_home_assistant</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (1)</i></summary>
<blockquote><ul>
<li><code>automation.db_purge_mariadb_repack</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L6C1 - QUALITÉ AIR (APPART)</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~15 entités (corrigé 2026-07-19)</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_01_Vignette/L6C1_Vignette_AIR_QUALITE.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_01_Vignette/L6C1_Vignette_AIR_QUALITE.yaml">YAML Vignette</a>

<details>
<summary><b>📂 Fichiers sources</b> <i>- ajouté 2026-07-19, grille PM2.5+tCOV par pièce</i></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (6)</i></summary>
<blockquote><ul>
<li><code>sensor.qualite_air_salon_ikea_pm25</code> - déjà listé dans "Fichiers sources" de la Page</li>
<li><code>sensor.qualite_air_bureau_ikea_pm25</code> - déjà listé dans "Fichiers sources" de la Page</li>
<li><code>sensor.qualite_air_chambre_ikea_pm25</code> - déjà listé dans "Fichiers sources" de la Page</li>
<li><code>sensor.qualite_air_salon_ikea_voc_index</code> - nouveau, non consolidé ailleurs (visible en pop-up #scov)</li>
<li><code>sensor.qualite_air_bureau_ikea_voc_index</code> - nouveau, non consolidé ailleurs (visible en pop-up #bcov)</li>
<li><code>sensor.qualite_air_chambre_ikea_voc_index</code> - nouveau, non consolidé ailleurs (visible en pop-up #ccov)</li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>🧩 <b>Cartes mushroom</b> - PM2.5 et tCOV, Bureau et Chambre <i>- ajouté 2026-11-22</i></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_03_Carte_PM_Bureau/L6C1_Carte_PM_BUREAU.md">L6C1_Carte_PM_BUREAU (doc)</a> &nbsp; ⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_03_Carte_PM_Bureau/L6C1_Carte_PM_BUREAU.yaml">YAML</a><br>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_04_Carte_VOC_Bureau/L6C1_Carte_VOC_BUREAU.md">L6C1_Carte_VOC_BUREAU (doc)</a> &nbsp; ⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_04_Carte_VOC_Bureau/L6C1_Carte_VOC_BUREAU.yaml">YAML</a><br>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_05_Carte_PM_Chambre/L6C1_Carte_PM_CHAMBRE.md">L6C1_Carte_PM_CHAMBRE (doc)</a> &nbsp; ⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_05_Carte_PM_Chambre/L6C1_Carte_PM_CHAMBRE.yaml">YAML</a><br>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_06_Carte_VOC_Chambre/L6C1_Carte_VOC_CHAMBRE.md">L6C1_Carte_VOC_CHAMBRE (doc)</a> &nbsp; ⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_06_Carte_VOC_Chambre/L6C1_Carte_VOC_CHAMBRE.yaml">YAML</a><br>
</blockquote>
</details>

<details>
<summary>📄 <b>Page</b> - 6 pop-up(s)</summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.yaml">YAML Page</a>


<details>
<summary>💬 Pop-up <code>#spm25</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.pm2_5_salon_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#scov</code> - 3 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.qualite_air_salon_ikea_voc_index</code> - <i>Natif HA</i></li>
<li><code>sensor.tcov_salon_ppb</code> - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_salon_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>
<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : ce pop-up "Salon COV" contenait à tort une entité PM2.5
Bureau et un tCOV Bureau - incohérent avec son propre nom et la logique du dashboard
(un pop-up COV d'une pièce ne montre pas le PM2.5 d'une autre pièce). Recomposé avec les
3 entités COV/tCOV réelles du Salon (native + TPL + SEN), vérifiées dans les fichiers sources.
</blockquote>

<details>
<summary>💬 Pop-up <code>#bpm25</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.pm2_5_bureau_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#bcov</code> - 3 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.qualite_air_bureau_ikea_voc_index</code> - <i>Natif HA</i></li>
<li><code>sensor.tcov_bureau_ppb</code> - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_bureau_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>
<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : ce pop-up "Bureau COV" contenait à tort une entité PM2.5
Chambre et un tCOV Chambre - même erreur de croisement qu'au pop-up #scov. Recomposé avec
les 3 entités COV/tCOV réelles du Bureau.
</blockquote>

<details>
<summary>💬 Pop-up <code>#cpm25</code> - 1 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.pm2_5_chambre_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary>💬 Pop-up <code>#ccov</code> - 3 entité(s)</summary>
<blockquote><ul>
<li><code>sensor.qualite_air_chambre_ikea_voc_index</code> - <i>Natif HA</i></li>
<li><code>sensor.tcov_chambre_ppb</code> - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_chambre_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>
<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : ce pop-up "Chambre COV" n'avait qu'1 entité alors que les
pop-up COV des autres pièces en ont 3 (native + TPL + SEN) - complété par cohérence avec
#scov/#bcov, en s'appuyant sur les mêmes 3 fichiers sources déjà vérifiés.
</blockquote>


<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><code>AQ_01_air_quality.yaml</code> - 6 entité(s) - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.pm2_5_bureau_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.pm2_5_chambre_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.pm2_5_salon_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_bureau_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_chambre_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_salon_moy_24h</code> - <a href="sensors/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
</ul></blockquote>
</details>

<details>
<summary><code>AQ_01_air_quality.yaml</code> - 3 entité(s) - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></summary>
<blockquote><ul>
<li><code>sensor.tcov_bureau_ppb</code> - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_chambre_ppb</code> - <a href="templates/Air_Quality/AQ_01_air_quality.yaml">voir fichier</a></li>
<li><code>sensor.tcov_salon_ppb</code></li>
</ul></blockquote>
</details>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>sensor.qualite_air_bureau_ikea_pm25</code></li>
<li><code>sensor.qualite_air_chambre_ikea_pm25</code></li>
<li><code>sensor.qualite_air_salon_ikea_pm25</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L6C2 - POLLUTION & POLLEN</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~19 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_01_Vignette/L6C2_Vignette_POLLUTION_POLLEN.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_01_Vignette/L6C2_Vignette_POLLUTION_POLLEN.yaml">YAML Vignette</a>

<details>
<summary><b>📂 Fichiers sources</b> <i>- ajouté 2026-07-19, résumé Air/Pollen coloré</i></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (2)</i></summary>
<blockquote><ul>
<li><code>sensor.qualite_globale_vence</code> - déjà listé dans "Fichiers sources" de la Page</li>
<li><code>sensor.qualite_globale_pollen_vence</code> - déjà listé dans "Fichiers sources" de la Page</li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_02_Page/L6C2_Page_POLLUTION_POLLEN.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_02_Page/L6C2_Page_POLLUTION_POLLEN.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (19)</i></summary>
<blockquote><ul>
<li><code>sensor.concentration_ambroisie_vence</code></li>
<li><code>sensor.concentration_armoise_vence</code></li>
<li><code>sensor.concentration_aulne_vence</code></li>
<li><code>sensor.concentration_bouleau_vence</code></li>
<li><code>sensor.concentration_gramine_vence</code></li>
<li><code>sensor.concentration_olivier_vence</code></li>
<li><code>sensor.dioxyde_d_azote_vence</code></li>
<li><code>sensor.dioxyde_de_soufre_vence</code></li>
<li><code>sensor.niveau_ambroisie_vence</code></li>
<li><code>sensor.niveau_armoise_vence</code></li>
<li><code>sensor.niveau_aulne_vence</code></li>
<li><code>sensor.niveau_bouleau_vence</code></li>
<li><code>sensor.niveau_gramine_vence</code></li>
<li><code>sensor.niveau_olivier_vence</code></li>
<li><code>sensor.ozone_vence</code></li>
<li><code>sensor.pm10_vence</code></li>
<li><code>sensor.pm25_vence</code></li>
<li><code>sensor.qualite_globale_pollen_vence</code></li>
<li><code>sensor.qualite_globale_vence</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>L6C3 - VIGILANCE EAU</b> &nbsp;|&nbsp; 1 page(s) &nbsp;|&nbsp; ~3 entités</summary>
<blockquote>

<details>
<summary>🖼️ <b>Vignette</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C3_VIGIEAU/L6C3_VIGIEAU_01_Vignette/L6C3_Vignette_VIGIEAU.md">Doc Vignette</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C3_VIGIEAU/L6C3_VIGIEAU_01_Vignette/L6C3_Vignette_VIGIEAU.yaml">YAML Vignette</a>

<details>
<summary><b>📂 Fichiers sources</b> <i>- ajouté 2026-07-19, icône/texte niveau alerte</i></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (1)</i></summary>
<blockquote><ul>
<li><code>sensor.alert_level_in_vence</code> - déjà listé dans "Fichiers sources" de la Page</li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>📄 <b>Page</b></summary>
<blockquote>
📄 <a href="docs/02_docs_dashboard/02_dashboard_docs_MD/L6C3_VIGIEAU/L6C3_VIGIEAU_02_Page/L6C3_Page_VIGIEAU.md">Doc Page</a><br>
⚙️ <a href="docs/02_docs_dashboard/02_dashboard_docs_YAML/L6C3_VIGIEAU/L6C3_VIGIEAU_02_Page/L6C3_Page_VIGIEAU.yaml">YAML Page</a>



<details>
<summary><b>📂 Fichiers sources</b></summary>
<blockquote>

<details>
<summary><i>Entités natives HA / intégrations externes (3)</i></summary>
<blockquote><ul>
<li><code>sensor.alert_level_in_vence</code></li>
<li><code>sensor.alert_level_in_vence_numeric</code></li>
<li><code>this.entity_id</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

*Dernière mise à jour : 2026-07-19 (audit entites L1C1-L6C3, voir historique en tete de fichier)*
---

## ⚙️ 03 - AUTOMATIONS (54 automations)

*Chemins relatifs depuis `docs_automations/`*

<details>
<summary><b>GLOBAL_INDEX_AUTOMATIONS.md</b> &nbsp;|&nbsp; Index généré des automations (alias, id prod, id local, entity HA, fiche, YAML) - local, non poussé en prod</summary>
<blockquote>
📄 <a href="docs/03_docs_automations/GLOBAL_INDEX_AUTOMATIONS.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_automations/Gen_GLOBAL_INDEX_automations.py">Générateur</a> (régénéré à chaque /histo, ne pas modifier à la main)
</blockquote>
</details>

**11 catégories · 52 automations · 53 entrées dans l'index**

<details>
<summary>📋 <b>Table des matières</b></summary>
<blockquote>
<b>🔧 Backup Git</b> (7 automations)<br>
<b>🌤️ Météo</b> (5 automations)<br>
<b>🌡️ P1 - Clim & Chauffage</b> (10 automations)<br>
<b>🍳 P1 - Cuisine</b> (2 automations)<br>
<b>🚿 P1 - Salle de Bain</b> (9 automations)<br>
<b>🔌 P2 - Prises</b> (3 automations)<br>
<b>💡 P3 - Éclairage</b> (7 automations)<br>
<b>🏠 Stores</b> (2 automations)<br>
<b>⚡ Énergie</b> (2 automations)<br>
<b>🖥️ Système</b> (6 automations)<br>
<b>🍓 Raspberry Pi4 (archivé)</b> (1 automations)<br>
</blockquote>
</details>

---

<details>
<summary><b>🔧 Backup Git</b> &nbsp;|&nbsp; 7 automation(s) &nbsp;|&nbsp; <i>Sauvegardes automatiques de la config vers GitHub</i></summary>
<blockquote>

<details>
<summary>✅ <b>[00-Backup] Alerte si KO 15 min</b></summary>
<blockquote>
<i>Notification si le backup reste en KO pendant 15 minutes</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/Git_alerte_ko/Git_alerte_ko.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/00_Backup_alerte_si_ko_15_min/00_Backup_alerte_si_ko_15_min.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.backup_github_status</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>[01-Backup] Git hourly H+10</b></summary>
<blockquote>
<i>Push Git + backup natif HA toutes les heures à H+10</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/Git_hourly/Git_hourly.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/01_Backup_git_hourly_h_10/01_Backup_git_hourly_h_10.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time_pattern`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>[02-Backup] Git daily (03:00)</b></summary>
<blockquote>
<i>Backup natif HA + push Git quotidien à 03h00</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/02_Backup_git_daily_03_00/02_Backup_git_daily_03_00.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/02_Backup_git_daily_03_00/02_Backup_git_daily_03_00.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>[03-Backup] Git weekly (dim 01:30)</b></summary>
<blockquote>
<i>Backup natif HA + push + tag weekly chaque dimanche à 01:30</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/Git_weekly/Git_weekly.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/03_Backup_git_weekly_dim_01_30/03_Backup_git_weekly_dim_01_30.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>[04-Backup] Git push manuel</b></summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/04_Backup_git_push_manuel/04_Backup_git_push_manuel.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/04_Backup_git_push_manuel/04_Backup_git_push_manuel.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>input_button.git_push_manuel</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>[05-Backup] Git push weekly manuel</b></summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/05_Backup_git_push_weekly_manuel/05_Backup_git_push_weekly_manuel.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/05_Backup_git_push_weekly_manuel/05_Backup_git_push_weekly_manuel.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>input_button.git_push_weekly_manuel</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Git au démarrage</b></summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Backup_ha_GitHub/Git_au_demarrage/Git_au_demarrage.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Backup_ha_GitHub/Git_push_au_demarrage_ha/Git_push_au_demarrage_ha.yaml">YAML source</a><br>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🌤️ Météo</b> &nbsp;|&nbsp; 5 automation(s) &nbsp;|&nbsp; <i>Alertes Météo France, foudre, tendances thermiques</i></summary>
<blockquote>

<details>
<summary>✅ <b>Alerte Météo France actualisation des "CARTES</b></summary>
<blockquote>
<i>Force la mise à jour des images d''alerte Météo France au démarrage,  aux</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Meteo/Alerte_meteo_cartes/Alerte_meteo_cartes.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Meteo/Alerte_meteo_france_actualisation_des_cartes/Alerte_meteo_france_actualisation_des_cartes.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant` · ⏰`time` · ⏰`time_pattern`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.meteo_france_alertes_image_today</code></li>
<li><code>sensor.meteo_france_alertes_image_tomorrow</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Update previous temperature</b></summary>
<blockquote>
<i>Enregistre la température toutes les 30 minutes pour calculer la tendance.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Meteo/Update_prev_temperature/Update_prev_temperature.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Meteo/Update_previous_temperature/Update_previous_temperature.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time_pattern`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>input_number.th_balcon_nord_temperature_previous</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Update previous humidity</b></summary>
<blockquote>
<i>Enregistre l'humidité toutes les 30 minutes pour calculer la tendance.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Meteo/Update_prev_humidity/Update_prev_humidity.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Meteo/Update_previous_humidity/Update_previous_humidity.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time_pattern`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>input_number.th_balcon_nord_humidity_previous</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Notification de la foudre</b></summary>
<blockquote>
<i>Alerte sur Poco X7 Pro avec distance, ville ou direction et décompte</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Meteo/Notif_foudre/Notif_foudre.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Meteo/Notification_de_la_foudre/Notification_de_la_foudre.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.maison_lightning_counter</code></li>
<li><code>sensor.blitzortung_lightning_localisation</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Mettre à jour le temps du dernier impact de foudre</b></summary>
<blockquote>
<i>Met à jour le temps du dernier impact de foudre lorsque le capteur</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Meteo/Maj_temps_foudre/Maj_temps_foudre.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Meteo/Mettre_a_jour_le_temps_du_dernier_impact_de_foudre/Mettre_a_jour_le_temps_du_dernier_impact_de_foudre.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.maison_lightning_counter</code></li>
<li><code>input_datetime.dernier_eclair</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🌡️ P1 - Clim & Chauffage</b> &nbsp;|&nbsp; 10 automation(s) &nbsp;|&nbsp; <i>Logique de climatisation, notifications, gardien éco</i></summary>
<blockquote>

<details>
<summary>✅ <b>(A - 0) 2026-01-11 AUTOMATISATION CLIM JOUR (07H30 <-> 21H00)</b></summary>
<blockquote>
<i>Pilotage clims jour avec boucle de relance et notification ciblée fenêtres</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00/A_0_2026_01_11_automatisation_clim_jour_07h30_21h00.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant` · ⏰`time` · 🔄`state`<br>
<br><details>
<summary>🔌 Entités (14) <i>- corrigé 2026-07-19, triggers réels du fichier</i></summary>
<blockquote><ul>
<li><code>sensor.mamour_network_type</code></li>
<li><code>sensor.eric_network_type</code></li>
<li><code>switch.clim_salon_nous</code></li>
<li><code>switch.clim_bureau_nous</code></li>
<li><code>switch.clim_chambre_nous</code></li>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_cuisine_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_chambre_sonoff_contact</code></li>
<li><code>sensor.groupe</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
<li><code>sensor.mode_ete_hiver</code></li>
<li><code>sensor.temperature_confort_jour</code></li>
</ul></blockquote>
<blockquote>
⚙️ Logique clim (climate.*, input_boolean.*_arret_securise_en_cours) déléguée au
<a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/P1_Master_gestion_clim/P1_Master_gestion_clim.yaml">script P1_Master_gestion_clim.yaml</a> -
ces entités ne sont pas dans l'automation elle-même, retirées de la liste ci-dessus.
</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(B - 0) 2026-01-11 AUTOMATISATION CLIM NUIT (21H00 <-> 07H30)</b></summary>
<blockquote>
<i>Pilotage clims nuit avec boucle de relance et notification ciblée fenêtres</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/B_0_2026_01_11_automatisation_clim_nuit_21h00_07h30/B_0_2026_01_11_automatisation_clim_nuit_21h00_07h30.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/B_0_2026_01_11_automatisation_clim_nuit_21h00_07h30/B_0_2026_01_11_automatisation_clim_nuit_21h00_07h30.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant` · ⏰`time` · 🔄`state`<br>
<br><details>
<summary>🔌 Entités (14) <i>- corrigé 2026-07-19, triggers réels du fichier</i></summary>
<blockquote><ul>
<li><code>sensor.mamour_network_type</code></li>
<li><code>sensor.eric_network_type</code></li>
<li><code>switch.clim_salon_nous</code></li>
<li><code>switch.clim_bureau_nous</code></li>
<li><code>switch.clim_chambre_nous</code></li>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_cuisine_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_chambre_sonoff_contact</code></li>
<li><code>sensor.groupe</code></li>
<li><code>sensor.th_balcon_nord_temperature</code></li>
<li><code>sensor.mode_ete_hiver</code></li>
<li><code>sensor.temperature_confort_nuit</code></li>
</ul></blockquote>
<blockquote>
⚙️ Logique clim (climate.*, input_boolean.*_arret_securise_en_cours) déléguée au
<a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/P1_Master_gestion_clim/P1_Master_gestion_clim.yaml">script P1_Master_gestion_clim.yaml</a> -
ces entités ne sont pas dans l'automation elle-même, retirées de la liste ci-dessus.
</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(D) Notification température Up ou Down de (7h30 -> 21h00)</b></summary>
<blockquote>
<i>Envoie le message personnalisé de clim si le texte change, OU au réveil</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/C_notification_temperature_up_ou_down_7h30_21h00/C_notification_temperature_up_ou_down_7h30_21h00.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/C_notification_temperature_up_ou_down_7h30_21h00/C_notification_temperature_up_ou_down_7h30_21h00.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state` · ⏰`time`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature</code> - <i>Natif HA (SONOFF/Z2M, corrigé 2026-07-19 - pas produit par M_04, qui ne produit que les *_trend)</i></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(E) Notification température Up ou Down de (21h00 -> 7h30)</b></summary>
<blockquote>
<i>Envoie le message personnalisé de clim si le texte change, OU au début</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/D_notification_temperature_up_ou_down_21h00_7h30/D_notification_temperature_up_ou_down_21h00_7h30.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/D_notification_temperature_up_ou_down_21h00_7h30/D_notification_temperature_up_ou_down_21h00_7h30.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state` · ⏰`time`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature</code> - <i>Natif HA (SONOFF/Z2M, corrigé 2026-07-19 - pas produit par M_04, qui ne produit que les *_trend)</i></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(F) (CLIM) Notification de fermeture des fenêtres</b></summary>
<blockquote>
<i>Envoie une notification lorsqu'une fenêtre est fermée.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/E_clim_notification_de_fermeture_des_fenetres/E_clim_notification_de_fermeture_des_fenetres.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/E_clim_notification_de_fermeture_des_fenetres/E_clim_notification_de_fermeture_des_fenetres.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>(G) (CLIM) Automatisation Arrêt Clim Notification</b></summary>
<blockquote>
<i>Notification quand une clim est coupée manuellement, seulement si</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/F_clim_automatisation_arret_clim_notification/F_clim_automatisation_arret_clim_notification.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/F_clim_automatisation_arret_clim_notification/F_clim_automatisation_arret_clim_notification.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (7)</summary>
<blockquote><ul>
<li><code>switch.clim_salon_nous</code></li>
<li><code>switch.clim_bureau_nous</code></li>
<li><code>switch.clim_chambre_nous</code></li>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_cuisine_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>binary_sensor.contact_fenetre_chambre_sonoff_contact</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(H) (CLIM) Notification de changement de mode Été/Fan/Hiver</b></summary>
<blockquote>
<i>Notification lorsque le mode change entre Été, Ventilateur ou Hiver</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/G_clim_notification_de_changement_de_mode_ete_fan_hiver/G_clim_notification_de_changement_de_mode_ete_fan_hiver.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/G_clim_notification_de_changement_de_mode_ete_fan_hiver/G_clim_notification_de_changement_de_mode_ete_fan_hiver.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.mode_ete_hiver</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(P) (CLIM) Track_Clim journal des consignes</b></summary>
<blockquote>
<i>Journal des consignes de la clim (par pièce : T réel, groupe, CNC, CT, CAD, CRE) écrit dans notifs/Track_Clim.txt</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/P_Track_Clim_journal_des_consignes/P_Track_Clim_journal_des_consignes.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/P_Track_Clim_journal_des_consignes/P_Track_Clim_journal_des_consignes.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`time_pattern`, `state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.groupe</code></li>
<li><code>notify.track_clim</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(I) (CLIM DEBUG) Force Mode Correct & Sécurité</b></summary>
<blockquote>
<i>WATCHDOG :   1. FORCE OFF si tentative d''allumage alors que Prise</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/H_clim_debug_force_mode_correct_securite/H_clim_debug_force_mode_correct_securite.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/H_clim_debug_force_mode_correct_securite/H_clim_debug_force_mode_correct_securite.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.mode_ete_hiver</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>(J) Synchro & Notif Clim si Prise Coupée</b></summary>
<blockquote>
<i>Met à jour l''état du thermostat et notifie proprement si la prise</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/I_synchro_notif_clim_si_prise_coupee/I_synchro_notif_clim_si_prise_coupee.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/I_synchro_notif_clim_si_prise_coupee/I_synchro_notif_clim_si_prise_coupee.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>(K) (DEBUG) Notifier les changements de message clim (Mobile)</b></summary>
<blockquote>
<i>Surveille et notifie les changements d'état du message personnalisé.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_01_Clim_chauffage/XX_J_debug_notifier_les_changements_de_message_clim_mobile/J_debug_notifier_les_changements_de_message_clim_mobile.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_01_Clim_chauffage/XX_J_debug_notifier_les_changements_de_message_clim_mobile/J_debug_notifier_les_changements_de_message_clim_mobile.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>sensor.message_clim_personnalise_7h30_21h00</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🍳 P1 - Cuisine</b> &nbsp;|&nbsp; 2 automation(s) &nbsp;|&nbsp; <i>Chauffage bain d'huile cuisine (plannings semaine/vacances)</i></summary>
<blockquote>

<details>
<summary>✅ <b>A - Chauffage Cuisine (entre 4h45 & 7h LMMJ ou 5:45h & 8h VSD avec T° 19,9°</b></summary>
<blockquote>
<i>Allume ou éteint le chauffage selon la température (19,9° <-> 20.5°)  aux</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_02_Cuisine/A_chauffage_cuisine/A_chauffage_cuisine.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_02_Cuisine/A_chauffage_cuisine_entre_4h45_7h_lmmj_ou_5_45h_8h_vsd_avec_t_19_9/A_chauffage_cuisine_entre_4h45_7h_lmmj_ou_5_45h_8h_vsd_avec_t_19_9.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time` · 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>person.eric</code></li>
<li><code>person.mamour</code></li>
<li><code>climate.radiateur_cuisine</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>B - Chauffage Cuisine Vacances</b></summary>
<blockquote>
<i>Allume ou éteint le chauffage selon la température entre 6h00 et 8h30  pendant</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_02_Cuisine/B_chauffage_cuisine_vacances/B_chauffage_cuisine_vacances.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_02_Cuisine/B_chauffage_cuisine_vacances/B_chauffage_cuisine_vacances.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time` · 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>sensor.th_cuisine_temperature</code></li>
<li><code>person.mamour</code></li>
<li><code>person.eric</code></li>
<li><code>climate.radiateur_cuisine</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🚿 P1 - Salle de Bain</b> &nbsp;|&nbsp; 9 automation(s) &nbsp;|&nbsp; <i>Soufflant SDB version finale 2026/2027 (routage + bouton Rodret) + gestion intelligente + watchdog soufflant + minuterie sèche-serviettes</i></summary>
<blockquote>

<details>
<summary>✅ <b>A - 2026/02/01 - SALLE DE BAIN - GESTION INTELLIGENTE SOUFFLANT</b></summary>
<blockquote>
<i>Cycle complet : Démarrage, Régulation, et Auto-off 60 min avec refroidissement</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/Z_soufflant_SDB_gestion_intelligente/Z_soufflant_SDB_gestion_intelligente.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/Z_2026_02_01_salle_de_bain_gestion_intelligente_soufflant/Z_2026_02_01_salle_de_bain_gestion_intelligente_soufflant.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state` · 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (6)</summary>
<blockquote><ul>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>switch.prise_soufflant_salle_de_bain_nous</code></li>
<li><code>remote.soufflant_sdb</code></li>
<li><code>input_select.etat_resistance_soufflant_sdb</code></li>
<li><code>climate.soufflant_salle_de_bain</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>C - SALLE DE BAIN : WATCHDOG SÉCURITÉ SOUFFLANT</b></summary>
<blockquote>
<i>Reset physique si T > 25°C, uniquement si la prise est alimentée</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/C_watchdog_soufflant_SDB/C_watchdog_soufflant_SDB.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/C_salle_de_bain_watchdog_securite_soufflant/C_salle_de_bain_watchdog_securite_soufflant.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>sensor.th_salle_de_bain_temperature</code></li>
<li><code>switch.prise_soufflant_salle_de_bain_nous</code></li>
<li><code>input_boolean.inter_soufflant_salle_de_bain</code></li>
<li><code>remote.soufflant_sdb</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>F - Minuterie Sèche Serviettes Salle de Bain (Timer Absolu 2h)</b> (ex E puis G)</summary>
<blockquote>
<i>Timer de 2h après détection de chauffe. Sécurité anti-redémarrage incluse.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/F_minuterie_seche_serviettes/F_minuterie_seche_serviettes.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/F_minuterie_seche_serviettes_salle_de_bain_timer_absolu_2h/F_minuterie_seche_serviettes_salle_de_bain_timer_absolu_2h.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_power</code></li>
<li><code>switch.prise_seche_serviette_salle_de_bain_nous</code></li>
</ul></blockquote>
</details>

<details>
<summary>✅ <b>B - 2026/09/28 - SDB SOUFFLANT : ROUTAGE (INTERRUPTEUR VERS SEQUENCES)</b></summary>
<blockquote>
<i>Entree unique du soufflant SDB : l'interrupteur virtuel declenche le demarrage ou l'arret. Verrou de 30 s tenu par les scripts.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/B_soufflant_SDB_routage/B_soufflant_SDB_routage.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/B_soufflant_SDB_routage/B_soufflant_SDB_routage.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>script.sdb_soufflant_demarrer</code></li>
<li><code>script.sdb_soufflant_arreter</code></li>
</ul></blockquote>
</details>

<details>
<summary>✅ <b>D - SDB - SOUFFLANT - DECOMPTE 60 MIN (timer)</b></summary>
<blockquote>
<i>Lance le timer 60 mn à la mise en marche réelle, l'annule à l'arrêt, coupe l'interrupteur à la fin d'un timer (non testé).</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/D_SDB_soufflant_decompte_60min/D_SDB_soufflant_decompte_60min.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/D_SDB_soufflant_decompte_60min_timer/D_SDB_soufflant_decompte_60min_timer.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`, ⏱`timer.finished`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>timer.soufflant_sdb_60mn</code></li>
<li><code>timer.soufflant_sdb_10mn</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>E - SDB - SOUFFLANT - RATTRAPAGE AU DEMARRAGE DE HA (timer 10 min)</b></summary>
<blockquote>
<i>30 s après le démarrage de HA : lève le verrou, lance le 10 mn si soufflant en marche sans timer actif (non testé).</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/E_SDB_soufflant_rattrapage_demarrage_ha/E_SDB_soufflant_rattrapage_demarrage_ha.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/E_SDB_soufflant_rattrapage_demarrage_ha_timer/E_SDB_soufflant_rattrapage_demarrage_ha_timer.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>input_boolean.verrou_soufflant_salle_de_bain</code></li>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>timer.soufflant_sdb_60mn</code></li>
<li><code>timer.soufflant_sdb_10mn</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>G - SDB - SECHE-SERVIETTES - DECOMPTE 2 H (timer)</b></summary>
<blockquote>
<i>Puissance > 50 W lance le timer 2 h ; fin de timer : coupure, notification, veille. Doublon temporaire avec G (non testé).</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/G_SDB_seche_serviettes_decompte_2h/G_SDB_seche_serviettes_decompte_2h.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/G_SDB_seche_serviettes_decompte_2h_timer/G_SDB_seche_serviettes_decompte_2h_timer.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📊`numeric_state`, 🔄`state`, ⏱`timer.finished`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>sensor.prise_seche_serviette_salle_de_bain_nous_power</code></li>
<li><code>switch.prise_seche_serviette_salle_de_bain_nous</code></li>
<li><code>timer.seche_serviettes_sdb_2h</code></li>
<li><code>timer.seche_serviettes_sdb_10mn</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>H - SDB - SECHE-SERVIETTES - RATTRAPAGE AU DEMARRAGE DE HA (timer 10 min)</b></summary>
<blockquote>
<i>30 s après le démarrage de HA : lance le 10 mn si la prise est en marche sans timer actif (non testé).</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/H_SDB_seche_serviettes_rattrapage_demarrage_ha/H_SDB_seche_serviettes_rattrapage_demarrage_ha.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/H_SDB_seche_serviettes_rattrapage_demarrage_ha_timer/H_SDB_seche_serviettes_rattrapage_demarrage_ha_timer.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>switch.prise_seche_serviette_salle_de_bain_nous</code></li>
<li><code>timer.seche_serviettes_sdb_2h</code></li>
<li><code>timer.seche_serviettes_sdb_10mn</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>A - 2026/09/28 - SDB SOUFFLANT : BOUTON IKEA RODRET (MQTT)</b></summary>
<blockquote>
<i>Le bouton IKEA Rodret SDB pilote l'interrupteur virtuel. Topic : zigbee2mqtt2/Inter Soufflant Salle de Bain (IKEA RODRET)/action</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/A_soufflant_SDB_bouton_rodret/A_soufflant_SDB_bouton_rodret.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P1_03_Chauffage_salle_de_bain/A_soufflant_SDB_bouton_rodret/A_soufflant_SDB_bouton_rodret.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>switch.inter_soufflant_salle_de_bain</code></li>
<li><code>input_boolean.inter_soufflant_salle_de_bain</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🔌 P2 - Prises</b> &nbsp;|&nbsp; 3 automation(s) &nbsp;|&nbsp; <i>Gestion PC bureau, TV chambre, éco prises dynamique</i></summary>
<blockquote>

<details>
<summary>✅ <b>Eco. PRISES DINAMIQUE -> By-Présence/Groupe</b></summary>
<blockquote>
<i>Pilotage des 7 prises en fonction du groupe de présence (G1 à G4).</i><br>
<i>Correctif + spy 2026-09-23 : liste lue via | from_json ; sensor.eco_prises_spy (groupe + états + écarts).</i><br>
<i>Correctif 2026-11-17 : filtre contre les transitions vers unavailable (rechargement des templates), garde de disponibilite sur sensor.eco_prises_spy.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P2_eCO_prises/eCO_prises_dynamique/eCO_prises_dynamique.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P2_eCO_prises/eCO_prises_dynamique_by_presence_groupe/eCO_prises_dynamique_by_presence_groupe.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state` · 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (8) <i>- corrigé 2026-07-19, liste réelle depuis P2_eCO_prises_config.yaml</i></summary>
<blockquote><ul>
<li><code>sensor.groupe</code></li>
<li><code>switch.prise_horloge_ikea</code></li>
<li><code>light.hue_smart_eco_salon</code></li>
<li><code>light.hue_smart_eco_tv_salon</code></li>
<li><code>light.hue_smart_eco_pc_bureau</code></li>
<li><code>switch.ecran_p_c_3_play_hue</code></li>
<li><code>light.hue_smart_eco_tv_chambre</code></li>
<li><code>switch.prise_tete_de_lit_chambre</code></li>
</ul></blockquote>
<blockquote>
⚠️ Retiré : <code>sensor.prise_bureau_pc_ikea_power</code> (fictif, absent de la config) et
<code>switch.prise_tv_salon_ikea</code> (mauvais domaine/nom - c'est <code>light.hue_smart_eco_tv_salon</code>).
Ajouté : <code>light.hue_smart_eco_tv_chambre</code> (absent de la liste précédente).
</blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Gestion PC bureau : Scène de Fin + Notif</b></summary>
<blockquote>
<i>Veille confirmée (< 70W, 12 min + filet 15 min) : coupe l'éclairage éco PC et notifie. Prise ON pour le suivi conso.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P2_eCO_prises/Gestion_pc_bureau/Gestion_pc_bureau.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P2_eCO_prises/Gestion_pc_bureau_scene_de_fin_notif/Gestion_pc_bureau_scene_de_fin_notif.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt` · 🔄`state` · ⏰`time_pattern`<br>
<br><details>
<summary>🔌 Entités (4)</summary>
<blockquote><ul>
<li><code>sensor.prise_bureau_pc_ikea_power</code></li>
<li><code>binary_sensor.veille_pc_bureau</code></li>
<li><code>light.hue_smart_eco_pc_bureau</code></li>
<li><code>sensor.eco_prises_spy_pc_tv</code> <i>(spy contrôle)</i></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Gestion TV Chambre : Scène de Fin + Notif</b></summary>
<blockquote>
<i>Veille confirmée (< 40W, 12 min + filet 15 min) : coupe l'éclairage éco TV et notifie. Prise de mesure ON pour le suivi conso.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P2_eCO_prises/Gestion_tv_chambre/Gestion_tv_chambre.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P2_eCO_prises/Gestion_tv_chambre_scene_de_fin_notif/Gestion_tv_chambre_scene_de_fin_notif.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt` · 🔄`state` · ⏰`time_pattern`<br>
<br><details>
<summary>🔌 Entités (5)</summary>
<blockquote><ul>
<li><code>sensor.prise_tv_chambre_nous_power</code></li>
<li><code>binary_sensor.veille_tv_chambre</code></li>
<li><code>light.hue_smart_eco_tv_chambre</code></li>
<li><code>switch.prise_tv_chambre_nous</code></li>
<li><code>sensor.eco_prises_spy_pc_tv</code> <i>(spy contrôle)</i></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>💡 P3 - Éclairage</b> &nbsp;|&nbsp; 7 automation(s) &nbsp;|&nbsp; <i>Boutons IKEA salon, bureau (Rodret/Somrig), watchdogs lampes</i></summary>
<blockquote>

<details>
<summary>✅ <b>P3_Allumage Lumière Entrée</b></summary>
<blockquote>
<i>Gestion de l''éclairage de l''entrée basée sur les transitions des</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P3_Eclairage/Allumage_lumiere_entree/Allumage_lumiere_entree.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P3_Eclairage/P3_Entree_allumage_lumiere/P3_Entree_allumage_lumiere.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>sensor.groupe</code></li>
<li><code>sun.sun</code></li>
<li><code>light.entree</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>[P3-SALON] BOUTON IKEA INTER SALON (4) - ON/OFF LIGHT.SALON</b></summary>
<blockquote>
<i>Pilotage de light.salon via le bouton IKEA 4 touches Salon. Topic</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Bouton_virtuel/Bouton_inter_ikea_4/Bouton_inter_ikea_4.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Bouton_virtuel/P3_Salon_bouton_ikea_inter_salon/P3_Salon_bouton_ikea_inter_salon.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>light.salon</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>[P3-SALON] BOUTON IKEA SOMRIG - TOUT MESSAGE = ON/OFF</b></summary>
<blockquote>
<i>Pilotage simplifié : n''importe quel appui sur le bouton 1 (simple,</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Bouton_virtuel/Bouton_inter_somrig/Bouton_inter_somrig.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Bouton_virtuel/P3_Salon_bouton_ikea_somrig/P3_Salon_bouton_ikea_somrig.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>light.salon</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>P3_BUREAU - BOUTON RODRET TOGGLE BLANCHES</b></summary>
<blockquote>
<i>Alterne l'allumage des 2 lampes blanches via MQTT (Mode Fainéant)</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P3_Eclairage/P3_Bureau_bouton_rodret_toggle_blanches/P3_Bureau_bouton_rodret_toggle_blanches.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P3_Eclairage/P3_Bureau_bouton_rodret_toggle_blanches/P3_Bureau_bouton_rodret_toggle_blanches.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📡`mqtt`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>light.hue_white_lamp_bureau_1</code></li>
<li><code>light.hue_white_lamp_bureau_2</code></li>
<li><code>sensor.bureau_etat</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>BUREAU - WATCHDOG SYNCHRONISATION LAMPES BLANCHES</b></summary>
<blockquote>
<i>Assure que les deux lampes de bureau (1 et 2) sont synchronisées si</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P3_Eclairage/P3_Bureau_watchdog_synchronisation_lampes_blanches/P3_Bureau_watchdog_synchronisation_lampes_blanches.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P3_Eclairage/P3_Bureau_watchdog_synchronisation_lampes_blanches/P3_Bureau_watchdog_synchronisation_lampes_blanches.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>light.hue_white_lamp_bureau_1</code></li>
<li><code>light.hue_white_lamp_bureau_2</code></li>
<li><code>sensor.bureau_etat</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Bureau - Forcer Play ON si PC tourne</b></summary>
<blockquote>
<i>Rallume les Hue Play si elles sont éteintes manuellement alors que</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P3_Eclairage/Bureau_forcer_play_on/Bureau_forcer_play_on.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P3_Eclairage/P3_Bureau_forcer_play_on_si_pc_tourne/P3_Bureau_forcer_play_on_si_pc_tourne.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>binary_sensor.moniteur_pc</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>BUREAU_ACTIVATION_ECRAN_SYNCHRO</b></summary>
<blockquote>
<i>Synchronise l'état de l'écran avec l'activité du PC bureau.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P3_Eclairage/Bureau_activation_ecran_synchro/Bureau_activation_ecran_synchro.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P3_Eclairage/P3_Bureau_activation_ecran_synchro/P3_Bureau_activation_ecran_synchro.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🔄`state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>binary_sensor.moniteur_pc</code></li>
<li><code>switch.ecran_p_c_3_play_hue</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🏠 Stores</b> &nbsp;|&nbsp; 2 automation(s) &nbsp;|&nbsp; <i>Volets motorisés salon et bureau (automatiques)</i></summary>
<blockquote>

<details>
<summary>✅ <b>Gestion Simple du Store Salon (Matin/Soir)</b></summary>
<blockquote>
<i>Ouvre le store au lever du soleil (pas avant 6h30) et le ferme au coucher.</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Gestion_des_stores/Gestion_store_salon/Gestion_store_salon.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Gestion_des_stores/Gestion_simple_du_store_salon_matin_soir/Gestion_simple_du_store_salon_matin_soir.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time` · ☀️`sun`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>binary_sensor.contact_fenetre_salon_sonoff_contact</code></li>
<li><code>sun.sun</code></li>
<li><code>cover.store_salon</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>Gestion Optimisée du Store Bureau</b></summary>
<blockquote>
<i>Priorité Sommeil et Anti-Reflet. Sécurité : Bloque tout mouvement</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Gestion_des_stores/Gestion_store_bureau/Gestion_store_bureau.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Gestion_des_stores/Gestion_optimisee_du_store_bureau/Gestion_optimisee_du_store_bureau.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time` · 🔄`state` · ☀️`sun`<br>
<br><details>
<summary>🔌 Entités (3)</summary>
<blockquote><ul>
<li><code>sensor.th_balcon_nord_temperature</code> - <i>Natif HA (SONOFF/Z2M, corrigé 2026-07-19 - pas produit par M_04, qui ne produit que les *_trend)</i></li>
<li><code>binary_sensor.contact_fenetre_bureau_sonoff_contact</code></li>
<li><code>cover.store_bureau</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>⚡ Énergie</b> &nbsp;|&nbsp; 2 automation(s) &nbsp;|&nbsp; <i>Basculement HP/HC, surveillance gros électro, écarts Linky</i></summary>
<blockquote>

<details>
<summary>✅ <b>AUTO. ENERGIE. Basculement Tarif HC/HP - Genelec Appart</b></summary>
<blockquote>
<i>Bascule le tarif des 4 UM Genelec Appart HP/HC aux heures de transition</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Tarif_hc_hp/Auto_energie_basculement_tarif_hc_hp_genelec_appart/Auto_energie_basculement_tarif_hc_hp_genelec_appart.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Tarif_hc_hp/Auto_energie_basculement_tarif_hc_hp_genelec_appart/Auto_energie_basculement_tarif_hc_hp_genelec_appart.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>Log Écart Linky vs Nodon</b></summary>
<blockquote>
<i>Enregistre l'écart à 23:59 pile</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P0_Energie/Log_ecart_linky_vs_nodon/Log_ecart_linky_vs_nodon.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Log_ecart_linky_vs_nodon/Log_ecart_linky_vs_nodon.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>
<br><details>
<summary>🔌 Entités (1)</summary>
<blockquote><ul>
<li><code>notify.log_ecart_energie</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<details>
<summary><b>🖥️ Système</b> &nbsp;|&nbsp; 6 automation(s) &nbsp;|&nbsp; <i>DB MariaDB, VS Code éco, GitHub releases, piles, Z2M, DIAG</i></summary>
<blockquote>

<details>
<summary>✅ <b>DB Purge MariaDB + Repack</b></summary>
<blockquote>
<i>Ménage nocturne pour réduire la taille de la base de données (7 jours</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Mariadb_et_vscode_optimisation/Db_purge_mariadb/Db_purge_mariadb.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Mariadb_et_vscode_optimisation/Db_purge_mariadb_repack/Db_purge_mariadb_repack.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>Système - Économie Énergie VS Code</b></summary>
<blockquote>
<i>Coupe VS Code si son CPU dépasse 10% ou s'il est inactif, avec confirmation</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Mariadb_et_vscode_optimisation/Economie_energie_vscode/Economie_energie_vscode.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Mariadb_et_vscode_optimisation/Systeme_economie_energie_vs_code/Systeme_economie_energie_vs_code.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 📊`numeric_state` · ⚡`event`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.studio_code_server_pourcentage_du_processeur</code></li>
<li><code>binary_sensor.studio_code_server_en_cours_d_execution</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

<details>
<summary>✅ <b>VEILLE GITHUB - Nouvelle release détectée</b></summary>
<blockquote>
<i>Surveille les flux Feedreader GitHub (HA core + HACS + cartes HACS).</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/_Sans_categorie/Veille_GitHub_nouvelle_release_detectee/Veille_GitHub_nouvelle_release_detectee.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/_Sans_categorie/Veille_GitHub_nouvelle_release_detectee/Veille_GitHub_nouvelle_release_detectee.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⚡`event`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>Système - Watchdog Piles (HUE/IKEA/SONOFF)</b></summary>
<blockquote>
<i>Vérification 3x/jour basée sur les groupes de la vue synthétique (seuil</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Watchdog_piles_hue_ikea_sonoff/Watchdog_piles/Watchdog_piles.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Watchdog_piles_hue_ikea_sonoff/Systeme_watchdog_piles_hue_ikea_sonoff/Systeme_watchdog_piles_hue_ikea_sonoff.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>Z2M last_seen</b></summary>
<blockquote>
<i>Surveillance des capteurs Zigbee injoignables (plus de 8h ou indisponibles)</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/Controle_entity_Z2M/Z2M_last_seen/Z2M_last_seen.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/Controle_entity_Z2M/Z2M_last_seen/Z2M_last_seen.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> ⏰`time` · ⏰`time_pattern`<br>

</blockquote>
</details>

<details>
<summary>✅ <b>DIAG - ENREGISTREMENT JOURNALIER (7 POSTES + DUT)</b></summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P0_Energie/Diag_enregistrement_journalier/Diag_enregistrement_journalier.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/P0_Energie/Diag_enregistrement_journalier/Diag_enregistrement_journalier.yaml">YAML source</a><br>

</blockquote>
</details>

</blockquote>
</details>

---

## ⚠️ Anomalies détectées


---

*Dernière mise à jour : 2026-07-19 | 48 automations (audit entités + comptages catégories corrigés)*
---

## 🔧 04 - SCRIPTS

*Scripts bash maintenance système + scripts HA YAML (clim)*

---

<details>
<summary><b>🐚 SCRIPTS BASH</b> &nbsp;|&nbsp; 5 scripts (3 actifs ; 2 ajoutés le 2026-10-12, activité non vérifiée) &nbsp;|&nbsp; Prod : <code>/homeassistant/.scripts/</code> &nbsp;|&nbsp; Local : <code>04_docs_scripts_SH/</code></summary>
<blockquote>

<details>
<summary><code>audit_md5.sh</code> &nbsp;|&nbsp; Audit MD5 GitHub ↔ prod (YAML config HA)</summary>
<blockquote>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Audit_md5/Audit_md5.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Audit_md5/Audit_md5.sh">Script source</a><br>
Sortie : <code>/homeassistant/.logs/audit_md5.log</code>
</blockquote>
</details>

<details>
<summary><code>ha_git_backup.sh</code> &nbsp;|&nbsp; Backup git automatique HA → GitHub</summary>
<blockquote>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Ha_git_backup/Ha_git_backup.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Ha_git_backup/Ha_git_backup.sh">Script source</a><br>
Sortie : repo GitHub <code>home_assistant_re-build</code>
</blockquote>
</details>

<details>
<summary><code>audit_md5_yaml.sh</code> &nbsp;|&nbsp; Audit MD5 YAML GitHub ↔ prod (ajouté le 2026-10-12, activité non vérifiée)</summary>
<blockquote>
Script source : <a href="docs/04_docs_scripts/04_docs_scripts_SH/Audit_md5_yaml/Audit_md5_yaml.sh">audit_md5_yaml.sh</a> (copie de <code>/homeassistant/.scripts/</code>)<br>
📄 <a href="docs/01_docs_config_system/01_config_system_MD/.scripts/01_scripts.sh_md/Audit_md5_yaml/Audit_md5_yaml.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>mf_vigilance_images.sh</code> &nbsp;|&nbsp; Cartes de vigilance Météo-France J0/J1 (ajouté le 2026-10-12, activité non vérifiée)</summary>
<blockquote>
Script source : <a href="docs/04_docs_scripts/04_docs_scripts_SH/Mf_vigilance_images/Mf_vigilance_images.sh">mf_vigilance_images.sh</a> (copie de <code>/homeassistant/scripts/</code>)<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Mf_vigilance_images/Mf_vigilance_images.md">Doc</a>
</blockquote>
</details>


</blockquote>
</details>

<details>
<summary><b>🐍 SCRIPTS PYTHON D'INDEX</b> &nbsp;|&nbsp; 14 scripts (ajoutés le 2026-10-13, le 2026-10-18, le 2026-10-19, le 2026-10-20, le 2026-10-23 et le 2026-10-25, lecture seule de la prod) &nbsp;|&nbsp; Local : <code>04_docs_scripts_SH/</code> &nbsp;|&nbsp; Non poussés en prod</summary>
<blockquote>

<details>
<summary><code>gen_global_index_automations.py</code> &nbsp;|&nbsp; Génère GLOBAL_INDEX_AUTOMATIONS.md (automations de H:\automations.yaml + registre HA)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_automations/Gen_GLOBAL_INDEX_automations.py">Script source</a><br>
Sortie : <a href="docs/03_docs_automations/GLOBAL_INDEX_AUTOMATIONS.md">GLOBAL_INDEX_AUTOMATIONS.md</a> (régénéré à chaque /histo)<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>gen_global_index_vignettes_pages.py</code> &nbsp;|&nbsp; Génère GLOBAL_INDEX_VIGNETTES_PAGES.md (vignettes et pages, arbre local docs/02_docs_dashboard)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_vignettes_pages/Gen_GLOBAL_INDEX_vignettes_pages.py">Script source</a><br>
Sortie : <a href="docs/02_docs_dashboard/GLOBAL_INDEX_VIGNETTES_PAGES.md">GLOBAL_INDEX_VIGNETTES_PAGES.md</a> (régénéré à chaque /histo)<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>gen_global_index_scripts.py</code> &nbsp;|&nbsp; Génère GLOBAL_INDEX_SCRIPTS_SH.md, GLOBAL_INDEX_SCRIPTS_PY.md et GLOBAL_INDEX_SCRIPTS_YAML.md</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_scripts/Gen_GLOBAL_INDEX_scripts.py">Script source</a><br>
Sorties : <a href="docs/04_docs_scripts/GLOBAL_INDEX_SCRIPTS_SH.md">GLOBAL_INDEX_SCRIPTS_SH.md</a> · <a href="docs/04_docs_scripts/GLOBAL_INDEX_SCRIPTS_PY.md">GLOBAL_INDEX_SCRIPTS_PY.md</a> · <a href="docs/04_docs_scripts/GLOBAL_INDEX_SCRIPTS_YAML.md">GLOBAL_INDEX_SCRIPTS_YAML.md</a> (régénérés à chaque /histo)<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>gen_global_index_ia.py</code> &nbsp;|&nbsp; Génère IA_GLOBAL_INDEX_memoire.md (fichiers de docs/00_IA)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Gen_GLOBAL_INDEX_ia/Gen_GLOBAL_INDEX_ia.py">Script source</a><br>
Sortie : <a href="docs/00_IA/">IA_GLOBAL_INDEX_memoire.md</a> (régénéré à chaque /histo)<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>check_sous_context_ia.py</code> &nbsp;|&nbsp; Contrôle en lecture seule des 9 fichiers de docs/00_IA/00_IA_SOUS_CONTEXT_IA</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Check_sous_context_ia/Check_sous_context_ia.py">Script source</a><br>
Lancé par /histo (étape 6, point 7) ; ne corrige rien.<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>check_global_index.py</code> &nbsp;|&nbsp; Contrôle en lecture seule des 7 index globaux</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Check_GLOBAL_INDEX/Check_GLOBAL_INDEX.py">Script source</a><br>
Lancé par /histo (étape 6, point 8) ; ne corrige rien.<br>
Pas de doc associée.
</blockquote>
</details>

<details>
<summary><code>controle_caracteres.py</code> &nbsp;|&nbsp; Contrôle typographique en lecture seule des fichiers texte (caractères hors écriture courante)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/controle_caracteres/controle_caracteres.py">Script source</a><br>
Lancé à la main (règle 11 de CLAUDE.md) avant de livrer un fichier écrit par l'IA ; code de sortie 1 si un caractère interdit est trouvé, ne corrige rien.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/controle_caracteres/controle_caracteres.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Verif_emplacements.py</code> &nbsp;|&nbsp; Contrôle en lecture seule des fichiers à plusieurs emplacements (local, prod racine, prod miroir, GitHub racine et docs/)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Verif_emplacements/Verif_emplacements.py">Script source</a><br>
Lancé par /histo (étape 6, point 9) ; ne corrige rien. Carte : <a href="docs/00_IA/00_IA_SOUS_CONTEXT_IA/IA_CARTE_EMPLACEMENTS/IA_CARTE_EMPLACEMENTS.md">IA_CARTE_EMPLACEMENTS.md</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Verif_emplacements/Verif_emplacements.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Verif_integrations_file.py</code> &nbsp;|&nbsp; Contrôle en lecture seule des intégrations File (notify) de HA contre leur fiche</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Verif_integrations_file/Verif_integrations_file.py">Script source</a><br>
Lancé par /histo (6E, point 10) ; ne corrige rien. Fiche de référence : <a href="docs/01_docs_config_system/01_config_system_MD/integrations_file/integrations_file.md">integrations_file.md</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Verif_integrations_file/Verif_integrations_file.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Check_XX_presents.py</code> &nbsp;|&nbsp; Contrôle en lecture seule de la présence des dossiers XX_ (local seul) contre un manifeste</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Check_XX_presents/Check_XX_presents.py">Script source</a><br>
Lancé avant chaque push par ha-push-docs, ha-push-md et ha-push-yaml (décidé par Eric le 2026-10-25) ; alerte si un dossier ou un fichier XX_ manque. Manifeste : <a href="docs/04_docs_scripts/04_docs_scripts_JSON/Check_XX_presents/XX_manifest.json">XX_manifest.json</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Check_XX_presents/Check_XX_presents.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Push_5C.py</code> &nbsp;|&nbsp; Push général de l'étape 5C de /histo (docs vers H:\docs), avec MD5 avant et après</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Push_5C/Push_5C.py">Script source</a><br>
Plan en lecture seule ou exécution ; ne pousse jamais XX_, 99_ (sauf ENTITES_GLOBAL_INDEX.md), .bak, secrets (décidé par Eric le 2026-10-30 et 2026-10-31). Lance d'abord Sync_98_sauvegarde en mode exec.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Push_5C/Push_5C.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Sync_98_sauvegarde.py</code> &nbsp;|&nbsp; Copie de Infra_Proxmox, TODO et historique vers docs/98_sauvegarde_hors_docs, secrets caviardés</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Sync_98_sauvegarde/Sync_98_sauvegarde.py">Script source</a><br>
Rend ces dossiers (hors docs) poussables en prod puis sur GitHub par le 5C (décidé par Eric le 2026-10-31). Exclut les .bak sauf ceux d'Infra_Proxmox ; masque identifiants, mots de passe, clé réseau Zigbee et jetons ghp_.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Sync_98_sauvegarde/Sync_98_sauvegarde.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Check_prod_fonctionnelle.py</code> &nbsp;|&nbsp; Contrôle en lecture seule des fichiers qui font tourner la prod (98 fichiers, 4 colonnes P R L M), étape D du trigul</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Check_prod_fonctionnelle/Check_prod_fonctionnelle.py">Script source</a><br>
Palier 1 (98 fichiers de config, automations et scripts unité par unité), palier 2 (notifs .txt et Dashboard), images en prod ; ne modifie rien (décidé par Eric le 2026-10-31).<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Check_prod_fonctionnelle/Check_prod_fonctionnelle.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Audit_md5_docs_local.sh</code> &nbsp;|&nbsp; Audit MD5 des docs en local (ancien nom Audit_md5_md_yaml, renommé le 2026-10-31)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Audit_md5_docs_local/Audit_md5_docs_local.sh">Script source</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Audit_md5_docs_local/Audit_md5_docs_local.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Verif_headers_yaml.py</code> &nbsp;|&nbsp; Controle en lecture seule des en-tetes des YAML de config (boites ASCII a largeur variable, 5 headers, slug, name, unique_id)</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Verif_headers_yaml/Verif_headers_yaml.py">Script source</a><br>
Lance par le skill ha-verif-headers ; ne corrige rien. Complete check_yaml_forme.py.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Verif_headers_yaml/Verif_headers_yaml.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>hermes_audit_trigul_arbres.py</code> &nbsp;|&nbsp; Superposition en lecture seule des 3 arbres (GitHub, local, prod) pour le trigul</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Hermes_audit_md5_trigul_3md/hermes_audit_trigul_arbres.py">Script source</a><br>
Lancé par trigul_run.py (étape A) ; écrit les rapports de historique/03_RAPPORTS/06_MD5/00_Verif_Final_trigul_arbres.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Hermes_audit_trigul_arbres/Hermes_audit_trigul_arbres.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>Hermes_audit_md5_trigul_unitaire.py</code> &nbsp;|&nbsp; Étape profonde du trigul : automations et scripts YAML unité par unité</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Hermes_audit_md5_trigul_3md/Hermes_audit_md5_trigul_unitaire.py">Script source</a><br>
Lancé par trigul_run.py (étape B1) ; écrit historique/03_RAPPORTS/06_MD5/01_trigul_profond.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Hermes_audit_md5_trigul_unitaire/Hermes_audit_md5_trigul_unitaire.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>trigul_run.py</code> &nbsp;|&nbsp; Lanceur du trigul avec journal de trace</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/Hermes_audit_md5_trigul_3md/trigul_run.py">Script source</a><br>
Enchaîne les étapes A, B1 et C et écrit historique/03_RAPPORTS/06_MD5/04_journal_trigul.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/Trigul_run/Trigul_run.md">Doc</a>
</blockquote>
</details>

<details>
<summary><code>histo_trace.py</code> &nbsp;|&nbsp; Journal de trace commun à /histo et /histo-final</summary>
<blockquote>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_SH/histo_trace/histo_trace.py">Script source</a><br>
Écrit historique/01_journal_trace/logs (une ligne par étape, détecte les étapes sans fin et les séquences interrompues) et, avec la commande html, les pages HTML du jour directement dans historique/01_journal_trace ; pas encore de fiche ; local seulement.
</blockquote>
</details>

</blockquote>
</details>

<details>
<summary><b>⚙️ SCRIPTS HA YAML</b> &nbsp;|&nbsp; 3 fichiers sources &nbsp;|&nbsp; Géré via UI HA &nbsp;|&nbsp; Local : <code>04_docs_scripts_YAML/</code></summary>
<blockquote>

<details>
<summary><code>p1_master_gestion_clim.yaml</code> &nbsp;|&nbsp; Script unique - pilotage clim jour/nuit (param <code>periode</code>)</summary>
<blockquote>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/P1_Master_gestion_clim/P1_Master_gestion_clim.md">Doc master</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/P1_Master_gestion_clim/P1_Master_gestion_clim.yaml">YAML source</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/P1_Master_gestion_clim/P1_Master_gestion_clim_Lisible.md">Fiche Lisible</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/P1_Master_gestion_clim/P1_Master_gestion_clim_corrige_2026_11_22.md">Fiche corrige_2026_11_22</a><br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/P1_Master_gestion_clim/P1_Master_gestion_clim_corrige_pour_editeur_UI.md">Fiche corrige_pour_editeur_UI</a><br>
Appelé par les automations (A-0) et (B-0) - voir section 03.

<blockquote>
⚠️ <b>Corrigé le 2026-07-19</b> : le fichier réel <code>p1_master_gestion_clim.yaml</code> est un
script unique (pas 4 sous-scripts). Le doc master lui-même
(<code>P1_MASTER_GESTION_CLIM.md</code>) précise "Créé par Refactoring LLM local - 2026-06"
et qu'il "remplace le code inline dupliqué dans A0/B0". Les 2 sous-entrées ci-dessous
(J 1-1/1-2/1-3 et J 2-0) décrivent une architecture pré-refactor (scripts
<code>j_1_1_salon_clim_on_off_intelligent</code> etc.) dont le yaml n'existe plus dans
<code>04_docs_scripts_YAML/</code> - conservées ici à titre historique uniquement.
Mise à jour 2026-10-12 : ces 4 scripts existent toujours dans la prod (scripts.yaml, aucune automation ne les appelle) et leurs YAML ont été extraits en local le 2026-10-12. Leur statut obsolète n'est pas confirmé (usage éventuel dans le dashboard non vérifié).
</blockquote>

<details>
<summary>🗄️ ARCHIVÉ (pré-refactor 2026-06) - J 1-1 / J 1-2 / J 1-3 &nbsp;|&nbsp; Routeurs CLIM ON/OFF INTELLIGENT (Salon / Bureau / Chambre)</summary>
<blockquote>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/Climatisation/Scripts_clim_on_off/Scripts_clim_on_off.md">Doc</a><br>
Scripts (obsolètes, non présents dans 04_docs_scripts_YAML/) : <code>j_1_1_salon_clim_on_off_intelligent</code> · <code>j_1_2_bureau_clim_on_off_intelligent</code> · <code>j_1_3_chambre_clim_on_off_intelligent</code>
YAML sources (extraits de la prod le 2026-10-12) : <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/J_1_1_salon_clim_on_off_intelligent/J_1_1_salon_clim_on_off_intelligent.yaml">j_1_1</a> · <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/J_1_2_bureau_clim_on_off_intelligent/J_1_2_bureau_clim_on_off_intelligent.yaml">j_1_2</a> · <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/J_1_3_chambre_clim_on_off_intelligent/J_1_3_chambre_clim_on_off_intelligent.yaml">j_1_3</a>. Les 3 scripts existent toujours dans la prod ; aucune automation ne les appelle.<br>
</blockquote>
</details>

<details>
<summary>🗄️ ARCHIVÉ (pré-refactor 2026-06) - J 2-0 &nbsp;|&nbsp; SECU - ARRÊT CLIM PROTÉGÉ</summary>
<blockquote>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_YAML_MD/Climatisation/J_2_0_secu_arret_clim_protege/J_2_0_secu_arret_clim_protege.md">Doc</a><br>
Script (obsolète, non présent dans 04_docs_scripts_YAML/) : <code>j_2_0_secu_arret_clim_protege</code>
YAML source (extrait de la prod le 2026-10-12) : <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Climatisation/J_2_0_secu_arret_clim_protege/J_2_0_secu_arret_clim_protege.yaml">j_2_0_secu_arret_clim_protege.yaml</a>. Le script existe toujours dans la prod ; aucune automation ne l'appelle.<br>

<details>
<summary><code>sdb_soufflant_demarrer.yaml</code> &nbsp;|&nbsp; Soufflant SDB : demarrage 2000 W + verrou 30 s</summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/P1_XX_SDB_soufflant_specification_2026/P1_XX_SDB_soufflant_specification_2026.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Soufflant_SDB/SDB_soufflant_demarrer/SDB_soufflant_demarrer.yaml">YAML source</a><br>
Appelé par l'automation H (section 03). Refuse de démarrer en mode cool (sensor.mode_ete_hiver, depuis le 2026-10-07 ; remplace la garde 25 degrés) (première ligne, avant le verrou). Pose le verrou, alimente la prise, 2 impulsions 1000 W,
passe le climate en heat, et éteint l'interrupteur si l'appareil tourne encore après 60 minutes.
</blockquote>
</details>

<details>
<summary><code>sdb_soufflant_arreter.yaml</code> &nbsp;|&nbsp; Soufflant SDB : resistances, ventilateur 1 min 30, prise</summary>
<blockquote>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/P1_03_Chauffage_salle_de_bain/P1_XX_SDB_soufflant_specification_2026/P1_XX_SDB_soufflant_specification_2026.md">Doc</a><br>
⚙️ <a href="docs/04_docs_scripts/04_docs_scripts_YAML/Soufflant_SDB/SDB_soufflant_arreter/SDB_soufflant_arreter.yaml">YAML source</a><br>
Appelé par l'automation H (section 03). Refusé pendant le verrou de démarrage. Remet le climate
sur off à la fin, après la coupure de la prise.
</blockquote>
</details>

<details>
<summary><code>audit_md5.yaml</code> &nbsp;|&nbsp; Script HA : lance <code>shell_command.audit_md5</code> (audit MD5 GitHub)</summary>
<blockquote>
<a href="docs/04_docs_scripts/04_docs_scripts_YAML/Audit_md5/Audit_md5.yaml">YAML source</a> (extrait de la prod le 2026-10-12)<br>
Pas de doc associée. Aucune automation de la prod ne l'appelle (vérifié le 2026-10-12).
</blockquote>
</details>

<details>
<summary><code>audit_md5_md_yaml.yaml</code> &nbsp;|&nbsp; Script HA : lance <code>shell_command.audit_md5_md_yaml</code> (audit MD5 docs)</summary>
<blockquote>
<a href="docs/04_docs_scripts/04_docs_scripts_YAML/Audit_md5_md_yaml/Audit_md5_md_yaml.yaml">YAML source</a> (extrait de la prod le 2026-10-12)<br>
Pas de doc associée. Aucune automation de la prod ne l'appelle (vérifié le 2026-10-12).
</blockquote>
</details>

</blockquote>
</details>
</blockquote>
</details>

</blockquote>
</details>

---

## 📋 05 - SYSTÈME MD

*Documents transversaux : index entités, MOC, templates, workflow ReBuild*

---

<details>
<summary><b>ENTITES_GLOBAL_INDEX.md</b> &nbsp;|&nbsp; Index global des entités HA (unique_id → fichier source)</summary>
<blockquote>
📄 <a href="docs/99_docs_MD_system/ENTITES_GLOBAL_INDEX/ENTITES_GLOBAL_INDEX.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>MOC_DEPENDANCES.md</b> &nbsp;|&nbsp; Map of Content - dépendances inter-fichiers YAML <i>(dossier MOC/ local, hors docs/ - non poussé)</i></summary>
<blockquote>
📄 <a href="MOC/MOC_DEPENDANCES/MOC_DEPENDANCES.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>MOC_DASHBOARD.md</b> &nbsp;|&nbsp; Map of Content - vignettes & pages dashboard (Obsidian) <i>(dossier MOC/ local, hors docs/ - non poussé)</i></summary>
<blockquote>
📄 <a href="MOC/MOC_DASHBOARD/MOC_DASHBOARD.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>MOC_PRESENCE.md</b> &nbsp;|&nbsp; Map of Content - pôle 4 présence (groupe_1 à groupe_4, statuts réseau) <i>(dossier MOC/ local, hors docs/ - non poussé)</i></summary>
<blockquote>
<a href="MOC/MOC_PRESENCE/MOC_PRESENCE.md">Doc</a>
</blockquote>
</details>

---

## 05 - SKILLS

*Copies des SKILL.md du projet (source : .claude/skills/), poussées vers H:\docs\05_docs_skills. Depuis le 2026-10-31 : copies utilisables en anglais dans docs/05_docs_skills/05_docs_skills_PURE/skill_<nom>/ (16 skills), fiches explicatives en francais dans docs/05_docs_skills/05_docs_skills_MD/skill_<nom>/ (histo et histo-final faites, les autres en cours), carte docs/05_docs_skills/MOC_SKILLS.md.*

---

<details>
<summary><b>fix-file.md</b> &nbsp;|&nbsp; analyse une erreur Home Assistant et retourne le bloc YAML corrigé</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_fix_file/fix_file.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-new-yaml.md</b> &nbsp;|&nbsp; génère un squelette YAML conforme aux conventions du projet</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_new_yaml/ha_new_yaml.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-push-docs.md</b> &nbsp;|&nbsp; synchronise les docs locales (*.md + yaml dashboard) vers H:\Docs</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_push_docs/ha_push_docs.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-push-md.md</b> &nbsp;|&nbsp; pousse uniquement les *.md de documentation vers H:\Docs</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_push_md/ha_push_md.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-push-yaml.md</b> &nbsp;|&nbsp; pousse un YAML config vers la prod, sauvegarde locale avant modification</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_push_yaml/ha_push_yaml.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-resync-tree.md</b> &nbsp;|&nbsp; resynchronise les YAML locaux depuis le repo GitHub (source de vérité n°2)</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_resync_tree/ha_resync_tree.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-status.md</b> &nbsp;|&nbsp; résumé ultra-compact de l'avancement du projet en 3 points</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_status/ha_status.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-trigul.md</b> &nbsp;|&nbsp; triangulation MD5 des docs local / prod / GitHub, rapports dans historique/03_RAPPORTS/06_MD5</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_trigul/ha_trigul.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-update-check-cli.md</b> &nbsp;|&nbsp; analyse les mises à jour HA en attente sans outils MCP (Claude Code en ligne de commande)</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_update_check_cli/ha_update_check_cli.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>ha-verif-headers.md</b> &nbsp;|&nbsp; verifie en lecture seule les en-tetes des YAML de config (boites ASCII, 5 headers, slug, name, unique_id)</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_ha_verif_headers/ha_verif_headers.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>hermes-aligne.md</b> &nbsp;|&nbsp; Hermes s'aligne sur Claude en lecture seule : il lit les règles et les modifications de Claude, les assimile et le dit, sans rien créer ni modifier</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_hermes_aligne/hermes_aligne.md">Doc (anglais)</a> &nbsp;|&nbsp; <a href="docs/05_docs_skills/05_docs_skills_MD/skill_hermes_aligne/hermes_aligne.md">Fiche FR</a>
</blockquote>
</details>

<details>
<summary><b>histo.md</b> &nbsp;|&nbsp; journal de bord, sync_index, journal fusionné, Obsidian, ménage des .bak, tree</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_histo/histo.md">Doc (anglais)</a> &nbsp;|&nbsp; <a href="docs/05_docs_skills/05_docs_skills_MD/skill_histo/histo.md">Fiche FR</a>
</blockquote>
</details>

<details>
<summary><b>histo-final.md</b> &nbsp;|&nbsp; histo complet, puis extinction de l'écran (switch.ecran_p_c_3_play_hue) et arrêt du PC après 5 minutes</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_histo_final/histo_final.md">Doc (anglais)</a> &nbsp;|&nbsp; <a href="docs/05_docs_skills/05_docs_skills_MD/skill_histo_final/histo_final.md">Fiche FR</a>
</blockquote>
</details>

<details>
<summary><b>journal-modifs.md</b> &nbsp;|&nbsp; note au fil de l'eau chaque modification de fichier dans un journal par auteur (claude, eric, hermes)</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_journal_modifs/journal_modifs.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>sync-index.md</b> &nbsp;|&nbsp; met à jour DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md et l'index après validation d'un YAML</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_sync_index/sync_index.md">Doc</a>
</blockquote>
</details>

<details>
<summary><b>update-arbo.md</b> &nbsp;|&nbsp; met à jour IA_ARBO_DETAIL.md (comptages local, prod, GitHub)</summary>
<blockquote>
<a href="docs/05_docs_skills/05_docs_skills_PURE/skill_update_arbo/update_arbo.md">Doc</a>
</blockquote>
</details>

---

## 🍓 06 - SAUVEGARDE RASPI (archive, hors HA actuel)

*Archive du Raspberry Pi 4 4 Go, conservé et non jeté. Les entités citées ici (fan.rpi_cooling_fan, sensor.system_monitor_temperature_du_processeur) ne figurent pas dans HA tant que le Pi est hors tension ; elles réapparaissent dès qu'on le rallume, avec son System Monitor et son ventilateur GPIO. Ne pas jeter, ne pas modifier : cette section documente ce que le Pi publie quand il tourne.*

<details>
<summary><b>🍓 Raspberry Pi4 (archivé)</b> &nbsp;|&nbsp; 1 automation(s) &nbsp;|&nbsp; <i>Gestion ventilateur CPU - archivé depuis migration NUC</i></summary>
<blockquote>

<details>
<summary>✅ <b>Raspberry CPU Fan PWM 6 States</b></summary>
<blockquote>
<i>Règle la vitesse du ventilateur du Raspberry en fonction de la température</i><br><br>
📄 <a href="docs/03_docs_automations/03_docs_automations_MD/XX_A_RASPI_fan_pwm_6_states%20(a%20ne%20pas%20jeter)/A_RASPI_fan_pwm_6_states.md">Documentation</a><br>
⚙️ <a href="docs/03_docs_automations/03_docs_automations_YAML/XX_A_RASPI_fan_pwm_6_states%20(a%20ne%20pas%20jeter)/A_RASPI_fan_pwm_6_states.yaml">YAML source</a><br>
<br><b>Déclencheurs :</b> 🏠`homeassistant` · 📊`numeric_state`<br>
<br><details>
<summary>🔌 Entités (2)</summary>
<blockquote><ul>
<li><code>sensor.system_monitor_temperature_du_processeur</code></li>
<li><code>fan.rpi_cooling_fan</code></li>
</ul></blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

<!-- annotations_log:
[2026-10-24] R83 / L5C1 : entity_id Hue d'entree renommes entee -> entree (Hue Smart button Entree 1 et 2), apres renommage dans HA, accord d'Eric 15:42 -->

<details>
<summary><code>#MPC_01_monitor_temp.sh.#</code> &nbsp;|&nbsp; Archive volontaire - Raspberry Pi 4 4 Go</summary>
<blockquote>
Script d'affichage terminal (boucle <code>while true</code> lisant <code>/sys/class/thermal</code>), conserve pour remettre
un <b>Raspberry Pi 4 4 Go</b> en service. <b>Ne pas jeter, ne pas modifier.</b><br>
Il <b>ne publie rien en MQTT</b> : aucune ligne mqtt, curl ou discovery dedans. Les capteurs
<code>sensor.proxmox_cpu_package</code>, <code>_carte_mere</code>, <code>_core_0-3</code> utilises par L4C1 sont vivants mais
publies par une autre source (MQTT Discovery externe, <code>unique_id proxmox_temp_cpu_package</code>, aucun appareil rattache) -
publieur non identifie au 2026-11-01.<br>
Aucune entite du Raspberry (<code>fan.rpi_cooling_fan</code>, <code>binary_sensor.rpi_power_status</code>, reseau <code>end0</code>)
n'est presente dans HA aujourd'hui : le Pi 4 4 Go est hors tension et le bloc GPIO du ventilateur (pin 14) est commente dans <code>configuration.yaml</code>. Ce n'est pas une entite fantome ni une entite morte : le Pi est conserve, et l'automation comme le script d'archive permettent de tout retablir. Ne pas jeter, ne pas supprimer, ne pas nettoyer.<br>
📄 <a href="docs/04_docs_scripts/04_docs_scripts_SH_MD/XX_MPC_01_monitor_temp_sh_RASPI%20(a%20ne%20pas%20jeter)/MPC_01_monitor_temp.md">Fiche</a><br>
<i>[2026-11-01] Entree renommee MP_01 -> MPC_01 et deplacee de la section 04 vers 06 : la fiche etait deja classee RASPI, sauvegarde pour le Raspberry Pi 4 4 Go.</i>
</blockquote>
</details>

<!-- RECAP-ENTITES:DEBUT -->

## Recapitulatif des entites citees par cet index

Total : **682 entites**. Origine de chacune : type, puis le nom de l integration telle qu elle apparait dans Appareils et services.

| origine | nombre | explication |
|:---|---:|:---|
| CREE template | 249 | creee par un YAML du depot, dossier `template`, sans aucune integration dans Appareils et services |
| NAT mqtt | 127 | chaine a trois maillons, verifiee le 2026-11-03 : Zigbee2MQTT (conteneur 200, Proxmox 10.32.154.244) publie vers le broker `core-mosquitto` (add-on Mosquitto, port 1883), que consomme l integration `mqtt` d Appareils et services. Si un des trois manque, les entites tombent |
| CREE utility_meter | 76 | creee par un YAML du depot, dossier `utility_meter`, sans aucune integration dans Appareils et services |
| NAT mobile_app | 49 | integration `mobile_app` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT hue | 35 | integration `hue` du coeur de Home Assistant, installee et visible dans Appareils et services |
| HACS atmofrance | 19 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services sous le nom `Atmo France - Vence` |
| HACS powercalc | 19 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services en 39 entrees (premiere : `Hue ambiance lamp salon 1`) |
| NAT systemmonitor | 11 | integration `systemmonitor` du coeur de Home Assistant, installee et visible dans Appareils et services |
| HACS scheduler | 9 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services sous le nom `Scheduler` |
| CREE statistics | 8 | creee par un YAML du depot, dossier `statistics`, sans aucune integration dans Appareils et services |
| CREE input_booleans | 7 | creee par un YAML du depot, dossier `input_booleans`, sans aucune integration dans Appareils et services |
| HACS meross_lan | 6 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services en 2 entrees (premiere : `Store SALON`) |
| CREE command_line | 5 | creee par un YAML du depot, dossier `command_line`, sans aucune integration dans Appareils et services |
| NAT hassio | 5 | integration `hassio` du coeur de Home Assistant, installee et visible dans Appareils et services |
| CREE history_stats | 4 | creee par un YAML du depot, dossier `history_stats`, sans aucune integration dans Appareils et services |
| CREE timers | 4 | creee par un YAML du depot, dossier `timers`, sans aucune integration dans Appareils et services |
| NAT broadlink | 4 | integration `broadlink` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT meteo_france | 4 | integration `meteo_france` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT proxmoxve | 4 | integration `proxmoxve` du coeur de Home Assistant, installee et visible dans Appareils et services |
| CREE groups | 3 | creee par un YAML du depot, dossier `groups`, sans aucune integration dans Appareils et services |
| CREE smartir | 3 | creee par un YAML du depot, dossier `smartir`, sans aucune integration dans Appareils et services |
| HACS blitzortung | 3 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services sous le nom `Maison` |
| RASPI-PI4-4GO | 3 | entites du Raspberry Pi 4 4 Go : elles existent, le materiel est hors tension (pour Raspberry Pi4 4Go) |
| CREE input_button | 2 | creee par un YAML du depot, dossier `input_button`, sans aucune integration dans Appareils et services |
| CREE input_number | 2 | creee par un YAML du depot, dossier `input_number`, sans aucune integration dans Appareils et services |
| CREE person | 2 | creee par un YAML du depot, dossier `person`, sans aucune integration dans Appareils et services |
| CREE script | 2 | creee par un YAML du depot, dossier `script`, sans aucune integration dans Appareils et services |
| HACS vigieau | 2 | deux temps : installee via HACS (qui va etre renomme marketplace), puis ajoutee dans Appareils et services sous le nom `Vigieau AEP` |
| NAT generic_thermostat | 2 | integration `generic_thermostat` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT template | 2 | integration `template` du coeur de Home Assistant, installee et visible dans Appareils et services |
| ARTEFACT-TEMPLATE | 1 | mot-cle de template, pas une entite |
| CREE automation | 1 | creee par un YAML du depot, dossier `automation`, sans aucune integration dans Appareils et services |
| CREE input_datetime | 1 | creee par un YAML du depot, dossier `input_datetime`, sans aucune integration dans Appareils et services |
| CREE input_select | 1 | creee par un YAML du depot, dossier `input_select`, sans aucune integration dans Appareils et services |
| CREE powercalc | 1 | creee par un YAML du depot, dossier `powercalc`, sans aucune integration dans Appareils et services |
| CREE rest | 1 | creee par un YAML du depot, dossier `rest`, sans aucune integration dans Appareils et services |
| CREE sql | 1 | creee par un YAML du depot, dossier `sql`, sans aucune integration dans Appareils et services |
| NAT cpuspeed | 1 | integration `cpuspeed` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT moon | 1 | integration `moon` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT season | 1 | integration `season` du coeur de Home Assistant, installee et visible dans Appareils et services |
| NAT-SANS-REGISTRE | 1 | fournie par Home Assistant sans entree au registre (zone.home) |

> **Chaine la plus fragile** : les `NAT mqtt` ne dependent pas que de Home Assistant. Mesure du 2026-11-03 : l integration `mqtt` pointe le broker add-on `core-mosquitto` (1883), et les mesures viennent de Zigbee2MQTT, conteneur 200 sur 10.32.154.244. Conteneur arrete, broker en vrac ou integration retiree : les entites tombent, sans que rien ne le signale dans l interface. A la meme date, 114 des 128 entites citees avaient remonte dans les 2 heures.

*Bloc ecrit par `recap_index.py`, encadre par deux marqueurs : il est remplace a chaque passage, jamais edite a la main. Classification : NAT <integration> si l entree de registre a un config entry ; NAT <integration> pour le coeur de Home Assistant, HACS <integration> pour ce qui vient de HACS ou d un depot (dossier custom_components) ; CREE <famille> sinon, famille = dossier du YAML qui declare l objet ; RASPI-PI4-4GO pour les trois entites du Pi 4 4 Go (materiel hors tension, entites existantes) ; SUPPRIMEE pour les noms remplaces ; ARTEFACT-TEMPLATE pour les mots-cles qui ne sont pas des entites.*

<!-- RECAP-ENTITES:FIN -->

<!-- annotations_log:
[2026-11-23] balise details en double retiree avant le bloc timers/P1_Consigne_nuit_21h_7h30 (section 01) : 447 ouvrantes / 446 fermantes -> 446 / 446, ecart present depuis au moins le 2026-11-13 (demande d Eric) -->
<!-- annotations_log: [2026-11-28] GLOBAL_INDEX_REPO : libelles alignes sur les noms reels (10 entrees), skill hermes-aligne ajoute (16 skills), nom P1_Master_gestion_clim ; pas encore pousse en prod (2 emplacements) ; bak a cote bak_2026_11_28_15h28m57s.md -->
<!-- annotations_log: [2026-11-28] index_repo : 9 entrees docs/00_IA ajoutees (refonte CLAUDE.md en sous-contextes), badge MaJ passe au 2026-11-28 (demande d Eric 2026-11-28) -->
<!-- annotations_log: [2026-11-28] mise_a_jour : entree IA_PRISE_eCO.md retiree (fiche mise a la corbeille Windows sur ordre d Eric 2026-11-28) -->
<!-- annotations_log: [2026-11-28] index_repo : entree controle_caracteres.py ajoutee (section 04 SCRIPTS) et ligne Derniere mise a jour, sur ordre d Eric (option 2) -->
<!-- annotations_log: [2026-12-12] R104.2 : 4 mentions historique/MD5 corrigees vers historique/03_RAPPORTS/06_MD5 -->
<!-- annotations_log: [2026-12-12] R126.8 : retrait entite supprimee HACS update (L2567, L2594) -->
