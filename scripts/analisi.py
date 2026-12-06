"""Testi di analisi delle schede costruiti dai dati: punteggio PadelMetrix e confronto con le racchette della stessa forma.

Ogni frase nasce da numeri della singola racchetta, così le schede non ripetono lo stesso testo con i dati cambiati.
"""
import statistics

import punteggio as PM
import sito as S
from sito import L, P, e, numero, euro

_TUTTI = {}


def tutti():
    if not _TUTTI:
        _TUTTI.update(PM.tutti())
    return _TUTTI


def voce(i):
    return [L("Potenza", "Power", "Potencia", "Puissance"), L("Controllo", "Control", "Control", "Contrôle"),
            L("Uscita di palla", "Ball output", "Salida de bola", "Sortie de balle"),
            L("Maneggevolezza", "Maneuverability", "Manejabilidad", "Maniabilité"), L("Sweet spot", "Sweet spot", "Punto dulce", "Sweet spot")][i]


def voce_min(i):
    return voce(i).lower()


def voce_art(i):
    """La voce con l'articolo giusto (in inglese senza articolo)."""
    return {"it": ["la potenza", "il controllo", "l'uscita di palla", "la maneggevolezza", "lo sweet spot"],
            "en": ["power", "control", "ball output", "maneuverability", "sweet spot"],
            "es": ["la potencia", "el control", "la salida de bola", "la manejabilidad", "el punto dulce"],
            "fr": ["la puissance", "le contrôle", "la sortie de balle", "la maniabilité", "le sweet spot"]}[S.lang()][i]


def nella(i):
    """Preposizione + voce: 'nel controllo', 'in power', 'en la potencia', 'sur la puissance'."""
    if S.lang() == "it":
        return ["nella potenza", "nel controllo", "nell'uscita di palla", "nella maneggevolezza", "nello sweet spot"][i]
    return L("", "in " + voce_art(i), "en " + voce_art(i), "sur " + voce_art(i))


def forme_pl(k):
    return {"rotonda": L("rotonde", "round rackets", "redondas", "raquettes rondes"),
            "goccia": L("a goccia", "teardrop rackets", "de lágrima", "raquettes en goutte d'eau"),
            "diamante": L("a diamante", "diamond rackets", "diamante", "raquettes diamant"),
            "ibrida": L("ibride", "hybrid rackets", "híbridas", "raquettes hybrides")}[k]


def pari(forma):
    return [x for x in tutti().values() if x["forma"] == forma]


def media_forma(forma, i):
    return statistics.mean(x["voci"][i] for x in pari(forma))


def percentile(forma, i, val):
    v = [x["voci"][i] for x in pari(forma)]
    return sum(1 for x in v if x < val) / len(v)


def p_url():
    return P("punteggio")


def card(slug, sh):
    """Riquadro con le cinque barre del punteggio PadelMetrix e l'indice."""
    r = tutti().get(slug)
    if not r:
        return ""
    rows = "\n".join(
        f'<div class="bar"><span>{e(voce(i))}</span><div class="track"><div class="fill" style="width:{round(v * 10)}%"></div></div><span class="v">{numero(v)}</span></div>'
        for i, v in enumerate(r["voci"]))
    if r["tipo"] == "combinato":
        t = r["test"]
        nota = L(f"Punteggio su 10: combina il test di {t['fonte']} (70%) con la stima dai dati tecnici (30%).",
                 f"Score out of 10: combines the {t['fonte']} test (70%) with the estimate from the specs (30%).",
                 f"Puntuación sobre 10: combina la prueba de {t['fonte']} (70%) con la estimación por los datos técnicos (30%).",
                 f"Note sur 10 : combine le test de {t['fonte']} (70 %) et l'estimation à partir des caractéristiques (30 %).")
    else:
        nota = L("Punteggio stimato su 10 dai dati tecnici (forma, peso, bilanciamento, tatto, materiali): nessun test indipendente pubblicato per ora.",
                 "Score out of 10 estimated from the specs (shape, weight, balance, feel, materials): no independent test published yet.",
                 "Puntuación estimada sobre 10 a partir de los datos técnicos (forma, peso, balance, tacto, materiales): todavía no hay pruebas independientes publicadas.",
                 "Note sur 10 estimée à partir des caractéristiques (forme, poids, équilibre, toucher, matériaux) : aucun test indépendant publié pour l'instant.")
    lab = L("stimato", "estimated", "estimado", "estimé") if r["tipo"] == "stimato" else ""
    return f'''<div class="card pmscore">
<h2>{L("Punteggio PadelMetrix", "PadelMetrix score", "Puntuación PadelMetrix", "Note PadelMetrix")}<span class="pm-idx">{numero(r["indice"])}<small>/10{(" · " + lab) if lab else ""}</small></span></h2>
<div class="bars">
{rows}
</div>
<p class="note">{nota} <a href="{p_url()}">{L("Come lo calcoliamo", "How we calculate it", "Cómo lo calculamos", "Notre méthode")}</a></p>
</div>'''


