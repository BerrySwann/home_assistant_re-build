# -*- coding: utf-8 -*-
"""Menage_bak.py - menage des .bak du perimetre docs et Antigravity md SAVE.

Remplace le menage refait a la main a chaque /histo (R77.1, decision d'Eric).
Les regles sont celles de CLAUDE.md (REGLE DE SAUVEGARDE) et de
histo_ref_menage.md, recopiees ici pour que le script soit la reference unique :
  - normalisation : si un backup porte l'extension avant .bak_
    (fichier.ext.bak_AAAA_MM_JJ...), il est regroupe avec fichier et renomme
    en fichier.bak_AAAA_MM_JJ.ext ;
  - un .bak horodate du jour par fichier : 10 au maximum, le 11e envoie le plus
    ancien a la corbeille ; avec --definitif, le plus recent du jour devient
    <nom>.bak_AAAA_MM_JJ[.ext] et les autres du jour partent a la corbeille ;
  - jours passes : pour chaque jour passe ayant des horodates, le plus recent
    est renomme en <nom>.bak_AAAA_MM_JJ[.ext] et les autres partent a la corbeille
    (collision : si la cible existe deja et est identique en MD5 ou plus recente,
    l'horodate part a la corbeille ; si l'horodate est plus recent et different,
    l'ancienne cible part a la corbeille et l'horodate plus recent prend sa place) ;
  - un .bak date par jour passe : 3 jours au maximum, au-dela le plus ancien part ;
  - badge Statut-Trash-f44336 pose sur les .md avec banniere avant envoi corbeille ;
  - JAMAIS de suppression definitive : tout part a la CORBEILLE WINDOWS,
    l'utilisateur peut restaurer. Le script ne vide jamais la corbeille.

PERIMETRE : docs/00_* a 05_* (recursif) et "Antigravity md SAVE".
HORS PERIMETRE : TODO, Github, historique, Infra_Proxmox, _old_avant_staging,
99_docs_MD_system, TEMPO.

USAGE :
  python -I -X utf8 Menage_bak.py                     -> dry-run, n'ecrit rien
  python -I -X utf8 Menage_bak.py --go                -> execute (menage courant)
  python -I -X utf8 Menage_bak.py --definitif --go    -> execute (cloture du jour)

Codes de sortie : 0 rien a faire ou tout fait, 1 erreur.
"""
import os
import re
import sys
import glob
import hashlib
import subprocess
import collections

PLAFOND_JOUR = 10
PLAFOND_JOURS_PASSES = 3
VERBE = "--go" in sys.argv
DEFINITIF = "--definitif" in sys.argv

BASE = r"C:\Users\Berry Swann\Documents\ReBuild"
SAVE = os.path.join(BASE, "Antigravity md SAVE")
CHECK_BADGES = os.path.join(
    BASE, "docs", "04_docs_scripts", "04_docs_scripts_SH",
    "Check_badges_fiches", "Check_badges_fiches.py"
)
AJOURDHUI = "2026_11_08"  # fige en debut d'execution par date_du_jour()

KNOWN_EXTS = {".md", ".yaml", ".yml", ".py", ".sh", ".txt", ".html", ".json", ".css", ".js"}

# nom valide : stem + .bak_AAAA_MM_JJ[_HHhMMmSSs][.ext]
PAT = re.compile(
    r"^(?P<stem>.+)\.bak_"
    r"(?P<annee>\d{4})_(?P<mois>\d{2})_(?P<jour>\d{2})"
    r"(?P<heure>_\d{2}h\d{2}m\d{2}s)?"
    r"(?:\.(?P<ext2>[A-Za-z0-9]+))?$"
)

BADGE_STATUT_RE = re.compile(
    r"(\[!\[Statut\]\(https://img\.shields\.io/badge/Statut-)[^-]+(-[0-9a-fA-F]{6}[^)]*\)\])"
)

EXCLUS_DIRS = {"__pycache__", "TEMPO", ".git", "99_docs_MD_system",
               "_old_avant_staging", "Infra_Proxmox"}


def date_du_jour():
    import datetime
    return datetime.date.today().strftime("%Y_%m_%d")


