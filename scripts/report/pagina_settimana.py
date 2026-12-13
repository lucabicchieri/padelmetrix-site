"""Pagina grafica del report del venerdì.

Uso: python3 pagina_settimana.py sett.json testi.json uscita.html
- sett.json: il JSON decodificato dalla riga REPORT_B64 del workflow report-dati (script dati_report.py)
- testi.json: {"titolo", "sintesi", "suggerimenti": [{"tipo","titolo","impatto","passi":[..]}],
               "keyword": [{"kw","pos","imp","clic","nota"}], "commento_lingue", "note": [..]}
Calcola i numeri dai dati e li inserisce nel modello settimana.html.
"""
import datetime as dt
import json
import pathlib
import sys

QUI = pathlib.Path(__file__).resolve().parent
MESI = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"]
LINGUE = {"it": "italiano", "en": "inglese", "es": "spagnolo", "fr": "francese", "home": "home", "altro": "altro"}
CANALI = {"AI Assistant": "Assistenti AI", "Referral": "Altri siti", "Direct": "Dirette", "Unassigned": "Non attribuite",
          "Organic Social": "Social", "Organic Search": "Motori di ricerca", "Paid Search": "Ricerca a pagamento", "Email": "Email"}
PAESI = {"Italy": "Italia", "Spain": "Spagna", "France": "Francia", "Germany": "Germania", "Netherlands": "Paesi Bassi", "United Kingdom": "Regno Unito",
         "United States": "Stati Uniti", "Switzerland": "Svizzera", "Belgium": "Belgio", "Egypt": "Egitto", "Brazil": "Brasile", "Ireland": "Irlanda", "Portugal": "Portogallo"}


def corta(d):
    return f"{d.day} {MESI[d.month - 1]}"


def var(a, b):
    return None if not b else round((a - b) / b * 100)


def settimane(righe, chiave, campo, fine, n=12):
    """Somme per settimana (7 giorni che finiscono a 'fine', poi indietro)."""
    m = {}
    for r in righe:
        k = r["keys"][0] if chiave == "keys" else r[chiave]
        m[dt.date.fromisoformat(k if "-" in k else f"{k[:4]}-{k[4:6]}-{k[6:]}")] = r[campo]
    out = []
    for i in range(n - 1, -1, -1):
        b = fine - dt.timedelta(days=7 * i)
        a = b - dt.timedelta(days=6)
        out.append({"etichetta": corta(a), "v": round(sum(m.get(a + dt.timedelta(days=j), 0) for j in range(7)), 1)})
    return out


def pagina_query(D):
    """Per ogni ricerca: la pagina mostrata più spesso da Google e quante pagine diverse compaiono."""
    m = {}
    for r in D.get("gsc_query_pagina", []):
        q, pg = r["keys"]
        m.setdefault(q, []).append((r["impressions"], pg.split(".com", 1)[-1] or "/"))
    return {q: {"p": max(v)[1], "n": len(v)} for q, v in m.items()}


