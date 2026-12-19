"""Relevé des indicateurs d'inégalité de revenu (INE, díptico « Desigualdad de ingresos 2022-2025 »).

La copie du díptico est TRONQUÉE (Common Crawl a coupé le PDF à 5 Mio sur 7 268 292 octets : plus d'arbre des pages,
``pdftotext`` échoue). Le flux de contenu de la page des tableaux (objet 2) est pourtant complet : on le décompresse,
on rejoue les opérateurs de texte (Tm, Td, cm) et l'on regroupe les caractères par coordonnées. Valeurs LUES, jamais
calculées. Écrit ``data/series/inegalites.csv``. Le corpus est ``$PY_CORPUS``.

    PYTHONPATH=src uv run --with xlrd python -m reperes_paraguay.releve_inegalites
"""

from __future__ import annotations

import os
import re
import zlib
from collections import defaultdict
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
PDF = CORPUS / "ephc-annuelle/doc/Diptico_desigualdad_ingresos_2022-2025_INE.pdf"
OBJET = 2
SORTIE = Path("data/series/inegalites.csv")
XLS_ANCIEN = CORPUS / "ine/ingresos/desigualdad-1997-2022.xls"
SOURCE_ANCIEN = "ine-desigualdad-1997-2022-ponderacion-anterior"
INDICATEURS = ("gini", "gini_topcoding", "dlm", "p90_p10")
AIRES = ("Total", "Urbana", "Rural")
DEPARTEMENTS = ("Asunción", "Concepción", "San Pedro", "Cordillera", "Guairá", "Caaguazú", "Caazapá", "Itapúa",
                "Misiones", "Paraguarí", "Alto Paraná", "Central", "Ñeembucú", "Amambay", "Canindeyú",
                "Presidente Hayes")
# Libellés tels que la couche texte les rend (lettres interverties par l'ordre de dessin des glyphes).
LIBELLES = {"Toatl país": "Total", "San Pedor": "San Pedro", "Codrillear": "Cordillera", "Paarguarí": "Paraguarí",
            "Alto Paarná": "Alto Paraná", "Centarl": "Central", "Pdte. Hayes": "Presidente Hayes"}
ENTETE = """\
# Indicateurs d'inégalité du revenu par habitant, 2022-2025 (INE, EPHC annuelle, pondération « revisión 2025 » ;
#   Boquerón, Alto Paraguay, communautés indigènes et logements collectifs exclus).
# Engendré par reperes_paraguay.releve_inegalites ; ne pas éditer à la main. Valeurs LUES.
# ine-diptico-desigualdad-2022-2025 : tableaux « Indicadores de desigualdad de ingresos por área de residencia »
#   et « … por año, según departamento ». gini = coeficiente de Gini ; gini_topcoding = Gini « top-coding
#   (suavizado) » ; dlm = desviación logarítmica media ; p90_p10 = razón P90/P10. serie = <indicateur>.<champ>,
#   champ = Total, Urbana, Rural ou le département.
# ine-desigualdad-1997-2022-ponderacion-anterior : xls « Indicadores de desigualdad de ingresos por área de residencia,
#   según año de la encuesta. Periodo 1997/98-2022 » (EPH 1997/98-2016, EPHC 2017-2022, « Cuarto trimestre. Serie
#   comparable »), pondération ANTÉRIEURE à la révision 2025 ; séries <indicateur>_1997.<champ>, cellules arrondies à
#   4 décimales ; 1997/98 noté 1997, 2000/01 noté 2000. Non raccordées aux séries 2022-2025.
# ine-deciles-2016-2022 / ine-deciles-2022-2024 : xls « Promedio y distribución del ingreso mensual per cápita … según
#   deciles » ; colonnes « Distribución porcentual » seulement : decil_<k>_part_t4.<aire> (4e trimestre, EPH 2016, EPHC
#   2017-2022, « serie comparable ») et decil_<k>_part_anual.<aire> (EPHC annuelle 2022-2024, édition antérieure à la
#   révision 2025, volumes du seul plan de sondage). Pondération ANTÉRIEURE ; non raccordées entre elles.
# ine-quintiles-estructura-2016-2022 / -2022-2024 : xls « Estructura de los ingresos familiares mensuales por quintiles
#   de ingreso per cápita mensual … según fuente de ingreso » (mêmes éditions que les déciles) : part de chaque source
#   dans le revenu des ménages du quintile (%), ingreso_<source>_{t4,anual}.<Total|Q1…Q5> (Q1 = 20 % más pobre) ;
#   cellules « (*) » (moins de 30 cas) non relevées.
serie,annee,valeur,unite,source,localisation
"""


