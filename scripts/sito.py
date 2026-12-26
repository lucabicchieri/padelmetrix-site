"""Struttura comune delle pagine del sito in tre lingue: dati normalizzati, layout, schede-card, coppie di confronto, percorsi.

La lingua corrente si imposta con set_lang("it"|"en"|"es"); L(it, en, es) sceglie il testo, P(sezione, slug) il percorso.
"""
import html
from font_locali import FONT_HEAD
import json
import pathlib
import re

from comune import racket_svg, racket_sprite, racket_use
import traduci as T
import consenso as C

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "racchette"
SITO = "https://www.padelmetrix.com"
LINGUE = ("it", "en", "es", "fr")
e = html.escape

_LANG = ["it"]


def set_lang(l):
    _LANG[0] = l


def lang():
    return _LANG[0]


class FrMancante(Exception):
    pass


FR_MANCANTI = []


def _fr_report():
    if FR_MANCANTI:
        from collections import Counter
        print("FR mancanti:", sorted(Counter(FR_MANCANTI).items())[:40])


import atexit  # noqa: E402
atexit.register(_fr_report)


def L(it, en, es, fr=None):
    l = _LANG[0]
    if l == "fr":
        if fr is None:
            import inspect
            f = inspect.stack()[1]
            FR_MANCANTI.append((f.filename.split("/")[-1], f.lineno))
            return en
        return fr
    return {"it": it, "en": en, "es": es}[l]


def tr(x):
    """Traduce un testo dei dati (scritto in italiano) nella lingua corrente."""
    return T.t(x, _LANG[0]) if isinstance(x, str) else x


# ---------------------------------------------------------------- date e numeri

MESI = {"it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"],
        "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
        "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]}
OGGI = "2026-10-24"


def data_txt(iso=OGGI):
    y, m, d = (int(x) for x in iso.split("-"))
    mese = MESI[_LANG[0]][m - 1]
    return L(f"{d} {mese} {y}", f"{d} {mese} {y}", f"{d} de {mese} de {y}", f"{'1er' if d == 1 else d} {mese} {y}")


def data_it_to_iso(txt):
    m = re.match(r"(\d+) (\w+) (\d{4})", txt or "")
    if not m:
        return OGGI
    return f"{m.group(3)}-{MESI['it'].index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"


OGGI_TXT = "24 ottobre 2026"


def euro(x, dec=True):
    """Prezzo nel formato della lingua: 1.234,5 € (it/es), €1,234.5 (en)."""
    if dec:
        s = f"{x:,.2f}"
        if s.endswith(".00"):
            s = s[:-3]
    else:
        s = f"{x:,.0f}"
    if _LANG[0] == "en":
        return "€" + s
    if _LANG[0] == "fr":
        return s.replace(",", "\u202f").replace(".", ",") + " €"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def numero(v):
    s = f"{v:g}"
    return s if _LANG[0] == "en" else s.replace(".", ",")


# ---------------------------------------------------------------- percorsi

SEZ = {
    "home": ("", "", "", ""),
    "racchette": ("racchette", "rackets", "palas", "raquettes"),
    "marche": ("marche", "brands", "marcas", "marques"),
    "confronta": ("confronta", "compare", "comparar", "comparer"),
    "guide": ("guide", "guides", "guias", "guides"),
    "bambini": ("bambini", "kids", "ninos", "enfants"),
    "abbigliamento": ("abbigliamento", "clothing", "ropa", "vetements"),
    "chi-siamo": ("chi-siamo", "about", "quienes-somos", "a-propos"),
    "punteggio": ("punteggio-padelmetrix", "padelmetrix-score", "puntuacion-padelmetrix", "note-padelmetrix"),
    "contatti": ("contatti", "contact", "contacto", "contact"),
    "autore": ("luca-bicchieri", "luca-bicchieri", "luca-bicchieri", "luca-bicchieri"),
    "report": ("report", "report", "informe", "rapport"),
    "dati": ("dati", "data", "datos", "donnees"),
    "glossario": ("glossario", "glossary", "glosario", "glossaire"),
    "domande": ("domande", "questions", "preguntas", "questions"),
    "pickleball": ("pickleball", "pickleball", "pickleball", "pickleball"),
    "selettore": ("trova-la-tua-racchetta", "racket-finder", "encuentra-tu-pala", "trouve-ta-raquette"),
    "articoli": ("articoli", "articles", "articulos", "articles"),
    "premier": ("premier-padel", "premier-padel", "premier-padel", "premier-padel"),
    "offerte": ("offerte", "deals", "ofertas", "offres"),
    "blackfriday": ("black-friday-racchette-padel", "black-friday-padel-rackets", "black-friday-palas-padel", "black-friday-raquettes-padel"),
    "privacy": ("privacy", "privacy", "privacidad", "confidentialite"),
    "cookie": ("cookie", "cookies", "cookies", "cookies"),
}