def main(f_dati, f_testi, f_out):
    D = json.loads(pathlib.Path(f_dati).read_text(encoding="utf-8"))
    T = json.loads(pathlib.Path(f_testi).read_text(encoding="utf-8"))
    PQ = pagina_query(D)
    ga_a, ga_b = [dt.date.fromisoformat(x) for x in D["ga_periodo"][:2]]
    gs_a, gs_b = [dt.date.fromisoformat(x) for x in D["gsc_periodo"][:2]]
    gt, gp = D.get("ga_totali", {}), D.get("ga_totali_prec", {})
    st, sp = D.get("gsc_totali", {}), D.get("gsc_totali_prec", {})
    amz = sum(x["eventCount"] for x in D.get("ga_clic_amazon", []) if x["eventName"] == "click")
    amzp = sum(x["eventCount"] for x in D.get("ga_clic_amazon_prec", []) if x["eventName"] == "click")
    ses_w = settimane(D.get("ga_giorni_84", []), "date", "sessions", ga_b)
    amz_w = settimane(D.get("ga_amazon_giorni_84", []), "date", "eventCount", ga_b)
    imp_w = settimane(D.get("gsc_giorni_84", []), "keys", "impressions", gs_b)

    def k(nome, v, p, nota, serie):
        return {"nome": nome, "valore": v, "prec": p, "var": var(v, p), "nota": nota, "serie": [x["v"] for x in serie]}

    lingue = []
    for code in ["it", "en", "es", "fr", "home", "altro"]:
        a = D.get("ga_lingue", {}).get(code, {}); b = D.get("ga_lingue_prec", {}).get(code, {})
        c = D.get("gsc_lingue", {}).get(code, {}); e = D.get("gsc_lingue_prec", {}).get(code, {})
        if not (a or b or c or e):
            continue
        lingue.append({"nome": LINGUE[code], "s": int(a.get("sessioni", 0)), "sv": var(a.get("sessioni", 0), b.get("sessioni", 0)),
                       "u": int(a.get("utenti", 0)), "i": int(c.get("impressioni", 0)), "iv": var(c.get("impressioni", 0), e.get("impressioni", 0)),
                       "c": int(c.get("clic", 0)), "cp": int(e.get("clic", 0))})
    canp = {c["sessionDefaultChannelGroup"]: c["sessions"] for c in D.get("ga_canali_prec", [])}
    disp = D.get("ga_dispositivi", [])
    R = {
        "periodo": f"{corta(ga_a)} – {corta(ga_b)} {ga_b.year}",
        "periodo_gsc": f"Google: {corta(gs_a)} – {corta(gs_b)} (Search Console ha 3 giorni di ritardo)",
        "titolo": T.get("titolo", ""), "sintesi": T.get("sintesi", ""),
        "kpi": [
            k("Visite", int(gt.get("sessions", 0)), int(gp.get("sessions", 0)), f"{int(gt.get('activeUsers', 0))} utenti, {int(gt.get('newUsers', 0))} nuovi", ses_w),
            k("Clic verso Amazon", int(amz), int(amzp), "clic in uscita sui link Amazon", amz_w),
            k("Impressioni Google", int(st.get("impressioni", 0)), int(sp.get("impressioni", 0)), f"posizione media {st.get('posizione', 0)}".replace(".", ","), imp_w),
            k("Clic da Google", int(st.get("clic", 0)), int(sp.get("clic", 0)), "Search Console", []),
        ],
        "suggerimenti": T.get("suggerimenti", []),
        "trend": {"sessioni": ses_w, "amazon": amz_w, "impressioni": imp_w, "pre_min": 120 * 7, "pre_max": 330 * 7},
        "keyword": T.get("keyword", []),
        "query": sorted([{"q": q["keys"][0], "imp": q["impressions"], "clic": q["clicks"], "pos": round(q["position"]), **PQ.get(q["keys"][0], {})} for q in D.get("gsc_query", [])],
                        key=lambda q: (-q["imp"], q["pos"]))[:10],
        "pagine_g": sorted([{"p": p["keys"][0].replace("https://www.padelmetrix.com", ""), "imp": p["impressions"], "pos": round(p["position"])} for p in D.get("gsc_pagine", [])],
                           key=lambda p: -p["imp"])[:8],
        "lingue": lingue, "commento_lingue": T.get("commento_lingue", ""),
        "canali": [{"nome": CANALI.get(c["sessionDefaultChannelGroup"], c["sessionDefaultChannelGroup"]), "s": int(c["sessions"]),
                    "p": int(canp.get(c["sessionDefaultChannelGroup"], 0))} for c in D.get("ga_canali", [])],
        "fonti": [{"nome": f["sessionSource"], "s": int(f["sessions"])} for f in D.get("ga_fonti", [])[:8]],
        "pagine": [{"p": p["pagePath"], "v": int(p["screenPageViews"]), "u": int(p["activeUsers"])} for p in D.get("ga_pagine", [])[:10]],
        "amazon_pagine": [{"p": p["pagePath"], "v": int(p["eventCount"])} for p in D.get("ga_clic_amazon_pagine", [])[:10]],
        "paesi": [{"nome": PAESI.get(p["country"], p["country"]), "u": int(p["activeUsers"])} for p in D.get("ga_paesi", [])[:8]],
        "mobile": round(100 * sum(x["activeUsers"] for x in disp if x["deviceCategory"] == "mobile") / max(1, sum(x["activeUsers"] for x in disp))),
        "comportamento": {"pag_sess": round(gt.get("screenPageViews", 0) / max(1, gt.get("sessions", 1)), 1), "durata": round(gt.get("averageSessionDuration", 0)),
                          "interazione": round(gt.get("engagementRate", 0) * 100), "interazione_prec": round(gp.get("engagementRate", 0) * 100)},
        "note": T.get("note", []), "errori": D.get("errori", []),
    }
    html = (QUI / "settimana.html").read_text(encoding="utf-8")
    pathlib.Path(f_out).write_text(html.replace("/*DATI*/{}", json.dumps(R, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print(f"Scritta {f_out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