def _unesc(b: bytes) -> str:
    b = re.sub(rb"\\\r\n?|\\\n", b"", b)
    out, i = bytearray(), 0
    while i < len(b):
        if b[i] == 92 and i + 1 < len(b):
            j, k = i + 1, b""
            while j < len(b) and len(k) < 3 and 48 <= b[j] <= 55:
                k += bytes([b[j]])
                j += 1
            if k:
                out.append(int(k, 8))
                i = j
            else:
                out.append({110: 10, 114: 13, 116: 9}.get(b[i + 1], b[i + 1]))
                i += 2
            continue
        out.append(b[i])
        i += 1
    return out.decode("latin1")


def _mul(a, b):
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2],
            a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def glyphes(pdf: Path = PDF, objet: int = OBJET) -> list[tuple[float, float, str]]:
    """Chaînes horizontales du flux de contenu, avec leur position (x, y) dans la page."""
    d = pdf.read_bytes()
    m = re.search(rb"(?<!\d)%d 0 obj.{0,400}?stream\r?\n" % objet, d, re.DOTALL)
    flux = zlib.decompressobj().decompress(d[m.end():d.find(b"endstream", m.end())])
    tok = re.compile(rb"\[(?:[^\]\\]|\\.)*\]\s*TJ|\((?:[^)\\]|\\.)*\)\s*Tj|(?:-?[\d.]+\s+){6}(?:Tm|cm)"
                     rb"|(?:-?[\d.]+\s+){2}T[dD]|BT|\bq\b|\bQ\b", re.DOTALL)
    tm, lm, ctm, pile, res = [1, 0, 0, 1, 0, 0], [0, 0], [1, 0, 0, 1, 0, 0], [], []
    for t in tok.finditer(flux):
        x = t.group(0)
        if x.endswith(b"Tm"):
            tm = list(map(float, x.split()[:6]))
            lm = tm[4:]
        elif x.endswith(b"cm"):
            ctm = _mul(list(map(float, x.split()[:6])), ctm)
        elif x == b"q":
            pile.append(ctm[:])
        elif x == b"Q":
            ctm = pile.pop()
        elif x == b"BT":
            tm, lm = [1, 0, 0, 1, 0, 0], [0, 0]
        elif x.endswith((b"Td", b"TD")):
            dx, dy = map(float, x.split()[:2])
            lm = [lm[0] + dx * tm[0] + dy * tm[2], lm[1] + dx * tm[1] + dy * tm[3]]
            tm = tm[:4] + lm
        else:
            s = "".join(_unesc(y) for y in re.findall(rb"\(((?:[^)\\]|\\.)*)\)", x, re.DOTALL))
            p = _mul(tm, ctm)
            if abs(p[1]) < 0.5:  # en-têtes verticaux écartés
                res.append((p[4], p[5], s))
    return res


def _lignes(gl, xmin, xmax, tol=1.6):
    """Regroupe les glyphes d'une bande x en lignes (y proches), chaque ligne en mots séparés par les blancs."""
    par_y = defaultdict(list)
    for x, y, s in gl:
        if xmin <= x <= xmax:
            par_y[round(y)].append((x, s))
    lignes, ys = [], sorted(par_y, reverse=True)
    for y in ys:
        cars = sorted(par_y[y])
        texte, dernier = "", None
        for x, s in cars:
            if dernier is not None and x - dernier > 2.5:
                texte += " "
            texte += s
            dernier = x + 2.2 * len(s)
        lignes.append((y, texte))
    return lignes


NOMBRE = re.compile(r"\d+,\d{3}")
XFIN = 630  # bord droit du tableau par département (x ≈ 9-620) ; étiquettes des graphiques au-delà de 640