# slug italiani -> (inglese, spagnolo)
SLUG = {
    "racchetta-padel-principianti": ("padel-racket-for-beginners", "pala-padel-principiantes"),
    "racchetta-padel-epicondilite": ("padel-racket-tennis-elbow", "pala-padel-epicondilitis"),
    "forme-racchetta-padel": ("padel-racket-shapes", "formas-pala-padel"),
    "racchette-padel-donna": ("womens-padel-rackets", "palas-padel-mujer"),
    "racchette-padel-economiche": ("cheap-padel-rackets", "palas-padel-baratas"),
    "racchette-padel-controllo": ("control-padel-rackets", "palas-padel-control"),
    "racchette-padel-potenza": ("power-padel-rackets", "palas-padel-potencia"),
    "racchette-padel-giocatore-sinistra": ("padel-rackets-left-side-players", "palas-padel-jugador-reves"),
    "racchette-giocatori-professionisti": ("pro-players-padel-rackets", "palas-jugadores-profesionales"),
    "racchette-padel-2026-2027-in-numeri": ("padel-rackets-2026-2027-in-numbers", "palas-padel-2026-2027-en-cifras"),
    "racchette-padel-2027-novita-per-marca": ("padel-rackets-2027-whats-new-by-brand", "palas-padel-2027-novedades-por-marca"),
    "ale-galan-chi-e-e-che-racchetta-usa": ("ale-galan-who-he-is-and-which-racket-he-uses", "ale-galan-quien-es-y-que-pala-usa"),
    "regolamento-padel-regole-spiegate": ("padel-rules-explained", "reglamento-padel-reglas-explicadas"),
    "regolamento-pickleball-regole-spiegate": ("pickleball-rules-explained", "reglamento-pickleball-reglas-explicadas"),
    "siux-diablo-pro-2026-vs-2027-cosa-cambia": ("siux-diablo-pro-2026-vs-2027-whats-changed", "siux-diablo-pro-2026-vs-2027-que-cambia"),
    "bilanciamento": ("balance", "balance"),
    "swingweight": ("swingweight", "swingweight"),
    "sweet-spot": ("sweet-spot", "punto-dulce"),
    "eva": ("eva-rubber", "goma-eva"),
    "foam": ("foam", "foam"),
    "carbonio-3k-12k-18k": ("carbon-3k-12k-18k", "carbono-3k-12k-18k"),
    "fibra-di-vetro": ("fiberglass", "fibra-de-vidrio"),
    "racchetta-diamante": ("diamond-racket", "pala-diamante"),
    "racchetta-rotonda": ("round-racket", "pala-redonda"),
    "racchetta-goccia": ("teardrop-racket", "pala-lagrima"),
    "superficie-ruvida": ("rough-face", "superficie-rugosa"),
    "misure-regolamentari": ("official-dimensions", "medidas-reglamentarias"),
    "quanto-pesa-una-racchetta-da-padel": ("how-much-does-a-padel-racket-weigh", "cuanto-pesa-una-pala-de-padel"),
    "quanto-costa-una-racchetta-da-padel": ("how-much-does-a-padel-racket-cost", "cuanto-cuesta-una-pala-de-padel"),
    "forma-racchetta-padel-piu-diffusa": ("most-common-padel-racket-shape", "forma-de-pala-de-padel-mas-comun"),
}


# slug italiani -> francese (dove serve una traduzione dedicata)
SLUG_FR = {
    "racchetta-padel-principianti": "raquette-padel-debutant",
    "racchetta-padel-epicondilite": "raquette-padel-tennis-elbow",
    "forme-racchetta-padel": "formes-raquette-padel",
    "racchette-padel-donna": "raquettes-padel-femme",
    "racchette-padel-economiche": "raquettes-padel-pas-cheres",
    "racchette-padel-controllo": "raquettes-padel-controle",
    "racchette-padel-potenza": "raquettes-padel-puissance",
    "racchette-padel-giocatore-sinistra": "raquettes-padel-joueur-gauche",
    "racchette-giocatori-professionisti": "raquettes-joueurs-professionnels",
    "racchette-padel-2026-2027-in-numeri": "raquettes-padel-2026-2027-en-chiffres",
    "racchette-padel-2027-novita-per-marca": "raquettes-padel-2027-nouveautes-par-marque",
    "ale-galan-chi-e-e-che-racchetta-usa": "ale-galan-qui-est-il-et-quelle-raquette-utilise-t-il",
    "regolamento-padel-regole-spiegate": "regles-du-padel-expliquees",
    "regolamento-pickleball-regole-spiegate": "regles-du-pickleball-expliquees",
    "siux-diablo-pro-2026-vs-2027-cosa-cambia": "siux-diablo-pro-2026-vs-2027-ce-qui-change",
    "racchette-padel-2027-vs-2026-cosa-cambia": "raquettes-padel-2027-vs-2026-ce-qui-change",
    "migliori-racchette-padel-2026-classifiche-indipendenti": "meilleures-raquettes-padel-2026-classements-independants",
    "bilanciamento": "equilibre",
    "swingweight": "swingweight",
    "sweet-spot": "sweet-spot",
    "eva": "gomme-eva",
    "foam": "mousse-foam",
    "carbonio-3k-12k-18k": "carbone-3k-12k-18k",
    "fibra-di-vetro": "fibre-de-verre",
    "racchetta-diamante": "raquette-diamant",
    "racchetta-rotonda": "raquette-ronde",
    "racchetta-goccia": "raquette-goutte-d-eau",
    "superficie-ruvida": "surface-rugueuse",
    "misure-regolamentari": "dimensions-reglementaires",
    "quanto-pesa-una-racchetta-da-padel": "combien-pese-une-raquette-de-padel",
    "quanto-costa-una-racchetta-da-padel": "combien-coute-une-raquette-de-padel",
    "forma-racchetta-padel-piu-diffusa": "forme-de-raquette-de-padel-la-plus-courante",
}


