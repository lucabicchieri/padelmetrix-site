#!/usr/bin/env python3
"""Punteggio PadelMetrix: cinque voci (potenza, controllo, uscita di palla, maneggevolezza, sweet spot) su 10.

Metodo (descritto in pubblico nella pagina /it/punteggio-padelmetrix/):
- un modello lineare (regressione ridge) stima ogni voce dai dati tecnici della racchetta: forma, peso, bilanciamento,
  tatto, materiale della superficie (fibra di vetro, carbonio e grado K, alluminizzato), livello e stile dichiarati;
- il modello è calibrato sui punteggi pubblicati da test indipendenti (Padelful, PadelZoom, ...) presenti nel database;
- se la racchetta ha un test indipendente, il punteggio PadelMetrix combina test (70%) e stima (30%);
  altrimenti è la sola stima dai dati tecnici ed è indicato come "stimato".

Uso:
    python3 scripts/punteggio.py fit     # ricalcola i coefficienti (serve numpy) -> data/punteggio_modello.json
    python3 scripts/punteggio.py         # stampa un riepilogo
Il calcolo dei punteggi (usato dai generatori) è in Python puro e legge i coefficienti dal JSON.
"""
import json
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "racchette"
MODELLO = ROOT / "data" / "punteggio_modello.json"

VOCI = ["Potenza", "Controllo", "Uscita di palla", "Maneggevolezza", "Sweet spot"]
PESO_TEST = 0.7  # peso del test indipendente quando c'è
MIN_V, MAX_V = 5.0, 9.8

_BIL = [("medio-basso", -.5), ("medio-alto", .5), ("basso", -1), ("alto", 1), ("medio", 0), ("neutro", 0)]
_TAT = [("medio-morbido", -.5), ("medio-duro", .5), ("medio-dura", .5), ("morbido", -1), ("duro", 1), ("dura", 1),
        ("fermo", .7), ("secco", .7), ("medio", 0), ("media", 0)]
_LIV = {"principiante": 0, "principiante-intermedio": 1, "intermedio": 2, "intermedio-avanzato": 3, "avanzato": 4, "professionale": 5}


def _peso(d):
    m = re.findall(r"\d{3}", str(d.get("peso") or d.get("peso_g") or d.get("peso_nominale_g") or ""))
    return statistics.mean(int(x) for x in m) if m else None


def _scala(s, tab):
    s = str(s or "").lower()
    return next((v for k, v in tab if s.startswith(k)), None)


def caratteristiche(d):
    """Vettore di caratteristiche (dict ordinato) da un JSON racchetta."""
    f = {}
    fo = d.get("forma")
    for k in ("rotonda", "goccia", "diamante", "ibrida"):
        f["f_" + k] = 1.0 * (fo == k)
    w = _peso(d)
    f["peso"] = ((w or 362) - 362) / 10
    f["peso_na"] = 1.0 * (w is None)
    b = _scala(d.get("bilanciamento"), _BIL)
    f["bil"], f["bil_na"] = (b or 0.0), 1.0 * (b is None)
    t = _scala(d.get("sensazione") or d.get("tatto"), _TAT)
    f["tat"], f["tat_na"] = (t or 0.0), 1.0 * (t is None)
    su = str(d.get("superficie") or d.get("plano") or "").lower()
    f["vetro"] = 1.0 * ("vetro" in su and "carbonio" not in su)
    k = re.search(r"(\d+)\s*k", su)
    import math
    f["k"] = math.log2(int(k.group(1)) / 3 + 1) if k else 0.0
    f["allum"] = 1.0 * ("allumin" in su)
    f["carb"] = 1.0 * ("carbonio" in su)
    f["liv"] = min(4.0, float(_LIV.get(d.get("livello"), 2.5)))  # "professionale" come "avanzato": evita stime gonfiate
    st = str(d.get("stile") or "")
    f["off"] = 1.0 * st.startswith(("offens", "attac", "pot"))
    f["ctrl"] = 1.0 * st.startswith("contr")
    return f