def _peso_txt(r):
    pz = [x["peso"] for x in pari(r["forma"]) if x["peso"]]
    if not r["peso"] or len(pz) < 10:
        return ""
    med = statistics.median(pz)
    diff = r["peso"] - med
    fp = forme_pl(r["forma"])
    mg = round(med)
    if diff <= -8:
        return L(f"È più leggera della media delle racchette {fp} (peso mediano {mg} g): più facile da muovere a rete e meno faticosa per il braccio.",
                 f"It is lighter than the typical {fp} (median weight {mg} g): easier to move at the net and less tiring for the arm.",
                 f"Es más ligera que la media de las palas {fp} (peso mediano {mg} g): más fácil de mover en la red y menos cansada para el brazo.",
                 f"Elle est plus légère que la moyenne des {fp} (poids médian {mg} g) : plus facile à manier au filet et moins fatigante pour le bras.")
    if diff >= 8:
        return L(f"È più pesante della media delle racchette {fp} (peso mediano {mg} g): più inerzia nei colpi, ma chiede un braccio allenato.",
                 f"It is heavier than the typical {fp} (median weight {mg} g): more inertia in the shot, but it needs a trained arm.",
                 f"Es más pesada que la media de las palas {fp} (peso mediano {mg} g): más inercia en el golpe, pero pide un brazo entrenado.",
                 f"Elle est plus lourde que la moyenne des {fp} (poids médian {mg} g) : plus d'inertie dans la frappe, mais elle demande un bras entraîné.")
    return L(f"Il peso è in linea con le altre racchette {fp} (mediana {mg} g).", f"Its weight is in line with other {fp} (median {mg} g).",
             f"El peso está en línea con las demás palas {fp} (mediana {mg} g).", f"Son poids est dans la moyenne des {fp} (médiane {mg} g).")


def _prezzo_txt(r):
    if not r["prezzo"] or not r["livello"]:
        return ""
    pr = [x["prezzo"] for x in tutti().values() if x["prezzo"] and x["livello"] == r["livello"]]
    if len(pr) < 8:
        return ""
    med = statistics.median(pr)
    lv = S.LIVN(r["livello"]).lower()
    if r["prezzo"] >= med * 1.2:
        return L(f"Il listino ({euro(r['prezzo'])}) è sopra la mediana delle racchette di livello {lv} ({euro(med)}).",
                 f"The list price ({euro(r['prezzo'])}) is above the median for {lv} rackets ({euro(med)}).",
                 f"El precio de lista ({euro(r['prezzo'])}) está por encima de la mediana de las palas de nivel {lv} ({euro(med)}).",
                 f"Le prix public ({euro(r['prezzo'])}) est au-dessus de la médiane des raquettes de niveau {lv} ({euro(med)}).")
    if r["prezzo"] <= med * 0.8:
        return L(f"Il listino ({euro(r['prezzo'])}) è sotto la mediana delle racchette di livello {lv} ({euro(med)}).",
                 f"The list price ({euro(r['prezzo'])}) is below the median for {lv} rackets ({euro(med)}).",
                 f"El precio de lista ({euro(r['prezzo'])}) está por debajo de la mediana de las palas de nivel {lv} ({euro(med)}).",
                 f"Le prix public ({euro(r['prezzo'])}) est en dessous de la médiane des raquettes de niveau {lv} ({euro(med)}).")
    return ""