def releve(gl=None) -> list[dict]:
    gl = glyphes() if gl is None else gl
    rows = []
    # Tableau par aire : lignes « 2022 … 2025 » suivies de 12 nombres (Total, Urbana, Rural × 4 indicateurs).
    for y, t in _lignes(gl, 0, 10_000):
        m = re.match(r"^(202[2-5])\s+(.*)$", t.strip())
        if m and len(NOMBRE.findall(m.group(2))) == 12:
            v = NOMBRE.findall(m.group(2))
            for a, aire in enumerate(AIRES):
                for i, ind in enumerate(INDICATEURS):
                    rows.append({"champ": aire, "annee": int(m.group(1)), "indicateur": ind,
                                 "valeur": v[4 * a + i], "loc": "cuadro por área de residencia"})
    assert len(rows) == 4 * 3 * 4, len(rows)
    # Tableau par département : nom, puis 4 années × (gini, gini_topcoding, dlm, p90_p10). La couche texte insère des
    # blancs dans les noms et, pour les premières lignes, dessine la colonne P90/P10 un point plus haut (ou les autres
    # colonnes un point plus bas) : on réunit la ligne du nom et ses voisines à ±1,6 point.
    noms = {**{d: d for d in DEPARTEMENTS}, **LIBELLES}
    cle = {n.replace(" ", ""): v for n, v in noms.items()}
    lignes = _lignes(gl, 0, XFIN)
    for y, t in lignes:
        lettres = re.match(r"^([^\d]+)", t.strip())
        champ = cle.get(lettres.group(1).replace(" ", "")) if lettres else None
        if champ is None:
            continue
        groupes = [NOMBRE.findall(t2.replace(lettres.group(1), "", 1) if y2 == y else t2)
                   for y2, t2 in lignes if abs(y2 - y) <= 1.6]
        groupes = [g for g in groupes if g]
        if len(groupes) == 1:
            v = groupes[0]
        else:
            g12 = next(g for g in groupes if len(g) == 12)
            g4 = next(g for g in groupes if len(g) == 4)
            v = [w for a in range(4) for w in g12[3 * a:3 * a + 3] + [g4[a]]]
        assert len(v) == 16, (champ, t)
        if champ == "Total":  # ligne « Total país » du tableau départemental : contrôlée contre le tableau par aire
            assert v == [r["valeur"] for r in rows[:48] if r["champ"] == "Total"], v
            continue
        for a in range(4):
            for i, ind in enumerate(INDICATEURS):
                rows.append({"champ": champ, "annee": 2022 + a, "indicateur": ind, "valeur": v[4 * a + i],
                             "loc": "cuadro por departamento"})
    assert len(rows) == 48 + 16 * 16, len(rows)
    return rows


