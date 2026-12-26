"""Pagine della sitemap che Google non indicizza come vorremmo (duplicate, 404, canonical diverso). Stampa REPORT_B64.
Ispeziona in parallelo tutte le sezioni tranne le schede, più un campione di schede e quelle molto simili tra loro."""
import base64
import json
import random
import re
from concurrent.futures import ThreadPoolExecutor

from dati_report import SITO, sessione

SIMILI = re.compile(r"adidas-(match|drive|cross-it|arrow-hit)|lok-carbon-hype|vibor-a|siux-astra|siux-fenix|nox-ml10-pro-cup|starvie|quad-")
MAX = 1500  # la quota giornaliera di Google è 2000 ispezioni


def main():
    s, _ = sessione()
    urls = re.findall(r"<loc>([^<]+)</loc>", open("../../sitemap.xml").read())
    schede = [u for u in urls if re.search(r"/(racchette|rackets|palas|raquettes)/.", u)]
    prime = [u for u in urls if u not in set(schede)] + [u for u in schede if SIMILI.search(u)]
    resto = [u for u in schede if not SIMILI.search(u)]
    random.seed(3)
    random.shuffle(resto)
    lista = (prime + resto)[:MAX]

    def uno(u):
        try:
            j = s.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
                       json={"inspectionUrl": u, "siteUrl": SITO, "languageCode": "it"}, timeout=60).json()
            ir = j.get("inspectionResult", {}).get("indexStatusResult", {})
            return [u, ir.get("coverageState"), ir.get("googleCanonical"), ir.get("userCanonical"), ir.get("lastCrawlTime"), j.get("error", {}).get("message")]
        except Exception as e:  # noqa: BLE001
            return [u, None, None, None, None, type(e).__name__]

    with ThreadPoolExecutor(8) as ex:
        ris = list(ex.map(uno, lista))
    dati = base64.b64encode(json.dumps(ris, ensure_ascii=False).encode()).decode()
    for i in range(0, len(dati), 30000):
        print("REPORT_B64 " + dati[i:i + 30000])


if __name__ == "__main__":
    main()
