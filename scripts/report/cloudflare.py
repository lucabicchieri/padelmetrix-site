"""Visite registrate da Cloudflare (lato server, quindi anche di chi non accetta i cookie).

Usa la GraphQL Analytics API (dataset httpRequestsAdaptiveGroups, 31 giorni su tutti i piani).
Conta solo le pagine HTML servite con esito 200 a client reali (requestSource=eyeball),
escludendo gli user agent di bot, crawler, strumenti e anteprime dei social.
Serve il segreto CLOUDFLARE_API_TOKEN (permessi Zone > Analytics > Read e Zone > Zone > Read).
"""
import datetime as dt
import os
import zoneinfo

import requests

API = "https://api.cloudflare.com/client/v4"
ROMA = zoneinfo.ZoneInfo("Europe/Rome")
# user agent da escludere (il confronto di Cloudflare distingue maiuscole e minuscole)
BOT = ["%bot%", "%Bot%", "%BOT%", "%crawl%", "%Crawl%", "%spider%", "%Spider%", "%slurp%", "%Slurp%",
       "%HeadlessChrome%", "%Headless%", "%Lighthouse%", "%PageSpeed%", "%python%", "%Python%", "%curl%",
       "%Wget%", "%wget%", "%Go-http%", "%okhttp%", "%axios%", "%node-fetch%", "%Java/%", "%libwww%",
       "%facebookexternalhit%", "%meta-externalagent%", "%WhatsApp%", "%TelegramBot%", "%Preview%",
       "%preview%", "%Scrapy%", "%HTTrack%", "%monitor%", "%Monitor%", "%uptime%", "%Uptime%",
       "%GPT%", "%Claude%", "%Perplexity%", "%Bytespider%", "%Amazonbot%", "%Applebot%", "%Google-%"]
HOST = ["padelmetrix.com", "www.padelmetrix.com"]


def _h():
    return {"Authorization": f"Bearer {os.environ['CLOUDFLARE_API_TOKEN']}", "Content-Type": "application/json"}


def zona():
    if os.environ.get("CF_ZONE_ID"):
        return os.environ["CF_ZONE_ID"]
    r = requests.get(f"{API}/zones", params={"name": os.environ.get("CF_ZONE_NAME", "padelmetrix.com")}, headers=_h(), timeout=60)
    j = r.json()
    if not j.get("success") or not j.get("result"):
        raise RuntimeError(f"zona non trovata ({r.status_code}): {str(j.get('errors'))[:200]} - il token deve avere anche Zone > Zone > Read")
    return j["result"][0]["id"]


def gql(query, var):
    r = requests.post(f"{API}/graphql", json={"query": query, "variables": var}, headers=_h(), timeout=120)
    j = r.json()
    if j.get("errors"):
        raise RuntimeError(str(j["errors"])[:300])
    return j["data"]["viewer"]["zones"][0]


def _filtro(a, b, umani=True):
    f = [{"datetime_geq": a.isoformat().replace("+00:00", "Z")}, {"datetime_lt": b.isoformat().replace("+00:00", "Z")},
         {"requestSource": "eyeball"}, {"edgeResponseStatus": 200}, {"edgeResponseContentTypeName": "html"},
         {"clientRequestHTTPHost_in": HOST}]
    if umani:
        f += [{"userAgent_notlike": b_} for b_ in BOT]
    return {"AND": f}


VAR = "$z:String!,$f:ZoneHttpRequestsAdaptiveGroupsFilter_InputObject!"
Q_BASE = """query(%s,$fall:ZoneHttpRequestsAdaptiveGroupsFilter_InputObject!){viewer{zones(filter:{zoneTag:$z}){
 ore:httpRequestsAdaptiveGroups(filter:$f,limit:10000){count sum{visits} dimensions{datetimeHour}}
 ip:httpRequestsAdaptiveGroups(filter:$f,limit:10000){count dimensions{datetimeHour clientIP}}
 tutti:httpRequestsAdaptiveGroups(filter:$fall,limit:10){count}
}}}""" % VAR
# dettagli del giorno: ognuno a parte, perché il piano Free non dà accesso a tutti i campi
DETTAGLI = {"paesi": ("clientCountryName", 12), "pagine": ("clientRequestPath", 15),
            "ref": ("clientRequestReferer", 15), "dev": ("clientDeviceType", 10)}


