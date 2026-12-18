"""Figures « Ce que pèse … » des présentations de volume, en blocs Markdown statiques.

Les valeurs sont lues dans ``data/series/securite-sociale.csv`` (relevées sur pièce, jamais calculées
ici) ; pour chaque figure et chaque langue, la commande écrit :

- ``site/<l>/<volume>/_gen/poids-<slug>.png`` : le graphique (dans `_gen/`, versionné, pas `_fig/` ignoré) ;
- ``site/<l>/<volume>/_gen/poids-<slug>.md`` : le bloc à onglets (graphique, données), la ligne
  Source et la note de lecture, que le ``index.qmd`` inclut par ``{{< include _gen/poids-<slug>.md >}}``.

Aucun noyau Jupyter au rendu (comme ``socle-engendrer``) ; un fichier n'est réécrit que s'il change.

Usage : ``uv run python -m reperes_paraguay.figures_poids [--racine .]``
"""

from __future__ import annotations

import argparse
import csv
import io
from dataclasses import dataclass, field
from pathlib import Path

LANGUES = ("en", "es")
CSV = Path("data/series/securite-sociale.csv")

ONGLETS = {"en": ("Chart", "Data"), "es": ("Gráfico", "Datos")}
SOURCE = {"en": "Source", "es": "Fuente"}
NOTE = {"en": "Note", "es": "Nota"}
ANNEE = {"en": "Year", "es": "Año"}


def lire_series(chemin: Path) -> dict[str, dict[int, float]]:
    lignes = [ligne for ligne in chemin.read_text(encoding="utf-8").splitlines()
              if ligne and not ligne.startswith("#")]
    series: dict[str, dict[int, float]] = {}
    for r in csv.DictReader(lignes):
        series.setdefault(r["serie"], {})[int(r["annee"])] = float(r["valeur"])
    return series


def nombre(x: float, langue: str, decimales: int = 0) -> str:
    """799664 → « 799,664 » (en) / « 799.664 » (es) ; 8.86 → « 8.86 » / « 8,86 »."""
    s = f"{x:,.{decimales}f}"
    if langue == "es":
        s = s.replace(",", " ").replace(".", ",").replace(" ", ".")
    return s.replace("-", "−")


@dataclass
class Colonne:
    serie: str
    titre: dict[str, str]
    decimales: int = 0


@dataclass
class Figure:
    slug: str
    volume: str
    titre: dict[str, str]
    colonnes: list[Colonne]
    source: dict[str, str]
    note: dict[str, str]
    trace: str  # « barres », « panneaux », « soldes »
    etiquettes: dict[str, dict[str, str]] = field(default_factory=dict)