def md5_fichier(chemin):
    h = hashlib.md5()
    with open(chemin, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def poser_badge_trash(chemin):
    """Passe Statut a Trash-f44336 sur un .md porteur d'une banniere de badges."""
    if not chemin.lower().endswith(".md"):
        return
    if "05_docs_skills_pure" in chemin.lower():
        return
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            contenu = f.read()
    except OSError:
        return
    nouveau = BADGE_STATUT_RE.sub(r"\1Trash-f44336\2", contenu, count=1)
    if nouveau != contenu:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(nouveau)


def corbeille(chemin):
    """Envoie UN fichier a la corbeille Windows. Rend True si parti."""
    import ctypes
    from ctypes import wintypes

    class SHFILEOPSTRUCTW(ctypes.Structure):
        _fields_ = [
            ("hwnd", wintypes.HWND), ("wFunc", wintypes.UINT),
            ("pFrom", wintypes.LPCWSTR), ("pTo", wintypes.LPCWSTR),
            ("fFlags", ctypes.c_uint16), ("fAnyOperationsAborted", wintypes.BOOL),
            ("hNameMappings", ctypes.c_void_p), ("lpszProgressTitle", wintypes.LPCWSTR),
        ]

    FO_DELETE = 3
    FOF_ALLOWUNDO = 0x0040
    FOF_NOCONFIRMATION = 0x0010
    FOF_NOERRORUI = 0x0400
    FOF_SILENT = 0x0004

    op = SHFILEOPSTRUCTW(
        hwnd=None, wFunc=FO_DELETE, pFrom=os.path.abspath(chemin) + "\0",
        pTo=None,
        fFlags=FOF_ALLOWUNDO | FOF_NOCONFIRMATION | FOF_NOERRORUI | FOF_SILENT,
        fAnyOperationsAborted=False, hNameMappings=None, lpszProgressTitle=None,
    )
    res = ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op))
    return res == 0 and not op.fAnyOperationsAborted


def racines():
    for n in range(6):
        for d in glob.glob(os.path.join(BASE, "docs", "%02d_*" % n)):
            if os.path.isdir(d) and os.path.basename(d) not in EXCLUS_DIRS:
                yield d
    if os.path.isdir(SAVE):
        yield SAVE


def normaliser_stem_ext(stem, ext2):
    """Deplace l'extension avant .bak_ (ex: foo.md.bak_...) vers ext2=.md."""
    if ext2:
        return stem, "." + ext2
    base_stem, ext_avant = os.path.splitext(stem)
    if ext_avant.lower() in KNOWN_EXTS and base_stem:
        return base_stem, ext_avant
    return stem, ""


def collecte():
    """Rend (groupes, mal_nommes). Un groupe = un fichier d'origine."""
    groupes = collections.defaultdict(lambda: collections.defaultdict(list))
    mal_nommes = []
    for r in racines():
        for root, dirs, files in os.walk(r):
            dirs[:] = [d for d in dirs if d not in EXCLUS_DIRS]
            for f in files:
                if ".bak_" not in f:
                    continue
                chemin = os.path.join(root, f)
                m = PAT.match(f)
                if not m:
                    mal_nommes.append(chemin)
                    continue
                date = "%s_%s_%s" % (m.group("annee"), m.group("mois"), m.group("jour"))
                stem, ext2 = normaliser_stem_ext(m.group("stem"), m.group("ext2"))
                cle = (root, stem, ext2)
                groupes[cle][date].append((m.group("heure") or "", chemin))
    return groupes, mal_nommes


