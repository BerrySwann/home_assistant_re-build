#!/usr/bin/env python3
"""Check_histo_manquants.py - Detecte les jours avec MODIFS_ sans histo_.

Lecture seule. Ignore le jour courant (session en cours).
Usage :
  python -I Check_histo_manquants.py          # 30 derniers jours
  python -I Check_histo_manquants.py --tout   # tout l'historique
  python -I Check_histo_manquants.py --jours 14
Code de sortie :
  0 = aucun manque sur la periode
  1 = au moins un jour avec MODIFS_ sans histo_
"""
import argparse
import datetime as dt
import os
import re
import sys

MODIFS_DIR = r"C:\Users\Berry Swann\Documents\ReBuild\historique\03_RAPPORTS\01_MODIFS_IA"
HISTO_DIR = r"C:\Users\Berry Swann\Documents\ReBuild\historique\02_HISTO_ET_FUSIONNE"
OBS_DIR = r"D:\Cerveau-Obsidian\14 Boulot\Journal"
RE_MODIF = re.compile(r"^MODIFS_(\d{4}-\d{2}-\d{2})_[^.]+\.md$")


def has_histo(date_str):
    if os.path.isfile(os.path.join(HISTO_DIR, f"histo_{date_str}.html")):
        return True
    prefix = f"histo_{date_str}_"
    for d in (HISTO_DIR, OBS_DIR):
        if not os.path.isdir(d):
            continue
        for name in os.listdir(d):
            if name.startswith(prefix) and name.endswith((".md", ".txt")):
                return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Verifie les MODIFS_ sans histo_.")
    parser.add_argument("--jours", type=int, default=30, help="Nombre de jours a verifier (defaut: 30)")
    parser.add_argument("--tout", action="store_true", help="Verifier tout l'historique")
    args = parser.parse_args()

    today = dt.date.today()
    cutoff = None if args.tout else (today - dt.timedelta(days=args.jours))

    by_date = {}
    if not os.path.isdir(MODIFS_DIR):
        print(f"ERREUR : dossier introuvable : {MODIFS_DIR}")
        return 2

    for name in sorted(os.listdir(MODIFS_DIR)):
        m = RE_MODIF.match(name)
        if not m:
            continue
        d_str = m.group(1)
        try:
            d_obj = dt.date.fromisoformat(d_str)
        except ValueError:
            continue
        if d_obj >= today:
            continue
        if cutoff is not None and d_obj < cutoff:
            continue
        size = os.path.getsize(os.path.join(MODIFS_DIR, name))
        by_date.setdefault(d_str, []).append((name, size))

    missing = []
    for d_str in sorted(by_date.keys()):
        if not has_histo(d_str):
            missing.append((d_str, by_date[d_str]))

    scope = "tout l'historique" if args.tout else f"{args.jours} derniers jours"
    if not missing:
        print(f"OK : aucun MODIFS_ sans histo_ ({scope}, hors aujourd'hui {today.isoformat()}).")
        return 0

    print(f"ATTENTION : {len(missing)} jour(s) avec MODIFS_ sans histo_ ({scope}) :")
    for d_str, files in missing:
        detail = ", ".join(f"{n} ({s} o)" for n, s in files)
        print(f"  - {d_str} : {detail}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

# annotations_log:
# [2027-01-01] Creation (R146.4) : script lecture seule detectant les jours MODIFS_ sans histo_ (hors jour courant)
