"""Analisi una tantum (solo lettura): user agent nelle due ore del picco del 20/12/2026."""
import datetime as dt, json
import cloudflare as c
zid, acc = c.zona()
U = dt.timezone.utc
def srv(a, b, extra, dims, lim=15):
    f = {"AND": [{"datetime_geq": c._iso(a)}, {"datetime_lt": c._iso(b)}, {"clientRequestHTTPHost_in": c.HOST}] + extra}
    q = ("query($z:String!,$f:ZoneHttpRequestsAdaptiveGroupsFilter_InputObject!){viewer{zones(filter:{zoneTag:$z}){"
         "x:httpRequestsAdaptiveGroups(filter:$f,limit:" + str(lim) + ",orderBy:[count_DESC]){count dimensions{" + " ".join(dims) + "}}}}}")
    try:
        return [{**r["dimensions"], "n": r["count"]} for r in c.gql(q, {"z": zid, "f": f})["zones"][0]["x"]]
    except Exception as e:
        return "errore " + str(e)[:200]
out = {}
for nome, h, paese in (("de_18utc", 18, "DE"), ("us_21utc", 21, "US")):
    a = dt.datetime(2026, 12, 20, h, tzinfo=U); b = a + dt.timedelta(hours=1)
    html = [{"edgeResponseContentTypeName": "html"}, {"clientCountryName": paese}]
    out[nome] = {
        "ua_html": srv(a, b, html, ["userAgent"]),
        "rum_beacon": srv(a, b, [{"clientCountryName": paese}, {"clientRequestPath_like": "%cdn-cgi/rum%"}], ["userAgent"]),
        "ip_html": srv(a, b, html, ["clientIP"], 10),
        "minuti": srv(a, b, html, ["datetimeMinute"], 60),
    }
print("ANALISI_JSON " + json.dumps(out, ensure_ascii=False).replace("{", "(").replace("}", ")"))