def plan(groupes):
    """Calcule les suppressions avant renommage, les renommages et les suppressions apres."""
    a_retirer_avant = []
    a_renommer = []
    a_retirer = []
    collisions_ok = []
    collisions_remplacees = []

    for cle, par_date in sorted(groupes.items()):
        root, stem, ext2 = cle
        jours_conserves = []

        for date in sorted(par_date):
            items = sorted(par_date[date])
            horodates = [(h, p) for h, p in items if h]
            fixes = [p for h, p in items if not h]

            cible = os.path.join(root, "%s.bak_%s%s" % (stem, date, ext2))
            cibles_conformes = [p for p in fixes if os.path.normcase(p) == os.path.normcase(cible)]
            fixes_a_renommer = [p for p in fixes if os.path.normcase(p) != os.path.normcase(cible)]

            consolider = (date != AJOURDHUI) or DEFINITIF
            if not consolider:
                if len(horodates) > PLAFOND_JOUR:
                    for _, chemin in horodates[: len(horodates) - PLAFOND_JOUR]:
                        a_retirer.append((chemin, "plafond jour (%d > %d)" % (len(horodates), PLAFOND_JOUR)))
                continue

            if cibles_conformes:
                cible_existante = cibles_conformes[0]
                # fixes sans extension finale a cote d'une cible conforme
                for p_fix in fixes_a_renommer:
                    a_retirer.append((p_fix, "doublon sans extension finale (cible %s presente)" % os.path.basename(cible)))

                if horodates:
                    _, plus_recent = horodates[-1]
                    autres = [p for _, p in horodates[:-1]]
                    for p in autres:
                        a_retirer.append((p, "consolidation jour %s" % date))

                    diff_contenu = md5_fichier(plus_recent) != md5_fichier(cible_existante)
                    plus_recent_mtime = os.path.getmtime(plus_recent) > os.path.getmtime(cible_existante)
                    if diff_contenu and plus_recent_mtime:
                        collisions_remplacees.append((cible_existante, plus_recent))
                        a_retirer_avant.append((cible_existante, "collision remplacee par horodate plus recent"))
                        a_renommer.append((plus_recent, cible))
                        jours_conserves.append((date, cible, True))
                    else:
                        collisions_ok.append((plus_recent, cible_existante, "identique ou cible plus recente"))
                        a_retirer.append((plus_recent, "collision resolue (identique ou cible plus recente)"))
                        jours_conserves.append((date, cible_existante, False))
                else:
                    jours_conserves.append((date, cible_existante, False))
            else:
                # Pas de cible conforme : on prend le plus recent horodate, sinon le fixe non conforme
                if horodates:
                    _, plus_recent = horodates[-1]
                    a_renommer.append((plus_recent, cible))
                    for _, chemin in horodates[:-1]:
                        a_retirer.append((chemin, "consolidation jour %s" % date))
                    for p_fix in fixes_a_renommer:
                        a_retirer.append((p_fix, "consolidation jour %s (extension deplacee)" % date))
                    jours_conserves.append((date, cible, True))
                elif fixes_a_renommer:
                    a_renommer.append((fixes_a_renommer[-1], cible))
                    for p_fix in fixes_a_renommer[:-1]:
                        a_retirer.append((p_fix, "doublon jour %s" % date))
                    jours_conserves.append((date, cible, True))

        # Plafond 3 jours passes (hors jour courant si non definitif)
        jours_passes = [(d, c, ren) for d, c, ren in jours_conserves if d != AJOURDHUI]
        if len(jours_passes) > PLAFOND_JOURS_PASSES:
            for date, cible_p, _ in jours_passes[: len(jours_passes) - PLAFOND_JOURS_PASSES]:
                a_retirer.append((cible_p, "plafond jours passes (jour %s)" % date))

    return a_retirer_avant, a_renommer, a_retirer, collisions_ok, collisions_remplacees


