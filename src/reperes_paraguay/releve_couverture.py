"""Relevé de la couverture des pensions et des cotisations d'après les tableaux de l'INE (EPH/EPHC, ancienne pondération).

Trois classeurs de la page « Otros temas sociales » de l'INE, copiés depuis Wayback (``corpus/ine/seguridad-social``,
PROVENANCE.md) :

- ``tipo-pension-60-2016-2020.xls`` : part des 60 ans et plus qui perçoivent une pension, par type, 2016-2020
  (quatrième trimestre, « serie comparable ») ; contrôle : somme des types = « alguna pensión » à 0,15 près ;
- ``seguridad-social-1997-2022.xls`` : part des salariés de 10 ans et plus qui cotisent à un régime de retraite,
  1997/98-2022 (hors employés domestiques) ; contrôle : effectif total = urbain + rural ;
- ``seguridad-social-60-2021.xls`` : salariés de 60 ans et plus qui cotisent, 2021.

Valeurs LUES, jamais calculées. Écrit ``data/series/couverture.csv``.

    PYTHONPATH=src uv run --with xlrd python -m reperes_paraguay.releve_couverture
"""

from __future__ import annotations

import os
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
DOSSIER = CORPUS / "ine/seguridad-social"
SORTIE = Path("data/series/couverture.csv")
AIRES = ("Total", "Urbana", "Rural")
TYPES = {"Total de adultos mayores que reciben alguna pensión": "alguna",
         "Perceptores de Jubilación": "jubilacion", "Perceptores de Tekopora": "tekopora",
         "Perceptores de Pensión": "pension", "Perceptores de divorcio o cuidado de hijos": "divorcio",
         "Perceptores Ley de Adulto mayor": "adulto_mayor", "Total": "poblacion"}
ENTETE = """\
# Couverture des pensions et des cotisations, d'après les tableaux de l'INE (ancienne pondération, quatrième
#   trimestre, « serie comparable » ; Boquerón et Alto Paraguay exclus). Corpus : ine/seguridad-social (PROVENANCE).
# Engendré par reperes_paraguay.releve_couverture ; ne pas éditer à la main. Valeurs LUES.
# pension60.<type>.<aire> : % des 60 ans et plus qui perçoivent ce type de pension (pension60.poblacion = effectif) ;
#   types : alguna (au moins une), jubilacion, tekopora, pension, divorcio (divorce ou garde d'enfants),
#   adulto_mayor (pension alimentaire « Ley de Adulto mayor ») ; source ine-pension-60-2016-2020.
# aporte_asal.<aire> : % des salariés de 10 ans et plus (hors employés domestiques) qui cotisent à un régime de
#   retraite ; aporte_asal_n.<aire> : effectif ; 1997/98 et 2000/01 placés en 1997 et 2000 ;
#   source ine-seguridad-social-1997-2022.
# aporte_asal60.<sexe> : % des salariés de 60 ans et plus qui cotisent, 2021 ; source ine-seguridad-social-60-2021.
serie,annee,valeur,unite,source,localisation
"""


def _ws(nom: str):
    import xlrd

    return xlrd.open_workbook(str(DOSSIER / nom)).sheet_by_index(0)


def releve_pension60() -> list[str]:
    ws = _ws("tipo-pension-60-2016-2020.xls")
    annees = [int(v) for v in ws.row_values(2) if isinstance(v, float)]
    assert annees == list(range(2016, 2021)), annees
    out, val = [], {}
    for i in range(ws.nrows):
        lib = str(ws.cell_value(i, 1)).strip()
        if lib not in TYPES:
            continue
        nums = [v for v in ws.row_values(i)[2:] if v != ""]
        assert len(nums) == 15, (lib, nums)
        for k, v in enumerate(nums):
            a, aire = annees[k // 3], AIRES[k % 3]
            val[TYPES[lib], aire, a] = v
            unite = "personas" if TYPES[lib] == "poblacion" else "%"
            out.append(f"pension60.{TYPES[lib]}.{aire},{a},{v:.10g},{unite},ine-pension-60-2016-2020,fila {i + 1}\n")
    for a in annees:
        for aire in AIRES:
            s = sum(val[t, aire, a] for t in ("jubilacion", "tekopora", "pension", "divorcio", "adulto_mayor"))
            assert abs(s - val["alguna", aire, a]) < 0.15, (a, aire, s, val["alguna", aire, a])
        assert val["poblacion", "Total", a] == val["poblacion", "Urbana", a] + val["poblacion", "Rural", a]
    return out


def releve_aporte() -> list[str]:
    ws = _ws("seguridad-social-1997-2022.xls")
    entete = [v for v in ws.row_values(3) if v != ""]
    annees = [int(str(v)[:4]) if isinstance(v, str) else int(v) for v in entete]
    assert len(annees) == 24 and annees[0] == 1997 and annees[-1] == 2022, annees
    out, bloc, val = [], None, {}
    for i in range(ws.nrows):
        lib = str(ws.cell_value(i, 1)).strip()
        if lib in ("Porcentaje", "Valor absoluto"):
            bloc = "aporte_asal" if lib == "Porcentaje" else "aporte_asal_n"
            continue
        aire = "Total" if lib.startswith("Total país") else lib if lib in AIRES else None
        if bloc is None or aire is None:
            continue
        nums = [v for v in ws.row_values(i)[2:] if v != ""]
        assert len(nums) == 24, (lib, len(nums))
        for a, v in zip(annees, nums):
            val[bloc, aire, a] = v
            unite = "%" if bloc == "aporte_asal" else "personas"
            out.append(f"{bloc}.{aire},{a},{v:.10g},{unite},ine-seguridad-social-1997-2022,fila {i + 1}\n")
    for a in annees:
        assert val["aporte_asal_n", "Total", a] == val["aporte_asal_n", "Urbana", a] + val["aporte_asal_n", "Rural", a]
    return out


def releve_aporte60() -> list[str]:
    ws = _ws("seguridad-social-60-2021.xls")
    out = []
    for i in range(ws.nrows):
        lib = str(ws.cell_value(i, 1)).strip()
        if lib.startswith("Aporta"):
            nums = [v for v in ws.row_values(i)[2:] if v != ""]
            for champ, v in zip(("Total", "Hombres", "Mujeres"), nums):
                out.append(f"aporte_asal60.{champ},2021,{v:.10g},%,ine-seguridad-social-60-2021,fila {i + 1}\n")
    assert len(out) == 3, out
    return out


def releve() -> list[str]:
    return releve_pension60() + releve_aporte() + releve_aporte60()


if __name__ == "__main__":
    lignes = releve()
    SORTIE.write_text(ENTETE + "".join(lignes), encoding="utf-8")
    print(f"{len(lignes)} valeurs → {SORTIE}")