def _slug(s, l):
    if s is None:
        return None
    if l == "it":
        return s
    if l == "fr" and s in SLUG_FR:
        return SLUG_FR[s]
    if s in SLUG:
        return SLUG[s][0 if l == "en" else 1] if l != "fr" else SLUG[s][0]
    m = re.match(r"racchetta-(.+)$", s)
    if m and not s.startswith("racchetta-padel"):
        return {"en": f"{m.group(1)}-padel-racket", "es": f"pala-{m.group(1)}", "fr": f"raquette-{m.group(1)}"}[l]
    return s


def _carica_slug_articoli():
    """Slug tradotti degli articoli, salvati da genera_articoli in data/articoli.json: così anche home,
    guide e offerte linkano gli articoli con l'indirizzo giusto in ogni lingua."""
    import json as _json
    f = ROOT / "data" / "articoli.json"
    if not f.exists():
        return
    try:
        for a in _json.loads(f.read_text(encoding="utf-8")):
            u = a.get("url", {})
            if all(k in u for k in ("en", "es", "fr")) and a["slug"] not in SLUG:
                SLUG[a["slug"]] = (u["en"].rstrip("/").split("/")[-1], u["es"].rstrip("/").split("/")[-1])
                SLUG_FR.setdefault(a["slug"], u["fr"].rstrip("/").split("/")[-1])
    except (ValueError, KeyError):
        pass


_carica_slug_articoli()


def P(sez, slug=None, l=None):
    """Percorso di una pagina nella lingua indicata (o in quella corrente)."""
    l = l or _LANG[0]
    base = f"/{l}/" + (SEZ[sez][LINGUE.index(l)] + "/" if SEZ[sez][LINGUE.index(l)] else "")
    s = _slug(slug, l)
    return base + (f"{s}/" if s else "")


def ALT(sez, slug=None):
    return {l: P(sez, slug, l) for l in LINGUE}


def loc(u):
    """Converte un link interno italiano (/it/... o /racchette/...) nel percorso della lingua corrente."""
    if not u or u.startswith("http") or u.startswith("#"):
        return u
    q = ""
    if "?" in u:
        u, q = u.split("?", 1)
        q = "?" + q
    if u.startswith("/racchette/") or u.startswith("/confronta/"):
        u = "/it" + u
    parts = [x for x in u.strip("/").split("/") if x]
    if not parts or parts[0] != "it":
        return u + q
    rev = {v[0]: k for k, v in SEZ.items() if v[0]}
    if len(parts) == 1:
        return P("home") + q
    sez = rev.get(parts[1])
    if not sez:
        return u + q
    slug = parts[2] if len(parts) > 2 else None
    return P(sez, slug) + q


def loc_html(s):
    """Riscrive i link interni italiani dentro un frammento HTML."""
    if not s or _LANG[0] == "it":
        return s
    return re.sub(r'href="(/[^"]*)"', lambda m: f'href="{loc(m.group(1))}"', s)


# ---------------------------------------------------------------- vocabolario dei dati

FORMA_IT = {"diamante": "Diamante", "rotonda": "Rotonda", "goccia": "Goccia", "ibrida": "Ibrida"}
_FORMA = {"diamante": ("Diamante", "Diamond", "Diamante", "Diamant"), "rotonda": ("Rotonda", "Round", "Redonda", "Ronde"),
          "goccia": ("Goccia", "Teardrop", "Lágrima", "Goutte d'eau"), "ibrida": ("Ibrida", "Hybrid", "Híbrida", "Hybride")}
LIV = ["principiante", "principiante-intermedio", "intermedio", "intermedio-avanzato", "avanzato", "professionale"]
LIV_IT = {"principiante": "Principiante", "principiante-intermedio": "Principiante / intermedio", "intermedio": "Intermedio",
          "intermedio-avanzato": "Intermedio / avanzato", "avanzato": "Avanzato", "professionale": "Avanzato / professionale"}
_LIV = {"principiante": ("Principiante", "Beginner", "Principiante", "Débutant"),
        "principiante-intermedio": ("Principiante / intermedio", "Beginner / intermediate", "Principiante / intermedio", "Débutant / intermédiaire"),
        "intermedio": ("Intermedio", "Intermediate", "Intermedio", "Intermédiaire"),
        "intermedio-avanzato": ("Intermedio / avanzato", "Intermediate / advanced", "Intermedio / avanzado", "Intermédiaire / confirmé"),
        "avanzato": ("Avanzato", "Advanced", "Avanzado", "Confirmé"),
        "professionale": ("Avanzato / professionale", "Advanced / professional", "Avanzado / profesional", "Confirmé / expert")}
STILE_IT = {"offensivo": "Attacco", "controllo": "Controllo", "polivalente": "Polivalente"}
_STILE = {"offensivo": ("Attacco", "Attack", "Ataque", "Attaque"), "controllo": ("Controllo", "Control", "Control", "Contrôle"),
          "polivalente": ("Polivalente", "All-round", "Polivalente", "Polyvalente")}


def FORMA(k):
    return _FORMA[k][LINGUE.index(_LANG[0])] if k in _FORMA else None


