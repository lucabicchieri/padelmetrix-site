#!/usr/bin/env python3
"""Genera sitemap.xml (con le versioni linguistiche di ogni pagina) e robots.txt."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import indice  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITO = "https://www.padelmetrix.com"
OGGI = "2026-10-24"


def data_pagina(path):
    """Data dell'ultimo aggiornamento scritta nella pagina stessa (dateModified o data della guida), "" se non c'è."""
    import re
    from genera_sezioni import GUIDA_DATA
    import sito
    for s, iso in GUIDA_DATA.items():
        if path in sito.ALT("guide", s).values():
            return iso
    if path in sito.ALT("guide").values():
        return max(GUIDA_DATA.values())
    f = ROOT / path.strip("/") / "index.html"
    m = re.findall(r'"dateModified": ?"(\d{4}-\d\d-\d\d)', f.read_text(encoding="utf-8")) if f.exists() else []
    return max(m, default="")


def main():
    import sito
    print(sito.riscrivi_tutto(), "pagine con link portati sulla pagina unica del modello")
    voci = [{"path": f"/{l}/", "alt": {x: f"/{x}/" for x in ("it", "en", "es", "fr")}} for l in ("it", "en", "es", "fr")]
    for nome in ("pagine_schede.json", "pagine_sezioni.json", "pagine_geo.json", "pagine_legale.json", "pagine_pickleball.json", "pagine_selettore.json", "pagine_articoli.json", "pagine_offerte.json", "pagine_premier.json"):
        f = ROOT / "scripts" / nome
        if f.exists():
            voci += json.loads(f.read_text(encoding="utf-8"))
    agg = {}
    for f in (ROOT / "data" / "racchette").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        agg[d["slug"]] = d.get("aggiornato", OGGI)
    righe, visti = [f"  <url><loc>{SITO}/</loc><lastmod>{OGGI}</lastmod></url>"], {"/"}
    for v in voci:
        p = v["path"]
        if p in visti:
            continue
        visti.add(p)
        if not indice.indicizzabile(p, v.get("alt")):
            continue
        slug = p.strip("/").split("/")[-1]
        mod = max(agg.get(slug, OGGI), data_pagina(p))
        alt = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITO}{u}"/>' for l, u in v.get("alt", {}).items())
        if v.get("alt"):
            xd = "/" if p in ("/it/", "/en/", "/es/", "/fr/") else v["alt"].get("en", p)
            alt += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITO}{xd}"/>'
        righe.append(f"  <url><loc>{SITO}{p}</loc><lastmod>{mod}</lastmod>{alt}</url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(righe) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITO}/sitemap.xml\n", encoding="utf-8")
    print(len(righe), "URL nella sitemap")


if __name__ == "__main__":
    main()