def _dettaglio(z, f, campo, n):
    q = "query(%s){viewer{zones(filter:{zoneTag:$z}){x:httpRequestsAdaptiveGroups(filter:$f,limit:%d,orderBy:[count_DESC]){count dimensions{%s}}}}}" % (VAR, n, campo)
    return [{"nome": r["dimensions"][campo], "v": r["count"]} for r in gql(q, {"z": z, "f": f})["x"]]


def dati(g, n=28):
    """Visite Cloudflare: serie di n giorni (ora di Roma) fino a g e dettaglio del giorno g."""
    z = zona()
    inizio = dt.datetime.combine(g - dt.timedelta(days=n - 1), dt.time(), ROMA).astimezone(dt.timezone.utc)
    g0 = dt.datetime.combine(g, dt.time(), ROMA).astimezone(dt.timezone.utc)
    fine = dt.datetime.combine(g + dt.timedelta(days=1), dt.time(), ROMA).astimezone(dt.timezone.utc)
    # il dataset accetta al massimo ~31 giorni per query: 28 giorni stanno dentro
    d = gql(Q_BASE, {"z": z, "f": _filtro(inizio, fine), "fall": _filtro(g0, fine, umani=False)})
    det, non_disp = {}, []
    for k, (campo, n_) in DETTAGLI.items():
        try:
            det[k] = _dettaglio(z, _filtro(g0, fine), campo, n_)
        except Exception:  # noqa: BLE001 - campo non disponibile sul piano
            det[k], non_disp = [], non_disp + [k]

    def giorno(ts):
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(ROMA).date().isoformat()

    serie = {}
    for r in d["ore"]:
        s = serie.setdefault(giorno(r["dimensions"]["datetimeHour"]), {"pagine": 0, "visite": 0, "ip": set()})
        s["pagine"] += r["count"]
        s["visite"] += r["sum"]["visits"]
    for r in d["ip"]:
        serie.setdefault(giorno(r["dimensions"]["datetimeHour"]), {"pagine": 0, "visite": 0, "ip": set()})["ip"].add(r["dimensions"]["clientIP"])
    giorni = []
    for i in range(n):
        k = (g - dt.timedelta(days=n - 1 - i)).isoformat()
        s = serie.get(k, {"pagine": 0, "visite": 0, "ip": set()})
        giorni.append({"date": k, "persone": len(s["ip"]), "visite": s["visite"], "pagine": s["pagine"]})
    from urllib.parse import urlparse
    ref = {}
    for r in det["ref"]:
        h = urlparse(r["nome"]).netloc if r["nome"] else "(diretto o nascosto)"
        ref[h or "(diretto o nascosto)"] = ref.get(h or "(diretto o nascosto)", 0) + r["v"]
    return {
        "cf_giorni": giorni,
        "cf_troncato": len(d["ip"]) >= 10000,
        "cf_pagine_tutte": sum(r["count"] for r in d["tutti"]),  # pagine HTML di ieri, bot compresi
        "cf_paesi": det["paesi"],
        "cf_pagine": [{"p": r["nome"], "v": r["v"]} for r in det["pagine"]],
        "cf_referer": [{"nome": k, "v": v} for k, v in sorted(ref.items(), key=lambda kv: -kv[1])],
        "cf_device": det["dev"],
        "cf_non_disponibili": non_disp,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(dati(dt.datetime.now(ROMA).date() - dt.timedelta(days=1)), indent=1, ensure_ascii=False))