def LIVN(k):
    return _LIV[k][LINGUE.index(_LANG[0])] if k in _LIV else None


def STILEN(k):
    return _STILE[k][LINGUE.index(_LANG[0])] if k in _STILE else None


def forme_d():
    return {k: FORMA(k) for k in _FORMA}


def stili_d():
    return {k: STILEN(k) for k in _STILE}


# ---------------------------------------------------------------- dati

def slugify(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _stile(s):
    s = (s or "").lower()
    if any(w in s for w in ("attacco", "offens", "potenza")):
        return "offensivo"
    if "controllo" in s:
        return "controllo"
    return "polivalente" if s else None


def _peso(d):
    if isinstance(d.get("peso"), str):
        return d["peso"]
    if isinstance(d.get("peso_g"), list):
        return f"{d['peso_g'][0]}–{d['peso_g'][1]} g"
    return None


_DB = []


def carica():
    if _DB:
        return _DB
    out = []
    for f in sorted(DATA.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "pagina" not in d:
            continue
        p = d["pagina"]
        peso = _peso(d)
        pm = re.findall(r"\d{3}", peso or "")
        liv = d.get("livello") if d.get("livello") in LIV else None
        forma = d.get("forma") if d.get("forma") in FORMA_IT else None
        n = dict(
            slug=d["slug"], marca=d["marca"], marca_slug=slugify(d["marca"]), modello=d["modello"], anno=d["anno"],
            titolo=p["titolo"], forma=forma, livello=liv, stile=_stile(d.get("stile")), peso=peso.split(" (")[0] if peso else None,
            peso_min=int(pm[0]) if pm else None, prezzo=d.get("prezzo_listino_eur"), categoria=d.get("categoria", "adulto"),
            donna=bool(d.get("donna")), giocatore=d.get("giocatore"), superficie=d.get("superficie") or d.get("plano"),
            sensazione=d.get("sensazione") or d.get("tatto"), bilanciamento=d.get("bilanciamento"), nucleo=d.get("nucleo") or d.get("gomma"),
            val=p.get("valutazioni"), lead=p.get("lead", ""), d=d,
            asin=next((x.get("asin") for x in (p.get("negozi") or []) if isinstance(x, dict) and x.get("amazon") and x.get("asin")), None),
        )
        n["tatto"], n["tatto_stima"] = tatto3(n)
        n["nome"] = n["titolo"].replace(n["marca"] + " ", "", 1)
        if str(n["anno"]) not in n["nome"]:
            n["nome"] += f" {n['anno']}"
        out.append(n)
    _DB.extend(out)
    return _DB


# ---------------------------------------------------------------- pagina unica per modello (6 dicembre 2026)
# Le racchette dello stesso marchio e modello in anni diversi hanno una sola pagina: quella dell'anno più recente,
# con una sezione per ogni anno precedente (id "v<anno>"). I vecchi indirizzi vanno in 301 (worker.js + data/redirect_modelli.json).
_MOD = {}


def modelli():
    """{slug_canonico: [slug più recente, slug anni precedenti...]} solo per i modelli con più anni."""
    if _MOD:
        return _MOD
    gruppi = {}
    for f in sorted(DATA.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "pagina" in d:
            gruppi.setdefault((d["marca"], d["modello"]), []).append((int(d["anno"]), d["slug"]))
    for v in gruppi.values():
        if len(v) > 1 and len({a for a, _ in v}) == len(v):
            v.sort(reverse=True)
            _MOD[v[0][1]] = [x for _, x in v]
    return _MOD


def canonico(slug):
    """Slug della pagina che ospita questa racchetta (sé stessa se non è un anno precedente)."""
    for c, membri in modelli().items():
        if slug in membri:
            return c
    return slug


def assorbita(slug):
    """True per gli anni precedenti, che non hanno più una pagina propria."""
    return canonico(slug) != slug


_RX_SCHEDA = None


def _mappa_link():
    """{percorso vecchio: percorso nuovo con ancora} per tutte le lingue."""
    if _MAPPA:
        return _MAPPA
    m = _MAPPA
    for c, membri in modelli().items():
        for o in membri[1:]:
            anno = o.rsplit("-", 1)[-1]
            for l in LINGUE:
                m[P("racchette", o, l)] = (P("racchette", c, l), f"#v{anno}")
        for i, a in enumerate(membri):
            for b in membri[i + 1:]:
                for l in LINGUE:
                    m[P("confronta", confronto_slug(a, b), l)] = (P("racchette", c, l), "#confronto")
    return m


_MAPPA = {}


def riscrivi_tutto():
    """Applica riscrivi_link a tutte le pagine già scritte (anche quelle dei generatori che non passano da scrivi)."""
    n = 0
    for f in list(ROOT.glob("*/**/index.html")) + [ROOT / "index.html"]:
        if f.parts[len(ROOT.parts)] not in LINGUE and f != ROOT / "index.html":
            continue
        t = f.read_text(encoding="utf-8")
        t2 = riscrivi_link(t)
        if t2 != t:
            f.write_text(t2, encoding="utf-8")
            n += 1
    return n


def riscrivi_link(html_txt):
    """Porta i link alle schede degli anni precedenti sulla pagina unica del modello (con l'ancora dell'anno)."""
    global _RX_SCHEDA
    m = _mappa_link()
    if not m:
        return html_txt
    if _RX_SCHEDA is None:
        _RX_SCHEDA = re.compile(r'(?P<pre>' + re.escape(SITO) + r')?(?P<path>/(?:it/racchette|en/rackets|es/palas|fr/raquettes|it/confronta|en/compare|es/comparar|fr/comparer)/[a-z0-9-]+/)(?P<post>#[\w-]+)?')

    def sost(x):
        nuovo = m.get(x.group("path"))
        if not nuovo:
            return x.group(0)
        if x.group("pre"):  # URL assoluto (dati strutturati, canonical): niente ancora
            return x.group("pre") + nuovo[0]
        return nuovo[0] + (x.group("post") or nuovo[1])
    return _RX_SCHEDA.sub(sost, html_txt)


def url_r(n):
    return P("racchette", n["slug"])


def coppie(db):
    """Coppie di confronto da pubblicare come pagine: primo simile interno (gli anni dello stesso modello stanno nella pagina unica)."""
    per_slug = {n["slug"]: n for n in db}
    ks = set()
    for n in db:
        for s in n["d"]["pagina"].get("simili", []):
            u = s["url"]
            if u.startswith("/racchette/"):
                t = u.strip("/").split("/")[-1]
                if t in per_slug and canonico(t) == canonico(n["slug"]):
                    break  # stesso modello in un altro anno: è già nella pagina unica (niente nuovi confronti)
                if t in per_slug:
                    ks.add(tuple(sorted((n["slug"], t))))
                    break
    return sorted(ks)


def confronto_slug(a, b):
    x, y = sorted((a, b))
    return f"{x}-vs-{y}"


def confronto_url(a, b):
    return P("confronta", confronto_slug(a, b))


# ---------------------------------------------------------------- layout

LOGO = '<svg width="36" height="36" viewBox="0 0 64 64" aria-hidden="true"><rect x="6" y="14" width="52" height="36" rx="4" fill="none" stroke="#0F3D2E" stroke-width="4"/><line x1="19" y1="14" x2="19" y2="50" stroke="#0F3D2E" stroke-width="2"/><line x1="45" y1="14" x2="45" y2="50" stroke="#0F3D2E" stroke-width="2"/><line x1="19" y1="32" x2="45" y2="32" stroke="#0F3D2E" stroke-width="2"/><line x1="32" y1="9" x2="32" y2="55" stroke="#0F3D2E" stroke-width="4" stroke-linecap="round"/><circle cx="45" cy="23" r="6.5" fill="#C6F432" stroke="#0F3D2E" stroke-width="2"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230F3D2E'/%3E%3Crect x='8' y='16' width='48' height='32' rx='3' fill='none' stroke='%23EAF5EC' stroke-width='4'/%3E%3Cline x1='32' y1='11' x2='32' y2='53' stroke='%23EAF5EC' stroke-width='4'/%3E%3Ccircle cx='45' cy='25' r='7' fill='%23C6F432'/%3E%3C/svg%3E"
RESTYLING_CSS = (ROOT / "scripts" / "restyling.css").read_text(encoding="utf-8")
CSS = (ROOT / "scripts" / "scheda.css").read_text(encoding="utf-8") + (ROOT / "scripts" / "pagine.css").read_text(encoding="utf-8") + RESTYLING_CSS


def nav():
    return [("racchette", L("Racchette", "Rackets", "Palas", "Raquettes"), P("racchette")),
            ("pickleball", "Pickleball", P("pickleball")),
            ("bambini", L("Bambini", "Kids", "Niños", "Enfants"), P("bambini")),
            ("confronta", L("Confronta", "Compare", "Comparar", "Comparer"), P("confronta")),
            ("guide", L("Guide", "Guides", "Guías", "Guides"), P("guide")),
            ("articoli", L("Articoli", "Articles", "Artículos", "Articles"), P("articoli")),
            ("premier", "Premier Padel", P("premier")),
            ("offerte", L("Offerte", "Deals", "Ofertas", "Offres"), P("offerte"))]


def header(on, alt=None):
    l = _LANG[0]
    alt = alt or ALT("home")
    items = "\n".join(f'<a class="{("hot " if k == "offerte" else "") + ("on" if k == on else "")}" href="{h}">{t}</a>' for k, t, h in nav())
    langs = " · ".join(f'<a{" class=\"on\"" if x == l else ""} href="{alt.get(x, P("home", l=x))}" hreflang="{x}">{x.upper()}</a>' for x in LINGUE)
    cerca = L("Cerca una racchetta", "Search a racket", "Busca una pala", "Chercher une raquette")
    return f'''<header class="site"><div class="wrap">
<a class="brand" href="{P("home")}">{LOGO}<span><b>padel</b>metrix</span></a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false" onclick="var h=this.closest('header'),o=h.classList.toggle('open');this.setAttribute('aria-expanded',o)"><span></span><span></span><span></span></button>
<div class="menu">
<nav class="main" aria-label="{L("Principale", "Main", "Principal", "Principal")}">
{items}
</nav>
<form class="hsearch" action="{P("racchette")}" method="get" role="search"><input type="search" name="q" placeholder="{cerca}" aria-label="{cerca}"></form>
<div class="langs" aria-label="{L("Lingua", "Language", "Idioma", "Langue")}">{langs}</div>
</div>
</div></header>'''


NOVITA_2027 = {"it": "/it/articoli/racchette-padel-2027-novita-per-marca/", "en": "/en/articles/padel-rackets-2027-whats-new-by-brand/",
               "es": "/es/articulos/palas-padel-2027-novedades-por-marca/", "fr": "/fr/articles/raquettes-padel-2027-nouveautes-par-marque/"}


def url_novita_2027():
    return NOVITA_2027[_LANG[0]]


def footer():
    testo = L("PadelMetrix è un sito indipendente di Luca Bicchieri. In qualità di Affiliato Amazon, PadelMetrix riceve un guadagno dagli acquisti idonei. Alcuni link verso altri negozi sono link di affiliazione.",
              "PadelMetrix is an independent website by Luca Bicchieri. As an Amazon Associate, PadelMetrix earns from qualifying purchases. Some links to other shops are affiliate links.",
              "PadelMetrix es una web independiente de Luca Bicchieri. Como Afiliado de Amazon, PadelMetrix obtiene ingresos por las compras adscritas que cumplen los requisitos aplicables. Algunos enlaces a otras tiendas son enlaces de afiliado.", "PadelMetrix est un site indépendant de Luca Bicchieri. En tant que Partenaire Amazon, PadelMetrix est rémunéré pour les achats éligibles. Certains liens vers d'autres boutiques sont des liens d'affiliation.")
    links = [(P("racchette"), L("Racchette", "Rackets", "Palas", "Raquettes")), (url_novita_2027(), L("Novità 2027", "New 2027 rackets", "Novedades 2027", "Nouveautés 2027")), (P("guide"), L("Guide", "Guides", "Guías", "Guides")),
             (P("articoli"), L("Articoli", "Articles", "Artículos", "Articles")), (P("domande"), L("Domande", "Questions", "Preguntas", "Questions")), (P("glossario"), L("Glossario", "Glossary", "Glosario", "Glossaire")),
             (P("dati"), L("Dati aperti", "Open data", "Datos abiertos", "Données ouvertes")), (P("chi-siamo"), L("Chi siamo e metodo", "About and method", "Quiénes somos y método", "À propos et méthode")), (P("contatti"), L("Contatti", "Contact", "Contacto", "Contact")),
             (P("privacy"), L("Privacy", "Privacy", "Privacidad", "Confidentialité")), (P("cookie"), L("Cookie", "Cookies", "Cookies", "Cookies"))]
    return f'''<footer><div class="wrap">
<span style="max-width:760px">{testo}</span>
<span>{social_links()}</span>
<span>{" · ".join([f'<a href="{u}">{t}</a>' for u, t in links] + ([C.link_footer(_LANG[0])] if C.attivo() else []))} · © 2026 PadelMetrix</span>
</div></footer>'''


def crumbs(items):
    """items = [(nome, url|None)]; restituisce html e JSON-LD BreadcrumbList."""
    parts, ld = [], []
    for i, (nome, u) in enumerate(items, 1):
        parts.append(f'<a href="{u}">{e(nome)}</a>' if u else f"<span>{e(nome)}</span>")
        el = {"@type": "ListItem", "position": i, "name": nome}
        if u:
            el["item"] = SITO + u
        ld.append(el)
    # Google vuole "item" su ogni elemento tranne l'ultimo: i livelli intermedi senza pagina restano solo nell'HTML
    ld = [x for k, x in enumerate(ld) if "item" in x or k == len(ld) - 1]
    for k, x in enumerate(ld, 1):
        x["position"] = k
    htm = f'<nav class="crumbs" aria-label="{L("Percorso", "Breadcrumb", "Ruta", "Fil d'Ariane")}">' + "<span>›</span>".join(parts) + "</nav>"
    return htm, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld}


def home_crumb():
    return ("Accueil" if _LANG[0] == "fr" else "Home", P("home"))


OG_LOCALE = {"it": "it_IT", "en": "en_GB", "es": "es_ES", "fr": "fr_FR"}


def og_tags(og=None):
    """Immagine di anteprima per i social: quella della pagina, altrimenti quella generica della lingua."""
    u = SITO + (og or f"/og/padelmetrix-{_LANG[0]}.jpg")
    return (f'<meta property="og:image" content="{u}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{u}">')


def pagina(titolo, desc, path, corpo, on=None, ld=(), extra_js="", alt=None, og=None):
    """alt = {lingua: percorso} delle versioni della stessa pagina, per hreflang e selettore lingua."""
    l = _LANG[0]
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    hreflang = ""
    if alt:
        hreflang = "\n".join(f'<link rel="alternate" hreflang="{x}" href="{SITO}{alt[x]}">' for x in LINGUE if x in alt)
        hreflang += f'\n<link rel="alternate" hreflang="x-default" href="{SITO}{alt.get("en", alt.get("it"))}">'
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
{C.head(l)}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="max-image-preview:large">
<title>{e(titolo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITO}{path}">
{hreflang}
<meta property="og:title" content="{e(titolo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITO}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{OG_LOCALE[l]}">
<meta property="og:site_name" content="PadelMetrix">
{og_tags(og)}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONT_HEAD}
{lds}
<style>
{CSS}
</style>
</head>
<body>
{racket_sprite()}
{header(on, alt)}
<main class="wrap">
{corpo}
</main>
{footer()}
{extra_js}
{amazon_js(corpo)}
{C.body(l, P("cookie"))}
</body>
</html>
'''


def amazon_js(corpo):
    """Immagini ufficiali Amazon (Creators API) per gli elementi con data-asin.

    Licenza Amazon: ogni immagine deve portare alla pagina prodotto Amazon e il link
    all'immagine si può conservare al massimo 24 ore: oltre, resta il disegno.
    """
    if "data-asin" not in corpo:
        return ""
    cred = L("Immagine: Amazon", "Image: Amazon", "Imagen: Amazon", "Image : Amazon")
    return ("<script>(function(){var els=document.querySelectorAll('[data-asin]');if(!els.length)return;"
            "fetch('/amazon/immagini.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(j){"
            "var t=Date.parse(j.aggiornato||'');if(!t||Date.now()-t>864e5)return;"
            "els.forEach(function(el){var a=el.getAttribute('data-asin'),x=(j.prodotti||{})[a];if(!x)return;"
            "var o=el.innerHTML,big=el.classList.contains('photo'),alt=(el.getAttribute('data-alt')||'').replace(/\"/g,'&quot;');"
            "el.classList.add('has-img');"
            "el.innerHTML='<a href=\"https://www.amazon.it/dp/'+a+'?tag=padelmetrix-21\" rel=\"sponsored nofollow noopener\" target=\"_blank\" title=\"Amazon\">"
            "<img src=\"'+x.img+'\" alt=\"'+alt+'\" loading=\"lazy\"></a>'+(big?'<small>" + cred + "</small>':'');"
            "el.querySelector('img').onerror=function(){el.innerHTML=o;el.classList.remove('has-img')}});"
            "var d=new Date(t),hh=('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2),gg=d.getDate()+'/'+(d.getMonth()+1);"
            "document.querySelectorAll('[data-pzb]').forEach(function(el){var x=(j.prodotti||{})[el.getAttribute('data-pzb')];if(!x||!x.prezzo)return;var f=function(v){return String(v).replace(/\\u00a0/g,' ').replace(/[<>&]/g,'')};el.innerHTML=(x.sconto>=10&&x.prima?'<span><s>'+f(x.prima)+'</s><em>−'+(+x.sconto)+'%</em></span>':'')+'<b>'+f(x.prezzo)+'</b>'});"
            "document.querySelectorAll('[data-pz]').forEach(function(el){var x=(j.prodotti||{})[el.getAttribute('data-pz')];if(!x||!x.prezzo)return;"
            "el.textContent='" + L("Prezzo su Amazon: ", "Price on Amazon.it: ", "Precio en Amazon: ", "Prix sur Amazon : ") + "'+x.prezzo.replace(/\\u00a0/g,' ')+' (" + L("aggiornato il ", "updated ", "actualizado el ", "mis à jour le ") + "'+gg+' " + L("alle", "at", "a las", "à") + " '+hh+')'})"
            "}).catch(function(){})})();</script>")


def tatto3(n):
    """Tatto in tre classi (morbido, medio, duro): dichiarato se c'è, altrimenti stimato dalla gomma."""
    def da_testo(t, gomma=False):
        t = str(t or "").lower().replace("durezza media", "media").replace("dureza media", "media").replace("medium hardness", "media")
        if any(w in t for w in ("morbid", "soft", "blando", "blanda", "comfort", "bassa densit", "low densit", "low-densit", "baja densidad")):
            return "morbido"
        if any(w in t for w in ("dur", "rigid", "secc", "ferm", "hard", "high memory", "alta densit", "high densit", "high-densit")):
            return "duro"
        if any(w in t for w in ("medi", "medium", "mid")):
            return "medio"
        return None
    t = da_testo(n.get("sensazione"))
    if t:
        return t, False
    t = da_testo(n.get("nucleo"), True)
    return (t, True) if t else (None, False)


def TATTI():
    return {"morbido": L("Morbido", "Soft", "Blando", "Souple"), "medio": L("Medio", "Medium", "Medio", "Moyen"), "duro": L("Duro", "Hard", "Duro", "Dur")}


def card(n, extra=""):
    bits = [x for x in (FORMA(n["forma"]), n["peso"], LIVN(n["livello"])) if x]
    attrs = (f'data-marca="{n["marca_slug"]}" data-forma="{n["forma"] or ""}" data-livello="{n["livello"] or ""}" '
             f'data-stile="{n["stile"] or ""}" data-cat="{"junior" if n["categoria"] == "junior" else ("donna" if n["donna"] else "adulto")}" '
             f'data-prezzo="{n["prezzo"] or ""}" data-anno="{n["anno"]}" data-tatto="{n.get("tatto") or ""}" data-nome="{e((n["titolo"] + " " + (n["giocatore"] or "")).lower())}"')
    testo = f'<small>{e(n["marca"])} · {n["anno"]}</small><b>{e(n["nome"])}</b><small>{e(" · ".join(bits))}</small>{extra}'
    if n.get("asin"):
        # Con immagine Amazon: l'immagine porta ad Amazon (obbligo della licenza), il testo alla scheda
        return (f'<div class="rcard has-asin" {attrs}><div class="ill" data-asin="{e(n["asin"])}" data-alt="{e(n["titolo"])}">{racket_use(n["forma"], 64, n["titolo"])}</div>'
                f'<a class="rtxt" href="{url_r(n)}">{testo}</a></div>')
    return (f'<a class="rcard" href="{url_r(n)}" {attrs}><div class="ill">{racket_use(n["forma"], 64, n["titolo"])}</div>'
            f'<div>{testo}</div></a>')


def griglia(items, visibili=None):
    """visibili = quante card mostrare subito; le altre partono nascoste (le mostra lo script dei filtri)."""
    out = []
    for i, n in enumerate(items):
        c = card(n)
        if visibili is not None and i >= visibili:
            c = c.replace('class="rcard', 'hidden class="rcard', 1)
        out.append(c)
    return '<div class="rgrid">' + "\n".join(out) + "</div>"


def ordina(items):
    return sorted(items, key=lambda n: (-n["anno"], n["marca"], n["nome"]))


# Profilo LinkedIn di Luca: lasciare "" finché non è confermato l'indirizzo esatto
LINKEDIN_LUCA = "https://www.linkedin.com/in/luca-bicchieri/"


def autore():
    d = {"@type": "Person", "@id": SITO + "/#luca", "name": "Luca Bicchieri", "url": SITO + P("autore")}
    if LINKEDIN_LUCA:
        d["sameAs"] = [LINKEDIN_LUCA]
    return d


INSTAGRAM = "https://www.instagram.com/padelmetrix/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61595943486589"
_ICO = {
    "Instagram": '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
    "Facebook": '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg>',
}
# Instagram rimosso: account bloccato definitivamente (dicembre 2026)
SOCIAL = [("Facebook", FACEBOOK)]
# Profili per i dati strutturati Organization: Instagram escluso finché l'account è disabilitato (dicembre 2026)
SAME_AS = [FACEBOOK]


def organizzazione():
    return {"@type": "Organization", "@id": SITO + "/#org", "name": "PadelMetrix", "alternateName": "padelmetrix.com",
            "url": SITO + "/", "logo": {"@type": "ImageObject", "url": SITO + "/logo-512.png", "width": 512, "height": 512},
            "email": "info@padelmetrix.com", "founder": {"@type": "Person", "name": "Luca Bicchieri"}, "sameAs": SAME_AS}


def social_links(sep=" · "):
    """Link ai profili social con icona, per footer e pagine."""
    return sep.join(f'<a href="{u}" rel="me noopener" target="_blank" style="display:inline-flex;align-items:center;gap:6px">{_ICO[n]}{n}</a>' for n, u in SOCIAL)


def editore():
    return organizzazione()


def data_riga(femm=False, iso=None):
    agg = L("Aggiornata" if femm else "Aggiornato", "Updated", "Actualizada" if femm else "Actualizado", "Mis à jour")
    by = L("a cura di", "by", "por", "par")
    return f'<p class="note">{agg} {L("il ", "on ", "el ", "le ")}{data_txt(iso) if iso else data_txt()} · {by} <a href="{P("chi-siamo")}">Luca Bicchieri, PadelMetrix</a></p>'


PAGINE = []  # (percorso, {lingua: percorso}) per la sitemap


_FR_COLON = re.compile(r"(?<=[^\s\d/:\u00a0]):(?=\s|$)")


def tipo_fr(html_txt):
    """Tipografia francese: spazio insecabile prima dei due punti, solo nel testo visibile (non in tag, script, style)."""
    out, pos = [], 0
    for m in re.finditer(r"<script.*?</script>|<style.*?</style>|<[^>]+>", html_txt, flags=re.S):
        out.append(_FR_COLON.sub("\u00a0:", html_txt[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_FR_COLON.sub("\u00a0:", html_txt[pos:]))
    return "".join(out)


def scrivi(path, html_txt, alt=None):
    import indice
    html_txt = riscrivi_link(html_txt)
    html_txt = indice.applica(html_txt, path, alt)
    if path.startswith("/fr/"):
        html_txt = tipo_fr(html_txt)
    dest = ROOT / path.strip("/") / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html_txt, encoding="utf-8")
    PAGINE.append({"path": path, "alt": alt or {}})


_FOTO_ART = None


def foto_figura(chiave):
    """Foto in testa a un articolo o a una guida (data/foto_articoli.json), con credito al fotografo."""
    global _FOTO_ART
    if _FOTO_ART is None:
        f = ROOT / "data" / "foto_articoli.json"
        _FOTO_ART = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    v = _FOTO_ART.get(chiave)
    if not v:
        return ""
    alt = html.escape(L(*v["alt"]))
    chi = "" if v["autore"] == v["fonte"] else f'<a href="{v["url"]}" rel="nofollow noopener" target="_blank">{html.escape(v["autore"])}</a> ' + L("su", "on", "en", "sur") + " "
    fonte = v["fonte"] if chi else f'<a href="{v["url"]}" rel="nofollow noopener" target="_blank">{v["fonte"]}</a>'
    return (f'<figure style="margin:0 0 24px"><img src="/{v["src"]}" width="1200" height="675" style="width:100%;height:auto;border-radius:12px;display:block" alt="{alt}" fetchpriority="high">'
            f'<figcaption class="note" style="margin-top:6px">{L("Foto", "Photo", "Foto", "Photo")}: {chi}{fonte}</figcaption></figure>')
