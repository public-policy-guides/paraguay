"""Relevé des statistiques comparées des sept caisses de retraite d'après le bulletin du MTESS.

*Boletín Estadístico de Seguridad Social 2025* (MTESS), « Estadísticas comparadas », cuadros 67 à 72
(pp. 122-124 imprimées) : cotisants actifs, retraités et pensionnés, rapport actifs/pensionnés, salaire moyen
des cotisants, prestation moyenne et rapport prestation/salaire, par caisse, décembre 2020-2024.

Lecture de la couche texte (``pdftotext -layout``) ; chaque nombre est rattaché à l'année dont l'en-tête est le plus
proche par la position de sa fin de colonne (les cases vides — CAJUBI 2022 — restent vides). Contrôles :

- cuadros 67-68 : ligne Total = somme des caisses présentes (2022 : sans la CAJUBI) ;
- cuadro 69 : rapport publié = cotisants / pensionnés à 0,005 près ;
- cuadro 72 : rapport publié = prestation moyenne / salaire moyen à 0,05 point près.

Valeurs LUES, jamais calculées. Écrit ``data/series/cajas.csv``.

    PYTHONPATH=src uv run python -m reperes_paraguay.releve_cajas
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
PDF = CORPUS / "mtess/boletin-seguridad-social-2025.pdf"
SORTIE = Path("data/series/cajas.csv")
ANNEES = list(range(2020, 2025))
CAJAS = {"IPS": "ips", "Fiscal": "fiscal", "Bancaria": "bancaria", "Municipal": "municipal",
         "ANDE": "ande", "CAJUBI": "cajubi", "Ferroviaria": "ferroviaria", "Total": "total"}
# cuadro → (indicateur, unité, page imprimée)
CUADROS = {67: ("cotizantes", "personas", 122), 68: ("pasivos", "personas", 122),
           69: ("ratio", "cotizantes por jubilado/pensionado", 123),
           70: ("salario", "PYG por mes", 124), 71: ("beneficio", "PYG por mes", 124),
           72: ("tasa", "% del salario promedio", 125)}
ENTETE = """\
# Statistiques comparées des caisses de retraite, décembre 2020-2024, d'après le MTESS, Boletín Estadístico de
#   Seguridad Social 2025, cuadros 67-72 (corpus/mtess/boletin-seguridad-social-2025.pdf).
# Engendré par reperes_paraguay.releve_cajas ; ne pas éditer à la main. Valeurs LUES.
# caja.<indicateur>.<caisse> ; indicateurs : cotizantes (cotisants actifs), pasivos (retraités et pensionnés),
#   ratio (cotisants par pensionné, publié), salario (salaire moyen des cotisants), beneficio (prestation moyenne),
#   tasa (prestation moyenne en % du salaire moyen, publiée). Caisses : ips, fiscal, bancaria, municipal, ande,
#   cajubi, ferroviaria, total (cuadros 67, 68, 70, 71). CAJUBI 2022 : case vide dans la source.
serie,annee,valeur,unite,source,localisation
"""

_NOMBRE = re.compile(r"\d[\d.]*(?:,\d+)?%?")


def _texte() -> list[str]:
    return subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True,
                          check=True).stdout.splitlines()


def _valeur(s: str) -> float:
    s = s.rstrip("%")
    return float(s.replace(".", "").replace(",", ".")) if "," in s else float(s.replace(".", ""))


def releve_cuadro(lignes: list[str], n: int) -> dict[str, dict[int, float]]:
    # dernière occurrence du titre : la première est celle de l'index des cuadros
    debut = max(i for i, l in enumerate(lignes) if re.match(rf"^\s*Cuadro {n}:", l))
    en_tete = next(i for i in range(debut, debut + 14) if all(str(a) in lignes[i] for a in ANNEES))
    fins = [lignes[en_tete].index(str(a)) + 4 for a in ANNEES]
    out: dict[str, dict[int, float]] = {}
    for l in lignes[en_tete + 1:en_tete + 15]:
        if l.strip().startswith("Fuente"):
            break
        nom = l.split()[0] if l.split() else ""
        if nom not in CAJAS:
            continue
        vals = {}
        for m in _NOMBRE.finditer(l[len(l) - len(l.lstrip()) + len(nom):]):
            fin = m.end() + len(l) - len(l.lstrip()) + len(nom)
            a = ANNEES[min(range(5), key=lambda k: abs(fins[k] - fin))]
            assert a not in vals, (n, nom, l)
            vals[a] = _valeur(m.group())
        out[CAJAS[nom]] = vals
    return out


def releve() -> dict[str, dict[str, dict[int, float]]]:
    lignes = _texte()
    t = {CUADROS[n][0]: releve_cuadro(lignes, n) for n in CUADROS}
    for ind in ("cotizantes", "pasivos"):
        for a in ANNEES:
            somme = sum(v[a] for c, v in t[ind].items() if c != "total" and a in v)
            assert somme == t[ind]["total"][a], (ind, a, somme)
    for c, v in t["ratio"].items():
        for a, r in v.items():
            assert abs(t["cotizantes"][c][a] / t["pasivos"][c][a] - r) <= 0.005, (c, a)
    for c, v in t["tasa"].items():
        for a, r in v.items():
            assert abs(100 * t["beneficio"][c][a] / t["salario"][c][a] - r) <= 0.05, (c, a, r)
    assert len(t["cotizantes"]) == 8 and 2022 not in t["cotizantes"]["cajubi"]
    return t


NOMS = {"ips": "IPS", "fiscal": "Caja Fiscal", "bancaria": "Caja Bancaria", "municipal": "Caja Municipal",
        "ande": "Caja de la ANDE", "cajubi": "CAJUBI (Itaipú)", "ferroviaria": "Caja Ferroviaria"}
TEXTES = {
    "en": {"titre": "The seven pension funds followed by the MTESS, December 2024",
           "cols": ("Fund", "Active contributors", "Pensioners", "Contributors per pensioner",
                    "Average wage (PYG a month)", "Average benefit (PYG a month)", "Benefit / wage (%)"),
           "source": "Source: MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-72 "
                     "[@mtess_bess_2025, pp. 122-125].",
           "note": "Note: stocks and averages for December 2024, from the administrative records of the funds as "
                   "harmonised by the MTESS. Pensioners include survivors. The ratio of contributors to "
                   "pensioners and the benefit-to-wage ratio are those published by the MTESS. Funds are "
                   "ordered by number of contributors."},
    "es": {"titre": "Las siete cajas de jubilaciones relevadas por el MTESS, diciembre de 2024",
           "cols": ("Caja", "Cotizantes activos", "Jubilados/pensionados", "Cotizantes por jubilado/pensionado",
                    "Salario promedio (PYG por mes)", "Beneficio promedio (PYG por mes)",
                    "Beneficio / salario (%)"),
           "source": "Fuente: MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-72 "
                     "[@mtess_bess_2025, pp. 122-125].",
           "note": "Nota: stocks y promedios de diciembre de 2024, a partir de los registros administrativos de las "
                   "cajas armonizados por el MTESS. Los jubilados/pensionados incluyen a los pensionados por "
                   "sobrevivencia. La relación entre cotizantes y jubilados/pensionados y la relación entre "
                   "beneficio y salario son las publicadas por el MTESS. Las cajas se ordenan por número de "
                   "cotizantes."},
}


def _fmt(x: float, langue: str, decimales: int = 0) -> str:
    s = f"{x:,.{decimales}f}"
    return s if langue == "en" else s.replace(",", "\0").replace(".", ",").replace("\0", ".")


def tableau(t: dict, langue: str, annee: int = 2024) -> str:
    """Tableau Markdown de la coupe ``annee`` (classe « prose » : pas d'année en en-tête ni en colonne)."""
    x = TEXTES[langue]
    lignes = ["<!-- Engendré par reperes_paraguay.releve_cajas ; ne pas éditer à la main. -->", "",
              "| " + " | ".join(x["cols"]) + " |", "|---|" + "---:|" * 6]
    for c in sorted(NOMS, key=lambda c: -t["cotizantes"][c][annee]):
        lignes.append("| " + " | ".join([
            NOMS[c], _fmt(t["cotizantes"][c][annee], langue), _fmt(t["pasivos"][c][annee], langue),
            _fmt(t["ratio"][c][annee], langue, 2), _fmt(t["salario"][c][annee], langue),
            _fmt(t["beneficio"][c][annee], langue), _fmt(t["tasa"][c][annee], langue, 1)]) + " |")
    lignes += ["", f": {x['titre']} {{#tbl-retraites-cajas .striped}}", "", x["source"], "", x["note"], ""]
    return "\n".join(lignes)


def chemin_tableau(langue: str, racine: Path = Path(".")) -> Path:
    return racine / "site" / langue / "retraites" / "_gen" / "cajas-2024.md"


def depuis_csv(chemin: Path = SORTIE) -> dict[str, dict[str, dict[int, float]]]:
    """Relit ``data/series/cajas.csv`` dans la forme de `releve` (pour les tests, sans le PDF)."""
    t: dict[str, dict[str, dict[int, float]]] = {}
    for l in chemin.read_text(encoding="utf-8").splitlines():
        if l.startswith(("#", "serie,")) or not l.strip():
            continue
        serie, annee, valeur = l.split(",")[:3]
        _, ind, caja = serie.split(".")
        t.setdefault(ind, {}).setdefault(caja, {})[int(annee)] = float(valeur)
    return t


def main() -> None:
    t = releve()
    for langue in TEXTES:
        chemin_tableau(langue).write_text(tableau(t, langue), encoding="utf-8")
    lignes = []
    for n, (ind, unite, page) in CUADROS.items():
        for c, v in t[ind].items():
            for a, x in sorted(v.items()):
                x = int(x) if x == int(x) and ind not in ("ratio", "tasa") else x
                lignes.append(f"caja.{ind}.{c},{a},{x},{unite},mtess_bess_2025,cuadro {n} p. {page}")
    SORTIE.write_text(ENTETE + "\n".join(lignes) + "\n")
    print(f"{len(lignes)} valeurs → {SORTIE}")


if __name__ == "__main__":
    main()
