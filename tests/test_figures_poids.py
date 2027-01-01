"""Figures « Ce que pèse … » : valeurs lues (pas calculées), formats par langue, blocs à jour."""

from pathlib import Path

import pytest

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


def test_caja_fiscal_flux():
    """Page MEF « Situación de la Caja Fiscal » (2003-2025, millions) ; contrôle par l'IFP-PGN 2021, cuadro 1.8.1."""
    s = fp.lire_series(RACINE / fp.CSV)
    ing, gas, res = s["cajafiscal.ingreso"], s["cajafiscal.gasto"], s["cajafiscal.resultado"]
    assert sorted(ing) == sorted(gas) == sorted(res) == list(range(2003, 2026))
    assert (ing[2025], gas[2025]) == (3313893, 5873795)
    for a in ing:  # le solde publié = ingreso - gasto, à l'arrondi de la publication
        assert abs(ing[a] - gas[a] - res[a]) <= 1, a
    # même série que le cuadro 1.8.1 (milliards, hors 13e mois) : gastos 2010-2019, ingresos 2013-2019
    ap, ju = s["cajafiscal.ifp2021_aportes"], s["cajafiscal.ifp2021_jubilaciones"]
    assert sorted(ap) == sorted(ju) == list(range(2010, 2020))
    for a in ju:
        assert abs(gas[a] / 1000 - ju[a]) <= 0.5, a
        if a >= 2013:
            assert abs(ing[a] / 1000 - ap[a]) <= 0.5, a
    assert ing[2010] / 1000 - ap[2010] > 50  # 2010-2012 : recettes révisées (1 141 contre 1 072)
    # tableau « Superávit/Déficit » : six secteurs dont la somme est la ligne Totales
    secteurs = [s[f"cajafiscal.resultado_{c}"] for c in
                ("admin", "magistrados", "magisterio", "docentes_univ", "ffaa", "policia")]
    assert all(sorted(x) == sorted(res) for x in secteurs)
    assert secteurs[2][2025] == -1173079 and secteurs[0][2003] == 30416
    for a in res:
        assert abs(sum(x[a] for x in secteurs) - res[a]) <= 3, a
    for langue, montant in (("en", "2,219 billion"), ("es", "2.219 mil millones")):
        assert montant in (RACINE / "site" / langue / "retraites" / "index.qmd").read_text(encoding="utf-8")


def test_blocs_a_jour():
    for fig in fp.FIGURES:
        s = fp.series_figure(fig, RACINE)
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
    assert 2020 not in s["sml.mensual"]  # pas de révision en 2020
    assert (s["sml.mensual"][2024], s["sml.jornal"][2024]) == (2798309, 107627)  # Res. MTESS 507/2024, art. 1
    # les montants retenus par le dispositif sont ceux de la série
    import yaml
    disp = yaml.safe_load((RACINE / "dispositifs" / "salaire_minimum.yml").read_text(encoding="utf-8"))
    params = {p["id"]: p["valeurs"] for p in disp["parametres"]}
    for pid, serie in (("sml_mensual", "sml.mensual"), ("sml_jornal", "sml.jornal")):
        for date, v in params[pid].items():
            assert s[serie][int(str(date)[:4])] == v


def test_macro_releve():
    s = fp.lire_series(RACINE / fp.CSV_MACRO)
    # BCP, Anexo, Cuadro 11 : SML réel 1980-2025 (2026 partiel écarté) ; réel = nominal / IPC × 100
    assert min(s["bcp.sml_indice_reel"]) == 1980 and max(s["bcp.sml_indice_reel"]) == 2025
    assert round(s["bcp.sml_indice_reel"][2025], 1) == 126.9 and s["bcp.sml_moyen"][2024] == 2739341
    for a, v in s["bcp.sml_moyen"].items():
        assert abs(v / s["bcp.ipc_1980"][a] * 100 / s["bcp.sml_reel_1980"][a] - 1) < 1e-5, a  # IPC arrondi à 3 déc.
    assert round(s["pib.nominal"][2025]) == 371826  # BCP, Anexo 16-12-2026, Cuadro 2 (tbl-macro-pib)
    assert round(s["mefp.ingresos_tributarios_pib"][2024], 1) == 11.3  # MEFP 2001, % PIB
    assert s["dnit.presion"][2009] == 8.2 and s["bess.cotizantes_7cajas"][2024] == 1050347
    # les ratios publiés par le MEF ont pour dénominateur le PIB de l'Anexo du BCP, 2025 compris
    # (contrôle à 0,01 point ; voir docs/notes/ecart-pib-2025.md).
    for a, v in s["mefp.iva"].items():
        assert abs(v / s["pib.nominal"][a] * 100 - s["mefp.iva_pib"][a]) < 0.01, a


def test_emploi_releve():
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    d = s["ephc.tasa_desocupacion"]
    assert len(d) == 39 and min(d) == (2017, 1) and max(d) == (2026, 3)  # 2017-T1 à 2026-T3
    # 2026-T3 (Anexo, conversion texte) recoupé par le boletín T3 2026 : 73,0 / 70,0 / 4,1 ; femmes 4,7 ; formels 43,1
    assert (d[(2026, 3)], s["ephc.tasa_fuerza_trabajo"][(2026, 3)], s["ephc.tasa_ocupacion"][(2026, 3)]) == (4.1, 73.0, 70.0)
    assert s["ephc.tasa_desocupacion_mujeres"][(2026, 3)] == 4.7 and s["ephc.formalidad_no_agro"][(2026, 3)] == 43.1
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
    # sous-emploi (subocupación visible), deux définitions (notes 2/ et 3/ du Cuadro 1), jamais
    # raccordées : T4 2025 = 3,5 % (nota 3/, concordant avec @tbl-emploi-t4) et 3,7 % (nota 2/)
    n3, n2 = s["ephc.tasa_subocupacion_nota3"], s["ephc.tasa_subocupacion_nota2"]
    assert round(n3[(2025, 4)], 1) == 3.5
    assert round(n2[(2025, 4)], 1) == 3.7
    assert min(n3) == (2017, 1) and max(n3) == (2026, 3) and (2020, 2) not in n3  # nota 3/ : lacune
    assert min(n2) == (2019, 1) and max(n2) == (2026, 3)  # nota 2/ : recalculée à partir de 2019
    # formalité trimestrielle (Cuadro 14, % de formels publié ; l'informel n'est pas calculé)
    f = s["ephc.formalidad_no_agro"]
    assert len(f) == 39 and min(f) == (2017, 1) and max(f) == (2026, 3)
    assert round(f[(2025, 3)], 1) == 41.5 and round(f[(2017, 1)], 1) == 36.2
    assert "ephc.informalidad_no_agro_trimestral" not in s

