"""Figures « Ce que pèse … » : valeurs lues (pas calculées), formats par langue, blocs à jour."""

from pathlib import Path

from reperes_paraguay import figures_poids as fp

RACINE = Path(__file__).resolve().parents[1]


def test_nombre_par_langue():
    assert fp.nombre(799664, "en") == "799,664"
    assert fp.nombre(799664, "es") == "799.664"
    assert fp.nombre(8.86, "es", 2) == "8,86"
    assert fp.nombre(-0.8, "en", 1) == "−0.8"


def test_series_relevees():
    s = fp.lire_series(RACINE / fp.CSV)
    assert s["ips.cotizantes"][2024] == 799664  # MTESS BESS 2025, cuadro 67
    assert s["cajafiscal.saldo"][2025] == -379  # MEF IFP 2025, tabla 33
    # le total publié égale la somme des programmes (contrôle à l'arrondi de la publication)
    for a, total in s["cajafiscal.saldo"].items():
        assert abs(s["cajafiscal.saldo_civil"][a] + s["cajafiscal.saldo_no_civil"][a] - total) <= 1


def test_blocs_a_jour():
    s = fp.lire_series(RACINE / fp.CSV)
    for fig in fp.FIGURES:
        for langue in fp.LANGUES:
            md = RACINE / "site" / langue / fig.volume / "_gen" / f"poids-{fig.slug}.md"
            assert md.read_text(encoding="utf-8") == fp.bloc(fig, s, langue), (
                f"{md} périmé : relancer python -m reperes_paraguay.figures_poids")
