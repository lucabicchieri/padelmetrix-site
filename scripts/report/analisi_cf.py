"""Analisi una tantum: chi ha generato il picco Cloudflare Web Analytics del 20/12/2026 (solo lettura)."""
import datetime as dt, json
import cloudflare as c

def finestra(d):
    a = dt.datetime.combine(d, dt.time(), c.ROMA).astimezone(dt.timezone.utc)
    return a, a + dt.timedelta(days=1)

def rum(acc, d, dims, lim=50):
    a, b = finestra(d)
    try:
        return [{**r["dimensions"], "pv": r["count"], "visite": r["sum"]["visits"]} for r in c._rum_gruppi(acc, c._rum(a, b), dims, lim, ordina=True)]
    except Exception as e:
        return f"errore: {e}"

def srv(zid, d, dims, extra=None, lim=30):
    a, b = finestra(d)
    f = {"AND": [{"datetime_geq": c._iso(a)}, {"datetime_lt": c._iso(b)}, {"edgeResponseStatus": 200},
                 {"edgeResponseContentTypeName": "html"}, {"clientRequestHTTPHost_in": c.HOST}] + (extra or [])}
    q = ("query($z:String!,$f:ZoneHttpRequestsAdaptiveGroupsFilter_InputObject!){viewer{zones(filter:{zoneTag:$z}){"
         "x:httpRequestsAdaptiveGroups(filter:$f,limit:" + str(lim) + ",orderBy:[count_DESC]){count dimensions{" + " ".join(dims) + "}}}}}")
    try:
        return [{**r["dimensions"], "n": r["count"]} for r in c.gql(q, {"z": zid, "f": f})["zones"][0]["x"]]
    except Exception as e:
        return f"errore: {e}"

zid, acc = c.zona()
out = {}
for d in (dt.date(2026, 12, 19), dt.date(2026, 12, 20)):
    k = d.isoformat()
    out[k] = {
        "rum_ore": rum(acc, d, ["datetimeHour"], 30),
        "rum_browser": rum(acc, d, ["countryName", "userAgentBrowser", "userAgentOS", "deviceType"], 25),
        "srv_paesi": srv(zid, d, ["clientCountryName"], lim=10),
        "srv_asn_deus": srv(zid, d, ["clientCountryName", "clientASNDescription"], [{"clientCountryName_in": ["DE", "US"]}], 25),
        "srv_ua_deus": srv(zid, d, ["userAgent"], [{"clientCountryName_in": ["DE", "US"]}], 25),
        "srv_ore_deus": srv(zid, d, ["datetimeHour", "clientCountryName"], [{"clientCountryName_in": ["DE", "US"]}], 60),
        "srv_sorgente": srv(zid, d, ["requestSource"], lim=10),
    }
print("ANALISI_JSON " + json.dumps(out, ensure_ascii=False))