def test_informalite_2012_2022():
    """Série « comparable » du 4e trimestre 2012-2022 (ancienne pondération), chiffres du texte de
    sec-emploi-longue-periode ; jamais raccordée à la série annuelle révisée (2022 : 63,0 contre 62,5)."""
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    v = s["ephc.informalidad_no_agro_t4_2012"]
    assert sorted(v) == list(range(2012, 2023))
    assert (round(v[2012], 1), round(v[2022], 1)) == (65.8, 63.0)
    assert (round(min(v[a] for a in range(2013, 2022)), 1), round(max(v[a] for a in range(2013, 2022)), 1)) == (63.7, 65.4)
    h, f = s["ephc.informalidad_no_agro_t4_2012_hombres"], s["ephc.informalidad_no_agro_t4_2012_mujeres"]
    assert (round(f[2012], 1), round(f[2022], 1), round(h[2012], 1), round(h[2022], 1)) == (68.8, 65.2, 63.4, 61.3)
    for a in v:  # le total est entre les valeurs des deux sexes
        assert min(h[a], f[a]) <= v[a] <= max(h[a], f[a])
    assert round(s["ephc.informalidad_no_agro"][2022], 1) == 62.5


def test_emploi_revision_2025():
    """Effet de la révision 2025 des pondérations (texte de sec-emploi-definitions) : édition du Cuadro 1
    archivée en octobre 2023 contre la série relevée ; chiffres du texte (en, es) figés ici."""
    pytest.importorskip("openpyxl")
    from reperes_paraguay import releve_emploi as re_
    if not (re_.CORPUS / re_.EDITION_2023).exists():
        pytest.skip("corpus absent")
    ancien = re_.edition_2023()
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    ecarts = {}
    for serie, vals in ancien.items():
        assert len(vals) == 26  # 2017-T1 à 2023-T2
        ecarts[serie] = {p: s[serie][tuple(map(int, p.split("-T")))] - v for p, v in vals.items()}
    d = ecarts["ephc.tasa_desocupacion"]
    assert max(map(abs, d.values())) < 0.4 and round(sum(map(abs, d.values())) / len(d), 1) == 0.1
    for serie in ("ephc.tasa_fuerza_trabajo", "ephc.tasa_ocupacion"):
        e = ecarts[serie]
        assert max(abs(v) for p, v in e.items() if not p.startswith("2020")) < 0.6
        assert round(max(abs(v) for p, v in e.items() if p.startswith("2020")), 1) <= 1.2


# tbl-emploi-qui : libellé de ligne (en) → série de data/series/emploi.csv (Cuadros 1, 2, 4, 6 de l'INE).
_QUI = {
    "**All employed persons outside agriculture**": "ephc.informalidad_no_agro",
    "Women": "ephc.informalidad_no_agro_mujeres", "Men": "ephc.informalidad_no_agro_hombres",
    "Urban areas": "ephc.informalidad_no_agro_urbana", "Rural areas": "ephc.informalidad_no_agro_rural",
    "15 to 19": "ephc.informalidad_no_agro_edad_15_19", "20 to 24": "ephc.informalidad_no_agro_edad_20_24",
    "35 to 39": "ephc.informalidad_no_agro_edad_35_39", "60 to 64": "ephc.informalidad_no_agro_edad_60_64",
    "65 and over": "ephc.informalidad_no_agro_edad_65_mas",
    "Public-sector employees": "ephc.informalidad_no_agro_cat_publico",
    "Private-sector employees": "ephc.informalidad_no_agro_cat_privado",
    "Employers": "ephc.informalidad_no_agro_cat_empleador",
    "Own-account workers": "ephc.informalidad_no_agro_cat_cuenta_propia",
    "Unpaid family workers": "ephc.informalidad_no_agro_cat_familiar",
    "Domestic workers": "ephc.informalidad_no_agro_cat_domestico",
    "All wage earners": "ephc.informalidad_asalariados_no_agro",
    "Less than 1": "ephc.informalidad_asalariados_no_agro_sm_0_1",
    "1 to less than 1.5": "ephc.informalidad_asalariados_no_agro_sm_1_15",
    "1.5 to less than 2": "ephc.informalidad_asalariados_no_agro_sm_15_2",
    "2 to less than 2.5": "ephc.informalidad_asalariados_no_agro_sm_2_25",
    "2.5 to less than 3": "ephc.informalidad_asalariados_no_agro_sm_25_3",
    "3 or more": "ephc.informalidad_asalariados_no_agro_sm_3_mas",
}

# tbl-emploi-qui-travail (Cuadros 3, 7, 8).
_I = "ephc.informalidad_no_agro"
_QUI_TRAVAIL = {
    "No schooling": _I + "_estudio_0", "1 to 6 years": _I + "_estudio_1_6", "7 to 12 years": _I + "_estudio_7_12",
    "13 to 18 years": _I + "_estudio_13_18", "1 to 10 persons": _I + "_empresa_1_10",
    "11 to 30 persons": _I + "_empresa_11_30", "31 to 50 persons": _I + "_empresa_31_50",
    "51 persons or more": _I + "_empresa_51_mas", "Manufacturing": _I + "_rama_industria",
    "Construction": _I + "_rama_construccion", "Trade, restaurants and hotels": _I + "_rama_comercio",
    "Transport, storage and communications": _I + "_rama_transporte",
    "Finance, insurance and real estate": _I + "_rama_finanzas",
    "Social, community and personal services": _I + "_rama_servicios",
}


# tbl-emploi-qui-lieu (Cuadros 11 et 5).
_QUI_LIEU = {**{("Presidente Hayes" if k == "Pdte. Hayes" else k): _I + "_dpto_" + v for k, v in {
    "Asunción": "asuncion", "Concepción": "concepcion", "San Pedro": "san_pedro", "Cordillera": "cordillera",
    "Guairá": "guaira", "Caaguazú": "caaguazu", "Caazapá": "caazapa", "Itapúa": "itapua", "Misiones": "misiones",
    "Paraguarí": "paraguari", "Alto Paraná": "alto_parana", "Central": "central", "Ñeembucú": "neembucu",
    "Amambay": "amambay", "Canindeyú": "canindeyu", "Pdte. Hayes": "presidente_hayes"}.items()},
    "Less than 2 months": _I + "_antig_0_2m", "2 months to less than 1 year": _I + "_antig_2m_1a",
    "1 to less than 2 years": _I + "_antig_1_2a", "2 to less than 3 years": _I + "_antig_2_3a",
    "3 years or more": _I + "_antig_3a_mas"}