def _famiglia_txt(slug, r, sh):
    """Confronto con le altre racchette della stessa linea e marca nel database."""
    fam = [(s, x) for s, x in tutti().items() if s != slug and x["marca"] == r["marca"] and x["modello"] == r["modello"]]
    if not fam:
        return ""
    s2, o = sorted(fam, key=lambda z: -z[1]["anno"])[0]
    d = [round(a - b, 1) for a, b in zip(r["voci"], o["voci"])]
    i = max(range(5), key=lambda k: abs(d[k]))
    nome2 = f"{o['modello']} {o['anno']}"
    if abs(d[i]) < 0.3:
        return L(f"Rispetto alla {nome2} il profilo è quasi identico: indice {numero(o['indice'])} contro {numero(r['indice'])}.",
                 f"Compared with the {nome2} the profile is almost identical: index {numero(o['indice'])} versus {numero(r['indice'])}.",
                 f"Frente a la {nome2} el perfil es casi idéntico: índice {numero(o['indice'])} frente a {numero(r['indice'])}.",
                 f"Par rapport à la {nome2}, le profil est presque identique : indice {numero(o['indice'])} contre {numero(r['indice'])}.")
    piu = d[i] > 0
    nv = nella(i)
    return L(f"Rispetto alla {nome2} la differenza più netta è {nv}: {numero(r['voci'][i])} contro {numero(o['voci'][i])}" + (" a favore della " + sh if piu else "") + ".",
             f"Compared with the {nome2} the clearest difference is {nv}: {numero(r['voci'][i])} versus {numero(o['voci'][i])}" + (", in favour of the " + sh if piu else "") + ".",
             f"Frente a la {nome2} la diferencia más clara está {nv}: {numero(r['voci'][i])} frente a {numero(o['voci'][i])}" + (", a favor de la " + sh if piu else "") + ".",
             f"Par rapport à la {nome2}, l'écart le plus net porte {nv} : {numero(r['voci'][i])} contre {numero(o['voci'][i])}" + (", à l'avantage de la " + sh if piu else "") + ".")


