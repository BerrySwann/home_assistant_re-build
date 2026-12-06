# Menage_bak.py - menage des .bak

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![MàJ](https://img.shields.io/badge/MàJ-2026--12--06-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.12.0-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Scripts-4fc3f7?style=flat-square)](.)

</div>

## Identite

- **Fichier** : `docs/04_docs_scripts/04_docs_scripts_SH/Menage_bak/Menage_bak.py`
- **Type** : script Python, lecture seule par defaut, action seulement avec `--go`
- **Cree le** : 2026-11-08 (R77.1, ferme la decision d'Eric du 2026-10-18)
- **Origine** : le menage des `.bak` etait refait a la main a chaque `/histo`, en suivant `histo_ref_menage.md`. Eric a demande qu il devienne un vrai script range, pour ne plus dependre d une lecture de consigne a chaque fois.

## Ce qu il fait

Applique la REGLE DE SAUVEGARDE de `CLAUDE.md` et `histo_ref_menage.md` :

- **Normalisation** : si un backup porte l'extension avant `.bak_` (`fichier.ext.bak_AAAA_MM_JJ...`), il est regroupe avec `fichier` et renomme en `fichier.bak_AAAA_MM_JJ.ext`.
- **`.bak` horodates du jour** (`fichier.bak_AAAA_MM_JJ_HHhMMmSSs.ext`) : 10 au maximum par fichier d'origine (le 11e envoie le plus ancien a la corbeille). Avec `--definitif`, le plus recent du jour est renomme en `.bak_AAAA_MM_JJ[.ext]` et les autres du jour partent a la corbeille.
- **Consolidation des jours passes** : pour chaque jour passe ayant des `.bak` horodates, le plus recent est renomme en `.bak_AAAA_MM_JJ[.ext]` et les autres partent a la corbeille. En cas de collision (cible `.bak_AAAA_MM_JJ[.ext]` deja presente), l'horodate part a la corbeille si la cible est identique en MD5 ou plus recente ; si l'horodate est plus recent et different, l'ancienne cible part a la corbeille et l'horodate le remplace.
- **`.bak` dates des jours passes** (`fichier.bak_AAAA_MM_JJ.ext`) : 3 jours differents au maximum par fichier. Au-dela, les `.bak` des jours les plus anciens partent.
- **Badge `Trash`** : avant envoi a la corbeille, tout `.md` portant une banniere de badges (hors `05_docs_skills_PURE`) recoit `Statut-Trash-f44336`. En fin d'execution `--go`, lance `Check_badges_fiches.py --bak --fix`.

**Aucune suppression definitive.** Tout passe par la CORBEILLE WINDOWS (`SHFileOperationW` avec `FOF_ALLOWUNDO`), donc tout est restaurable. Le script ne vide JAMAIS la corbeille : c est une action separee et volontaire.

## Perimetre

**Traite** : `docs/00_*` a `docs/05_*`, recursif, plus `Claude md SAVE`.

**Jamais touche** : `TODO`, `Github`, `historique`, `Infra_Proxmox`, `_old_avant_staging`, `99_docs_MD_system`, `TEMPO`, `__pycache__`, `.git`.

Les `.bak` du jour ne sont jamais touches a la main : seuls les depassements les font partir.

## Usage

```bash
# dry-run : affiche le plan, ne touche a rien
python -I -X utf8 Menage_bak.py

# execution (menage courant)
python -I -X utf8 Menage_bak.py --go

# execution definitive (cloture du jour / /histo-final)
python -I -X utf8 Menage_bak.py --definitif --go
```

Codes de sortie : 0 = rien a faire ou tout fait, 1 = echec.

## Noms hors format

Le script **signale** les `.bak` dont le nom ne respecte pas la convention, il ne les renomme jamais lui-meme. Le menage manuel des noms reste une decision humaine : renommer un fichier qu on n a pas nomme est une faute (regle de securite des fichiers).

Format degrade connu : `fichier.bak_2026_11_04_20h_45m05s.md`, avec un underscore parasite dans l heure. Repere, non traite.

## Place dans /histo

Etape 5 (BACKUP CLEANUP), a la place du menage refait a la main. Le dry-run s affiche, et l execution `--go` demande l accord d Eric a la premiere passe sur un dossier. La premiere execution est toujours en dry-run.

## Historique

- **2026-11-08** : creation. Premier dry-run sur le depot reel : 448 fichiers porteurs, 1103 `.bak`, 20 a envoyer a la corbeille, 16 noms hors format.
- **2026-12-06** : ajout consolidation des jours passes en `.bak_AAAA_MM_JJ[.ext]`, mode `--definitif`, resolution des collisions (identique en MD5 ou cible plus recente -> corbeille), badge `Trash` sur `.md` avant corbeille et appel `Check_badges_fiches.py --bak --fix`.

<!-- annotations_log:
[2026-12-06] Mise a jour de la doc Menage_bak (consolidation jours passes, --definitif, collisions, badge Trash, normalisation extension)
-->