@pytest.mark.parametrize("ancre,table", [("tbl-emploi-qui", _QUI), ("tbl-emploi-qui-travail", _QUI_TRAVAIL),
                                         ("tbl-emploi-qui-lieu", _QUI_LIEU)])
def test_tableau_informalite_qui(ancre, table):
    """Les valeurs des tableaux d'informalité (en et es) sont celles relevées dans les Cuadros de l'INE."""
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    textes = {l: (RACINE / f"site/{l}/marche_travail/_emploi.qmd").read_text(encoding="utf-8") for l in ("en", "es")}
    def lignes(texte):
        bloc = texte[: texte.index("{#" + ancre + " ")]
        bloc = bloc[bloc.rindex("| Gr"):]
        return [[c.strip() for c in l.strip("|").split("|")] for l in bloc.splitlines()
                if l.startswith("|") and not l.startswith("|---") and l.count("|") == 4]
    en, es = lignes(textes["en"]), lignes(textes["es"])
    assert len(en) == len(es)
    vues = 0
    for (lib, v22, v25), (_, w22, w25) in zip(en[1:], es[1:]):
        if not v22:
            continue  # intertitre
        serie = s[table[lib]]
        for annee, ven, ves in ((2022, v22, w22), (2025, v25, w25)):
            attendu = round(serie[annee], 1)
            assert float(ven.strip("*")) == attendu, (lib, annee)
            assert float(ves.strip("*").replace(",", ".")) == attendu, (lib, annee)
        vues += 1
    assert vues == len(table)


def test_informalite_pauvrete():
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    assert s[_I + "_pobre"][2025] == 88.3 and s[_I + "_no_pobre"][2025] == 57.7  # Cuadro 10, % (fila)
    assert s[_I + "_pobre_part_informels"][2025] == 11.2


def test_informalite_groupes_2012_2022():
    """Cuadros 2012-2022 (4e trimestre, ancienne pondération) par groupe et pauvreté 2017-2022 / 2023-2024 :
    chiffres du texte de sec-emploi-longue-periode (en, es) figés ici."""
    s = fp.lire_series(RACINE / fp.CSV_EMPLOI)
    a = "ephc.informalidad_no_agro_t4_2012"
    r = lambda serie, an: round(s[a + serie][an], 1)
    assert (r("_cat_privado", 2012), r("_cat_privado", 2022)) == (66.4, 59.6)
    assert (r("_cat_cuenta_propia", 2012), r("_cat_cuenta_propia", 2022)) == (81.1, 75.6)
    assert (r("_rama_construccion", 2012), r("_rama_construccion", 2022)) == (88.4, 82.6)
    assert (r("_estudio_13_18", 2012), r("_estudio_13_18", 2022)) == (35.6, 39.1)
    assert (r("_cat_publico", 2022), r("_cat_domestico", 2022)) == (23.8, 97.6)
    ans = range(2017, 2023)
    assert sorted(s[a + "_pobre"]) == list(ans)
    bornes = lambda serie: (min(r(serie, x) for x in ans), max(r(serie, x) for x in ans))
    assert bornes("_pobre") == (88.3, 92.6) and bornes("_no_pobre") == (59.2, 61.3)
    assert bornes("_pobre_part_informels") == (15.6, 19.0)
    assert max(ans, key=lambda x: s[a + "_pobre_part_informels"][x]) == 2020
    b = "ephc.informalidad_no_agro_anual_ant"
    assert [round(s[b + x][y], 1) for x in ("_pobre", "_no_pobre", "_pobre_part_informels") for y in (2023, 2024)] \
        == [89.0, 89.4, 58.7, 59.6, 15.5, 13.4]
    for x in ans:  # parts des pauvres et des non-pauvres parmi les informels = 100
        assert abs(s[a + "_pobre_part_informels"][x] + s[a + "_no_pobre_part_informels"][x] - 100) < 0.01


def test_irp_seuil_reel():
    """tbl-irp-seuil-reel (fiscalite/_irp.qmd, en + es) = calcul sur l'IPC de décembre du BCP (Cuadro 15)."""
    import re

    s = fp.lire_series(RACINE / fp.CSV_MACRO)
    i, f = s["bcp.ipc_dic"], s["bcp.inflacion_dic"]
    attendu = {a: (f[a], (i[a] / i[2019] - 1) * 100, 80 * i[2019] / i[a]) for a in range(2020, 2026)}
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/fiscalite/_irp.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-irp-seuil-reel")[0].rsplit("|---|", 1)[1]
        lignes = re.findall(r"^\| (20\d\d) \| ([\d.,]+) \| ([\d.,]+) \| ([\d.,]+) \|$", bloc, re.M)
        assert [int(l[0]) for l in lignes] == list(attendu)
        for a, *v in lignes:
            assert [float(x.replace(",", ".")) for x in v] == [round(x, 1) for x in attendu[int(a)]], (langue, a)


@pytest.mark.parametrize("slug,courant,attendu", [
    ("iva-recaudacion-ifp", "ifp.iva", {2022: (17156, 50.6), 2023: (18448, 53.8), 2024: (20389, 51.2), 2025: (21587, 52.0)}),
    ("iva-recaudacion-ac", "ifp_ac.iva", {2017: (15804, 51.4), 2018: (16059, 51.1), 2019: (15467, 49.6),
                                          2020: (15193, 51.4), 2021: (16912, 51.6), 2022: (17126, 50.6), 2023: (18325, 53.4)}),
    ("irp-recaudacion-ifp", "ifp.irp", {2022: (489, 1.4), 2023: (492, 1.4), 2024: (524, 1.3), 2025: (555, 1.3)}),
    ("isc-recaudacion-ifp", "ifp.isc", {2022: (3165, 9.3), 2023: (3325, 9.7), 2024: (3897, 9.8), 2025: (3728, 9.0)}),
    ("isc-recaudacion-ac", "ifp_ac.isc", {2017: (4133, 13.5), 2018: (4342, 13.8), 2019: (4004, 12.8),
                                          2020: (3608, 12.2), 2021: (3704, 11.3), 2022: (3093, 9.1), 2023: (3391, 9.9)})])
