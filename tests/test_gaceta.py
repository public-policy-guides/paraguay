"""Tests du connecteur Gaceta Oficial — AUCUN réseau : fixtures HTML enregistrées."""

from pathlib import Path

from reperes_paraguay import gaceta

FX = Path(__file__).parent / "fixtures"


def lire(nom):
    return (FX / nom).read_text(encoding="utf-8")


def test_parse_gacetas():
    g = gaceta.parse_gacetas(lire("gacetas-2019-p1.html"))
    assert len(g) == 10
    assert g[0] == {"numero": 253, "fecha": "2019-12-30", "presidente": "Mario Abdo",
                    "gaceta_id": 61714}
    assert gaceta.a_page_suivante(lire("gacetas-2019-p1.html"))


def test_parse_contenidos():
    t = gaceta.parse_contenidos(lire("contenidos-ley-2019-p1.html"))
    assert len(t) == 10
    assert (t[0]["numero"], t[0]["tipo"], t[0]["fecha"], t[0]["gaceta_id"]) == (
        "6450", "Ley", "2019-12-30", 61496)
    assert "DOMINIO PÚBLICO MUNICIPAL" in t[0]["contenido"]  # entités décodées


def test_parse_detalle_une_section():
    d = gaceta.parse_detalle(lire("detalle-60725.html"))
    assert (d["numero"], d["fecha"]) == (186, "2019-09-25")
    assert d["url_documento"].endswith("/index/getDocumento/60727")
    assert d["textes"][0][:3] == ("Ley", "6380", "25/09/2019")


def test_parse_detalle_registro_et_avisos():
    d = gaceta.parse_detalle(lire("detalle-61714.html"))
    assert d["numero"] == 253
    assert set(d["documentos"]) == {"registro_oficial", "avisos"}
    assert d["url_documento"].endswith("/61716")  # le Registro Oficial, pas les Avisos
    assert any(t[:2] == ("Decreto", "3184") for t in d["textes"])


class ClientFactice:
    def __init__(self):
        self.urls = []

    def get(self, url):
        self.urls.append(url)

        class R:
            status_code = 200
            text = lire("gacetas-2019-p1.html").replace("SIGUIENTE", "")

            def raise_for_status(self):
                pass
        return R()


def test_cache_disque_et_pagination(tmp_path):
    cli = ClientFactice()
    site = gaceta.Site(tmp_path, delai_s=0, client=cli)
    assert len(gaceta.gacetas_annee(site, 2019)) == 10
    assert len(cli.urls) == 1 and "anho=2019" in cli.urls[0]
    gaceta.gacetas_annee(site, 2019)  # relu depuis le cache
    assert len(cli.urls) == 1 and site.n_reseau == 1


def test_catalogue_reprenable(tmp_path, monkeypatch):
    page = lire("contenidos-ley-2019-p1.html").replace("SIGUIENTE", "")
    monkeypatch.setattr(gaceta.Site, "page", lambda self, chemin, **kw: (
        lire("gacetas-2019-p1.html").replace("SIGUIENTE", "") if "Gacetas" in chemin else page))
    site = gaceta.Site(tmp_path / "c", delai_s=0, client=object())
    sortie = tmp_path / "cat.csv"
    b1 = gaceta.construire_catalogue(site, "ley", [2019], sortie)
    b2 = gaceta.construire_catalogue(site, "ley", [2019], sortie)
    assert b1["nouveaux"] == 10 and b2["nouveaux"] == 0 and b2["total"] == 10
    lignes = gaceta.lire_catalogue(sortie)
    assert list(lignes[0]) == gaceta.COLONNES
    assert {r["gaceta_numero"] for r in lignes if r["gaceta_id"] == "61647"} == {"252"}


def test_candidats(tmp_path, monkeypatch):
    sans_suite = lire("gacetas-2019-p1.html").replace("SIGUIENTE", "")
    monkeypatch.setattr(gaceta.Site, "page", lambda self, chemin, **kw: (
        sans_suite if "buscarGacetas" in chemin else lire("detalle-61714.html")))

    class M:
        destination = tmp_path
        delai_s = 0
    res = gaceta.candidats(M, 2019)
    assert len(res) == 10 and res[0] == (253, "https://www.gacetaoficial.gov.py/index/getDocumento/61716")


def test_parse_detalle_ancienne_collection():
    page = ("<h3> Colecci&oacute;n 1993 </h3><span>Mes: 1</span> <span>N&uacute;mero: 3</span>"
            '<div role="tabpanel" id="registro_oficial"><a href="/index/getDocumento/37965"></body>')
    d = gaceta.parse_detalle(page)
    assert (d["numero"], d["fecha"]) == (3, "1993-01")
    assert d["url_documento"].endswith("/37965")
