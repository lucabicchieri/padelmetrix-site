"""Negozi affiliati e confronto prezzi nelle schede.

Ogni negozio affiliato (oltre ad Amazon) è descritto in NEGOZI. Finché non è "attivo" (programma approvato e
codici inseriti) non compare sul sito.

I prezzi dei negozi arrivano dai cataloghi prodotto delle reti di affiliazione (CJ, Awin) e vengono scritti
in negozi/prezzi.json con questa forma:

    {"aggiornato": "2026-12-10T06:00:00Z",
     "prodotti": {"<slug racchetta>": {"padelnuestro": {"euro": 189.95, "url": "https://www.padelnuestro.com/..."}}}}

La pagina li legge al caricamento (come i prezzi Amazon), ordina i negozi dal prezzo più basso e lo mostra
anche nella barra in basso su mobile.
"""
import json
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
PREZZI = ROOT / "negozi" / "prezzi.json"

# Reti: modello del link tracciato. {pid} = ID del sito sulla rete, {aid}/{mid} = ID del programma, {url} = pagina prodotto.
RETI = {
    "cj": "https://www.anrdoezrs.net/click-{pid}-{aid}?url={url}",
    "awin": "https://www.awin1.com/cread.php?awinmid={mid}&awinaffid={pid}&ued={url}",
}

NEGOZI = {
    "padelnuestro": {
        "nome": "Padel Nuestro", "rete": "cj", "programma": "5233286", "aid": None, "pid": None,
        "lingue": ["it", "en", "es", "fr"], "attivo": False,
        "nota": {"it": "Spedizione in Europa", "en": "Ships across Europe", "es": "Envío a toda Europa", "fr": "Livraison en Europe"},
    },
    "padeliberico": {
        "nome": "Padel Ibérico", "rete": "cj", "programma": "7969352", "aid": None, "pid": None,
        "lingue": ["es"], "attivo": False,
        "nota": {"it": "Negozio spagnolo", "en": "Spanish shop", "es": "Tienda española", "fr": "Boutique espagnole"},
    },
}


def link(chiave, url_prodotto):
    """Link tracciato verso la pagina prodotto del negozio (None se il negozio non è pronto)."""
    n = NEGOZI[chiave]
    if not n["attivo"] or not n.get("pid"):
        return None
    t = RETI[n["rete"]]
    return t.format(pid=n["pid"], aid=n.get("aid") or "", mid=n.get("programma") or "", url=quote(url_prodotto, safe=""))


_P = {}


def prezzi():
    if not _P:
        try:
            _P.update(json.loads(PREZZI.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            _P.update({"prodotti": {}})
    return _P


def offerte(slug, lingua):
    """Negozi affiliati attivi che hanno questa racchetta, per la lingua della pagina: [(chiave, dati negozio, url tracciato)]."""
    out = []
    for k, n in NEGOZI.items():
        if not n["attivo"] or lingua not in n["lingue"]:
            continue
        p = (prezzi().get("prodotti", {}).get(slug) or {}).get(k)
        if not p or not p.get("url"):
            continue
        u = link(k, p["url"])
        if u:
            out.append((k, n, u))
    return out