FIGURES = [
    Figure(
        slug="ips-cotizantes", volume="cotisations_sociales",
        titre={"en": "Active contributors to the IPS, 2020-2024 (persons, December)",
               "es": "Cotizantes activos del IPS, 2020-2024 (personas, diciembre)"},
        colonnes=[Colonne("ips.cotizantes", {"en": "Active contributors (persons)",
                                             "es": "Cotizantes activos (personas)"})],
        source={"en": "Ministry of Labour, Employment and Social Security (MTESS), *Boletín Estadístico "
                      "de Seguridad Social 2025*, cuadro 67 [@mtess_bess_2025, p. 122].",
                "es": "Ministerio de Trabajo, Empleo y Seguridad Social (MTESS), *Boletín Estadístico "
                      "de Seguridad Social 2025*, cuadro 67 [@mtess_bess_2025, p. 122]."},
        note={"en": "persons with at least one contribution, stock in December of each year, from the "
                    "administrative records of the IPS as harmonised by the MTESS; the figures may differ "
                    "from those published by the IPS. The revenue those contributions yield is not "
                    "shown: no series of it has been read in a primary source for this edition.",
              "es": "personas con al menos un aporte, stock de diciembre de cada año, a partir de los "
                    "registros administrativos del IPS armonizados por el MTESS; las cifras pueden "
                    "diferir de las que publica el IPS. No se muestra lo que recaudan esos aportes: "
                    "ninguna serie se ha leído en una fuente primaria para esta edición."},
        trace="barres",
    ),
    Figure(
        slug="retraites-effectifs", volume="retraites",
        titre={"en": "Contributors and pensioners of the IPS and of the Caja Fiscal, 2020-2024 "
                     "(persons, December)",
               "es": "Cotizantes y jubilados/pensionados del IPS y de la Caja Fiscal, 2020-2024 "
                     "(personas, diciembre)"},
        colonnes=[
            Colonne("ips.cotizantes", {"en": "IPS contributors", "es": "Cotizantes IPS"}),
            Colonne("ips.pasivos", {"en": "IPS pensioners", "es": "Jubilados/pensionados IPS"}),
            Colonne("ips.ratio_activos_pasivos", {"en": "IPS ratio", "es": "Relación IPS"}, 2),
            Colonne("cajafiscal.cotizantes", {"en": "Caja Fiscal contributors",
                                              "es": "Cotizantes Caja Fiscal"}),
            Colonne("cajafiscal.pasivos", {"en": "Caja Fiscal pensioners",
                                           "es": "Jubilados/pensionados Caja Fiscal"}),
            Colonne("cajafiscal.ratio_activos_pasivos", {"en": "Caja Fiscal ratio",
                                                         "es": "Relación Caja Fiscal"}, 2),
        ],
        source={"en": "MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-69 "
                      "[@mtess_bess_2025, p. 122].",
                "es": "MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-69 "
                      "[@mtess_bess_2025, p. 122]."},
        note={"en": "stocks in December of each year, from the administrative records of the funds as "
                    "harmonised by the MTESS. Pensioners include survivors. The ratio is the number of "
                    "active contributors per pensioner, as published by the MTESS (cuadro 69). The "
                    "counts of the Ministry of Economy and Finance for the Caja Fiscal follow other "
                    "definitions and are not added to this series.",
              "es": "stocks de diciembre de cada año, a partir de los registros administrativos de las "
                    "cajas armonizados por el MTESS. Los jubilados/pensionados incluyen a los "
                    "sobrevivientes. La relación es el número de cotizantes activos por "
                    "jubilado/pensionado, tal como la publica el MTESS (cuadro 69). Los recuentos del "
                    "Ministerio de Economía y Finanzas para la Caja Fiscal siguen otras definiciones y "
                    "no se añaden a esta serie."},
        trace="panneaux",
        etiquettes={"en": {"cot": "Active contributors (thousands)", "pas": "Pensioners (thousands)"},
                    "es": {"cot": "Cotizantes activos (miles)", "pas": "Jubilados/pensionados (miles)"}},
    ),
    Figure(
        slug="caja-fiscal-saldo", volume="retraites",
        titre={"en": "Balance of the Caja Fiscal by programme, 2021-2025 (USD million)",
               "es": "Saldo de la Caja Fiscal por programa, 2021-2025 (millones de USD)"},
        colonnes=[
            Colonne("cajafiscal.saldo_civil", {"en": "Civil programme (USD million)",
                                               "es": "Programa civil (millones de USD)"}),
            Colonne("cajafiscal.saldo_no_civil", {"en": "Non-civil programme (USD million)",
                                                  "es": "Programa no civil (millones de USD)"}),
            Colonne("cajafiscal.saldo", {"en": "Total (USD million)", "es": "Total (millones de USD)"}),
            Colonne("cajafiscal.saldo_pib", {"en": "Total (% of GDP)", "es": "Total (% del PIB)"}, 1),
        ],
        source={"en": "Ministry of Economy and Finance (MEF), *Informe de las Finanzas Públicas 2025*, "
                      "tabla 33, from the DGJP [@mef_ifp_2025, tabla 33].",
                "es": "Ministerio de Economía y Finanzas (MEF), *Informe de las Finanzas Públicas 2025*, "
                      "tabla 33, con datos de la DGJP [@mef_ifp_2025, tabla 33]."},
        note={"en": "balance of each programme in millions of current US dollars, as published by "
                    "the MEF from the accounts of the DGJP; a negative value is a deficit. The civil "
                    "programme covers the public administration, teachers, university staff and "
                    "judges; the non-civil programme, the armed forces and the police. According to "
                    "the MEF, the deficit of the non-civil programme is financed by the Treasury, and "
                    "the civil surpluses of 2022 and 2023 came from non-recurring revenue.",
              "es": "saldo de cada programa en millones de dólares corrientes, tal como lo publica el "
                    "MEF a partir de la contabilidad de la DGJP; un valor negativo es un déficit. El "
                    "programa civil comprende la administración pública, el magisterio, los docentes "
                    "universitarios y los magistrados; el programa no civil, las Fuerzas Armadas y la "
                    "Policía. Según el MEF, el déficit del programa no civil se financia con recursos "
                    "del Tesoro, y los superávits civiles de 2022 y 2023 provinieron de ingresos "
                    "extraordinarios de carácter no permanente."},
        trace="soldes",
        etiquettes={"en": {"civil": "Civil programme", "nc": "Non-civil programme", "tot": "Total",
                           "y": "USD million"},
                    "es": {"civil": "Programa civil", "nc": "Programa no civil", "tot": "Total",
                           "y": "Millones de USD"}},
    ),
]


def _annees(fig: Figure, series) -> list[int]:
    return sorted({a for c in fig.colonnes for a in series[c.serie]})


