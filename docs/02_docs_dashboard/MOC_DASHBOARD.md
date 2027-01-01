# MOC_DASHBOARD.md - 1 YAML = 1 fiche .md (dashboard)

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2027--01--01-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.4-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Dashboard-4fc3f7?style=flat-square)](.)

</div>

Genere le 2027-01-01 15:39. Genere par docs/04_docs_scripts/04_docs_scripts_SH/gen_moc_dashboard/gen_moc_dashboard.py. Ne pas modifier a la main : le script ecrase les modifications.

Regle d'Eric (2026-10-28) : chaque YAML de docs/02_docs_dashboard (hors Dashboard_COMPLET) a sa fiche .md. Le rapprochement se fait par le nom du fichier, sinon par une fiche de la meme cellule qui cite le fichier YAML, sinon par un rattachement manuel (table FORCE du script). Sous la ligne de chaque page ou vignette figurent toutes les cartes (autres YAML) de la meme cellule avec leur fiche (Page.md). Sont ignores : sauvegardes .bak, dossiers XX_, Dashboard_COMPLET, *_ORIGINAL, *_archive*, et les fichiers qui ne sont pas des YAML (.js, .svg, .sh). Les liens sont relatifs a ce fichier.

## Controle

- YAML suivis : 71
- YAML avec fiche : 71
- YAML sans fiche (MANQUANT) : 0
- Fiches .md sans YAML correspondant (tutos, fiches renommees, etc.) : 0

## Vignettes et pages