def test_esterno(d):
    """Le cinque voci del test indipendente (scala 10), se la scheda le ha tutte."""
    v = (d.get("pagina") or {}).get("valutazioni")
    if not v:
        return None
    m = {r["nome"]: r["valore"] * 10 / v["scala"] for r in v["voci"]}
    if not all(a in m for a in VOCI):
        return None
    fonte = re.sub(r"^Valutazioni( di| del)?\s*", "", v.get("titolo", "")).split(" (")[0].strip() or "test"
    return {"voci": [m[a] for a in VOCI], "fonte": fonte}


def valutabile(d):
    """Servono almeno forma e uno tra peso e superficie; esclusi i junior (pochi test per calibrare)."""
    return d.get("categoria", "adulto") != "junior" and d.get("forma") in ("rotonda", "goccia", "diamante", "ibrida") \
        and (_peso(d) is not None or d.get("superficie"))


def fit():
    import numpy as np
    X, Y = [], []
    for p in sorted(DATA.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        t = test_esterno(d)
        if t and valutabile(d):
            X.append(list(caratteristiche(d).values()))
            Y.append(t["voci"])
    X, Y = np.array(X), np.array(Y)
    nomi = list(caratteristiche({}).keys())
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1
    Z = (X - mu) / sd
    alpha = 3.0
    coef, inter, mae = [], [], []
    for i in range(len(VOCI)):
        y = Y[:, i]
        # errore medio con validazione incrociata a 10 blocchi
        idx = np.arange(len(y))
        err = []
        for b in range(10):
            te = idx % 10 == b
            tr_ = ~te
            ym = y[tr_].mean()
            A = Z[tr_]
            w = np.linalg.solve(A.T @ A + alpha * np.eye(A.shape[1]), A.T @ (y[tr_] - ym))
            err.extend(np.abs(Z[te] @ w + ym - y[te]))
        mae.append(round(float(np.mean(err)), 2))
        ym = y.mean()
        w = np.linalg.solve(Z.T @ Z + alpha * np.eye(Z.shape[1]), Z.T @ (y - ym))
        # riporta i coefficienti sulla scala originale
        coef.append({n: round(float(w[j] / sd[j]), 5) for j, n in enumerate(nomi)})
        inter.append(round(float(ym - (w / sd) @ mu), 5))
    out = {"voci": VOCI, "n_test": int(len(Y)), "errore_medio": mae, "coefficienti": coef, "intercetta": inter,
           "peso_test": PESO_TEST, "aggiornato": __import__("datetime").date.today().isoformat()}
    MODELLO.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "dati" / "punteggio_modello.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")  # copia pubblica
    print("calibrato su", len(Y), "test; errore medio per voce:", dict(zip(VOCI, mae)))


_M = {}


def modello():
    if not _M:
        _M.update(json.loads(MODELLO.read_text(encoding="utf-8")))
    return _M


def _clamp(x):
    return round(min(MAX_V, max(MIN_V, x)), 1)


def stima(d):
    m = modello()
    f = caratteristiche(d)
    return [_clamp(m["intercetta"][i] + sum(c * f[k] for k, c in m["coefficienti"][i].items())) for i in range(len(VOCI))]


def punteggio(d):
    """{"voci": [5 valori], "indice": x, "tipo": "stimato"|"combinato", "test": {...}|None} oppure None."""
    if not valutabile(d):
        return None
    s = stima(d)
    t = test_esterno(d)
    if t:
        v = [_clamp(PESO_TEST * a + (1 - PESO_TEST) * b) for a, b in zip(t["voci"], s)]
        tipo = "combinato"
    else:
        v, tipo = s, "stimato"
    return {"voci": v, "indice": round(sum(v) / len(v), 1), "tipo": tipo, "test": t, "stima": s}


def tutti():
    """Punteggi di tutte le racchette valutabili: {slug: punteggio + forma, peso, prezzo, livello, marca, anno}."""
    out = {}
    for p in sorted(DATA.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        r = punteggio(d)
        if r:
            r.update(forma=d.get("forma"), peso=_peso(d), prezzo=d.get("prezzo_listino_eur"), livello=d.get("livello"),
                     marca=d["marca"], anno=d["anno"], modello=d["modello"])
            out[d["slug"]] = r
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["fit"]:
        fit()
    else:
        t = tutti()
        print(len(t), "racchette con punteggio;", sum(1 for x in t.values() if x["tipo"] == "combinato"), "combinate con un test")
        for s in list(t)[:5]:
            print(s, t[s]["indice"], t[s]["voci"], t[s]["tipo"])
