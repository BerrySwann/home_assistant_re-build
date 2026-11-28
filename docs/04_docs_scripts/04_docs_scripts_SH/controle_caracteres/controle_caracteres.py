#!/usr/bin/env python3
"""Controle typographique.

Liste les caracteres qui ne font pas partie de l'ecriture courante tapee au clavier, dans
les fichiers passes en argument. Tout ce qui n'est ni un caractere ASCII imprimable, ni une
lettre accentuee francaise, est signale.

Usage:
    python controle_caracteres.py fichier.md [autre.md ...]
    python controle_caracteres.py --dossier D:/Cerveau-Obsidian --motif "*.md"
    python controle_caracteres.py --detail --ignorer 00A7 MEMORY.md USER.md

--ignorer prend des codes Unicode en hexadecimal, separes par des virgules. Il existe pour les
caracteres qui ne sont pas de l'ecriture mais du format machine: le signe paragraphe 00A7 est
le separateur des fichiers de memoire d'Hermes (ENTRY_DELIMITER dans tools/memory_tool_store.py,
ligne 23). Le retirer fusionnerait toutes les entrees en une seule, donc les fichiers du dossier
memories se controlent avec --ignorer 00A7, et c'est le defaut de la fonction controle().

Code de sortie: 1 si au moins un caractere interdit est trouve, 0 sinon. Utilisable tel quel
dans un script de controle ou un crochet avant publication.
"""

import argparse
import glob
import os
import sys
import unicodedata

AUTORISES = set(chr(c) for c in range(32, 127))
AUTORISES |= set("àâäçéèêëîïôöùûüÿœÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸŒ")
AUTORISES |= set("\n\r\t")

NOMS = {
    0x2014: "tiret cadratin",
    0x2013: "tiret demi-cadratin",
    0x2012: "tiret figure",
    0x2015: "barre horizontale",
    0x2026: "points de suspension en un caractere",
    0x00AB: "guillemet francais ouvrant",
    0x00BB: "guillemet francais fermant",
    0x2018: "apostrophe typographique",
    0x2019: "apostrophe typographique",
    0x201C: "guillemet courbe ouvrant",
    0x201D: "guillemet courbe fermant",
    0x00B7: "point median",
    0x00A0: "espace insecable",
    0x202F: "espace fine insecable",
    0x2009: "espace fine",
    0x2212: "signe moins mathematique",
    0x00D7: "signe multiplication",
    0x00B0: "symbole degre",
    0x00A7: "signe paragraphe (separateur des fichiers de memoire)",
    0x2022: "puce",
    0x2192: "fleche",
    0x2264: "inferieur ou egal",
    0x2265: "superieur ou egal",
    0x2610: "case a cocher",
    0x2611: "case cochee",
    0x2713: "coche",
}


def nom(car):
    code = ord(car)
    if code in NOMS:
        return NOMS[code]
    if code >= 0x1F000:
        return "emoji"
    try:
        return unicodedata.name(car, "inconnu").lower()
    except Exception:
        return "inconnu"


def controle(chemin, ignorer=frozenset({0x00A7})):
    """ignorer: codes Unicode a neutraliser avant comptage.

    Par defaut 00A7, le signe paragraphe. Il n'appartient pas a l'ecriture: c'est le
    separateur structurel des fichiers de memoire d'Hermes (ENTRY_DELIMITER dans
    tools/memory_tool_store.py). Le retirer fusionnerait toutes les entrees en une seule.
    """
    trouves = {}
    with open(chemin, encoding="utf-8", errors="replace") as fh:
        for no, ligne in enumerate(fh, 1):
            for car in ligne:
                if car in AUTORISES or ord(car) in ignorer:
                    continue
                trouves.setdefault(car, []).append((no, ligne.strip()[:110]))
    return trouves


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fichiers", nargs="*")
    p.add_argument("--dossier")
    p.add_argument("--motif", default="*.md")
    p.add_argument("--ignorer", default="",
                   help="codes Unicode a ignorer, separes par des virgules (ex: 00A7)")
    p.add_argument("--detail", action="store_true",
                   help="afficher toutes les occurrences au lieu d'un exemple")
    a = p.parse_args()

    ignorer = frozenset(int(x, 16) for x in a.ignorer.replace(" ", "").split(",") if x)
    if not a.ignorer:
        ignorer = frozenset({0x00A7})

    cibles = list(a.fichiers)
    if a.dossier:
        cibles += sorted(glob.glob(os.path.join(a.dossier, "**", a.motif), recursive=True))

    cibles = [c for c in cibles if os.path.isfile(c)]
    if not cibles:
        raise SystemExit("aucun fichier a controler")

    total = 0
    for chemin in cibles:
        trouves = controle(chemin, ignorer)
        if not trouves:
            continue
        n = sum(len(v) for v in trouves.values())
        total += n
        print("%s : %d caracteres interdits" % (chemin, n))
        for car, occurrences in sorted(trouves.items(), key=lambda x: -len(x[1])):
            print("   U+%04X  %-52s %3d fois   ligne %d: %s"
                  % (ord(car), nom(car), len(occurrences), occurrences[0][0], occurrences[0][1]))
            if a.detail:
                for no, texte in occurrences:
                    print("        ligne %d: %s" % (no, texte))

    if total == 0:
        print("aucun caractere interdit dans %d fichier(s)" % len(cibles))
    else:
        print("\ntotal: %d caracteres interdits dans %d fichier(s)" % (total, len(cibles)))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
# annotations_log: [2026-11-28] CREE : copie du script archive hermes-config-inspection (Hermes, fichier du 2026-09-27, md5 6dafa973, identique a la copie hermes\scripts) dans ReBuild sur ordre d Eric (option 2) ; la regle 11 de CLAUDE.md pointe ici
