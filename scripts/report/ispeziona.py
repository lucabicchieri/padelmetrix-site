"""Ispezione URL (stato indice) per un elenco di pagine. Stampa REPORT_B64."""
import base64
import json

from dati_report import SITO, sessione

URLS = [
    "https://www.padelmetrix.com/it/racchette/bullpadel-neuron-02-2027/",
    "https://www.padelmetrix.com/en/rackets/bullpadel-neuron-02-2027/",
    "https://www.padelmetrix.com/es/palas/bullpadel-neuron-02-2027/",
    "https://www.padelmetrix.com/fr/raquettes/bullpadel-neuron-02-2027/",
    "https://www.padelmetrix.com/en/rackets/siux-diablo-pro-2027/",
]


def main():
    s, _ = sessione()
    out = []
    for u in URLS:
        r = s.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", json={"inspectionUrl": u, "siteUrl": SITO, "languageCode": "it"})
        ir = r.json().get("inspectionResult", {}).get("indexStatusResult", {})
        out.append({k: ir.get(k) for k in ("verdict", "coverageState", "robotsTxtState", "indexingState", "lastCrawlTime", "pageFetchState", "googleCanonical", "userCanonical", "crawledAs")} | {"url": u})
    print("REPORT_B64 " + base64.b64encode(json.dumps(out).encode()).decode())


if __name__ == "__main__":
    main()