def test_recettes_prix_2025(slug, courant, attendu):
    """Figures de recettes (onglet Données) : prix de 2025 = montant courant × IPC 2025 / IPC de l'année (BCP,
    cuadro 11) et part = montant / total, valeurs des tableaux qu'elles remplacent (31e session)."""
    fig = next(f for f in fp.FIGURES if f.slug == slug)
    s = fp.series_figure(fig, RACINE)
    part = fig.colonnes[0].serie
    assert sorted(s[courant]) == sorted(attendu)
    for a, (constant, pct) in attendu.items():
        assert round(s[courant + "@2025"][a]) == constant and round(s[part][a], 1) == pct, (slug, a)


def test_caja_fiscal_secteurs_prix_2025():
    """Résultat par secteur aux prix de 2025 = montant publié × IPC 2025 / IPC de l'année (BCP, cuadro 11)."""
    fig = next(f for f in fp.FIGURES if f.slug == "caja-fiscal-secteurs-prix-2025")
    s, brut = fp.series_figure(fig, RACINE), fp.lire_series(RACINE / fp.CSV)
    i = fp.lire_series(RACINE / fp.CSV_MACRO)["bcp.ipc_1980"]
    for c in fig.colonnes:
        assert s[c.serie][2025] == brut[c.serie][2025]
        for a, v in brut[c.serie].items():
            assert s[c.serie][a] == pytest.approx(v * i[2025] / i[a])
    assert round(s["cajafiscal.resultado_magisterio"][2003] / 1000) == -200
    for langue, montants in (("en", ("PYG 200 billion", "PYG 2,560 billion")),
                             ("es", ("200 mil millones", "2.560 mil millones"))):
        texte = (RACINE / "site" / langue / "retraites" / "_caja_fiscal.qmd").read_text(encoding="utf-8")
        assert all(m in texte for m in montants)


def _sml_bcp():
    import csv
    lignes = [l for l in (RACINE / "data/series/sml-bcp.csv").read_text(encoding="utf-8").splitlines()
              if l and not l.startswith("#")]
    return list(csv.DictReader(lignes))


def test_sml_bcp_tranches():
    """Périodes du Cuadro 11 (BCP) : moyenne pondérée par les mois = SML moyen annuel publié (1980-2025) ;
    montants de juillet = salaire-minimum.csv ; tbl-sml-bcp (en + es) = variations de la série."""
    import re

    t = _sml_bcp()
    moyen = fp.lire_series(RACINE / fp.CSV_MACRO)["bcp.sml_moyen"]
    for a in range(1980, 2026):
        p = [r for r in t if r["debut"].startswith(str(a))]
        mois = [int(r["fin"][5:]) - int(r["debut"][5:]) + 1 for r in p]
        assert sum(mois) == 12, a
        assert abs(sum(m * float(r["valeur"]) for m, r in zip(mois, p)) / 12 - moyen[a]) < 0.01, a
    sml = fp.lire_series(RACINE / fp.CSV_SML)["sml.mensual"]
    juillet = {int(r["debut"][:4]): float(r["valeur"]) for r in t if r["debut"][5:] == "07"}
    for a, v in sml.items():
        if a >= 2017:
            assert juillet[a] == v, a
    attendu, prec = [], None
    for r in t:
        v = float(r["valeur"])
        if v != prec:
            attendu.append((v, None if prec is None else round((v / prec - 1) * 100, 1)))
        prec = v
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/marche_travail/_salaire_minimum.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-sml-bcp")[0].rsplit("|---|", 1)[1]
        lignes = re.findall(r"^\| [^|]+ \| ([\d.,]+) \| ([\d.,—]+) \|$", bloc, re.M)
        num = (lambda x: float(x.replace(",", ""))) if langue == "en" else \
            (lambda x: float(x.replace(".", "").replace(",", ".")))
        lu = [(num(m), None if r == "—" else num(r)) for m, r in lignes]
        assert lu == attendu, langue


def test_sml_ipc_juin():
    """tbl-sml-ipc-juin (en + es) : taux des montants BCP (tbl-sml-bcp) et inflation de juin du BCP (cuadro 15)."""
    import re

    t, prec, taux = _sml_bcp(), None, {}
    for r in t:
        v = float(r["valeur"])
        if prec is not None and v != prec:
            taux[int(r["debut"][:4])] = round((v / prec - 1) * 100, 1)
        prec = v
    inf = fp.lire_series(RACINE / fp.CSV_MACRO)["bcp.inflacion_jun"]
    assert [taux[a] for a in (2016, 2017, 2018, 2019, 2021, 2022, 2023)] == [7.7, 3.9, 3.5, 3.8, 4.4, 11.4, 5.1]  # MTESS
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/marche_travail/_salaire_minimum.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-sml-ipc-juin")[0].rsplit("|---|", 1)[1]
        lignes = re.findall(r"^\| (20\d\d) \| ([\d.,—]+) \| ([\d.,]+) \|$", bloc, re.M)
        assert [int(a) for a, *_ in lignes] == list(range(2016, 2027))
        for a, r, i in lignes:
            num = lambda x: None if x == "—" else float(x.replace(",", "."))
            assert (num(r), num(i)) == (taux.get(int(a)), round(inf[int(a)], 1)), (langue, a)


