"""Ispezione URL (stato indice) per un elenco di pagine. Stampa REPORT_B64."""
import base64
import json

from dati_report import SITO, sessione

URLS = [
    "https://www.padelmetrix.com/it/racchette/adidas-metalbone-2027/",
    "https://www.padelmetrix.com/en/rackets/adidas-metalbone-2027/",
    "https://www.padelmetrix.com/es/palas/adidas-metalbone-2027/",
    "https://www.padelmetrix.com/fr/raquettes/adidas-metalbone-2027/",
    "https://www.padelmetrix.com/it/racchette/adidas-metalbone-2026/",
]
CERCA = "metalbone"  # ricerche Search Console che contengono questa parola (ultimi 28 giorni, con la pagina)


def main():
    s, _ = sessione()
    out = []
    for u in URLS:
        r = s.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", json={"inspectionUrl": u, "siteUrl": SITO, "languageCode": "it"})
        ir = r.json().get("inspectionResult", {}).get("indexStatusResult", {})
        out.append({k: ir.get(k) for k in ("verdict", "coverageState", "robotsTxtState", "indexingState", "lastCrawlTime", "pageFetchState", "googleCanonical", "userCanonical", "crawledAs")} | {"url": u})
    import datetime as dt
    b = dt.date.today(); a = b - dt.timedelta(days=28)
    corpo = {"startDate": a.isoformat(), "endDate": b.isoformat(), "dimensions": ["query", "page", "country"], "rowLimit": 500, "dataState": "all",
             "dimensionFilterGroups": [{"filters": [{"dimension": "query", "operator": "contains", "expression": CERCA}]}]}
    r = s.post(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{SITO.replace(':', '%3A').replace('/', '%2F')}/searchAnalytics/query", json=corpo)
    righe = r.json().get("rows", [])
    print("REPORT_B64 " + base64.b64encode(json.dumps({"ispezione": out, "query": righe}).encode()).decode())


if __name__ == "__main__":
    main()