def main():
    global AJOURDHUI
    AJOURDHUI = date_du_jour()

    groupes, mal_nommes = collecte()
    total = sum(len(items) for d in groupes.values() for items in d.values())
    a_retirer_avant, a_renommer, a_retirer, collisions_ok, collisions_remplacees = plan(groupes)

    print("Menage_bak - %s (mode=%s)" % (AJOURDHUI, "definitif" if DEFINITIF else "courant"))
    print("perimetre : docs/00_* a 05_*, Antigravity md SAVE")
    print("fichiers porteurs de .bak : %d | .bak au total : %d" % (len(groupes), total))
    print("plafonds : %d horodates du jour, %d jours passes par fichier"
          % (PLAFOND_JOUR, PLAFOND_JOURS_PASSES))

    if mal_nommes:
        print("\nNOMS HORS FORMAT : %d (non traites, a renommer a la main)" % len(mal_nommes))
        for c in sorted(mal_nommes)[:10]:
            print("   ", os.path.relpath(c, BASE))
        if len(mal_nommes) > 10:
            print("    ... et %d autres" % (len(mal_nommes) - 10))

    if collisions_ok:
        print("\nCOLLISIONS RESOLUES (cible identique ou plus recente -> horodate supprime) : %d" % len(collisions_ok))
        for src, cible, raison in collisions_ok:
            print("   %s -> %s (%s)" % (os.path.relpath(src, BASE), os.path.basename(cible), raison))

    if collisions_remplacees:
        print("\nCOLLISIONS REMPLACEES (horodate plus recent remplace l'ancienne cible) : %d" % len(collisions_remplacees))
        for anc, nouv in collisions_remplacees:
            print("   %s <- %s" % (os.path.relpath(anc, BASE), os.path.basename(nouv)))

    if not a_retirer_avant and not a_renommer and not a_retirer:
        print("\nRESULTAT : rien a renommer ni a envoyer a la corbeille")
        return 0

    if a_renommer:
        print("\nA RENOMMER EN .bak_AAAA_MM_JJ[.ext] : %d" % len(a_renommer))
        for src, cible in a_renommer:
            print("   %s -> %s" % (os.path.relpath(src, BASE), os.path.basename(cible)))

    total_corbeille = len(a_retirer_avant) + len(a_retirer)
    if total_corbeille:
        print("\nA ENVOYER A LA CORBEILLE : %d" % total_corbeille)
        for chemin, raison in a_retirer_avant + a_retirer:
            print("   %s | %s" % (os.path.relpath(chemin, BASE), raison))

    if not VERBE:
        print("\nDRY-RUN : rien n'a ete touche. Relancer avec --go pour executer.")
        return 0

    print("\nexecution...")
    ok, ko = 0, []
    for chemin, _ in a_retirer_avant:
        if not os.path.exists(chemin):
            continue
        poser_badge_trash(chemin)
        if corbeille(chemin):
            ok += 1
        else:
            ko.append(chemin)

    ren_ok, ren_ko = 0, []
    for src, cible in a_renommer:
        try:
            if os.path.exists(cible):
                ren_ko.append((src, "cible existe deja"))
            else:
                os.rename(src, cible)
                ren_ok += 1
        except OSError as e:
            ren_ko.append((src, str(e)))
    print("   renommes : %d | echecs renommage : %d" % (ren_ok, len(ren_ko)))
    for c, err in ren_ko:
        print("   ECHEC RENOMMAGE :", os.path.relpath(c, BASE), err)

    for chemin, _ in a_retirer:
        if not os.path.exists(chemin):
            continue
        poser_badge_trash(chemin)
        if corbeille(chemin):
            ok += 1
        else:
            ko.append(chemin)
    print("   partis corbeille : %d | echecs : %d" % (ok, len(ko)))
    for c in ko:
        print("   ECHEC CORBEILLE :", os.path.relpath(c, BASE))

    if (ren_ok > 0 or ok > 0) and os.path.isfile(CHECK_BADGES):
        print("\nmise a jour des badges .bak...")
        subprocess.run([sys.executable, "-I", "-X", "utf8", CHECK_BADGES, "--bak", "--fix"], check=False)

    ra, r2, ret2, _, _ = plan(collecte()[0])
    print("   actions restantes : avant=%d renommer=%d corbeille=%d" % (len(ra), len(r2), len(ret2)))
    return 0 if not ko and not ren_ko and not ra and not r2 and not ret2 else 1


if __name__ == "__main__":
    sys.exit(main())

# annotations_log:
# [2026-12-06] Consolidation des horodates en .bak_AAAA_MM_JJ[.ext] (jours passes + mode --definitif), resolution des collisions (identique/cible plus recente -> corbeille), badge Trash avant corbeille et appel Check_badges_fiches --bak --fix
# [2026-12-06] Normalisation fichier.ext.bak_... -> fichier.bak_AAAA_MM_JJ.ext et remplacement de l'ancienne cible en collision si l'horodate est plus recent
