"""Séries BCP « Cuentas Nacionales Anuales » (informes de cierre 2022-2025), base 2014.

Valeurs LUES dans les informes (corpus ${POLICY_GUIDES_SOURCES}/paraguay/corpus/bcp/), jamais
calculées. Chaque valeur est retrouvée sur sa page du PDF (pdftotext) ; les identités sont contrôlées.
Écrit : data/series/bcp-cna-editions.csv (instantané long) et data/seriescache/<id>.csv ;
contrôles : data/series/bcp-cna-controles.csv. Une édition = une année (l'informe de l'année N
ne publie que N) ; aucune édition n'est raccordée à une autre.
Usage : uv run --with-editable ../../socle-socio-fiscal python scripts/series_py_cna.py
"""
import csv, os, re, subprocess
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parent.parent
CORPUS = Path(os.environ.get("POLICY_GUIDES_SOURCES", Path.home() / "data/policy-guides-sources")) / "paraguay/corpus/bcp"
ED = {2022: "CNA 2022", 2023: "CNA 2023", 2024: "CNA 2024 (préliminaire)", 2025: "CNA 2025 (préliminaire)"}
PDF = {a: f"informe-cna-{a}.pdf" for a in ED}

# CEI : millions de PYG courants. code SCN 2008 -> (libellé, {année: valeur})
CEI = {
 "B.1*g": ("Produit intérieur brut (PIB)", {2022: 292946789, 2023: 314281973, 2024: 338236551, 2025: 370980924}),
 "B.5*g": ("Revenu national brut (INB)", {2022: 283452618, 2023: 302662343, 2024: 325075890, 2025: 356763242}),
 "B.6": ("Revenu disponible brut (IDB)", {2022: 287221464, 2023: 307586242, 2024: 333063224, 2025: 367653022}),
 "P.3": ("Consommation finale", {2022: 226485074, 2023: 245512191, 2024: 265713448, 2025: 286982858}),
 "B.8g": ("Épargne brute", {2022: 60736390, 2023: 62074050, 2024: 67349776, 2025: 80670165}),
 "P.5": ("Formation brute de capital", {2022: 81106523, 2023: 63354170, 2024: 78162698, 2025: 89332097}),
 "B.12": ("Solde courant avec le reste du monde", {2022: -20370132, 2023: -1280120, 2024: -10812922, 2025: -8661932}),
}
# Parts (%) par secteur : ordre S.11, S.12, S.13, S.14
PARTS = {
 "B.1g": ("Part du VAB par secteur institutionnel", {2022: (56.2, 5.8, 9.7, 28.2), 2023: (56.6, 6.0, 9.8, 27.6), 2024: (57.3, 6.1, 9.6, 27.1), 2025: (58.5, 5.7, 9.4, 26.4)}),
 "D.1": ("Part de la rémunération des salariés payée, par secteur", {2022: (47.4, 4.5, 29.7, 18.5), 2023: (47.9, 4.7, 29.5, 17.9), 2024: (48.8, 4.8, 28.7, 17.7), 2025: (49.9, 4.4, 28.5, 17.1)}),
 "B.2g": ("Part de l'excédent brut d'exploitation, par secteur", {2022: (80.5, 8.2, None, 11.4), 2023: (80.7, 8.3, None, 11.0), 2024: (81.2, 8.4, None, 10.5), 2025: (82.3, 7.9, None, 9.8)}),
}
SECT = ["S.11", "S.12", "S.13", "S.14"]
SEC_LIB = {"S.11": "sociétés non financières", "S.12": "sociétés financières", "S.13": "administrations publiques (Gobierno)", "S.14": "ménages (Hogares)"}


def pages(a):
    txt = subprocess.run(["pdftotext", "-layout", str(CORPUS / PDF[a]), "-"], capture_output=True, text=True).stdout
    return txt.split("\f")


def fmt(v):
    return f"{abs(v):,}".replace(",", ".")


def trouve(pg, a, motif):
    for i, p in enumerate(pg, 1):
        if re.search(motif, re.sub(r"\s+", " ", p)):
            return i
    raise SystemExit(f"introuvable {a} {motif}")


