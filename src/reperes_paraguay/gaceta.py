"""Gaceta Oficial du Paraguay (https://www.gacetaoficial.gov.py) : connecteur `socle.corpus`
et commande `reperes-py-gaceta`.

Faits du site (vérifiés en 2026) :
- `/index/buscarGacetas?offset&max&numero&fecha&anho` liste les gacetas (Número, Fecha,
  Presidente, lien `/index/detalle_publicacion/<id>`) ; la page fait 10 lignes quel que soit
  `max` ; le bouton SIGUIENTE signale la page suivante. Les numéros repartent chaque année.
- `/index/buscarContenidos?…&tipoPublicacion=1218|1219|1220&numero&anho` liste les textes
  (Ley / Decreto / Resolución) ; le lien pointe vers la GACETA qui les contient.
- la page détail d'une gaceta porte des onglets (Registro Oficial, Avisos…) ; le « Registro
  Oficial » donne `/index/getDocumento/<id>` = archive ZIP contenant le PDF (scan, à OCRiser).
Les numéros de textes ne sont pas uniques : toujours numéro + année.

Politesse : requêtes séquentielles, délai (2,5 s par défaut), cache disque des pages (une page
déjà vue n'est jamais redemandée sauf `--rafraichir`).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import re
import os
import sys
import time
from pathlib import Path

import httpx

BASE = "https://www.gacetaoficial.gov.py"
UA = "Mozilla/5.0"
TIPOS = {"ley": 1218, "decreto": 1219, "resolucion": 1220}
NOMS_TIPO = {1218: "Ley", 1219: "Decreto", 1220: "Resolución"}
COLONNES = ["tipo", "numero", "fecha", "anho", "contenido", "institucion", "gaceta_id",
            "gaceta_numero", "url_detalle", "url_documento"]
# Catalogue tenu dans le dépôt de sources (~/data/policy-guides-sources/paraguay), pas dans le guide ;
# surcharge : variable d'environnement SOURCES_PARAGUAY (racine du dépôt de sources) ; défaut :
# $POLICY_GUIDES_SOURCES/paraguay (racine commune des sources, défaut ~/data/policy-guides-sources).
_RACINE = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
SOURCES = Path(os.environ.get("SOURCES_PARAGUAY") or _RACINE / "paraguay")
CATALOGUE = SOURCES / "sources" / "gaceta-textes.csv"
DELAI_DEFAUT = 2.5
MAX_PAGES = 400  # garde-fou de pagination


# ---------------------------------------------------------------------------
# parsing (pur, testé sur fixtures)
# ---------------------------------------------------------------------------

def _texte(cellule: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", cellule)).split())


def _lignes_tableau(page: str) -> list[list[str]]:
    """Cellules (HTML brut) de chaque ligne du premier tableau de résultats."""
    i = page.find("<tbody>")
    j = page.find("</tbody>", i)
    if i < 0:
        return []
    corps = page[i:j]
    return [re.findall(r"<td[^>]*>(.*?)</td>", tr, re.DOTALL)
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", corps, re.DOTALL)]


def _id_detalle(cellule: str) -> int | None:
    m = re.search(r"detalle_publicacion/(\d+)", cellule)
    return int(m.group(1)) if m else None


def _fecha_iso(fecha: str) -> str:
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", fecha.strip())
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else fecha.strip()


def a_page_suivante(page: str) -> bool:
    return "SIGUIENTE" in page


def parse_gacetas(page: str) -> list[dict]:
    """Liste des gacetas : [{numero, fecha (aaaa-mm-dd), presidente, gaceta_id}]."""
    sortie = []
    for c in _lignes_tableau(page):
        if len(c) < 4 or _id_detalle(c[3]) is None:
            continue
        sortie.append({"numero": int(_texte(c[0])), "fecha": _fecha_iso(_texte(c[1])),
                       "presidente": _texte(c[2]), "gaceta_id": _id_detalle(c[3])})
    return sortie


def parse_contenidos(page: str) -> list[dict]:
    """Textes : [{numero, contenido, fecha, tipo, institucion, gaceta_id}]."""
    sortie = []
    for c in _lignes_tableau(page):
        if len(c) < 6 or _id_detalle(c[5]) is None:
            continue
        sortie.append({"numero": _texte(c[0]), "contenido": _texte(c[1]),
                       "fecha": _fecha_iso(_texte(c[2])), "tipo": _texte(c[3]),
                       "institucion": _texte(c[4]), "gaceta_id": _id_detalle(c[5])})
    return sortie


def parse_detalle(page: str) -> dict:
    """Page détail d'une gaceta : numero, fecha, `url_documento` (Registro Oficial),
    `documentos` {onglet: url}, `textes` [(tipo, numero, fecha, descripción)]."""
    m = re.search(r"Gaceta\s+N(?:&deg;|°)\s*(\d+)\s*(?:<[^>]*>\s*)*(\d{2}/\d{2}/\d{4})", page)
    res = {"numero": int(m.group(1)) if m else None,
           "fecha": _fecha_iso(m.group(2)) if m else None, "documentos": {}, "textes": []}
    if m is None:  # gacetas anciennes : « Colección 1993 Mes: 1 Número: 3 », sans date
        a = re.search(r"Colecci(?:&oacute;|ó)n\s+(\d{4})\s+Mes:\s*(\d+)\s+N(?:&uacute;|ú)mero:\s*(\d+)",
                      re.sub(r"<[^>]+>|\s+", " ", page))
        if a:
            res["numero"] = int(a.group(3))
            res["fecha"] = f"{a.group(1)}-{int(a.group(2)):02d}"  # année-mois seulement
    for panneau in re.finditer(
            r'role="tabpanel"[^>]*id="(\w+)"(.*?)(?=role="tabpanel"|</body>)', page, re.DOTALL):
        d = re.search(r"/index/getDocumento/(\d+)", panneau.group(2))
        if d:
            res["documentos"][panneau.group(1)] = f"{BASE}/index/getDocumento/{d.group(1)}"
    res["url_documento"] = (res["documentos"].get("registro_oficial")
                            or next(iter(res["documentos"].values()), ""))
    ro = re.search(r'id="registro_oficial"(.*?)(?=role="tabpanel"|</body>)', page, re.DOTALL)
    for c in _lignes_tableau(ro.group(1)) if ro else []:
        if len(c) >= 4:
            res["textes"].append(tuple(_texte(x) for x in c[:4]))
    return res


# ---------------------------------------------------------------------------
# accès réseau : séquentiel, poli, caché sur disque
# ---------------------------------------------------------------------------

class Site:
    """Client poli avec cache disque (`dossier_cache`). `n_reseau` compte les requêtes réelles."""

    def __init__(self, dossier_cache: Path, delai_s: float = DELAI_DEFAUT,
                 rafraichir: bool = False, client: httpx.Client | None = None):
        self.cache = Path(dossier_cache).expanduser()
        self.delai_s, self.rafraichir = delai_s, rafraichir
        self.client = client or httpx.Client(
            timeout=60, follow_redirects=True, headers={"User-Agent": UA})
        self.n_reseau = 0
        self._derniere = 0.0

    def _fichier(self, url: str) -> Path:
        return self.cache / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".html")

    def page(self, chemin: str, **params) -> str:
        url = str(httpx.URL(BASE + chemin, params={k: v for k, v in params.items()}))
        f = self._fichier(url)
        if f.exists() and not self.rafraichir:
            return f.read_text(encoding="utf-8")
        reste = self._derniere + self.delai_s - time.monotonic()
        if reste > 0:
            time.sleep(reste)
        erreur: Exception | None = None
        for essai in range(1, 5):
            try:
                r = self.client.get(url)
                if r.status_code in (429, 500, 502, 503, 504, 526):
                    raise httpx.HTTPError(f"HTTP {r.status_code}")
                r.raise_for_status()
                break
            except httpx.HTTPError as e:
                erreur = e
                time.sleep(self.delai_s * essai * 2)
        else:
            raise RuntimeError(f"échec GET {url} : {erreur}")
        self._derniere = time.monotonic()
        self.n_reseau += 1
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(r.text, encoding="utf-8")
        return r.text

    def pages(self, chemin: str, **params):
        """Itère les pages d'un listing paginé (offset/max=10) jusqu'à absence de SIGUIENTE."""
        for k in range(MAX_PAGES):
            page = self.page(chemin, offset=k * 10, max=10, **params)
            yield page
            if not a_page_suivante(page):
                return


def gacetas_annee(site: Site, annee: int) -> list[dict]:
    sortie: list[dict] = []
    for page in site.pages("/index/buscarGacetas", numero="", fecha="", anho=annee):
        sortie += parse_gacetas(page)
    return sortie


def detalle(site: Site, gaceta_id: int) -> dict:
    return parse_detalle(site.page(f"/index/detalle_publicacion/{gaceta_id}"))


def textes(site: Site, tipo: int, anho: int | str = "", numero: int | str = ""):
    """Itère les pages de résultats de `buscarContenidos`, liste de dicts par page."""
    for page in site.pages("/index/buscarContenidos", numero=numero, tipoPublicacion=tipo,
                           contenidoPublicacion="", fecha="", anho=anho):
        yield parse_contenidos(page)


# ---------------------------------------------------------------------------
# connecteur socle.corpus
# ---------------------------------------------------------------------------

def _dossier_cache(manifeste) -> Path:
    return Path(manifeste.destination).expanduser() / "cache-gaceta"


def candidats(manifeste, annee: int, site: Site | None = None) -> list[tuple[int, str]]:
    """(numéro de gaceta, URL du Registro Oficial) pour l'année : listing → détail → document.

    Les Avisos (annonces commerciales) ne sont pas inventoriés. Gaceta sans document : sautée
    avec avertissement.
    """
    site = site or Site(_dossier_cache(manifeste), manifeste.delai_s)
    sortie = []
    for g in gacetas_annee(site, annee):
        url = detalle(site, g["gaceta_id"])["url_documento"]
        if url:
            sortie.append((g["numero"], url))
        else:
            print(f"  ! gaceta n°{g['numero']}/{annee} sans document, sautée", file=sys.stderr)
    return sortie


# ---------------------------------------------------------------------------
# catalogue CSV
# ---------------------------------------------------------------------------

def lire_catalogue(chemin: Path) -> list[dict]:
    if not Path(chemin).exists():
        return []
    with open(chemin, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ecrire_catalogue(chemin: Path, lignes: list[dict]) -> None:
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    lignes = sorted(lignes, key=lambda r: (r["tipo"], int(r["anho"] or 0), r["fecha"],
                                           r["numero"], r["gaceta_id"]))
    tmp = chemin.with_suffix(".csv.part")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES)
        w.writeheader()
        w.writerows(lignes)
    tmp.replace(chemin)


def construire_catalogue(site: Site, tipo: str, annees: list[int], chemin: Path,
                         documentos: bool = False) -> dict:
    """Complète le catalogue `chemin` pour `tipo` et `annees`. Reprenable : le cache disque évite
    de re-télécharger une page vue ; les lignes existantes sont mises à jour sans doublon."""
    code = TIPOS[tipo]
    existant = {(r["tipo"], r["numero"], r["fecha"], r["gaceta_id"]): r
                for r in lire_catalogue(chemin)}
    gacetas: dict[int, dict] = {}
    n_pages = nouveaux = 0
    for annee in annees:
        gacetas.update({g["gaceta_id"]: g for g in gacetas_annee(site, annee)})
        n_pages += 1
        for lot in textes(site, code, anho=annee):
            n_pages += 1
            for t in lot:
                cle = (t["tipo"], t["numero"], t["fecha"], str(t["gaceta_id"]))
                if cle not in existant:
                    nouveaux += 1
                existant[cle] = {
                    "tipo": t["tipo"], "numero": t["numero"], "fecha": t["fecha"],
                    "anho": t["fecha"][:4], "contenido": t["contenido"],
                    "institucion": t["institucion"], "gaceta_id": t["gaceta_id"],
                    "gaceta_numero": "", "url_detalle":
                        f"{BASE}/index/detalle_publicacion/{t['gaceta_id']}",
                    "url_documento": existant.get(cle, {}).get("url_documento", "")}
            ecrire_catalogue(chemin, list(existant.values()))  # sauvegarde à chaque page
    for r in existant.values():
        g = gacetas.get(int(r["gaceta_id"]))
        if g:
            r["gaceta_numero"] = g["numero"]
    if documentos:
        for gid in sorted({int(r["gaceta_id"]) for r in existant.values()
                           if not r["url_documento"] or not r["gaceta_numero"]}):
            d = detalle(site, gid)
            for r in existant.values():
                if int(r["gaceta_id"]) == gid:
                    r["url_documento"], r["gaceta_numero"] = d["url_documento"], d["numero"] or ""
    ecrire_catalogue(chemin, list(existant.values()))
    return {"pages": n_pages, "nouveaux": nouveaux, "total": len(existant),
            "requetes_reseau": site.n_reseau}


# ---------------------------------------------------------------------------
# trouver / telecharger
# ---------------------------------------------------------------------------

def trouver(site: Site, tipo: str, numero: int, anho: int | None = None) -> list[dict]:
    """Textes de ce type et de ce numéro (filtrés par année si donnée) avec leur gaceta."""
    trouves = []
    for lot in textes(site, TIPOS[tipo], anho=anho or "", numero=numero):
        for t in lot:
            if t["numero"] == str(numero) and (not anho or t["fecha"].startswith(str(anho))):
                trouves.append(t)
    for t in trouves:
        d = detalle(site, t["gaceta_id"])
        t["gaceta_numero"], t["gaceta_fecha"] = d["numero"], d["fecha"]
        t["url_detalle"] = f"{BASE}/index/detalle_publicacion/{t['gaceta_id']}"
        t["url_documento"] = d["url_documento"]
    return trouves


def telecharger_gaceta(manifeste, anho: int, numero: int | None = None,
                       gaceta_id: int | None = None, site: Site | None = None) -> dict:
    """Rapatrie une gaceta (par n° + année, ou par id) vers la destination du corpus, via
    `socle.corpus` (ZIP→PDF, provenance, sha256). Enregistre la gaceta dans le cache du corpus."""
    from ppg_core import corpus
    site = site or Site(_dossier_cache(manifeste), manifeste.delai_s)
    if gaceta_id is None:
        g = next((g for g in gacetas_annee(site, anho) if g["numero"] == numero), None)
        if g is None:
            raise LookupError(f"gaceta n°{numero}/{anho} introuvable")
        gaceta_id = g["gaceta_id"]
    d = detalle(site, gaceta_id)
    numero = numero or d["numero"]
    if not d["url_documento"]:
        raise LookupError(f"gaceta id {gaceta_id} sans document")
    cnx = corpus.ouvrir_cache(manifeste.destination)
    cnx.execute("INSERT INTO fascicules(pays, annee, numero, url, statut) VALUES(?,?,?,?,'present')"
                " ON CONFLICT(pays, annee, numero) DO UPDATE SET url=excluded.url",
                (manifeste.pays, anho, numero, d["url_documento"]))
    cnx.commit()
    cnx.close()
    liste = Path(manifeste.destination) / f".liste-{anho}-{numero}.txt"
    liste.write_text(f"{anho} {numero}\n", encoding="utf-8")
    try:
        return corpus.telecharger(manifeste, liste=liste)
    finally:
        liste.unlink(missing_ok=True)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="reperes-py-gaceta", description=__doc__.split("\n")[0])
    p.add_argument("--manifeste", type=Path, default=Path("corpus.yml"))
    p.add_argument("--delai", type=float, default=None, help="secondes entre requêtes")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("catalogue", help="catalogue CSV des lois/décrets/résolutions")
    c.add_argument("--tipo", choices=sorted(TIPOS), required=True)
    c.add_argument("--anho", type=int)
    c.add_argument("--de", type=int)
    c.add_argument("--a", type=int)
    c.add_argument("--sortie", type=Path, default=CATALOGUE)
    c.add_argument("--documentos", action="store_true",
                   help="ouvre la page de chaque gaceta (1 requête chacune) pour url_documento")
    c.add_argument("--rafraichir", action="store_true", help="ignorer le cache disque")
    t = sub.add_parser("trouver", help="où est publié tel texte ?")
    t.add_argument("--tipo", choices=sorted(TIPOS), required=True)
    t.add_argument("--numero", type=int, required=True)
    t.add_argument("--anho", type=int)
    d = sub.add_parser("telecharger", help="rapatrie une gaceta vers le corpus")
    d.add_argument("--anho", type=int, required=True)
    d.add_argument("--numero", type=int, help="n° de la gaceta dans l'année")
    d.add_argument("--gaceta-id", type=int)
    args = p.parse_args(argv)

    from ppg_core.corpus import charger_manifeste
    man = charger_manifeste(args.manifeste)
    site = Site(_dossier_cache(man), args.delai if args.delai is not None else
                max(man.delai_s, DELAI_DEFAUT), rafraichir=getattr(args, "rafraichir", False))
    if args.cmd == "catalogue":
        if args.anho:
            annees = [args.anho]
        elif args.de and args.a:
            annees = list(range(args.de, args.a + 1))
        else:
            p.error("catalogue : --anho ou --de/--a")
        bilan = construire_catalogue(site, args.tipo, annees, args.sortie, args.documentos)
        print(f"catalogue {args.sortie} : {bilan}")
    elif args.cmd == "trouver":
        res = trouver(site, args.tipo, args.numero, args.anho)
        if not res:
            sys.exit(f"aucun {args.tipo} n°{args.numero}" + (f"/{args.anho}" if args.anho else ""))
        for r in res:
            print(f"{r['tipo']} {r['numero']} ({r['fecha']}) — Gaceta n°{r['gaceta_numero']} "
                  f"du {r['gaceta_fecha']}\n  {r['contenido'][:200]}\n  {r['url_detalle']}\n"
                  f"  {r['url_documento']}")
    elif args.cmd == "telecharger":
        if not (args.numero or args.gaceta_id):
            p.error("telecharger : --numero ou --gaceta-id")
        telecharger_gaceta(man, args.anho, args.numero, args.gaceta_id, site)


if __name__ == "__main__":
    main()
