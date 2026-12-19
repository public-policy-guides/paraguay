"""Relevé de la pauvreté par département (INE, « Pobreza monetaria » 2025, Anexo, Cuadro N° 3, p. 26).

Lit la couche texte du PDF (``pdftotext -layout``, page 26) et écrit ``data/series/pauvrete-departements.csv``
(valeurs LUES, jamais calculées). Les valeurs entre parenthèses dans le cuadro (précision insuffisante selon
l'INE) gardent la marque ``imprecis = 1``. Le corpus est ``$PY_CORPUS``.

    PYTHONPATH=src uv run python -m reperes_paraguay.releve_pauvrete
"""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
PDF = CORPUS / "ephc-annuelle/doc/Pobreza_Monetaria_EPHC_2025_INE.pdf"
PAGE = 26
SORTIE = Path("data/series/pauvrete-departements.csv")
BLOCS = {"Pobreza total 2025 (%)": "total_pct", "Pobreza extrema 2025 (%)": "extrema_pct",
         "Pobreza total 2025 (Absoluto)": "total_personas", "Pobreza extrema 2025 (Absoluto)": "extrema_personas"}
DEPARTEMENTS = ("Asunción", "Concepción", "San Pedro", "Cordillera", "Guairá", "Caaguazú", "Caazapá", "Itapúa",
                "Misiones", "Paraguarí", "Alto Paraná", "Central", "Ñeembucú", "Amambay", "Canindeyú",
                "Presidente Hayes")
ENTETE = """\
# Pauvreté monétaire par département, 2025 (INE, EPHC 2025 annuelle ; Boquerón et Alto Paraguay exclus).
# Engendré par reperes_paraguay.releve_pauvrete ; ne pas éditer à la main. Valeurs LUES.
# ine_pobreza_monetaria_2025 : Anexo, Cuadro N° 3 « Indicadores de precisión », p. 26 : estimation, erreur
#   d'échantillonnage, coefficient de variation (%), intervalle de confiance à 95 %. imprecis = 1 : valeur
#   entre parenthèses dans le cuadro : « cifra basada en menos a 30 casos muestrales » (Asunción, pauvreté extrême).
departement,indicateur,estimacion,error,cv,ic_inf,ic_sup,imprecis,source,localisation
"""


def _nombre(x: str) -> float:
    signe = -1 if x.startswith("-") else 1  # « -(452) » : borne inférieure négative imprimée (Asunción)
    return signe * float(x.lstrip("-").strip("()").replace(".", "").replace(",", "."))


def releve(texte: str) -> list[dict]:
    lignes, bloc = [], None
    for brut in texte.splitlines():
        l = brut.strip()
        if l in BLOCS:
            bloc = BLOCS[l]
            continue
        if not bloc or not l:
            continue
        m = re.match(r"^(\D+?)\s+((?:-?\(?-?[\d.,]+\)?\s+){4}-?\(?-?[\d.,]+\)?)$", l)
        if not m:
            continue
        nom = re.sub(r"\s+", "", m.group(1))
        dep = next((d for d in DEPARTEMENTS if d.replace(" ", "") == nom), None)
        if dep is None:
            continue
        v = m.group(2).split()
        lignes.append({"departement": dep, "indicateur": bloc, "valeurs": [_nombre(x) for x in v],
                       "imprecis": int(v[0].startswith("("))})
    assert len(lignes) == 4 * len(DEPARTEMENTS), len(lignes)
    return lignes


def main() -> int:
    texte = subprocess.run(["pdftotext", "-f", str(PAGE), "-l", str(PAGE), "-layout", str(PDF), "-"],
                           capture_output=True, text=True, check=True).stdout
    out = [ENTETE]
    for r in releve(texte):
        vals = [f"{x:g}" if not x.is_integer() or "pct" in r["indicateur"] else str(int(x)) for x in r["valeurs"]]
        out.append(f'{r["departement"]},{r["indicateur"]},{",".join(vals)},{r["imprecis"]},ine_pobreza_monetaria_2025,'
                   f'"Anexo, Cuadro N° 3, p. 26"\n')
    SORTIE.write_text("".join(out), encoding="utf-8")
    print(f"releve_pauvrete : {SORTIE} écrit ({len(out) - 1} lignes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