| Code | Cellule | Vignette | Vignette.md | Page | Page.md |
|:-----|:--------|:---------|:------------|:-----|:--------|
| L0C0 | L0C0_PAGE_Home | - | - | [Page_Home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/02_Page/Page_Home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/02_Page/Page_Home.md) |
|  |  | - | - | [Card_meteocss_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/Card_meteocss_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/Carte%20m%C3%A9t%C3%A9o%20vence.md) (rattachement manuel : fiche Carte meteo vence.md, nom different du YAML) |
|  |  | - | - | [Meteocss-card.js (carte HACS modifiee)](02_dashboard_docs_YAML/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/Meteocss-card.js) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/Meteocss_card_modif.md) (rattachement manuel : fichier JS de la carte meteocss (HACS), range avec la carte ; sa fiche Meteocss_card_modif.md decrit la modification manuelle du JS, nom different du fichier) |
|  |  | - | - | [Www_meteocons (SVG animes)](02_dashboard_docs_YAML/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/Www_meteocons) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/03_Carte%20m%C3%A9t%C3%A9o/www_meteocons/Meteocons_install.md) (rattachement manuel : dossier des icones meteo SVG animees, range avec la carte ; sa fiche Meteocons_install.md decrit leur installation, nom different du dossier) |
|  |  | - | - | [Card_vscode_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/04_Studio%20code%20server/Card_vscode_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/04_Studio%20code%20server/Card_vscode_home.md) |
|  |  | - | - | [Card_foudre_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/05_Impacte%20de%20foudre/Card_foudre_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/05_Impacte%20de%20foudre/Card_foudre_home.md) |
|  |  | - | - | [Card_lave_linge_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/06_Lave%20linge/Card_lave_linge_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/06_Lave%20linge/Card_lave_linge_home.md) |
|  |  | - | - | [Card_lave_vaisselle_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/07_Lave%20vaisselle/Card_lave_vaisselle_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/07_Lave%20vaisselle/Card_lave_vaisselle_home.md) |
|  |  | - | - | [Card_congelateur_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/08_Cong%C3%A9lateur/Card_congelateur_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/08_Cong%C3%A9lateur/Card_congelateur_home.md) |
|  |  | - | - | [Card_detecteur_fuite_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/09_D%C3%A9tecteur%20de%20fuite/Card_detecteur_fuite_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/09_D%C3%A9tecteur%20de%20fuite/Card_detecteur_fuite_home.md) |
|  |  | - | - | [Card_meteoalarm_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/10_Carte%20meteoalarm/Card_meteoalarm_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/10_Carte%20meteoalarm/Card_meteoalarm_home.md) |
|  |  | - | - | [Card_presence_home.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/11_Carte%20pr%C3%A9sence/Card_presence_home.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/11_Carte%20pr%C3%A9sence/Card_presence_home.md) |
|  |  | - | - | [Card_calcul_consignes_clim.yaml](02_dashboard_docs_YAML/L0C0_PAGE_Home/Card_calcul_consignes_clim.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L0C0_PAGE_Home/Card_calcul_consignes_clim.md) |
| <br> |  |  |  |  |  |
| L1C1 | L1C1_METEO | [L1C1_Vignette_METEO.yaml](02_dashboard_docs_YAML/L1C1_METEO/L1C1_METEO_01_Vignette/L1C1_Vignette_METEO.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L1C1_METEO/L1C1_METEO_01_Vignette/L1C1_Vignette_METEO.md) | [L1C1_Page_METEO.yaml](02_dashboard_docs_YAML/L1C1_METEO/L1C1_METEO_02_Page/L1C1_Page_METEO.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C1_METEO/L1C1_METEO_02_Page/L1C1_Page_METEO.md) |
|  |  | - | - | [Card_duree_du_jour.yaml](02_dashboard_docs_YAML/L1C1_METEO/Card_duree_du_jour.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C1_METEO/Card_duree_du_jour.md) |
|  |  | - | - | Note : TUTO_L1C1_images_alertes_meteo_france | Page.md OK [fiche](02_dashboard_docs_MD/L1C1_METEO/TUTO_L1C1_images_alertes_meteo_france.md) (rattachement manuel : tutoriel pour produire les images des alertes Meteo France (command_line/meteo/carte_meteo_france.yaml), utilise par le pop-up alerte de la page meteo ; pas de YAML du meme nom) |
| <br> |  |  |  |  |  |
| L1C2 | L1C2_TEMPERATURES | [L1C2_Vignette_TEMPERATURES.yaml](02_dashboard_docs_YAML/L1C2_TEMPERATURES/L1C2_TEMPERATURES_01_Vignette/L1C2_Vignette_TEMPERATURES.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L1C2_TEMPERATURES/L1C2_TEMPERATURES_01_Vignette/L1C2_Vignette_TEMPERATURES.md) | [L1C2_Page_TEMPERATURES.yaml](02_dashboard_docs_YAML/L1C2_TEMPERATURES/L1C2_TEMPERATURES_02_Page/L1C2_Page_TEMPERATURES.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C2_TEMPERATURES/L1C2_TEMPERATURES_02_Page/L1C2_Page_TEMPERATURES.md) |
| <br> |  |  |  |  |  |
| L1C3 | L1C3_CLIM | [L1C3_Vignette_CLIM.yaml](02_dashboard_docs_YAML/L1C3_CLIM/L1C3_CLIM_01_Vignette/L1C3_Vignette_CLIM.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/L1C3_CLIM_01_Vignette/L1C3_Vignette_CLIM.md) | [L1C3_Page_CLIM.yaml](02_dashboard_docs_YAML/L1C3_CLIM/L1C3_CLIM_02_Page/L1C3_Page_CLIM.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/L1C3_CLIM_02_Page/L1C3_Page_CLIM.md) |
|  |  | - | - | [Card_calcule_temp_cible.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_calcule_temp_cible.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_calcule_temp_cible.md) |
|  |  | - | - | [Card_prog_clim_bureau.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_prog_clim_bureau.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_prog_clim_bureau.md) |
|  |  | - | - | [Card_prog_clim_chambre.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_prog_clim_chambre.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_prog_clim_chambre.md) |
|  |  | - | - | [Card_prog_clim_salon.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_prog_clim_salon.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_prog_clim_salon.md) |
|  |  | - | - | [Card_prog_radiateur_cuisine.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_prog_radiateur_cuisine.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_prog_radiateur_cuisine.md) |
|  |  | - | - | [Card_prog_soufflant_SDB.yaml](02_dashboard_docs_YAML/L1C3_CLIM/Card_prog_soufflant_SDB.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L1C3_CLIM/Card_prog_soufflant_SDB.md) |
| <br> |  |  |  |  |  |
| L2C1 | L2C1_ENERGIE_GENERALE | [L2C1_Vignette_ENERGIE_GENERALE.yaml](02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_01_Vignette/L2C1_Vignette_ENERGIE_GENERALE.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_01_Vignette/L2C1_Vignette_ENERGIE_GENERALE.md) | [L2C1_Page_ENERGIE_GENERALE_temps_reel.yaml](02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_02_Page_temps_reel/L2C1_Page_ENERGIE_GENERALE_temps_reel.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_02_Page_temps_reel/L2C1_Page_ENERGIE_GENERALE_temps_reel.md) |
|  |  | - | - | [L2C1_Page_ENERGIE_GENERALE_principale.yaml](02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_03_Page_principale/L2C1_Page_ENERGIE_GENERALE_principale.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_03_Page_principale/L2C1_Page_ENERGIE_GENERALE_principale.md) |
|  |  | - | - | [L2C1_Page_ENERGIE_GENERALE_mensuel.yaml](02_dashboard_docs_YAML/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_04_Page_mensuel/L2C1_Page_ENERGIE_GENERALE_mensuel.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/L2C1_ENERGIE_GENERALE_04_Page_mensuel/L2C1_Page_ENERGIE_GENERALE_mensuel.md) |
|  |  | - | - | Note : COULEURS_PRISES_PAR_PIECE | Page.md OK [fiche](02_dashboard_docs_MD/L2C1_ENERGIE_GENERALE/COULEURS_PRISES_PAR_PIECE.md) (rattachement manuel : palette de couleurs par piece pour harmoniser les cartes des prises connectees (graphiques et onglets de la page energie) ; note de reference sans YAML, cite d'anciens noms de YAML) |
| <br> |  |  |  |  |  |
| L2C2 | L2C2_ENERGIE_CLIM | [L2C2_Vignette_ENERGIE_CLIM.yaml](02_dashboard_docs_YAML/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_01_Vignette/L2C2_Vignette_ENERGIE_CLIM.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_01_Vignette/L2C2_Vignette_ENERGIE_CLIM.md) | [L2C2_Page_ENERGIE_CLIM.yaml](02_dashboard_docs_YAML/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_02_Page/L2C2_Page_ENERGIE_CLIM.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L2C2_ENERGIE_CLIM/L2C2_ENERGIE_CLIM_02_Page/L2C2_Page_ENERGIE_CLIM.md) |
| <br> |  |  |  |  |  |
| L2C3 | L2C3_ENERGIE_ECLAIRAGE | [L2C3_Vignette_ENERGIE_ECLAIRAGE.yaml](02_dashboard_docs_YAML/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_01_Vignette/L2C3_Vignette_ENERGIE_ECLAIRAGE.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_01_Vignette/L2C3_Vignette_ENERGIE_ECLAIRAGE.md) | [L2C3_Page_ENERGIE_ECLAIRAGE.yaml](02_dashboard_docs_YAML/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_02_Page/L2C3_Page_ENERGIE_ECLAIRAGE.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/L2C3_ENERGIE_ECLAIRAGE_02_Page/L2C3_Page_ENERGIE_ECLAIRAGE.md) |
|  |  | - | - | Note : Couleurs_eclairage_par_piece | Page.md OK [fiche](02_dashboard_docs_MD/L2C3_ENERGIE_ECLAIRAGE/Couleurs_eclairage_par_piece.md) (rattachement manuel : palette officielle des 10 pieces pour harmoniser les couleurs des cartes eclairage ; note de reference sans YAML) |
| <br> |  |  |  |  |  |
| L3C1 | L3C1_ECLAIRAGE | [L3C1_Vignette_ECLAIRAGE.yaml](02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_01_Vignette/L3C1_Vignette_ECLAIRAGE.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_01_Vignette/L3C1_Vignette_ECLAIRAGE.md) | [L3C1_Page_ECLAIRAGE_gauche.yaml](02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_02_Page_gauche/L3C1_Page_ECLAIRAGE_gauche.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_02_Page_gauche/L3C1_Page_ECLAIRAGE_gauche.md) |
|  |  | - | - | [L3C1_Page_ECLAIRAGE_droite.yaml](02_dashboard_docs_YAML/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_03_Page_droite/L3C1_Page_ECLAIRAGE_droite.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L3C1_ECLAIRAGE/L3C1_ECLAIRAGE_03_Page_droite/L3C1_Page_ECLAIRAGE_droite.md) |
| <br> |  |  |  |  |  |
| L3C2 | L3C2_PRISES | [L3C2_Vignette_PRISES.yaml](02_dashboard_docs_YAML/L3C2_PRISES/L3C2_PRISES_01_Vignette/L3C2_Vignette_PRISES.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L3C2_PRISES/L3C2_PRISES_01_Vignette/L3C2_Vignette_PRISES.md) | [L3C2_Page_PRISES.yaml](02_dashboard_docs_YAML/L3C2_PRISES/L3C2_PRISES_02_Page/L3C2_Page_PRISES.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L3C2_PRISES/L3C2_PRISES_02_Page/L3C2_Page_PRISES.md) |
| <br> |  |  |  |  |  |
| L3C3 | L3C3_STORES | [L3C3_Vignette_STORES.yaml](02_dashboard_docs_YAML/L3C3_STORES/L3C3_STORES_01_Vignette/L3C3_Vignette_STORES.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L3C3_STORES/L3C3_STORES_01_Vignette/L3C3_Vignette_STORES.md) | [L3C3_Page_STORES.yaml](02_dashboard_docs_YAML/L3C3_STORES/L3C3_STORES_02_Page/L3C3_Page_STORES.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L3C3_STORES/L3C3_STORES_02_Page/L3C3_Page_STORES.md) |
| <br> |  |  |  |  |  |
| L4C1 | L4C1_MINI_PC | [L4C1_Vignette_MINI_PC.yaml](02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_01_Vignette/L4C1_Vignette_MINI_PC.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L4C1_MINI_PC/L4C1_MINI_PC_01_Vignette/L4C1_Vignette_MINI_PC.md) | [L4C1_Page_MINI_PC.yaml](02_dashboard_docs_YAML/L4C1_MINI_PC/L4C1_MINI_PC_02_Page/L4C1_Page_MINI_PC.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C1_MINI_PC/L4C1_MINI_PC_02_Page_MINI_PC/L4C1_Page_MINI_PC.md) |
|  |  | - | - | [Card_popup_memory.yaml](02_dashboard_docs_YAML/L4C1_MINI_PC/Card_popup_memory.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C1_MINI_PC/Card_popup_memory.md) |
| <br> |  |  |  |  |  |
| L4C2 | L4C2_PROXMOX | [L4C2_Vignette_PROXMOX.yaml](02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_01_Vignette/L4C2_Vignette_PROXMOX.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L4C2_PROXMOX/L4C2_PROXMOX_01_Vignette/L4C2_Vignette_PROXMOX.md) | [L4C2_Page_PROXMOX.yaml](02_dashboard_docs_YAML/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C2_PROXMOX/L4C2_PROXMOX_02_Page/L4C2_Page_PROXMOX.md) |
|  |  | - | - | [Card_services_ha_Z2M_mariadb.yaml](02_dashboard_docs_YAML/L4C2_PROXMOX/Card_services_ha_Z2M_mariadb.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C2_PROXMOX/Card_services_ha_Z2M_mariadb.md) |
| <br> |  |  |  |  |  |
| L4C3 | L4C3_MAJ_HA | [L4C3_Vignette_MAJ_HA.yaml](02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_01_Vignette/L4C3_Vignette_MAJ_HA.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_01_Vignette/L4C3_Vignette_MAJ_HA.md) | [L4C3_Page_MAJ_HA_gauche.yaml](02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_02_Page_gauche/L4C3_Page_MAJ_HA_gauche.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_02_Page_gauche/L4C3_Page_MAJ_HA_gauche.md) |
|  |  | - | - | [L4C3_Page_MAJ_HA_droite.yaml](02_dashboard_docs_YAML/L4C3_MAJ_HA/L4C3_MAJ_HA_03_Page_droite/L4C3_Page_MAJ_HA_droite.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_03_Page_droite/L4C3_Page_MAJ_HA_droite.md) |
|  |  | - | - | [page_L4C3_maj_ha.yaml](02_dashboard_docs_YAML/L4C3_MAJ_HA/page_L4C3_maj_ha.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L4C3_MAJ_HA/L4C3_MAJ_HA_03_Page_droite/L4C3_Page_MAJ_HA_droite.md) (par chemin cite) |
| <br> |  |  |  |  |  |
| L5C1 | L5C1_PILES_BATTERIES | [L5C1_Vignette_PILES_BATTERIES.yaml](02_dashboard_docs_YAML/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_01_Vignette/L5C1_Vignette_PILES_BATTERIES.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_01_Vignette/L5C1_Vignette_PILES_BATTERIES.md) | [L5C1_Page_PILES_BATTERIES.yaml](02_dashboard_docs_YAML/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_02_Page/L5C1_Page_PILES_BATTERIES.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C1_PILES_BATTERIES/L5C1_PILES_BATTERIES_02_Page/L5C1_Page_PILES_BATTERIES.md) |
| <br> |  |  |  |  |  |
| L5C2 | L5C2_BATTERIES_PORTABLES | [L5C2_Vignette_BATTERIES_PORTABLES.yaml](02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_01_Vignette/L5C2_Vignette_BATTERIES_PORTABLES.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_01_Vignette/L5C2_Vignette_BATTERIES_PORTABLES.md) | [L5C2_Page_BATTERIES_PORTABLES_gauche.yaml](02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_02_Page_gauche/L5C2_Page_BATTERIES_PORTABLES_gauche.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_02_Page_gauche/L5C2_Page_BATTERIES_PORTABLES_gauche.md) |
|  |  | - | - | [L5C2_Page_BATTERIES_PORTABLES_droite.yaml](02_dashboard_docs_YAML/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_03_Page_droite/L5C2_Page_BATTERIES_PORTABLES_droite.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C2_BATTERIES_PORTABLES/L5C2_BATTERIES_PORTABLES_03_Page_droite/L5C2_Page_BATTERIES_PORTABLES_droite.md) |
| <br> |  |  |  |  |  |
| L5C3 | L5C3_MARIADB | [L5C3_Vignette_MARIADB.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/L5C3_MARIADB_01_Vignette/L5C3_Vignette_MARIADB.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/L5C3_MARIADB_01_Vignette/L5C3_Vignette_MARIADB.md) | [L5C3_Page_MARIADB_mariadb.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/L5C3_MARIADB_02_Page_mariadb/L5C3_Page_MARIADB_mariadb.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/L5C3_MARIADB_02_Page_mariadb/L5C3_Page_MARIADB_mariadb.md) |
|  |  | - | - | [Card_audit_buttons.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/Card_audit_buttons.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/Card_audit_buttons.md) |
|  |  | - | - | [Card_audit_journal.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/Card_audit_journal.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/Card_audit_journal.md) |
|  |  | - | - | [Card_audit_md5.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/Card_audit_md5.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/Card_audit_md5.md) |
|  |  | - | - | [Card_audit_recap.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/Card_audit_recap.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/Card_audit_recap.md) |
|  |  | - | - | [Card_mariadb.yaml](02_dashboard_docs_YAML/L5C3_MARIADB/Card_mariadb.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L5C3_MARIADB/Card_mariadb.md) |
| <br> |  |  |  |  |  |
| L6C1 | L6C1_AIR_QUALITE | [L6C1_Vignette_AIR_QUALITE.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_01_Vignette/L6C1_Vignette_AIR_QUALITE.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_01_Vignette/L6C1_Vignette_AIR_QUALITE.md) | [L6C1_Page_AIR_QUALITE.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_02_Page/L6C1_Page_AIR_QUALITE.md) |
|  |  | - | - | [L6C1_Carte_PM_BUREAU.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_03_Carte_PM_Bureau/L6C1_Carte_PM_BUREAU.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_03_Carte_PM_Bureau/L6C1_Carte_PM_BUREAU.md) |
|  |  | - | - | [L6C1_Carte_VOC_BUREAU.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_04_Carte_VOC_Bureau/L6C1_Carte_VOC_BUREAU.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_04_Carte_VOC_Bureau/L6C1_Carte_VOC_BUREAU.md) |
|  |  | - | - | [L6C1_Carte_PM_CHAMBRE.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_05_Carte_PM_Chambre/L6C1_Carte_PM_CHAMBRE.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_05_Carte_PM_Chambre/L6C1_Carte_PM_CHAMBRE.md) |
|  |  | - | - | [L6C1_Carte_VOC_CHAMBRE.yaml](02_dashboard_docs_YAML/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_06_Carte_VOC_Chambre/L6C1_Carte_VOC_CHAMBRE.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C1_AIR_QUALITE/L6C1_AIR_QUALITE_06_Carte_VOC_Chambre/L6C1_Carte_VOC_CHAMBRE.md) |
| <br> |  |  |  |  |  |
| L6C2 | L6C2_POLLUTION_POLLEN | [L6C2_Vignette_POLLUTION_POLLEN.yaml](02_dashboard_docs_YAML/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_01_Vignette/L6C2_Vignette_POLLUTION_POLLEN.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_01_Vignette/L6C2_Vignette_POLLUTION_POLLEN.md) | [L6C2_Page_POLLUTION_POLLEN.yaml](02_dashboard_docs_YAML/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_02_Page/L6C2_Page_POLLUTION_POLLEN.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C2_POLLUTION_POLLEN/L6C2_POLLUTION_POLLEN_02_Page/L6C2_Page_POLLUTION_POLLEN.md) |
| <br> |  |  |  |  |  |
| L6C3 | L6C3_VIGIEAU | [L6C3_Vignette_VIGIEAU.yaml](02_dashboard_docs_YAML/L6C3_VIGIEAU/L6C3_VIGIEAU_01_Vignette/L6C3_Vignette_VIGIEAU.yaml) | Vignette.md OK [fiche](02_dashboard_docs_MD/L6C3_VIGIEAU/L6C3_VIGIEAU_01_Vignette/L6C3_Vignette_VIGIEAU.md) | [L6C3_Page_VIGIEAU.yaml](02_dashboard_docs_YAML/L6C3_VIGIEAU/L6C3_VIGIEAU_02_Page/L6C3_Page_VIGIEAU.yaml) | Page.md OK [fiche](02_dashboard_docs_MD/L6C3_VIGIEAU/L6C3_VIGIEAU_02_Page/L6C3_Page_VIGIEAU.md) |

## Fiches sans YAML correspondant

- aucune