def test_pauvrete_lignes_ipc():
    """tbl-pauvrete-lignes-ipc (en + es) : hausse des lignes INE (fig-pauvrete-lignes) et inflation de juin du BCP
    (cuadros 14 b et 15) ; lignes extrêmes = IPC alimentaire de juin à la 3e décimale."""
    import re

    s = fp.lire_series(RACINE / fp.CSV_MACRO)
    ine = fp.lire_series(RACINE / fp.CSV_PAUVRETE_INE)  # lignes de l'INE (fig-pauvrete-lignes), arrondies au guaraní
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        num = (lambda x: float(x.replace(",", ""))) if langue == "en" else \
            (lambda x: float(x.replace(".", "").replace(",", ".")))
        lignes = {a: [round(ine[f"ine.{c}"][a]) for c in ("lpe_urbana", "lpt_urbana", "lpe_rural", "lpt_rural")]
                  for a in ine["ine.lpe_urbana"]}
        assert sorted(lignes) == [2022, 2023, 2024, 2025], langue
        bloc = texte.split("{#tbl-pauvrete-lignes-ipc")[0].rsplit("|---|", 1)[1]
        lu = re.findall(r"^\| (20\d\d) \|" + r" ([\d,.]+) \|" * 7 + "$", bloc, re.M)
        assert [int(r[0]) for r in lu] == [2023, 2024, 2025], langue
        for a, *v in lu:
            a, v = int(a), [float(x.replace(",", ".")) for x in v]
            # colonnes INE : extrême urbaine, totale urbaine, extrême rurale, totale rurale
            hausse = [(lignes[a][k] / lignes[a - 1][k] - 1) * 100 for k in range(4)]
            for k in (0, 2):  # identité des lignes extrêmes et de l'IPC alimentaire
                assert abs(hausse[k] - s["bcp.inflacion_alim_jun"][a]) < 0.001, (langue, a, k)
            attendu = [round(hausse[0], 1), round(hausse[2], 1), round(s["bcp.inflacion_alim_jun"][a], 1),
                       round(hausse[1], 1), round(hausse[3], 1), round(s["bcp.inflacion_jun"][a], 1),
                       round(s["bcp.inflacion_sin_alim_jun"][a], 1)]
            assert v == attendu, (langue, a, v, attendu)


def test_cf_fuerzas_tasas():
    """tbl-cf-fuerzas-tasas (en + es) = grille de la Ley 7633/2026, art. 17 (nouvel art. 93 de la Ley 7280/2024) et
    art. 18 (nouvel art. 188 de la Ley 1115/1997), lue sur la fiche BACN (corpus/bacn/ley-7633-2026-bacn.html)."""
    import re

    loi = {25: [75.0, 77.4, 80.0, 83.0, 85.3, 88.0], 26: [75.4, 78.0, 80.5, 83.4, 85.7, 88.4],
           27: [75.8, 78.4, 81.0, 83.7, 86.1, 88.8], 28: [76.2, 78.8, 81.5, 84.0, 86.5, 89.2],
           29: [76.6, 79.2, 82.0, 84.4, 87.0, 89.6], 30: [77.0, 79.6, 82.5, 84.8, 87.6, 90.0]}
    for ligne in loi.values():  # croissante avec l'âge
        assert ligne == sorted(ligne)
    for c in range(6):  # croissante avec les années d'apports
        assert [loi[n][c] for n in range(25, 31)] == sorted(loi[n][c] for n in range(25, 31))
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/retraites/_caja_fiscal.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-cf-fuerzas-tasas")[0].rsplit("|---|", 1)[1]
        lu = {int(n): [float(x.replace(",", ".")) for x in v.split(" | ")]
              for n, v in re.findall(r"^\| (\d\d)[^|]* \| ([\d.,| ]+) \|$", bloc, re.M)}
        assert lu == loi, langue


def test_pauvrete_departements():
    """pauvrete-departements.csv (INE 2025, Anexo, Cuadro 3, p. 26) : 16 départements, totaux = national
    (tbl-pauvrete-aire : 985 126 pauvres, 146 938 extrêmes) ; tbl-pauvrete-departements (en + es) = CSV."""
    import csv
    import re

    with open(RACINE / "data/series/pauvrete-departements.csv", encoding="utf-8") as f:
        r = list(csv.DictReader(l for l in f if not l.startswith("#")))
    d = {}
    for x in r:
        d.setdefault(x["departement"], {})[x["indicateur"]] = x
    assert len(d) == 16 and all(len(v) == 4 for v in d.values())
    assert sum(float(v["total_personas"]["estimacion"]) for v in d.values()) == 985126
    assert sum(float(v["extrema_personas"]["estimacion"]) for v in d.values()) == 146938
    for v in d.values():  # estimation dans son intervalle
        for x in v.values():
            assert float(x["ic_inf"]) <= float(x["estimacion"]) <= float(x["ic_sup"]), x
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-pauvrete-departements")[0].rsplit("|---|", 1)[1]
        num = (lambda s: float(s.strip("()").replace(",", ""))) if langue == "en" else \
            (lambda s: float(s.strip("()").replace(".", "").replace(",", ".")))
        lu = re.findall(r"^\| ([^|]+?) \| ([\d.,]+) \| ([\d.,]+) – ([\d.,]+) \| (\(?[\d.,]+\)?) \| ([\d.,]+) \| ([\d.,]+) \|$",
                        bloc, re.M)
        assert len(lu) == 16, langue
        taux = [num(x[1]) for x in lu]
        assert taux == sorted(taux, reverse=True)
        for dep, t, a, b, e, cv, p in lu:
            v = d[dep]
            assert [num(t), num(a), num(b)] == [float(v["total_pct"][k]) for k in ("estimacion", "ic_inf", "ic_sup")]
            assert num(e) == float(v["extrema_pct"]["estimacion"]) and num(cv) == float(v["extrema_pct"]["cv"])
            assert e.startswith("(") == (v["extrema_pct"]["imprecis"] == "1")
            assert num(p) == float(v["total_personas"]["estimacion"])