def testo(slug, sh):
    """Paragrafo di analisi PadelMetrix per la scheda (vuoto se la racchetta non ha punteggio)."""
    r = tutti().get(slug)
    if not r:
        return ""
    fo = r["forma"]
    n = len(pari(fo))
    fp = forme_pl(fo)
    v = r["voci"]
    pc = [percentile(fo, i, v[i]) for i in range(5)]
    best = max(range(5), key=lambda i: pc[i])
    worst = min(range(5), key=lambda i: pc[i])
    pb, pw = pc[best], pc[worst]
    if r["tipo"] == "combinato":
        t = r["test"]
        tv = round(sum(t["voci"]) / 5, 1)
        apre = L(f"Il punteggio PadelMetrix della {sh} è {numero(r['indice'])}/10: combina il test di {t['fonte']} (media {numero(tv)}) con la nostra stima dai dati tecnici.",
                 f"The {sh} has a PadelMetrix score of {numero(r['indice'])}/10, combining the {t['fonte']} test (average {numero(tv)}) with our estimate from the specs.",
                 f"La puntuación PadelMetrix de la {sh} es {numero(r['indice'])}/10: combina la prueba de {t['fonte']} (media {numero(tv)}) con nuestra estimación por los datos técnicos.",
                 f"La note PadelMetrix de la {sh} est de {numero(r['indice'])}/10 : elle combine le test de {t['fonte']} (moyenne {numero(tv)}) et notre estimation à partir des caractéristiques.")
    else:
        apre = L(f"Non ci sono ancora test indipendenti della {sh}: dai dati tecnici stimiamo un punteggio PadelMetrix di {numero(r['indice'])}/10.",
                 f"There are no independent tests of the {sh} yet: from its specs we estimate a PadelMetrix score of {numero(r['indice'])}/10.",
                 f"Todavía no hay pruebas independientes de la {sh}: por sus datos técnicos estimamos una puntuación PadelMetrix de {numero(r['indice'])}/10.",
                 f"Il n'existe pas encore de test indépendant de la {sh} : d'après ses caractéristiques, nous estimons une note PadelMetrix de {numero(r['indice'])}/10.")

    def fascia(p, alto=None):
        if p >= .75:
            return L("tra le più alte", "among the highest", "entre las más altas", "parmi les plus élevées")
        if p >= .5:
            return L("sopra la media", "above average", "por encima de la media", "au-dessus de la moyenne")
        if p > .25:
            return L("sotto la media", "below average", "por debajo de la media", "en dessous de la moyenne")
        return L("tra le più basse", "among the lowest", "entre las más bajas", "parmi les plus faibles")
    vb, vw = voce_art(best), voce_art(worst)
    xb, xw = f"{numero(v[best])}, {fascia(pb)}", f"{numero(v[worst])}, {fascia(pw)}"
    if pw >= .5:  # nessun vero punto debole
        prof = L(f"Tra le {n} racchette {fp} del database spicca per {vb} ({xb}) e non ha veri punti deboli: anche la voce più bassa, {vw}, è sopra la media ({numero(v[worst])}).",
                 f"Among the {n} {fp} in our database it stands out for {vb} ({xb}) and has no real weak point: even its lowest criterion, {vw}, is above average ({numero(v[worst])}).",
                 f"Entre las {n} palas {fp} de la base de datos destaca por {vb} ({xb}) y no tiene un verdadero punto débil: incluso su criterio más bajo, {vw}, está por encima de la media ({numero(v[worst])}).",
                 f"Parmi les {n} {fp} de la base, elle se distingue par {vb} ({xb}) et n'a pas de vrai point faible : même son critère le plus bas, {vw}, est au-dessus de la moyenne ({numero(v[worst])}).")
    elif pb < .5:  # nessuna voce sopra la media
        prof = L(f"Tra le {n} racchette {fp} del database nessuna voce supera la media: la migliore è {vb} ({xb}), la più debole {vw} ({xw}).",
                 f"Among the {n} {fp} in our database none of its criteria is above average: the best is {vb} ({xb}), the weakest {vw} ({xw}).",
                 f"Entre las {n} palas {fp} de la base de datos ningún criterio supera la media: el mejor es {vb} ({xb}), el más débil {vw} ({xw}).",
                 f"Parmi les {n} {fp} de la base, aucun critère ne dépasse la moyenne : le meilleur est {vb} ({xb}), le plus faible {vw} ({xw}).")
    else:
        prof = L(f"Tra le {n} racchette {fp} del database il suo punto forte è {vb} ({xb}), quello debole è {vw} ({xw}).",
                 f"Among the {n} {fp} in our database, its strong point is {vb} ({xb}) and its weak point is {vw} ({xw}).",
                 f"Entre las {n} palas {fp} de la base de datos, su punto fuerte es {vb} ({xb}) y el débil es {vw} ({xw}).",
                 f"Parmi les {n} {fp} de la base, son point fort est {vb} ({xb}) et son point faible {vw} ({xw}).")
    parti = [apre, prof, _peso_txt(r), _famiglia_txt(slug, r, sh), _prezzo_txt(r)]
    out = " ".join(p for p in parti if p)
    return out


def dettaglio_test(d):
    """Le cinque voci di un test esterno in forma breve, nella lingua corrente."""
    t = PM.test_esterno(d)
    if not t:
        return None
    return " · ".join(f"{voce_min(i)} {numero(round(x, 1))}" for i, x in enumerate(t["voci"]))


def faq(slug, sh):
    r = tutti().get(slug)
    if not r:
        return None
    v = r["voci"]
    det = ", ".join(f"{voce_min(i)} {numero(x)}" for i, x in enumerate(v))
    q = L(f"Che punteggio ha la {sh}?", f"What score does the {sh} get?", f"¿Qué puntuación tiene la {sh}?", f"Quelle note obtient la {sh} ?")
    tipo = (L(" (stimato dai dati tecnici)", " (estimated from the specs)", " (estimado por los datos técnicos)", " (estimée à partir des caractéristiques)")
            if r["tipo"] == "stimato" else L(f" (test di {r['test']['fonte']} e dati tecnici)", f" ({r['test']['fonte']} test and specs)",
                                              f" (prueba de {r['test']['fonte']} y datos técnicos)", f" (test {r['test']['fonte']} et caractéristiques)"))
    a = L(f"Il punteggio PadelMetrix è {numero(r['indice'])}/10{tipo}: {det}.", f"Its PadelMetrix score is {numero(r['indice'])}/10{tipo}: {det}.",
          f"La puntuación PadelMetrix es {numero(r['indice'])}/10{tipo}: {det}.", f"Sa note PadelMetrix est de {numero(r['indice'])}/10{tipo} : {det}.")
    return q, a
