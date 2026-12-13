"""Visite reali da Cloudflare Web Analytics (anche di chi non accetta i cookie).

Web Analytics misura con uno script leggero senza cookie, iniettato da Cloudflare in ogni pagina:
conta i browser veri che caricano la pagina (bot esclusi con il filtro bot=0), non le richieste al server.
In più, dalle statistiche del server (httpRequestsAdaptiveGroups) prende le pagine HTML servite a tutti,
bot compresi, per dare un'idea di quanto traffico automatico arriva.
Serve il segreto CLOUDFLARE_API_TOKEN (Account Analytics Read, Zone Analytics Read, Zone Read).
"""
import datetime as dt
import os
import zoneinfo

import requests

API = "https://api.cloudflare.com/client/v4"
ROMA = zoneinfo.ZoneInfo("Europe/Rome")
HOST = ["padelmetrix.com", "www.padelmetrix.com"]


def _h():
    return {"Authorization": f"Bearer {os.environ['CLOUDFLARE_API_TOKEN']}", "Content-Type": "application/json"}


def zona():
    r = requests.get(f"{API}/zones", params={"name": os.environ.get("CF_ZONE_NAME", "padelmetrix.com")}, headers=_h(), timeout=60)
    j = r.json()
    if not j.get("success") or not j.get("result"):
        raise RuntimeError(f"zona non trovata ({r.status_code}): {str(j.get('errors'))[:200]}")
    z = j["result"][0]
    return z["id"], z["account"]["id"]


def gql(query, var):
    r = requests.post(f"{API}/graphql", json={"query": query, "variables": var}, headers=_h(), timeout=120)
    j = r.json()
    if j.get("errors"):
        raise RuntimeError(str(j["errors"])[:300])
    return j["data"]["viewer"]


def _iso(t):
    return t.isoformat().replace("+00:00", "Z")


def _rum(a, b):
    return {"AND": [{"datetime_geq": _iso(a)}, {"datetime_lt": _iso(b)}, {"requestHost_in": HOST}, {"bot": 0}]}


RUM = "rumPageloadEventsAdaptiveGroups"


def _rum_gruppi(acc, f, dims, limite=10000, ordina=False):
    ordine = ",orderBy:[count_DESC]" if ordina else ""
    ordine = ",orderBy:[count_DESC]" if ordina else ""
    q = ("query($a:String!,$f:AccountRumPageloadEventsAdaptiveGroupsFilter_InputObject!){viewer{accounts(filter:{accountTag:$a}){"
         + "x:" + RUM + "(filter:$f,limit:" + str(limite) + ordine + "){count sum{visits} dimensions{" + " ".join(dims) + "}}}}}")
    return gql(q, {"a": acc, "f": f})["accounts"][0]["x"]


def dati(g, n=28):
    """Serie di n giorni (ora di Roma) fino a g e dettaglio del giorno g."""
    zid, acc = zona()
    inizio = dt.datetime.combine(g - dt.timedelta(days=n - 1), dt.time(), ROMA).astimezone(dt.timezone.utc)
    g0 = dt.datetime.combine(g, dt.time(), ROMA).astimezone(dt.timezone.utc)
    fine = dt.datetime.combine(g + dt.timedelta(days=1), dt.time(), ROMA).astimezone(dt.timezone.utc)

    def giorno(ts):
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(ROMA).date().isoformat()

    serie = {}
    for r in _rum_gruppi(acc, _rum(inizio, fine), ["datetimeHour"]):
        s = serie.setdefault(giorno(r["dimensions"]["datetimeHour"]), {"pagine": 0, "visite": 0})
        s["pagine"] += r["count"]
        s["visite"] += r["sum"]["visits"]
    giorni = []
    for i in range(n):
        k = (g - dt.timedelta(days=n - 1 - i)).isoformat()
        s = serie.get(k, {"pagine": 0, "visite": 0})
        giorni.append({"date": k, "persone": s["visite"], "visite": s["visite"], "pagine": s["pagine"]})
    det, non_disp = {}, []
    for k, campo, lim in (("paesi", "countryName", 12), ("pagine", "requestPath", 15), ("ref", "refererHost", 15), ("dev", "deviceType", 10)):
        try:
            det[k] = [{"nome": r["dimensions"][campo] or "(diretto o nascosto)", "v": r["sum"]["visits"] if k in ("paesi", "ref", "dev") else r["count"]}
                      for r in _rum_gruppi(acc, _rum(g0, fine), [campo], lim, ordina=True)]
        except Exception:  # noqa: BLE001
            det[k], non_disp = [], non_disp + [k]
    # pagine HTML servite dal server ieri, bot compresi (per stimare il traffico automatico)
    tutte = None
    try:
        q = ("query($z:String!,$f:ZoneHttpRequestsAdaptiveGroupsFilter_InputObject!){viewer{zones(filter:{zoneTag:$z}){"
             "x:httpRequestsAdaptiveGroups(filter:$f,limit:10){count}}}}")
        f = {"AND": [{"datetime_geq": _iso(g0)}, {"datetime_lt": _iso(fine)}, {"requestSource": "eyeball"}, {"edgeResponseStatus": 200},
                     {"edgeResponseContentTypeName": "html"}, {"clientRequestHTTPHost_in": HOST}]}
        tutte = sum(r["count"] for r in gql(q, {"z": zid, "f": f})["zones"][0]["x"])
    except Exception:  # noqa: BLE001
        non_disp.append("server")
    return {
        "cf_fonte": "web_analytics",
        "cf_giorni": giorni,
        "cf_pagine_tutte": tutte,
        "cf_paesi": det["paesi"],
        "cf_pagine": [{"p": r["nome"], "v": r["v"]} for r in det["pagine"]],
        "cf_referer": [r for r in det["ref"] if "padelmetrix.com" not in r["nome"]],
        "cf_device": det["dev"],
        "cf_non_disponibili": non_disp,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(dati(dt.datetime.now(ROMA).date() - dt.timedelta(days=1)), indent=1, ensure_ascii=False))