def test_inegalites():
    """inegalites.csv (díptico INE « Desigualdad de ingresos 2022-2025 », copie tronquée lue par coordonnées) :
    valeurs que le texte du díptico cite en toutes lettres ; figure fig-pauvrete-inegalites (onglet Données) et
    tbl-pauvrete-inegalites-departements (coupe 2025, en + es) = CSV ; 16 départements."""
    import csv
    import re

    with open(RACINE / "data/series/inegalites.csv", encoding="utf-8") as f:
        r = [x for x in csv.DictReader(l for l in f if not l.startswith("#"))
             if x["source"] == "ine-diptico-desigualdad-2022-2025"]  # série 1997/98-2022 : test_inegalites_longue_periode
    v = {(*x["serie"].split(".", 1)[::-1], int(x["annee"])): float(x["valeur"]) for x in r}
    v = {(champ, a, ind): val for (champ, ind, a), val in v.items()}
    assert len(v) == len(r) == 304
    # Texte du díptico (paragraphes d'analyse, 2024 → 2025) et communiqué du 11-05-2026.
    cites = {("Total", "gini"): (0.439, 0.431), ("Urbana", "gini"): (0.412, 0.397), ("Rural", "gini"): (0.484, 0.502),
             ("Total", "gini_topcoding"): (0.415, 0.397), ("Urbana", "gini_topcoding"): (0.396, 0.380),
             ("Rural", "gini_topcoding"): (0.436, 0.414), ("Total", "dlm"): (0.334, 0.330),
             ("Urbana", "dlm"): (0.290, 0.269), ("Rural", "dlm"): (0.433, 0.496),
             ("Total", "p90_p10"): (6.831, 5.917), ("Urbana", "p90_p10"): (6.253, 5.550),
             ("Rural", "p90_p10"): (6.872, 5.896)}
    for (champ, ind), (a, b) in cites.items():
        assert (v[champ, 2024, ind], v[champ, 2025, ind]) == (a, b), (champ, ind)
    gini25 = {"Caaguazú": 0.605, "Canindeyú": 0.545, "Asunción": 0.447, "San Pedro": 0.441, "Misiones": 0.438,
              "Presidente Hayes": 0.434, "Caazapá": 0.427, "Guairá": 0.419, "Concepción": 0.415, "Itapúa": 0.415,
              "Alto Paraná": 0.409, "Paraguarí": 0.406, "Amambay": 0.399, "Central": 0.359, "Cordillera": 0.362,
              "Ñeembucú": 0.366}
    assert {d: v[d, 2025, "gini"] for d in gini25} == gini25
    ind = ("gini", "gini_topcoding", "dlm", "p90_p10")
    for langue in ("en", "es"):
        num = (lambda s: float(s)) if langue == "en" else (lambda s: float(s.replace(",", ".")))
        bloc = (RACINE / f"site/{langue}/cadre/_gen/pauvrete-inegalites.md").read_text(encoding="utf-8")
        lu = re.findall(r"^\| (\d{4}) \| (.+) \|$", bloc, re.M)
        assert [int(a) for a, _ in lu] == [2022, 2023, 2024, 2025], langue
        for a, cellules in lu:
            assert [num(x) for x in cellules.split(" | ")] == [
                v[champ, int(a), i] for i in ind for champ in ("Total", "Urbana", "Rural")]
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        assert "{{< include _gen/pauvrete-inegalites.md >}}" in texte
        bloc = texte.split("{#tbl-pauvrete-inegalites-departements")[0].rsplit("|---|", 1)[1]
        lu = re.findall(r"^\| ([^|]+?) \| ([\d.,]+) \| ([\d.,]+) \| ([\d.,]+) \| ([\d.,]+) \|$", bloc, re.M)
        assert {d for d, *_ in lu} == set(gini25), langue
        for d, *vals in lu:
            assert [num(x) for x in vals] == [v[d, 2025, i] for i in ind]


def test_pauvrete_contrefactuel_mef():
    """tbl-pauvrete-contrefactuel-mef (MEF NT 001/2023, graph. 6-7, p. 3) : la ligne « tous revenus » = taux de
    l'ancienne pondération (24,7 ; tbl-pauvrete-ancienne) ; écarts du texte du MEF : Adulto Mayor 1,8 pt,
    rural 3,7 et 3,5 pt, extrême national 1,7 pt ; en = es."""
    import re

    tableaux = {}
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        bloc = texte.split("{#tbl-pauvrete-contrefactuel-mef")[0].rsplit("|---|", 1)[1]
        lignes = re.findall(r"^\| [^|]+ \|((?: [\d.,]+ \|){6})$", bloc, re.M)
        tableaux[langue] = [[float(x.replace(",", ".")) for x in l.split("|") if x.strip()] for l in lignes]
    t = tableaux["en"]
    assert t == tableaux["es"] and len(t) == 4
    assert t[0][0] == 24.7 and t[3][0] == 26.9 and t[0][3] == 5.6 and t[3][3] == 7.3
    assert round(t[2][0] - t[0][0], 1) == 1.8  # « Adulto Mayor … 1,8 p.p. »
    assert round(t[3][2] - t[0][2], 1) == 3.7 and round(t[3][5] - t[0][5], 1) == 3.5
    assert round(t[3][3] - t[0][3], 1) == 1.7


def test_pauvrete_ine_et_macro_donnees():
    """Colonnes des onglets Données venues des tableaux convertis (_macro, _pauvrete) : contrôles comptables."""
    ine = fp.lire_series(RACINE / fp.CSV_PAUVRETE_INE)
    assert round(ine["ine.lpt_urbana"][2025]) == 933108 and round(ine["ine.lpe_rural"][2022]) == 308878
    for a in (2024, 2025):  # urbain + rural = pays ; % = personnes / population, au millième près
        for cle in ("poblacion", "pobres", "extremos"):
            assert ine[f"ine.{cle}_urbana"][a] + ine[f"ine.{cle}_rural"][a] == ine[f"ine.{cle}_total"][a], (cle, a)
        for aire in ("total", "urbana", "rural"):
            for cle in ("pobres", "extremos"):
                pct = ine[f"ine.{cle}_{aire}"][a] / ine[f"ine.poblacion_{aire}"][a] * 100
                assert abs(pct - ine[f"ine.{cle}_pct_{aire}"][a]) < 0.001, (cle, aire, a)
    assert ine["ine.pobres_urbana"][2025] == 597313 and ine["ine.pobres_rural"][2025] == 387813  # prose
    s = fp.lire_series(RACINE / fp.CSV_MACRO)
    for a, v in s["dnit.presion"].items():  # % publié = recettes / PIB, à l'arrondi d'une décimale
        assert round(s["dnit.recaudacion"][a] / s["dnit.pib"][a] * 100, 1) == v, a
    assert s["ifp.iva"][2024] == 19598 and s["ifp.iva_pib"][2025] == 5.8  # IFP 2025, Tabla 2, p. 26
    for a in s["ifp.iva"]:  # même PIB que la série MEFP : % DNIT = montant DNIT / PIB de l'Anexo
        assert round(s["ifp.iva"][a] / s["pib.nominal"][a] * 100, 1) == s["ifp.iva_pib"][a], a
    assert s["bess.ratio_ips"][2024] == 8.86 and s["bess.ratio_fiscal"][2020] == 3.2  # BESS 2025, cuadro 69


