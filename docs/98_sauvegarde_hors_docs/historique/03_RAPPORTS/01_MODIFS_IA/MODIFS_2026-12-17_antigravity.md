# Journal des modifications - 2026-12-17 (Antigravity)

- 18:27 | MODIFIE | 4 fichiers historique (JOURNAL_FUSIONNE_2026-07-15_2026-12-09.md, 2026-12-16.md, MODIFS_2026-11-22_hermes.md, push_docs_2026-12-06.txt) | nettoyage octets de controle + synchro 98_sauvegarde_hors_docs local et H:\docs | Check_qualite_docs OK (0 octet de controle)
- 18:27 | POUSSE | H:\.scripts\ha_git_backup.sh | depuis local (ancienne prod sauvegardee dans TEMPO\push_ha_git_backup_2026-12-17) | MD5=ca5c3b05
- 18:29 | MODIFIE | Db_purge_mariadb_repack.yaml + Db_purge_mariadb.md | alignement local sur prod (keep_days 14 -> 20) + pousse H:\docs
- 18:29 | MODIFIE | P1_Master_gestion_clim_Lisible.yaml | alignement sur H:\scripts.yaml (MD5=c709dfd3) + pousse H:\docs | trigul_profond 69/69 automations et 9/9 scripts IDENTIQUES
- 18:30 | MODIFIE | L6C1_Page_AIR_QUALITE.md | mise a jour doc (retrait ring-tile/Graph., tap_action navigate, --icon-symbol-size 32px) + pousse H:\docs
- 18:40 | ALIGNE | H:\timers\ | aligne sur le local (P1_Soufflant_SDB et P1_timers_seche_serviette_SDB), ancien H:\timers\P1_timers copie dans TEMPO\align_timers_prod_2026-12-17 et supprime + timer.reload OK
- 18:42 | MODIFIE | GLOBAL_INDEX_REPO.md | 4 liens P1_01_clim_logique_system_autom.yaml corriges + pousse H:\docs et H:\
- 18:42 | MODIFIE | IA_EQUIPEMENTS_REFERENTIELS.md + IA_PROTOCOLES_ET_ECHANGES.md | lien mort retire + 62/63 -> 69 automations + pousse H:\docs
- 18:42 | MODIFIE | TODO.html | R145.1 passe a FAIT + synchro 98_sauvegarde_hors_docs et H:\docs
- 18:53 | REORG | timers/ (local + H:\docs + H:\timers) + GLOBAL_INDEX_REPO.md | P1_Consigne_jour_06h00_21h00, P1_Consigne_nuit_21h00_06h00, sous-dossiers 10mn/60mn/2h SDB | anciens dossiers prod dans TEMPO\reorg_timers_2026-12-17 | timer.reload + Check_prod_fonctionnelle OK
- 18:58 | MENAGE | TEMPO (13 dossiers push_5C > 7j) + automations.bak_2026_12_08_21h51m00s.yaml -> corbeille Windows ; Check_prod_fonctionnelle.bak_2026_11_01.md et hermes_aligne.bak_2026_11_04.md corriges (a_revoir=0)
- 19:02 | MODIFIE | DEPENDANCES_GLOBALES_ANTIGRAVITY_memoire.md + IA_GLOBAL_INDEX_memoire.md | mise a jour date 2026-12-17 + regeneration + pousse H:\docs | Check_DEPENDANCES ecarts=0
- 19:04 | MODIFIE | IA_ARBO_DETAIL.md + IA_GLOBAL_INDEX_memoire.md | /update-arbo comptages local/prod/GitHub (6b9e7702) + pousse H:\docs
