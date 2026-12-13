"""Pagina grafica del report del mattino.

Uso: python3 pagina_mattino.py ieri.json testi.json uscita.html
- ieri.json: il JSON decodificato dalla riga REPORT_B64 del workflow report-dati (script ieri.py)
- testi.json: {"titolo", "sintesi", "azioni": [{"titolo","testo","link"?,"copia"?}], "novita": [{"quando","testo"}], "note": [..]}
  (le parti scritte da Claude ogni mattina)
Calcola tutti i numeri dai dati e li inserisce nel modello mattino.html.
"""
import datetime as dt
import json
import pathlib
import sys

QUI = pathlib.Path(__file__).resolve().parent
GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
LINGUE = {"it": "italiano", "en": "inglese", "es": "spagnolo", "fr": "francese", "home": "home", "altro": "altro"}
CANALI = {"AI Assistant": "Assistenti AI", "Referral": "Altri siti", "Direct": "Dirette", "Unassigned": "Non attribuite",
          "Organic Social": "Social", "Organic Search": "Motori di ricerca", "Paid Search": "Ricerca a pagamento", "Email": "Email"}


def data_txt(d):
    return f"{GIORNI[d.weekday()]} {d.day} {MESI[d.month - 1]}"


def serie(righe, chiave, campo, g, n=28):
    """Serie di n giorni fino a g (inclusa), con 0 nei giorni senza riga."""
    m = {r[chiave].replace("-", ""): r[campo] for r in righe}
    return [{"d": (g - dt.timedelta(days=n - 1 - i)).isoformat(), "v": m.get((g - dt.timedelta(days=n - 1 - i)).strftime("%Y%m%d"), 0)} for i in range(n)]


def kpi(nome, s, unita="", nota=""):
    ieri = s[-1]["v"]
    media = sum(x["v"] for x in s[-8:-1]) / 7
    sett = s[-8]["v"]
    if media:
        var = (ieri - media) / media * 100
        delta = f"{var:+.0f}% sulla media 7 giorni ({media:.1f})".replace(".", ",")
    else:
        var, delta = 0, "media 7 giorni: 0"
    tono = "su" if var >= 15 else "giu" if var <= -15 else "pari"
    return {"nome": nome, "valore": ieri, "unita": unita, "delta": delta, "tono": tono, "sett": sett, "serie": [x["v"] for x in s], "nota": nota}


# Web Analytics su PadelMetrix escludeva i visitatori europei fino al 13 dicembre 2026: confronti solo da qui
CF_VALIDO_DAL = "2026-12-14"


