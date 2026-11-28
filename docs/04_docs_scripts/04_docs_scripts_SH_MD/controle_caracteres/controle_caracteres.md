# controle_caracteres.py - controle typographique des fichiers texte (lecture seule)

<div align="center">

[![Statut](https://img.shields.io/badge/Statut-Actif-0f9d58?style=flat-square)](.)&nbsp;
[![Modifie](https://img.shields.io/badge/MàJ-2026--11--28-44739e?style=flat-square)](.)&nbsp;
[![HA](https://img.shields.io/badge/HA-2026.11.3-03a9f4?style=flat-square&logo=home-assistant&logoColor=white)](.)&nbsp;
[![IA Partner](https://img.shields.io/badge/IA_Partner-Claude_Sonnet_5.5-blueviolet?style=flat-square)](.)&nbsp;
[![Source](https://img.shields.io/badge/Source-Interne-2196f3?style=flat-square)](.)&nbsp;
[![Modifs](https://img.shields.io/badge/Modifs-Autorisees-0f9d58?style=flat-square)](.)&nbsp;
[![Expert](https://img.shields.io/badge/Expert-HAOS_Proxmox-success?style=flat-square)](.)&nbsp;
[![Type](https://img.shields.io/badge/Type-Script-4fc3f7?style=flat-square)](.)

</div>

| Champ | Valeur |
|:------|:-------|
| Source | `docs/04_docs_scripts/04_docs_scripts_SH/controle_caracteres/controle_caracteres.py` |
| Langage | Python 3 |
| Lance par | A la main, regle 11 de CLAUDE.md : avant de livrer un fichier ecrit par l IA. Aucune automation HA ne l appelle |
| Ecrit | rien : il signale, il ne corrige pas. Code de sortie 1 si un caractere interdit est trouve, 0 sinon |

## Role

Liste les caracteres qui ne font pas partie de l ecriture courante tapee au clavier, dans les fichiers passes en argument. Sont autorises : les caracteres ASCII imprimables (32 a 126), les lettres accentuees francaises (minuscules et majuscules, y compris oe), le saut de ligne, le retour chariot et la tabulation. Tout le reste est signale : tirets cadratin et demi-cadratin, points de suspension en un caractere, guillemets francais et courbes, apostrophe typographique, point median, espaces insecables et fines, fleches, puces, cases a cocher, emojis, symbole degre, signe multiplication, etc.

Le signe paragraphe (U+00A7) est ignore par defaut : c est le separateur des fichiers de memoire d Hermes, le retirer fusionnerait les entrees.

## Utilisation

```
python -I controle_caracteres.py fichier.md [autre.md ...]
python -I controle_caracteres.py --dossier D:/Cerveau-Obsidian --motif "*.md"
python -I controle_caracteres.py --detail --ignorer 00A7 MEMORY.md
```

- Sortie : une ligne par fichier en defaut (nombre de caracteres interdits), puis une ligne par caractere (code U+XXXX, nom, nombre de fois, premiere ligne concernee). `--detail` donne toutes les occurrences.
- Derniere ligne : `total: N caracteres interdits dans M fichier(s)`, ou `aucun caractere interdit dans M fichier(s)`.
- `--ignorer` prend des codes Unicode en hexadecimal separes par des virgules.
- Le fichier est lu en UTF-8 ; les octets invalides sont remplaces et comptent comme caractere interdit.
- Ne pas l appliquer a CLAUDE.md lui-meme : il garde des caracteres historiques (voir la regle 11 dans `IA_CONTEXT_BASE.md` et `IA_PROTOCOLES_ET_ECHANGES.md`).

## Origine de cette fiche

Script ecrit pour Hermes (skill hermes-config-inspection, aujourd hui archive dans `AppData\Local\hermes\skills\.archive\`, fichier du 2026-09-27). Copie placee dans ReBuild le 2026-11-28 par Claude sur ordre d Eric, parce que la regle 11 de CLAUDE.md pointait un chemin de skill archive. Le contenu est identique a l archive (md5 6dafa973) hors la ligne annotations_log ajoutee en fin de fichier. Hermes en garde aussi une copie dans `AppData\Local\hermes\scripts\`.

Fiche creee le 2026-11-28 par Claude, a partir de la lecture du code source et sur le modele de `Check_GLOBAL_INDEX.md`.

<!-- annotations_log: [2026-11-28] CREE : fiche du script copie dans ReBuild sur ordre d Eric (option 2), modele Check_GLOBAL_INDEX.md -->
