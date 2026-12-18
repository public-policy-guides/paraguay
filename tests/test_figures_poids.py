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
    for fig in fp.FIGURES:
        s = fp.lire_series(RACINE / fig.csv)
        for langue in fp.LANGUES:
            md = RACINE / "site" / langue / fig.volume / "_gen" / f"{fig.nom}.md"
            assert md.read_text(encoding="utf-8") == fp.bloc(fig, s, langue), (
                f"{md} périmé : relancer python -m reperes_paraguay.figures_poids")


def test_pauvrete_relevee():
    s = fp.lire_series(RACINE / fp.CSV_PAUVRETE)
    assert s["pobreza.total"][2025] == 16.0  # INE 2025, Anexo 1, cuadro 1, p. 24
    assert s["pobreza.extrema"][2023] == 4.4  # idem, p. 23
    for cle in ("total", "extrema"):
        for a, v in s[f"pobreza.{cle}"].items():  # le national est entre l'urbain et le rural
            assert s[f"pobreza.{cle}_urbana"][a] <= v <= s[f"pobreza.{cle}_rural"][a]


def test_sml_releve():
    s = fp.lire_series(RACINE / fp.CSV_SML)
    assert s["sml.mensual"][2026] == 3044000  # Decreto 6225/2026, art. 2
    assert s["sml.jornal"][2025] == 111502  # Decreto 4122/2025, art. 2
    assert 2024 not in s["sml.mensual"] and 2020 not in s["sml.mensual"]  # lacune, pas de révision
    # les montants retenus par le dispositif sont ceux de la série
    import yaml
    disp = yaml.safe_load((RACINE / "dispositifs" / "salaire_minimum.yml").read_text(encoding="utf-8"))
    params = {p["id"]: p["valeurs"] for p in disp["parametres"]}
    for pid, serie in (("sml_mensual", "sml.mensual"), ("sml_jornal", "sml.jornal")):
        for date, v in params[pid].items():
            assert s[serie][int(str(date)[:4])] == v


def test_macro_releve():
    s = fp.lire_series(RACINE / fp.CSV_MACRO)
    assert round(s["pib.nominal"][2025]) == 371033  # SITUFIN 2025-12, Aux (tbl-macro-pib)
    assert round(s["mefp.ingresos_tributarios_pib"][2024], 1) == 11.3  # MEFP 2001, % PIB
    assert s["dnit.presion"][2009] == 8.2 and s["bess.cotizantes_7cajas"][2024] == 1050347
    # les ratios publiés par le MEF ont pour dénominateur le PIB de SITUFIN (contrôle à 0,01 point),
    # sauf 2025 : le classeur MEFP (mai 2026) divise par un PIB implicite d'environ 371 830 Mds, non
    # celui de SITUFIN 2025-12 (371 033) — écart consigné au backlog, à élucider (millésime du PIB).
    for a, v in s["mefp.iva"].items():
        ecart = abs(v / s["pib.nominal"][a] * 100 - s["mefp.iva_pib"][a])
        assert (ecart < 0.01) if a < 2025 else (0.01 < ecart < 0.02), a


def test_emploi_releve():
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    d = s["ephc.tasa_desocupacion"]
    assert len(d) == 38 and min(d) == (2017, 1) and max(d) == (2026, 2)  # 2017-T1 à 2026-T2
    # concordance avec les notices INE (T4 2024 : 4,5 % ; T4 2025 : 3,6 %, activité 73,4, occupation 70,8)
    assert round(d[(2024, 4)], 1) == 4.5 and round(d[(2025, 4)], 1) == 3.6
    assert round(s["ephc.tasa_fuerza_trabajo"][(2025, 4)], 1) == 73.4
    assert round(s["ephc.tasa_ocupacion"][(2025, 4)], 1) == 70.8
    # informalité annuelle : 60,1 % en 2025 (notice INE 2891), femmes 62,5, hommes 58,2
    i = s["ephc.informalidad_no_agro"]
    assert sorted(i) == [2022, 2023, 2024, 2025] and round(i[2025], 1) == 60.1
    assert round(s["ephc.informalidad_no_agro_mujeres"][2025], 1) == 62.5
    assert round(s["ephc.informalidad_no_agro_hombres"][2025], 1) == 58.2
    # identité comptable à l'arrondi de la publication : occupation = activité × (1 − chômage)
    for p, v in d.items():
        assert abs(s["ephc.tasa_fuerza_trabajo"][p] * (1 - v / 100) - s["ephc.tasa_ocupacion"][p]) < 0.01, p