def tableau(fig: Figure, series, langue: str) -> str:
    annees = _annees(fig, series)
    entete = [ANNEE[langue]] + [c.titre[langue] for c in fig.colonnes]
    lignes = ["| " + " | ".join(entete) + " |",
              "|---|" + "---:|" * len(fig.colonnes)]
    for a in annees:
        cellules = [str(a)] + [nombre(series[c.serie][a], langue, c.decimales)
                               if a in series[c.serie] else "" for c in fig.colonnes]
        lignes.append("| " + " | ".join(cellules) + " |")
    return "\n".join(lignes)


def graphique(fig: Figure, series, langue: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    bleu, orange, gris = "#1f4e79", "#c55a11", "#595959"
    annees = _annees(fig, series)
    sep = (lambda v, _p: nombre(v, langue))
    if fig.trace == "barres":
        s = series[fig.colonnes[0].serie]
        f, ax = plt.subplots(figsize=(7, 3.6))
        ax.bar(annees, [s[a] / 1000 for a in annees], color=bleu, width=0.6)
        ax.set_ylabel(fig.colonnes[0].titre[langue].replace("(persons)", "(thousands)")
                      .replace("(personas)", "(miles)"))
    elif fig.trace == "panneaux":
        e = fig.etiquettes[langue]
        f, axes = plt.subplots(1, 2, figsize=(9, 3.6))
        for ax, cle, (s_ips, s_cf) in zip(axes, ("cot", "pas"),
                                          (("ips.cotizantes", "cajafiscal.cotizantes"),
                                           ("ips.pasivos", "cajafiscal.pasivos"))):
            ax.plot(annees, [series[s_ips][a] / 1000 for a in annees], marker="o", color=bleu,
                    label="IPS")
            ax.plot(annees, [series[s_cf][a] / 1000 for a in annees], marker="s", color=orange,
                    label="Caja Fiscal")
            ax.set_title(e[cle], fontsize=10)
            ax.set_ylim(bottom=0)
            ax.legend(frameon=False, fontsize=9)
    else:  # soldes
        e = fig.etiquettes[langue]
        civ = [series["cajafiscal.saldo_civil"][a] for a in annees]
        nc = [series["cajafiscal.saldo_no_civil"][a] for a in annees]
        tot = [series["cajafiscal.saldo"][a] for a in annees]
        f, ax = plt.subplots(figsize=(7, 3.6))
        w = 0.35
        ax.bar([a - w / 2 for a in annees], civ, width=w, color=bleu, label=e["civil"])
        ax.bar([a + w / 2 for a in annees], nc, width=w, color=orange, label=e["nc"])
        ax.plot(annees, tot, marker="o", color=gris, label=e["tot"])
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel(e["y"])
        ax.legend(frameon=False, fontsize=9, loc="lower left")
    for ax in f.axes:
        ax.set_xticks(annees)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(sep))
        ax.spines[["top", "right"]].set_visible(False)
    f.tight_layout()
    tampon = io.BytesIO()
    f.savefig(tampon, format="png", dpi=110, metadata={"Software": None})
    plt.close(f)
    return tampon.getvalue()


def bloc(fig: Figure, series, langue: str) -> str:
    g, d = ONGLETS[langue]
    return "\n".join([
        f"<!-- Engendré par reperes_paraguay.figures_poids depuis {CSV} ; ne pas éditer. -->",
        "", "::: {.panel-tabset}", "", f"## {g}", "",
        f"![{fig.titre[langue]}](_gen/poids-{fig.slug}.png){{#fig-{fig.slug}}}", "",
        f"## {d}", "", tableau(fig, series, langue), "", ":::", "",
        f"{SOURCE[langue]}: {fig.source[langue]}", "",
        f"{NOTE[langue]}: {fig.note[langue]}", "",
    ])


def _ecrire(chemin: Path, contenu: bytes) -> bool:
    if chemin.exists() and chemin.read_bytes() == contenu:
        return False
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_bytes(contenu)
    return True


def engendrer(racine: Path) -> list[Path]:
    series = lire_series(racine / CSV)
    ecrits = []
    for fig in FIGURES:
        for langue in LANGUES:
            dossier = racine / "site" / langue / fig.volume
            for chemin, contenu in (
                (dossier / "_gen" / f"poids-{fig.slug}.png", graphique(fig, series, langue)),
                (dossier / "_gen" / f"poids-{fig.slug}.md", bloc(fig, series, langue).encode()),
            ):
                if _ecrire(chemin, contenu):
                    ecrits.append(chemin)
    return ecrits


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--racine", type=Path, default=Path("."))
    a = p.parse_args(argv)
    ecrits = engendrer(a.racine)
    print(f"figures_poids : {len(ecrits)} fichier(s) écrit(s)")
    for c in ecrits:
        print(f"  {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