lignes, ctl, sonde = [], [], 0
for a in ED:
    pg = pages(a)
    for code, (lib, vals) in CEI.items():
        s = fmt(vals[a])
        p = trouve(pg, a, re.escape(s))
        sonde += 1
        lignes.append(dict(source=PDF[a], edition=ED[a], page_pdf=p, tableau="Cuentas Económicas Integradas", code=code, secteur="S.1/S.2",
                           operation=lib, annee=a, unite="millions PYG courants", valeur=vals[a]))
    for code, (lib, d) in PARTS.items():
        for sec, v in zip(SECT, d[a]):
            if v is None:
                continue
            s = f"{v:.1f}".replace(".", ",") + "%"
            # 2025 gráfico 8 et 2024 : nombres du graphique sans « % » ; on cherche le nombre
            p = None
            for i, t in enumerate(pg, 1):
                t = re.sub(r"\s+", " ", t)
                if not re.search(r"sector(es)? institucional|Sociedades [Nn]o [Ff]inancieras", t):
                    continue
                if re.search(r"(?<![\d,])" + re.escape(f"{v:.1f}".replace(".", ",")) + r"(?![\d])", t):
                    p = i
                    break
            if p is None:
                raise SystemExit(f"part introuvable {a} {code} {sec} {v}")
            sonde += 1
            lignes.append(dict(source=PDF[a], edition=ED[a], page_pdf=p, tableau="VAB par secteur institutionnel (texte du §3 / gráficos 8-9)", code=code, secteur=sec,
                               operation=lib + " — " + SEC_LIB[sec], annee=a, unite="% du total", valeur=v))
    # contrôles (unité du dernier chiffre imprimé : 1 million ; arrondi = 0,5 par valeur imprimée en jeu)
    g = lambda c: CEI[c][1][a]
    def ident(nom, ecart, n):
        tol = 0.5 * n
        ctl.append(dict(edition=ED[a], annee=a, controle=nom, ecart=ecart, tolerance=tol, resultat="ok" if abs(ecart) <= tol else "ECART"))
    ident("B.6 = P.3 + B.8g", g("B.6") - g("P.3") - g("B.8g"), 3)
    ident("B.12 = B.8g - P.5", g("B.12") - (g("B.8g") - g("P.5")), 3)
    for code, (lib, d) in PARTS.items():
        tot = sum(x for x in d[a] if x is not None)
        n = sum(1 for x in d[a] if x is not None)
        ident(f"somme des parts {code} = 100 %", round(tot - 100, 1), n) if False else ctl.append(
            dict(edition=ED[a], annee=a, controle=f"somme des parts {code} = 100", ecart=round(tot - 100, 1), tolerance=round(0.05 * n, 2),
                 resultat="ok" if abs(tot - 100) <= 0.05 * n + 1e-9 else "ECART"))
    ctl.append(dict(edition=ED[a], annee=a, controle="B.5*g <= B.1*g (rentes nettes versées)", ecart=g("B.5*g") - g("B.1*g"), tolerance="", resultat="info"))

# croisement : PIB de l'édition vs Anexo 2026-12-16 (millésimes révisés, écart attendu)
anexo = {}
for l in open(RACINE / "data/series/macro.csv", encoding="utf-8"):
    m = re.match(r"pib\.nominal,(\d{4}),([\d.]+),", l)
    if m:
        anexo[int(m[1])] = float(m[2]) * 1000
for a in ED:
    if a in anexo:
        e = CEI["B.1*g"][1][a] - anexo[a]
        ctl.append(dict(edition=ED[a], annee=a, controle="PIB édition − PIB Anexo 2026-12-16 (révision de millésime)", ecart=round(e), tolerance=1,
                        resultat="ok" if abs(e) <= 1 else "révision (informatif)"))

champs = ["source", "edition", "page_pdf", "tableau", "code", "secteur", "operation", "annee", "unite", "valeur"]
for f, rows, cs in [("data/series/bcp-cna-editions.csv", lignes, champs),
                    ("data/series/bcp-cna-controles.csv", ctl, ["edition", "annee", "controle", "ecart", "tolerance", "resultat"])]:
    (RACINE / f).parent.mkdir(parents=True, exist_ok=True)
    with open(RACINE / f, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cs)
        w.writeheader(); w.writerows(rows)

# cache : un fichier par (code, secteur) ; période = année ; base = édition (jamais raccordée)
ids = {}
for r in lignes:
    sid = "py.bcp_cna_" + r["code"].replace("*", "").replace(".", "").lower() + ("" if r["secteur"] == "S.1/S.2" else "_" + r["secteur"].replace(".", "").lower())
    ids.setdefault(sid, []).append(dict(periode=r["annee"], valeur=r["valeur"], base=f"2014 — {r['edition']}",
                                        source=f"BCP, Informe de cierre {r['edition']}, {r['tableau']}, p. {r['page_pdf']}"))
for sid, rows in ids.items():
    cache.ecrire(sid, rows, RACINE / "data/seriescache")
    assert len(cache.lire(sid, RACINE / "data/seriescache")) == len(rows)
ecarts = [c for c in ctl if c["resultat"] == "ECART"]
print(f"{len(lignes)} valeurs, {sonde} retrouvées sur leur page, {len(ids)} séries au cache")
print(f"contrôles : {len(ctl)} ; ok {sum(c['resultat']=='ok' for c in ctl)} ; ECART {len(ecarts)}")
for c in ecarts:
    print("  ECART", c["edition"], c["controle"], c["ecart"], "tol", c["tolerance"])