def releve_ancien(xls: Path = XLS_ANCIEN) -> list[str]:
    """Série 1997/98-2022 à l'ancienne pondération : une ligne par année, 4 indicateurs × (Total, Urbana, Rural)."""
    import xlrd

    ws = xlrd.open_workbook(str(xls)).sheet_by_index(0)
    out = []
    for i in range(ws.nrows):
        r = [c for c in ws.row_values(i) if c != ""]
        if len(r) == 13 and (isinstance(r[0], float) or str(r[0]).startswith(("1997/", "2000/"))):
            annee = int(str(r[0])[:4]) if isinstance(r[0], str) else int(r[0])
            for k, v in enumerate(r[1:]):
                ind, champ = INDICATEURS[k % 4], AIRES[k // 4]
                out.append(f"{ind}_1997.{champ},{annee},{v:.4f},indice,{SOURCE_ANCIEN},xls 1997/98-2022 fila {r[0]}\n")
    assert len(out) == 24 * 12, len(out)
    return out


DECILES = (("ine/ingresos/deciles-2016-2022.xls", "t4", "ine-deciles-2016-2022", range(2016, 2023)),
           ("ine/ingresos/deciles-2022-2024.xls", "anual", "ine-deciles-2022-2024", range(2022, 2025)))


def releve_deciles() -> list[str]:
    """Part de chaque décile dans le revenu par habitant (%), total et aires ; contrôle : somme = 100 à 0,05."""
    import xlrd

    out = []
    for fichier, suffixe, source, annees in DECILES:
        ws = xlrd.open_workbook(str(CORPUS / fichier)).sheet_by_index(0)
        annee, vus = None, []
        for i in range(ws.nrows):
            r = ws.row_values(i)[1:]  # colonne A vide
            lib = r[0]
            if isinstance(lib, float) and lib > 1990 and not any(isinstance(x, float) for x in r[1:]):
                annee, k = int(lib), 0
                vus.append(annee)
                continue
            if annee is None or not isinstance(r[4], float) or str(lib).strip() == "Total":
                continue
            k += 1
            for aire, v in zip(AIRES, r[4:7]):
                out.append(f"decil_{k}_part_{suffixe}.{aire},{annee},{v:.4f},%,{source},deciles {annee} fila {i + 1}\n")
        if vus != list(annees):
            raise ValueError(f"{fichier} : années {vus}")
        for a in annees:
            for aire in AIRES:
                s = sum(float(l.split(",")[2]) for l in out
                        if l.startswith("decil_") and f"_part_{suffixe}.{aire}," in l and l.split(",")[1] == str(a))
                assert abs(s - 100) < 0.05, (fichier, a, aire, s)
    return out


QUINTILES = (("ine/ingresos/quintiles-estructura-2016-2022.xls", "t4", "ine-quintiles-estructura-2016-2022",
              range(2016, 2023)),
             ("ine/ingresos/quintiles-estructura-2022-2024.xls", "anual", "ine-quintiles-estructura-2022-2024",
              range(2022, 2025)))
SOURCES_REVENU = {  # libellé (sans « Ing. », « Ing », espaces et appels de note) → suffixe
    "Ingresos laborales": "laborales", "por ayuda familiar del país": "ayuda_pais",
    "por ayuda familiar del exterior": "ayuda_exterior", "por jubilación o pensión": "jubilacion",
    "del Estado Monetario Tekopora": "tekopora", "del Estado Monetario Tekoporã": "tekopora",
    "del Estado Monetario Adulto Mayor": "adulto_mayor", "Otros ingresos": "otros",
    "Ingreso por Ñangareko": "nangareko", "Ingreso por Pytyvo": "pytyvo", "Ingreso por Pytyvõ": "pytyvo",
    "Ingreso adicional por Tekopora": "tekopora_adicional", "por almuerzo o cena": "almuerzo"}
CHAMPS_Q = ("Total", "Q1", "Q2", "Q3", "Q4", "Q5")


def releve_quintiles() -> list[str]:
    """Structure du revenu des ménages par source et quintile ; contrôle : chaque colonne somme à 100 (± 0,05)
    quand aucune cellule n'est masquée."""
    import xlrd

    out = []
    for fichier, suffixe, source, annees in QUINTILES:
        ws = xlrd.open_workbook(str(CORPUS / fichier)).sheet_by_index(0)
        annee, vus, sommes, masque = None, [], {}, set()
        for i in range(ws.nrows):
            r = ws.row_values(i)[1:]
            lib = r[0]
            if isinstance(lib, float) and lib > 1990:
                annee = int(lib)
                vus.append(annee)
                continue
            lib = re.sub(r"\s+", " ", re.sub(r"^Ing\.? ", "", str(lib).strip())).rstrip("0123456789/ ")
            if annee is None or lib == "TOTAL" or not isinstance(r[1], float):
                continue
            if lib not in SOURCES_REVENU:
                raise ValueError(f"{fichier} : libellé inconnu {lib!r} ({annee})")
            for champ, v in zip(CHAMPS_Q, r[1:7]):
                if not isinstance(v, float):
                    masque.add((annee, champ))
                    continue
                sommes[(annee, champ)] = sommes.get((annee, champ), 0) + v
                out.append(f"ingreso_{SOURCES_REVENU[lib]}_{suffixe}.{champ},{annee},{v:.4f},%,{source},"
                           f"quintiles {annee} fila {i + 1}\n")
        if vus != list(annees):
            raise ValueError(f"{fichier} : années {vus}")
        for cle, s in sommes.items():
            assert cle in masque or abs(s - 100) < 0.05, (fichier, cle, s)
    return out


def ecrire(rows, sortie: Path = SORTIE, ancien: list[str] | None = None) -> None:
    with sortie.open("w", encoding="utf-8") as f:
        f.write(ENTETE)
        for r in rows:
            f.write(f"{r['indicateur']}.{r['champ']},{r['annee']},{r['valeur'].replace(',', '.')},indice,"
                    f"ine-diptico-desigualdad-2022-2025,{r['loc']}\n")
        f.writelines(ancien or [])


if __name__ == "__main__":
    r = releve()
    ecrire(r, ancien=releve_ancien() + releve_deciles() + releve_quintiles())
    print(f"{len(r)} valeurs → {SORTIE}")