def test_pauvrete_longue_periode():
    """Séries INE 2008-2021 (poids révisés 2025) et 1997/98-2021 (pondération antérieure) : contrôles comptables,
    recoupement avec les relais (MEF, Banque mondiale) de tbl-pauvrete-ancienne, valeurs citées dans la prose."""
    s = fp.lire_series(RACINE / fp.CSV_PAUVRETE_INE)
    for a in range(2008, 2022):  # poids révisés : urbain + rural = pays ; extrêmes + non extrêmes = pauvres
        for cle in ("poblacion", "pobres", "extremos"):
            assert s[f"ine2008.{cle}_urbana"][a] + s[f"ine2008.{cle}_rural"][a] == s[f"ine2008.{cle}_total"][a], (cle, a)
        for aire in ("total", "urbana", "rural"):
            assert s[f"ine2008.extremos_{aire}"][a] + s[f"ine2008.no_extremos_{aire}"][a] == s[f"ine2008.pobres_{aire}"][a]
            pct = s[f"ine2008.pobres_{aire}"][a] / s[f"ine2008.poblacion_{aire}"][a] * 100
            assert abs(pct - s[f"ine2008.pobres_pct_{aire}"][a]) < 0.001, (aire, a)
    for a in s["ine1997.pobres_total"]:  # pondération antérieure : urbain + rural = pays (personnes)
        for cle in ("pobres", "extremos"):
            assert s[f"ine1997.{cle}_urbana"][a] + s[f"ine1997.{cle}_rural"][a] == s[f"ine1997.{cle}_total"][a], (cle, a)
    anc = {a: round(s["ine1997.pobres_pct_total"][a], 1) for a in range(2017, 2022)}
    assert anc == {2017: 26.4, 2018: 24.2, 2019: 23.5, 2020: 26.9, 2021: 26.9}  # = relais MEF / Banque mondiale
    rev = {a: round(s["ine2008.pobres_pct_total"][a], 1) for a in (2008, 2019, 2020, 2021)}
    assert rev == {2008: 40.5, 2019: 21.0, 2020: 26.0, 2021: 24.6}
    ecarts = {a: s["ine1997.pobres_pct_total"][a] - s["ine2008.pobres_pct_total"][a] for a in range(2008, 2022)}
    assert all(2.0 <= round(e, 1) <= 3.5 for a, e in ecarts.items() if a != 2020) and round(ecarts[2020], 1) == 0.8
    assert round(s["ine2008.pobres_total"][2021] / 1e6, 2) == 1.48 and round(s["ine1997.pobres_total"][2021] / 1e6, 2) == 1.95
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        assert "{{< include _gen/pauvrete-longue.md >}}" in texte and "INE-POBREZA-SERIE-RETRO close" in texte


def test_inegalites_longue_periode():
    """Série INE 1997/98-2022 (ancienne pondération, T4) : relais MEF (Gini 0,573 en 2002, 0,431 en 2021) et prose."""
    s = fp.lire_series(RACINE / fp.CSV_INEGALITES)
    g = s["gini_1997.Total"]
    assert len(g) == 24 and round(g[2002], 3) == 0.573 and round(g[2021], 3) == 0.431 and max(g.values()) == g[2002]
    assert round(g[2022], 3) == 0.453 and s["gini.Total"][2022] == 0.445  # 2022 : deux séries non raccordées
    p = s["p90_p10_1997.Total"]
    assert round(p[1997], 1) == 15.3 and round(p[2021], 1) == 6.8
    for langue in ("en", "es"):
        texte = (RACINE / f"site/{langue}/cadre/_pauvrete.qmd").read_text(encoding="utf-8")
        assert "{{< include _gen/pauvrete-gini-longue.md >}}" in texte


def test_deciles():
    """Parts des déciles extrêmes (deux éditions INE, ancienne pondération) : chiffres de la prose (en, es) figés."""
    s = fp.lire_series(RACINE / fp.CSV_INEGALITES)
    r = lambda k, e, a: round(s[f"decil_{k}_part_{e}.Total"][a], 1)
    assert [r(10, "t4", a) for a in (2016, 2017, 2020, 2021, 2022)] == [37.9, 39.5, 33.8, 33.6, 35.7]
    assert [r(1, "t4", a) for a in (2016, 2021, 2022)] == [1.5, 2.0, 1.7]
    assert [r(10, "anual", a) for a in (2022, 2023, 2024)] == [34.7, 34.7, 35.2]
    assert [r(1, "anual", a) for a in (2022, 2023, 2024)] == [1.7, 1.8, 1.9]
    for e, ans in (("t4", range(2016, 2023)), ("anual", range(2022, 2025))):
        for a in ans:  # somme des dix parts = 100 à l'arrondi
            assert abs(sum(s[f"decil_{k}_part_{e}.Total"][a] for k in range(1, 11)) - 100) < 0.05


def test_transferts_quintiles():
    """Structure des revenus par quintile (deux éditions INE, ancienne pondération) : chiffres de la prose figés."""
    s = fp.lire_series(RACINE / fp.CSV_INEGALITES)
    r = lambda src, e, q, a: round(s[f"ingreso_{src}_{e}.{q}"][a], 1)
    assert (r("adulto_mayor", "t4", "Q1", 2016), r("adulto_mayor", "t4", "Q1", 2022)) == (2.5, 5.6)
    assert [r("adulto_mayor", "anual", "Q1", a) for a in (2022, 2023, 2024)] == [6.3, 7.3, 6.6]
    assert (r("tekopora", "t4", "Q1", 2016), r("tekopora", "t4", "Q1", 2022)) == (4.6, 2.7)
    assert (r("tekopora", "anual", "Q1", 2022), r("tekopora", "anual", "Q1", 2024)) == (2.5, 2.0)
    j5 = [r("jubilacion", "t4", "Q5", a) for a in range(2016, 2023)]
    assert (min(j5), max(j5)) == (5.0, 6.9)
    j5a = [r("jubilacion", "anual", "Q5", a) for a in (2022, 2023, 2024)]
    assert (min(j5a), max(j5a)) == (7.5, 8.4)
    j1 = list(s["ingreso_jubilacion_t4.Q1"].values()) + list(s["ingreso_jubilacion_anual.Q1"].values())
    assert sorted(s["ingreso_jubilacion_t4.Q1"]) == [2019, 2020, 2021, 2022] and max(j1) < 1  # 2016-2018 masqués
    assert r("pytyvo", "t4", "Q1", 2020) == 4.3


