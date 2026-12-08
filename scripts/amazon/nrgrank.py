"""Amazon Creators API per NRGRank (nrgrank.com), con le stesse credenziali di PadelMetrix.

  python3 scripts/amazon/nrgrank.py cerca      -> candidati ASIN da nrgrank/cerca.txt (amazon-out/nrgrank-candidati.json)
  python3 scripts/amazon/nrgrank.py immagini   -> nrgrank/immagini.json dagli ASIN in nrgrank/asin.json
Le immagini non vengono copiate: NRGRank le mostra dagli URL Amazon restituiti dall'API.
"""
import datetime
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import creators  # noqa: E402

RADICE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CART = os.path.join(RADICE, "nrgrank")
SEARCH = "https://creatorsapi.amazon/catalog/v1/searchItems"
TAG = os.environ.get("NRG_TAG", "nrgrank-21")


def cerca():
    righe = [l.rstrip("\n").split("\t") for l in open(os.path.join(CART, "cerca.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")]
    tok, ver = creators.token()
    out = {}
    for i, (slug, kw) in enumerate(righe):
        corpo = {"partnerTag": TAG, "marketplace": "www.amazon.it", "keywords": kw, "searchIndex": "All", "itemCount": 6,
                 "resources": ["itemInfo.title", "itemInfo.byLineInfo", "offersV2.listings.price"]}
        res = None
        for tentativo in range(4):
            st, txt = creators._post(SEARCH, json.dumps(corpo).encode(), {"Authorization": f"Bearer {tok}, Version {ver}", "Content-Type": "application/json", "x-marketplace": "www.amazon.it"})
            if st == 429:
                time.sleep(3 + 3 * tentativo)
                continue
            break
        lista = []
        if st == 200:
            for it in (json.loads(txt).get("searchResult") or {}).get("items") or []:
                ii = it.get("itemInfo") or {}
                off = ((it.get("offersV2") or {}).get("listings") or [{}])[0]
                lista.append({"asin": it.get("asin"), "titolo": (ii.get("title") or {}).get("displayValue", ""),
                              "marca": ((ii.get("byLineInfo") or {}).get("brand") or {}).get("displayValue", ""),
                              "prezzo": (((off.get("price") or {}).get("money") or {}).get("displayAmount"))})
        else:
            lista = txt[:300]
        out[slug] = {"cerca": kw, "stato": st, "risultati": lista}
        print(f"{i + 1}/{len(righe)} {slug}: HTTP {st}")
        for r in lista if isinstance(lista, list) else []:
            print("CAND\t" + slug + "\t" + str(r["asin"]) + "\t" + r["marca"] + "\t" + str(r["prezzo"]) + "\t" + r["titolo"][:140].replace("\t", " "))
        time.sleep(1.1)
    os.makedirs("amazon-out", exist_ok=True)
    json.dump(out, open("amazon-out/nrgrank-candidati.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def immagini():
    f = os.path.join(CART, "asin.json")
    if not os.path.exists(f):
        sys.exit("nrgrank/asin.json non presente")
    mappa = json.load(open(f, encoding="utf-8"))  # {slug: asin}
    per_asin = {a: s for s, a in mappa.items() if a}
    tok, ver = creators.token()
    risultato, asins = {}, list(per_asin)
    for i in range(0, len(asins), 10):
        if i:
            time.sleep(1.5)
        res = creators.get_items(asins[i:i + 10], tok, ver, tag=TAG) or {}
        for it in (res.get("itemsResult") or {}).get("items") or res.get("items") or []:
            img = (((it.get("images") or {}).get("primary") or {}).get("large") or {})
            if not img.get("url"):
                continue
            r = {"asin": it["asin"], "img": img["url"], "w": img.get("width"), "h": img.get("height"),
                 "titolo": (((it.get("itemInfo") or {}).get("title") or {}).get("displayValue")) or ""}
            soldi = ((((it.get("offersV2") or {}).get("listings") or [{}])[0].get("price") or {}).get("money") or {})
            if soldi.get("displayAmount"):
                r["prezzo"], r["euro"] = soldi["displayAmount"], soldi.get("amount")
            risultato[per_asin[it["asin"]]] = r
        for err in res.get("errors") or []:
            print("errore:", str(err)[:200])
    if not risultato:
        sys.exit("Nessuna immagine ricevuta: il file esistente non viene toccato")
    oggi = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    json.dump({"aggiornato": oggi, "prodotti": risultato}, open(os.path.join(CART, "immagini.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Salvate {len(risultato)} immagini in nrgrank/immagini.json")


if __name__ == "__main__":
    {"cerca": cerca, "immagini": immagini}[sys.argv[1] if len(sys.argv) > 1 else "immagini"]()