def cloudflare(D, ses):
    """Pannello visite registrate da Cloudflare (anche senza consenso ai cookie) confrontate con GA4."""
    if D.get("cf_assente") or not D.get("cf_giorni") or D.get("cf_fonte") != "web_analytics":
        return {"attivo": False, "assente": bool(D.get("cf_assente"))}
    cg = D["cf_giorni"]
    ga = {x["d"]: x["v"] for x in ses}
    ieri = cg[-1]
    prec7 = cg[-8:-1]
    m7 = sum(x["visite"] for x in prec7) / 7
    ga_ieri = ga.get(ieri["date"], 0)
    validi = [x for x in cg[-7:] if x["date"] >= CF_VALIDO_DAL]
    ga7 = sum(ga.get(x["date"], 0) for x in validi)
    cf7 = sum(x["visite"] for x in validi)
    ok = ieri["date"] >= CF_VALIDO_DAL
    if len([x for x in prec7 if x["date"] >= CF_VALIDO_DAL]) < 7:
        m7 = 0
    return {
        "attivo": True,
        "persone": ieri["visite"], "visite": ieri["visite"], "pagine": ieri["pagine"], "ga": int(ga_ieri),
        "media7": round(m7, 1),
        "delta": round((ieri["visite"] - m7) / m7 * 100) if m7 else None,
        "quota": round(ga_ieri / ieri["visite"] * 100) if ieri["visite"] and ok else None,
        "valido_dal": None if ok else CF_VALIDO_DAL,
        "quota7": round(ga7 / cf7 * 100) if cf7 else None,
        "bot": max(0, D["cf_pagine_tutte"] - ieri["pagine"]) if D.get("cf_pagine_tutte") is not None else None,
        "serie": [{"d": x["date"], "cf": x["visite"], "ga": int(ga.get(x["date"], 0))} for x in cg],
        "paesi": D.get("cf_paesi", [])[:6],
        "pagine_top": D.get("cf_pagine", [])[:8],
        "referer": [r for r in D.get("cf_referer", []) if "padelmetrix" not in r["nome"]][:6],
        "troncato": D.get("cf_troncato", False),
    }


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
    g = dt.date.fromisoformat(D["giorno"])
    ses = serie(D.get("ga_giorni", []), "date", "sessions", g)
    ute = serie(D.get("ga_giorni", []), "date", "activeUsers", g)
    pv = serie(D.get("ga_giorni", []), "date", "screenPageViews", g)
    amz = serie(D.get("ga_amazon_giorni", []), "date", "eventCount", g)
    gsc = {r["keys"][0]: r for r in D.get("gsc_giorni", [])}
    imp = [{"d": x["d"], "v": gsc.get(x["d"], {}).get("impressions", 0)} for x in ses]
    clic = [{"d": x["d"], "v": gsc.get(x["d"], {}).get("clicks", 0)} for x in ses]
    rg = next((r for r in D.get("ga_giorni", []) if r["date"] == g.strftime("%Y%m%d")), {})
    imp7 = sum(x["v"] for x in imp[-7:]) / 7
    R = {
        "giorno": D["giorno"],
        "etichetta": data_txt(g),
        "oggi": data_txt(g + dt.timedelta(days=1)),
        "titolo": T.get("titolo", ""),
        "sintesi": T.get("sintesi", ""),
        "kpi": [
            kpi("Visite", ses, nota=f"{int(ute[-1]['v'])} utenti, {int(rg.get('newUsers', 0))} nuovi"),
            kpi("Clic verso Amazon", amz, nota="clic in uscita sui link Amazon"),
            kpi("Impressioni Google", imp, nota="dati di ieri ancora parziali"),
            kpi("Clic da Google", clic, nota="Search Console"),
        ],
        "azioni": T.get("azioni", []),
        "novita": T.get("novita", []),
        "note": T.get("note", []),
        "amazon": {"serie": amz, "pagine": [{"p": r["pagePath"], "v": int(r["eventCount"])} for r in D.get("ga_amazon_pagine", [])],
                   "tot7": int(sum(x["v"] for x in amz[-7:])), "prec7": int(sum(x["v"] for x in amz[-14:-7]))},
        "google": {"imp": imp, "clic": clic, "pre_min": 120, "pre_max": 330, "media7": round(imp7, 1),
                   "livello": round(imp7 / 225 * 100), "query": [{"q": q["keys"][0], "imp": q["impressions"], "pos": round(q["position"]), **PQ.get(q["keys"][0], {})} for q in D.get("gsc_query", [])[:8]]},
        "canali": [{"nome": CANALI.get(c["sessionDefaultChannelGroup"], c["sessionDefaultChannelGroup"]), "s": int(c["sessions"]), "i": round(c["engagementRate"] * 100)} for c in D.get("ga_canali_g", [])],
        "sorgenti": [{"nome": s["sessionSource"], "s": int(s["sessions"]), "i": round(s["engagementRate"] * 100)} for s in D.get("ga_sorgenti", [])[:8]],
        "lingue": [{"nome": LINGUE.get(k, k), "ieri": int(v), "prima": int(D.get("ga_lingue_prima", {}).get(k, 0)), "sett": int(D.get("ga_lingue_sett", {}).get(k, 0))}
                   for k, v in sorted(D.get("ga_lingue_g", {}).items(), key=lambda kv: -kv[1])],
        "paesi": [{"nome": p["country"], "s": int(p["sessions"])} for p in D.get("ga_paesi", [])[:6]],
        "mobile": round(100 * sum(x["sessions"] for x in D.get("ga_device", []) if x["deviceCategory"] == "mobile") / max(1, sum(x["sessions"] for x in D.get("ga_device", [])))),
        "comportamento": {"pag_sess": round(pv[-1]["v"] / max(1, ses[-1]["v"]), 1), "durata": round(rg.get("averageSessionDuration", 0)),
                          "interazione": round(rg.get("engagementRate", 0) * 100),
                          "ingresso": [{"p": r["landingPage"] or "(non rilevata)", "s": int(r["sessions"]), "i": round(r["engagementRate"] * 100)} for r in D.get("ga_ingresso", [])[:8]]},
        "errori": D.get("errori", []),
        "cloudflare": cloudflare(D, ses),
    }
    html = (QUI / "mattino.html").read_text(encoding="utf-8")
    dati = json.dumps(R, ensure_ascii=False).replace("</", "<\\/")
    pathlib.Path(f_out).write_text(html.replace("/*DATI*/{}", dati), encoding="utf-8")
    print(f"Scritta {f_out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