def test_couverture_pensions():
    """Pensions des 60 ans et plus (2016-2020) et salariés cotisants (1997/98-2022), INE ancienne pondération :
    chiffres de la prose (retraites/index, marche_travail/_emploi, en + es) figés ; types = « alguna » à l'arrondi."""
    s = fp.lire_series(RACINE / fp.CSV_COUVERTURE)
    r = lambda k, a: round(s[k][a], 1)
    assert [r(f"pension60.{t}.Total", 2020) for t in ("alguna", "jubilacion", "adulto_mayor", "pension")] \
        == [41.1, 8.7, 28.0, 3.1]
    assert [r(f"pension60.{t}.Total", 2016) for t in ("alguna", "jubilacion", "adulto_mayor")] == [33.5, 10.8, 18.2]
    assert (r("pension60.jubilacion.Urbana", 2020), r("pension60.jubilacion.Rural", 2020),
            r("pension60.adulto_mayor.Rural", 2020)) == (12.3, 2.8, 41.4)
    for a in range(2016, 2021):
        for aire in ("Total", "Urbana", "Rural"):
            somme = sum(s[f"pension60.{t}.{aire}"][a] for t in ("jubilacion", "tekopora", "pension", "divorcio",
                                                                  "adulto_mayor"))
            assert abs(somme - s[f"pension60.alguna.{aire}"][a]) < 0.15
    assert [r("aporte_asal.Total", a) for a in (1997, 2004, 2013, 2019, 2022)] == [33.6, 28.0, 42.7, 45.9, 45.8]
    assert (r("aporte_asal.Urbana", 2022), r("aporte_asal.Rural", 2022)) == (50.9, 29.6)
    assert s["aporte_asal_n.Total"][2022] == 808737
    assert [r(f"aporte_asal60.{c}", 2021) for c in ("Total", "Hombres", "Mujeres")] == [42.8, 38.6, 53.2]


def test_cajas_bess():
    """Sept caisses du MTESS (BESS 2025, cuadros 67-72) : contrôles du relevé rejoués sur le CSV, chiffres de la
    prose de retraites/index figés, tableau engendré à jour (en + es)."""
    from reperes_paraguay import releve_cajas as rc

    t = rc.depuis_csv(RACINE / rc.SORTIE)
    for ind in ("cotizantes", "pasivos"):
        for a in rc.ANNEES:
            assert sum(v[a] for c, v in t[ind].items() if c != "total" and a in v) == t[ind]["total"][a]
    for c, v in t["tasa"].items():
        for a, r in v.items():
            assert abs(100 * t["beneficio"][c][a] / t["salario"][c][a] - r) <= 0.05, (c, a)
    assert 2022 not in t["salario"]["cajubi"]
    assert [t["cotizantes"][c][2024] for c in ("bancaria", "municipal", "ande", "cajubi", "ferroviaria")] \
        == [12612, 8807, 4867, 1599, 3]
    assert (t["ratio"]["cajubi"][2024], t["ratio"]["ande"][2024], t["pasivos"]["ferroviaria"][2020]) == (0.69, 1.82, 373)
    baisse = [c for c in ("bancaria", "municipal", "ande", "cajubi", "ferroviaria")
              if t["ratio"][c][2024] < t["ratio"][c][2020]]
    assert baisse == ["bancaria", "municipal", "ande", "cajubi"]  # « four of the five funds »
    assert t["salario"]["ferroviaria"][2020] == t["salario"]["ferroviaria"][2022]
    for langue in rc.TEXTES:
        assert rc.chemin_tableau(langue, RACINE).read_text(encoding="utf-8") == rc.tableau(t, langue), (
            "relancer python -m reperes_paraguay.releve_cajas")


def test_ips_anuario():
    """Séries ips_anuario.* (lot P) : chiffres de la prose de _ips figés, et, si le
    corpus est présent, chaque valeur retrouvée telle quelle (format 1.234.567) dans la copie texte citée."""
    import os
    import re

    s = fp.lire_series(RACINE / fp.CSV)
    tit, rg = s["ips_anuario.titulares"], s["ips_anuario.regimen_general"]
    assert (tit[2025], rg[2025], tit[2016]) == (1043644, 801982, 743852)
    assert round(s["ips_anuario.cont_ss"][2025] / 1e9) == 11157
    assert round(s["ips_anuario.gasto_jubilados"][2016] / 1e9) == 2288
    assert 2016 not in s["ips_anuario.cont_ss"]
    corpus = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus")) / "ips"
    if not corpus.exists():
        pytest.skip("corpus absent")
    lignes = [l for l in (RACINE / fp.CSV).read_text(encoding="utf-8").splitlines() if l.startswith("ips_anuario.")]
    for l in lignes:
        serie, annee, valeur, _, source, _ = l.split(",", 5)
        texte = (corpus / f"{source}.jina.md").read_text(encoding="utf-8")
        lu = re.sub(r"(?<=\d)(?=(\d{3})+$)", ".", valeur)
        assert lu in texte, (serie, annee, lu, source)


def test_sml_diferenciados():
    """Annexe de la Res. MTESS 507/2024 (sélection) : jornal = mensual / 26 (art. 2), montants repris par
    tbl-sml-diferenciados (en + es)."""
    s = fp.lire_series(RACINE / "data/series/sml-diferenciados.csv")
    assert s["smldif.agricola.ganaderos.mensual"][2024] == 1958816  # anexo, p. 12
    assert s["smldif.servicios.seguridad.mensual"][2024] == 4197464  # anexo, p. 10
    postes = {k.rsplit(".", 1)[0] for k in s}
    assert len(postes) == 21
    for p in postes:
        m = s[f"{p}.mensual"][2024]
        if f"{p}.jornal" in s:
            assert abs(m / 26 - s[f"{p}.jornal"][2024]) <= 1, p
        for lang in ("en", "es"):
            qmd = (RACINE / "site" / lang / "marche_travail" / "_salaire_minimum.qmd").read_text(encoding="utf-8")
            bloc = qmd.split("{#tbl-sml-diferenciados")[0].rsplit("::: {.callout-note", 1)[1]
            assert fp.nombre(m, lang) in bloc, (p, lang)


def test_sml_diferenciados_2025_2026():
    """Res. MTESS 677/2025 et 670/2026 : chaque minimum mensuel de la sélection suit le taux du monto de référence
    (3,6 % puis 5 %), à l'arrondi au guaraní près."""
    s = fp.lire_series(RACINE / "data/series/sml-diferenciados.csv")
    sml = fp.lire_series(RACINE / fp.CSV_SML)["sml.mensual"]
    for k, v in s.items():
        if k.endswith(".mensual"):
            for a in (2025, 2026):
                assert abs(v[a - 1] * sml[a] / sml[a - 1] - v[a]) <= 1.5, (k, a)
