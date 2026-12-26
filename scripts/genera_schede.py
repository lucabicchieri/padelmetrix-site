#!/usr/bin/env python3
"""Genera le schede racchetta da data/racchette/*.json in it/racchette/, en/rackets/, es/palas/.

Uso:  python3 scripts/genera_schede.py
Ogni JSON contiene i dati tecnici e un blocco "pagina" con i testi editoriali in italiano;
le versioni inglese e spagnola passano dalla memoria di traduzione (scripts/traduci.py).
"""
import json
import re
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comune import racket_svg  # noqa: E402
import sito as S  # noqa: E402
from sito import (L, P, ALT, tr, e, carica, coppie, confronto_url, crumbs, pagina, SITO, FORMA, LIVN, STILEN,  # noqa: E402
                  loc, loc_html, numero, euro, data_txt, data_it_to_iso, LINGUE, set_lang)
import traduci as T  # noqa: E402
import analisi as A  # noqa: E402
import negozi as NG  # noqa: E402
_AF = pathlib.Path(__file__).resolve().parent.parent / "data" / "articoli.json"
ARTICOLI = json.loads(_AF.read_text(encoding="utf-8")) if _AF.exists() else []

ROOT = pathlib.Path(__file__).resolve().parent.parent

AMAZON = {"it": "www.amazon.it", "en": "www.amazon.com", "es": "www.amazon.es", "fr": "www.amazon.fr"}
# Tracking ID del Programma Affiliazione Amazon per paese (None = programma non ancora attivo)
AMAZON_TAG = {"it": "padelmetrix-21", "en": "padelmetrix-20", "es": "padelmetrix08-21", "fr": "padelmetrix03-21"}


def chips(items):
    return "".join(f"<span>{e(tr(c))}</span>" for c in items)


def li(items):
    return "".join(f"<li>{e(tr(x))}</li>" for x in items)


def bars(val):
    rows = []
    for r in val["voci"]:
        pct = round(r["valore"] / val["scala"] * 100)
        rows.append(
            f'<div class="bar"><span>{e(tr(r["nome"]))}</span><div class="track"><div class="fill" style="width:{pct}%"></div></div><span class="v">{numero(r["valore"])}</span></div>'
        )
    return f'''<div class="card">
<h2>{e(tr(val["titolo"]))}</h2>
<div class="bars">
{chr(10).join(rows)}
</div>
<p class="note">{loc_html(tr(val["nota_html"]))}</p>
</div>'''


def tratti(t):
    nota = re.sub(r"\s*Valutazioni indipendenti in arrivo.*$", "", t["nota_html"], flags=re.S)
    return f'''<div class="card">
<h2>{e(tr(t["titolo"]))}</h2>
<div class="chips">{chips(t["voci"])}</div>
<p class="note">{loc_html(tr(nota))}</p>
</div>'''


def store(s):
    cls = "btn lime" if s.get("amazon") else "btn"
    rel = "sponsored nofollow noopener" if s.get("amazon") else "nofollow noopener"
    u = s["url"]
    if s.get("amazon") and s.get("asin") and S.lang() == "it":
        u = "https://www.amazon.it/dp/" + s["asin"]
    if s.get("amazon"):
        u = u.replace("www.amazon.it", AMAZON[S.lang()])
        tag = AMAZON_TAG[S.lang()]
        if tag and "tag=" not in u:
            u += ("&" if "?" in u else "?") + "tag=" + tag
    return f'<div class="store"><div><strong>{e(s["nome"])}</strong><small>{e(tr(s["nota"]))}</small></div><a class="{cls}" href="{e(u)}" rel="{rel}" target="_blank">{e(tr(s["pulsante"]))}</a></div>'


def riga_prezzo(s):
    """Riga del confronto prezzi per un negozio della scheda (Amazon o rivenditore citato)."""
    html = store(s)
    pz = ""
    if s.get("amazon") and s.get("asin") and S.lang() == "it":  # prezzi Amazon disponibili solo per amazon.it
        pz = f'<span class="pz" data-amz="{e(s["asin"])}"></span>'
    else:
        pz = '<span class="pz pz-na">' + L("prezzo sul sito", "price on site", "precio en la web", "prix sur le site") + "</span>"
    html = html.replace('class="btn lime"', 'class="btn"')
    return html.replace('</small></div><a ', f'</small></div>{pz}<a ', 1)


def riga_negozio(k, n, u):
    """Riga di un negozio affiliato (CJ/Awin) con il prezzo dal catalogo."""
    bt = L("Vedi su ", "View on ", "Ver en ", "Voir sur ") + n["nome"]
    return (f'<div class="store"><div><strong>{e(n["nome"])}</strong><small>{e(n["nota"][S.lang()])}</small></div>'
            f'<span class="pz" data-neg="{e(k)}"></span>'
            f'<a class="btn" href="{e(u)}" rel="sponsored nofollow noopener" target="_blank">{e(bt)}</a></div>')


CONFRONTO_JS = ("<script>(function(){var b=document.getElementById('dove');if(!b||!window.fetch||!window.Promise)return;"
    "var slug=b.getAttribute('data-slug'),lg=document.documentElement.lang||'it',J=[];"
    "function fmt(v){try{return v.toLocaleString(lg,{style:'currency',currency:'EUR'})}catch(e){return v.toFixed(2)+' €'}}"
    "function get(u,h,f){J.push(fetch(u,{cache:'no-cache'}).then(function(r){return r.json()}).then(function(j){var t=Date.parse(j.aggiornato||'');if(!t||Date.now()-t>h*36e5)return;f(j)}).catch(function(){}))}"
    "if(b.querySelector('[data-amz]'))get('/amazon/immagini.json',24,function(j){[].forEach.call(b.querySelectorAll('[data-amz]'),function(el){var x=(j.prodotti||{})[el.getAttribute('data-amz')];if(x&&x.euro)el.setAttribute('data-euro',x.euro)})});"
    "if(b.querySelector('[data-neg]'))get('/negozi/prezzi.json',48,function(j){var p=(j.prodotti||{})[slug]||{};[].forEach.call(b.querySelectorAll('[data-neg]'),function(el){var x=p[el.getAttribute('data-neg')];if(x&&x.euro)el.setAttribute('data-euro',x.euro)})});"
    "Promise.all(J).then(function(){var box=b.querySelector('.stores'),rows=[].slice.call(box.querySelectorAll('.store')),min=null;"
    "rows.forEach(function(r){var el=r.querySelector('[data-euro]');r._e=el?+el.getAttribute('data-euro'):Infinity;if(el)el.textContent=fmt(r._e);if(el&&(min===null||r._e<min))min=r._e});"
    "rows.sort(function(a,c){return a._e-c._e});rows.forEach(function(r){box.appendChild(r)});"
    "if(min!==null){var n=rows.filter(function(r){return r._e<Infinity}).length;if(n>1){var t=rows[0].querySelector('.pz');t.classList.add('best');var a=rows[0].querySelector('a.btn');if(a)a.classList.add('lime');t.insertAdjacentHTML('beforeend','<em>PLACEHOLDER_BEST</em>')}"
    "var m=document.querySelector('[data-pzmin]');if(m)m.innerHTML='<small>" + "PLACEHOLDER_DA" + "</small> <b>'+fmt(min)+'</b>'}})})();</script>")


NON_TRADURRE = ("Marca", "Modello", "Giocatore", "Linea")


def specs(items):
    return "\n".join(f"<div><dt>{e(tr(k))}</dt><dd>{e((tr(v) if k == "Giocatore" and str(v).endswith(" (ispirata)") else v) if k in NON_TRADURRE else tr(v))}</dd></div>" for k, v in items)


def generata(sintesi):
    """True se la sintesi è quella automatica del lotto (testo della fonte ripetuto + 'recensioni ancora poche')."""
    return sintesi.startswith(("Per Padelful ottiene", "Le recensioni indipendenti di questo modello sono ancora poche"))


def rev_rows(items, d=None):
    out = []
    det = A.dettaglio_test(d) if d else None
    gen = d is not None and generata(d["pagina"]["sintesi"])
    for r in items:
        sint = e(tr(r["sintesi"]))
        dett = e(tr(r.get("voto_dettaglio", "")))
        if gen and det and r["fonte"] in d["pagina"].get("valutazioni", {}).get("titolo", ""):
            sint = L("Valori del test: ", "Test values: ", "Valores de la prueba: ", "Valeurs du test : ") + e(det) + "."
        out.append(
            f'<tr><td><a href="{e(r["url"])}" rel="nofollow noopener" target="_blank">{e(r["fonte"])}</a></td><td>{e(tr(r["voto"]))}<br><small>{dett}</small></td><td>{sint}</td></tr>'
        )
    return "\n".join(out)


def sim_cards(items):
    import indice
    out = []
    items = sorted(items, key=lambda s: 0 if s["url"].startswith("http") or indice.indicizzabile(loc(s["url"])) else 1)
    for s in items:
        u = loc(s["url"]) if not s["url"].startswith("http") else s["url"]
        if u.startswith("/it/") and S.lang() == "it":
            pass
        ext = u.startswith("http")
        attrs = ' rel="nofollow noopener" target="_blank"' if ext else ""
        out.append(
            f'<a href="{e(u)}"{attrs}><small>{e(tr(s["sopra"]))}</small><b>{e(s["nome"])}</b><small>{e(tr(s["testo"]))}</small></a>'
        )
    return "\n".join(out)


def short_of(d):
    return f"{d['modello']} {d['anno']}"


def art(sh):
    """Articolo davanti al nome della racchetta."""
    return L(f"la {sh}", f"the {sh}", f"la {sh}", f"la {sh}")


def faq(d, n, db):
    """Domande frequenti costruite solo dai dati della scheda."""
    sh = short_of(d)
    qa = []
    if n["peso"]:
        b = n["bilanciamento"].split(" (")[0] if isinstance(n.get("bilanciamento"), str) else None
        bil = (L(f" con bilanciamento {b}", f" with {tr(b)} balance", f" con balance {tr(b)}", f" avec un équilibre {tr(b)}") if b else "")
        qa.append((L(f"Quanto pesa la {sh}?", f"How much does the {sh} weigh?", f"¿Cuánto pesa la {sh}?", f"Combien pèse la {sh} ?"),
                   L(f"La {d['marca']} {sh} pesa {n['peso']}{bil}, secondo i dati dichiarati.",
                     f"The {d['marca']} {sh} weighs {n['peso']}{bil}, according to the declared specs.",
                     f"La {d['marca']} {sh} pesa {n['peso']}{bil}, según los datos declarados.", f"La {d['marca']} {sh} pèse {n['peso']}{bil}, selon les données déclarées.")))
    if n["livello"]:
        lv = LIVN(n["livello"]).lower()
        st = STILEN(n["stile"]).lower() if n["stile"] else None
        qa.append((L(f"Per che livello è la {sh}?", f"What level is the {sh} for?", f"¿Para qué nivel es la {sh}?", f"Pour quel niveau est la {sh} ?"),
                   L(f"È pensata per un livello {lv}.", f"It is designed for {lv} players.", f"Está pensada para un nivel {lv}.", f"Elle est pensée pour un niveau {lv}.")
                   + ((L(f" Stile di gioco: {st}.", f" Playing style: {st}.", f" Estilo de juego: {st}.", f" Style de jeu : {st}.")) if st else "")))
    if n["forma"]:
        spieg = {"diamante": L("Le racchette a diamante concentrano il peso in testa: più potenza nello smash, meno tolleranza in difesa.",
                               "Diamond rackets concentrate the weight in the head: more power on the smash, less forgiveness in defence.",
                               "Las palas diamante concentran el peso en la cabeza: más potencia en el remate, menos tolerancia en defensa.", "Les raquettes diamant concentrent le poids dans la tête : plus de puissance au smash, moins de tolérance en défense."),
                 "rotonda": L("Le racchette rotonde hanno lo sweet spot al centro e il peso verso il manico: più controllo e maneggevolezza.",
                              "Round rackets have the sweet spot in the centre and the weight towards the handle: more control and maneuverability.",
                              "Las palas redondas tienen el punto dulce en el centro y el peso hacia el mango: más control y manejabilidad.", "Les raquettes rondes ont le sweet spot au centre et le poids vers le manche : plus de contrôle et de maniabilité."),
                 "goccia": L("La forma a goccia sta a metà tra rotonda e diamante: un compromesso tra controllo e potenza.",
                             "The teardrop shape sits between round and diamond: a compromise between control and power.",
                             "La forma de lágrima está a medio camino entre redonda y diamante: un compromiso entre control y potencia.", "La forme goutte d'eau se situe entre la ronde et la diamant : un compromis entre contrôle et puissance."),
                 "ibrida": L("La forma ibrida combina caratteristiche di goccia e diamante, per un gioco versatile.",
                             "The hybrid shape combines features of teardrop and diamond, for versatile play.",
                             "La forma híbrida combina características de lágrima y diamante, para un juego versátil.", "La forme hybride combine des caractéristiques de la goutte d'eau et de la diamant, pour un jeu polyvalent.")}[n["forma"]]
        fo = FORMA(n["forma"]).lower()
        qa.append((L(f"Che forma ha la {sh}?", f"What shape is the {sh}?", f"¿Qué forma tiene la {sh}?", f"Quelle forme a la {sh} ?"),
                   L(f"Ha forma {fo}. ", f"It has a {fo} shape. ", f"Tiene forma {fo}. ", f"Elle a une forme {fo}. ") + spieg))
    altre = [o for o in db if o["marca"] == n["marca"] and o["modello"] == n["modello"] and o["anno"] != n["anno"]]
    if altre:
        o = sorted(altre, key=lambda x: -x["anno"])[0]
        txt = differenze(n, o)
        qa.append((L(f"Che differenza c'è tra la {sh} e la {o['modello']} {o['anno']}?",
                     f"What is the difference between the {sh} and the {o['modello']} {o['anno']}?",
                     f"¿Qué diferencia hay entre la {sh} y la {o['modello']} {o['anno']}?", f"Quelle différence entre la {sh} et la {o['modello']} {o['anno']} ?"),
                   txt + L(" Le trovi una sotto l'altra in questa pagina.", " You will find both on this page.", " Encontrarás las dos en esta página.", " Vous trouverez les deux sur cette page.")))
    fq = A.faq(d["slug"], sh)
    if fq:
        qa.insert(min(2, len(qa)), fq)
    if n["prezzo"]:
        pr = euro(n["prezzo"])
        qa.append((L(f"Quanto costa la {sh}?", f"How much does the {sh} cost?", f"¿Cuánto cuesta la {sh}?", f"Combien coûte la {sh} ?"),
                   L(f"Il prezzo di listino indicativo è {pr}; nei negozi online si trova spesso scontata.",
                     f"The indicative list price is {pr}; online shops often sell it at a discount.",
                     f"El precio de lista orientativo es {pr}; en las tiendas online suele encontrarse rebajada.", f"Le prix public indicatif est de {pr} ; les boutiques en ligne la proposent souvent en promotion.")))
    return qa[:6]


def differenze(n, o):
    """Frase con le differenze dichiarate tra due anni dello stesso modello."""
    diffs = []
    for k, lab in (("peso", L("peso", "weight", "peso", "poids")), ("forma", L("forma", "shape", "forma", "forme")),
                   ("superficie", L("superficie", "face", "cara", "surface")), ("nucleo", L("nucleo", "core", "núcleo", "noyau"))):
        a, b = n.get(k), o.get(k)
        if a and b and str(a).lower() != str(b).lower():
            if k == "forma":
                a, b = FORMA(a), FORMA(b)
            else:
                a, b = tr(a), tr(b)
            diffs.append(L(f"{lab} {b} nella {o['anno']} contro {a} nella {n['anno']}",
                           f"{lab} {b} on the {o['anno']} versus {a} on the {n['anno']}",
                           f"{lab} {b} en la {o['anno']} frente a {a} en la {n['anno']}", f"{lab} {b} sur la {o['anno']} contre {a} sur la {n['anno']}"))
    if diffs:
        return L("Differenze dichiarate: ", "Declared differences: ", "Diferencias declaradas: ", "Différences déclarées : ") + "; ".join(diffs) + "."
    return L("Sulla carta i dati che abbiamo coincidono; le differenze sono nei dettagli costruttivi e nel design.",
             "On paper the data we have are the same; the differences are in construction details and design.",
             "Sobre el papel los datos que tenemos coinciden; las diferencias están en los detalles de construcción y en el diseño.",
             "Sur le papier, les données dont nous disposons sont identiques ; les différences tiennent aux détails de construction et au design.")


def versioni(n, db):
    """Sezione con gli anni precedenti dello stesso modello (pagina unica per modello)."""
    membri = S.modelli().get(n["slug"])
    if not membri:
        return "", []
    per = {x["slug"]: x for x in db}
    vecchi = [per[m] for m in membri[1:] if m in per]
    blocchi = []
    for o in vecchi:
        od, op = o["d"], o["d"]["pagina"]
        sho = short_of(od)
        r = A.tutti().get(o["slug"])
        pm = ""
        if r:
            pm = (f'<p><b>{L("Punteggio PadelMetrix", "PadelMetrix score", "Puntuación PadelMetrix", "Note PadelMetrix")}: {numero(r["indice"])}/10</b> · '
                  + " · ".join(f"{A.voce_min(i)} {numero(v)}" for i, v in enumerate(r["voci"]))
                  + (f' ({L("stimato", "estimated", "estimado", "estimé")})' if r["tipo"] == "stimato" else "") + "</p>")
        negozi = [x for x in op.get("negozi", []) if isinstance(x, dict) and x.get("amazon")]
        blocchi.append(f'''<div class="card" id="v{o["anno"]}" style="margin-top:14px">
<h3 style="font-size:19px">{e(op["titolo"])}</h3>
<p>{e(in_breve(od, o))} {e(differenze(n, o))}</p>
{pm}
<dl class="specs">
{specs(op["specifiche"])}
</dl>
{"<div class='stores'>" + chr(10).join(store(x) for x in negozi) + "</div>" if negozi else ""}
</div>''')
    sh = short_of(n["d"])
    anni = ", ".join(str(o["anno"]) for o in vecchi)
    intro = L(f"Questa pagina riunisce tutte le versioni della {n['modello']}: sopra la {n['anno']}, qui sotto la {anni} con dati, punteggio e differenze.",
              f"This page brings together every version of the {n['modello']}: the {n['anno']} above, the {anni} below with specs, score and differences.",
              f"Esta página reúne todas las versiones de la {n['modello']}: arriba la {n['anno']}, aquí abajo la {anni} con datos, puntuación y diferencias.",
              f"Cette page réunit toutes les versions de la {n['modello']} : la {n['anno']} au-dessus, la {anni} ci-dessous avec caractéristiques, note et différences.")
    tit = L(f"{n['modello']}: le versioni precedenti", f"{n['modello']}: previous versions", f"{n['modello']}: versiones anteriores", f"{n['modello']} : versions précédentes")
    return (f'<section class="block" id="confronto"><h2>{e(tit)}</h2><p>{e(intro)}</p>' + "".join(blocchi) + "</section>"), vecchi


def novita_2027(n, db):
    """Link interni verso le schede 2027 (stesso marchio, oppure altri marchi se il marchio non ne ha),
    a rotazione: così ogni scheda 2027 riceve link anche dalle pagine più vecchie già indicizzate."""
    import zlib
    import indice
    tutte = [x for x in db if str(x["anno"]) == "2027" and x["slug"] != n["slug"] and not S.assorbita(x["slug"])]
    stesse = [x for x in tutte if x["marca_slug"] == n["marca_slug"]]
    lista = stesse or tutte
    if not lista:
        return ""
    lista.sort(key=lambda x: (0 if indice.indicizzabile(P("racchette", x["slug"])) else 1, x["slug"]))
    k = min(8, len(lista))
    i0 = zlib.crc32(n["slug"].encode()) % len(lista)
    scelte = [lista[(i0 + j) % len(lista)] for j in range(k)] if len(lista) > k else lista
    if stesse:
        tit = (L(f"Altre novità 2027 {n['marca']}", f"More {n['marca']} 2027 rackets", f"Más novedades 2027 de {n['marca']}", f"Autres nouveautés 2027 {n['marca']}")
               if str(n["anno"]) == "2027" else
               L(f"Le novità 2027 {n['marca']}", f"The new {n['marca']} 2027 rackets", f"Las novedades 2027 de {n['marca']}", f"Les nouveautés 2027 {n['marca']}"))
    else:
        tit = L("Le novità 2027 degli altri marchi", "New 2027 rackets from other brands", "Novedades 2027 de otras marcas", "Nouveautés 2027 des autres marques")
    card = []
    for x in scelte:
        sopra = " · ".join(v for v in ((FORMA(x["forma"]) if x.get("forma") else ""), x.get("peso") or "") if v)
        card.append(f'<a href="{P("racchette", x["slug"])}"><small>{e(x["marca"])}</small><b>{e(x["nome"])}</b><small>{e(sopra)}</small></a>')
    tutte_lk = L("Tutte le novità 2027 per marca", "All 2027 rackets by brand", "Todas las novedades 2027 por marca", "Toutes les nouveautés 2027 par marque")
    return (f'<section class="block" id="novita-2027"><h2>{e(tit)}</h2><div class="sim">' + "\n".join(card) + "</div>"
            f'<p class="note"><a href="{S.url_novita_2027()}">{e(tutte_lk)}</a></p></section>')


def frase_liv(k):
    return {"principiante": L("per chi inizia", "for beginners", "para quien empieza", "pour débutants"),
            "principiante-intermedio": L("per principianti e intermedi", "for beginners and intermediates", "para principiantes e intermedios", "pour débutants et intermédiaires"),
            "intermedio": L("per giocatori intermedi", "for intermediate players", "para jugadores intermedios", "pour joueurs intermédiaires"),
            "intermedio-avanzato": L("per intermedi e avanzati", "for intermediate and advanced players", "para intermedios y avanzados", "pour joueurs intermédiaires et confirmés"),
            "avanzato": L("per giocatori avanzati", "for advanced players", "para jugadores avanzados", "pour joueurs confirmés"),
            "professionale": L("per giocatori avanzati e agonisti", "for advanced and competitive players", "para jugadores avanzados y de competición", "pour joueurs confirmés et compétiteurs")}[k]


def in_breve(d, n):
    """Risposta in una frase: cosa è questa racchetta, con i dati che abbiamo."""
    l = S.lang()
    junior = n["categoria"] == "junior"
    stile = {"offensivo": L("d'attacco", "attacking", "de ataque", "d'attaque"), "controllo": L("di controllo", "control", "de control", "de contrôle"),
             "polivalente": L("polivalente", "all-round", "polivalente", "polyvalente")}.get(n["stile"])
    if l == "it":
        tipo = "racchetta junior" if junior else "racchetta"
        if n["forma"]:
            tipo += " " + {"diamante": "a diamante", "rotonda": "rotonda", "goccia": "a goccia", "ibrida": "ibrida"}[n["forma"]]
        if stile:
            tipo += " " + stile
        t = f"La {d['pagina']['titolo']} è una {tipo}"
        if n["peso"]:
            t += f" da {n['peso']}"
    elif l == "en":
        bits = [stile] if stile else []
        if n["forma"]:
            bits.append(FORMA(n["forma"]).lower())
        bits.append("junior racket" if junior else "racket")
        tipo = " ".join(bits)
        if n["peso"]:
            tipo = f"{n['peso']} " + tipo
        art_ = "an" if tipo[0] in "aeiou" else "a"
        t = f"The {d['pagina']['titolo']} is {art_} {tipo}"
    elif l == "fr":
        tipo = "raquette junior" if junior else "raquette"
        if n["forma"]:
            tipo += " " + {"diamante": "diamant", "rotonda": "ronde", "goccia": "en goutte d'eau", "ibrida": "hybride"}[n["forma"]]
        if stile:
            tipo += " " + stile
        t = f"La {d['pagina']['titolo']} est une {tipo}"
        if n["peso"]:
            t += f" de {n['peso']}"
    else:
        tipo = "pala junior" if junior else "pala"
        if n["forma"]:
            tipo += " " + {"diamante": "diamante", "rotonda": "redonda", "goccia": "de lágrima", "ibrida": "híbrida"}[n["forma"]]
        if stile:
            tipo += " " + stile
        t = f"La {d['pagina']['titolo']} es una {tipo}"
        if n["peso"]:
            t += f" de {n['peso']}"
    if n["livello"]:
        t += f" {frase_liv(n['livello'])}"
    if n["giocatore"] and "ispirata" not in n["giocatore"]:
        t += L(f", firmata da {n['giocatore']}", f", signed by {n['giocatore']}", f", firmada por {n['giocatore']}", f", signée par {n['giocatore']}")
    return t + "."


# Descrizioni Google scritte a mano per le schede con molte impressioni e pochi clic
META_SU_MISURA = {
    "adidas-metalbone-2027": {
        "it": "Adidas Metalbone 2027 di Ale Galán da 304,85 € (listino 390 €): punteggio, pro e contro, confronto con la 2026 e la Red e dove comprarla.",
        "en": "Adidas Metalbone 2027 by Ale Galán from €304.85 (list price €390): score, pros and cons, comparison with the 2026 and the Red, and where to buy it.",
        "es": "Adidas Metalbone 2027 de Ale Galán desde 304,85 € (PVP 390 €): puntuación, pros y contras, comparativa con la 2026 y la Red y dónde comprarla.",
        "fr": "Adidas Metalbone 2027 d'Ale Galán dès 304,85 € (prix public 390 €) : note, points forts et faibles, comparatif avec la 2026 et la Red, où l'acheter.",
    },
}
# Title scritti a mano (max ~65 caratteri prima di " | PadelMetrix")
TITOLO_SU_MISURA = {
    "adidas-metalbone-2027": {
        "it": "Metalbone 2027: recensione, prezzo migliore e confronto con la Red",
        "en": "Metalbone 2027: review, best price and comparison with the Red",
        "es": "Metalbone 2027: análisis, mejor precio y comparativa con la Red",
        "fr": "Metalbone 2027 : test, meilleur prix et comparatif avec la Red",
    },
}
# Note in testa alla scheda, scritte a mano (4 lingue)
NOTA_SU_MISURA = {
    "joma-slam-pro-iconic-2026": (
        "Joma ha riconfermato la Slam Pro Iconic anche per la collezione 2027, con le stesse caratteristiche: non esiste una versione 2027 diversa. Sulla forma le fonti non concordano: il sito Joma la indica come diamante, negozi e recensioni come goccia.",
        "Joma has kept the Slam Pro Iconic in its 2027 collection with the same specs: there is no different 2027 version. Sources disagree on the shape: Joma's website calls it a diamond, shops and reviews a teardrop.",
        "Joma ha mantenido la Slam Pro Iconic en la colección 2027 con las mismas características: no existe una versión 2027 distinta. Sobre la forma las fuentes no coinciden: la web de Joma la indica como diamante, tiendas y análisis como lágrima.",
        "Joma a reconduit la Slam Pro Iconic dans sa collection 2027 avec les mêmes caractéristiques : il n'existe pas de version 2027 différente. Les sources divergent sur la forme : le site Joma l'indique en diamant, les magasins et les tests en goutte d'eau."),
    "joma-tournament-pro-iconic-2026": (
        "Joma ha riconfermato la Tournament Pro Iconic anche per la collezione 2027, con le stesse caratteristiche: non esiste una versione 2027 diversa.",
        "Joma has kept the Tournament Pro Iconic in its 2027 collection with the same specs: there is no different 2027 version.",
        "Joma ha mantenido la Tournament Pro Iconic en la colección 2027 con las mismas características: no existe una versión 2027 distinta.",
        "Joma a reconduit la Tournament Pro Iconic dans sa collection 2027 avec les mêmes caractéristiques : il n'existe pas de version 2027 différente."),
}
# Pareri dei lettori che possiedono la racchetta (data/pareri_amici.json)
PARERI = json.loads((ROOT / "data" / "pareri_amici.json").read_text(encoding="utf-8")) if (ROOT / "data" / "pareri_amici.json").exists() else {}


def sez_pareri(slug, sh):
    voci = PARERI.get(slug)
    if not voci:
        return ""
    lang = S.lang()
    out = []
    for v in voci:
        testo = v["testo"].get(lang) or v["testo"]["it"]
        chi = e(v["nome"]) + (L(", la possiede", ", owns this racket", ", la tiene", ", la possède") if v.get("possiede") else "")
        trad = "" if lang == "it" else L("", " · translated from Italian", " · traducido del italiano", " · traduit de l'italien")
        out.append(f'<div class="card" style="margin:12px 0;border-left:4px solid #C6F432">'
                   f'<p style="margin:0;font-size:16px;font-style:italic">“{e(testo)}”</p>'
                   f'<p class="note" style="margin:10px 0 0"><b>{chi}</b> · {e(S.data_txt(v["data"]))}{trad}</p></div>')
    return (f'<section class="block" id="amici"><h2>{L("Il parere degli amici di PadelMetrix", "What PadelMetrix friends say", "La opinión de los amigos de PadelMetrix", "L’avis des amis de PadelMetrix")}</h2>'
            f'<p>{L(f"Giocatori che usano la {e(sh)} e ci hanno scritto cosa ne pensano. Sono opinioni personali, non test di laboratorio.", f"Players who use the {e(sh)} and told us what they think. These are personal opinions, not lab tests.", f"Jugadores que usan la {e(sh)} y nos han contado qué opinan. Son opiniones personales, no pruebas de laboratorio.", f"Des joueurs qui utilisent la {e(sh)} et nous ont dit ce qu’ils en pensent. Ce sont des avis personnels, pas des tests en laboratoire.")}</p>'
            + "".join(out)
            + f'<p class="note">{L("Hai questa racchetta? Scrivici la tua opinione a", "Do you own this racket? Send us your opinion at", "¿Tienes esta pala? Envíanos tu opinión a", "Vous avez cette raquette ? Envoyez-nous votre avis à")} <a href="mailto:info@padelmetrix.com">info@padelmetrix.com</a>.</p></section>')


VIDEO = json.loads((ROOT / "data" / "video_recensioni.json").read_text(encoding="utf-8")) if (ROOT / "data" / "video_recensioni.json").exists() else {}
_IDX = {"it": 0, "en": 1, "es": 2, "fr": 3}
_LINGUA_VIDEO = {"it": ("in italiano", "in Italian", "en italiano", "en italien"), "en": ("in inglese", "in English", "en inglés", "en anglais"),
                 "es": ("in spagnolo", "in Spanish", "en español", "en espagnol")}


def sez_video(slug, sh):
    voci = VIDEO.get(slug)
    if not voci:
        return ""
    i = _IDX.get(S.lang(), 0)
    out = []
    for v in voci:
        url = "https://www.youtube.com/watch?v=" + v["id"]
        info = " · ".join(x for x in (v.get("durata"), _LINGUA_VIDEO.get(v.get("lingua"), ("",) * 4)[i],
                                      S.data_txt(v["data"]) if v.get("data") else "") if x)
        out.append(f'<li style="margin:0 0 10px"><a href="{url}" target="_blank" rel="noopener"><b>{e(v["autore"])}</b></a>: {e(v["tema"][i])}'
                   f' <span class="note">({e(info)}, YouTube)</span></li>')
    return (f'<section class="block" id="video"><h2>{L("Video recensioni", "Video reviews", "Vídeos y reseñas", "Vidéos et avis")}</h2>'
            f'<p>{L(f"Chi vuole vedere la {e(sh)} in campo può guardare queste prove video di recensori indipendenti. I link portano a YouTube; PadelMetrix non è collegato agli autori.", f"To see the {e(sh)} on court, watch these video tests by independent reviewers. The links open YouTube; PadelMetrix is not affiliated with the authors.", f"Para ver la {e(sh)} en pista, mira estas pruebas en vídeo de reseñadores independientes. Los enlaces llevan a YouTube; PadelMetrix no tiene relación con los autores.", f"Pour voir la {e(sh)} sur le terrain, regardez ces tests vidéo de testeurs indépendants. Les liens ouvrent YouTube ; PadelMetrix n’est pas lié aux auteurs.")}</p>'
            f'<ul style="padding-left:20px">{"".join(out)}</ul></section>')


# Schede con il riquadro "confronto con l'anno prima + trova la tua racchetta" in testa
LINK_CONFRONTO = {"adidas-metalbone-2027"}


def render(d, n, db, pair_set):
    p = d["pagina"]
    slug = d["slug"]
    nome_completo = p["titolo"]
    sh = short_of(d)
    path = P("racchette", slug)
    alt = ALT("racchette", slug)
    title = L(f"{nome_completo}: scheda tecnica, opinioni e prezzo", f"{nome_completo}: specs, reviews and price", f"{nome_completo}: ficha técnica, opiniones y precio", f"{nome_completo} : fiche technique, avis et prix")
    # Titolo con i dati che si cercano (peso e forma): più clic dai risultati di Google
    _pz, _fo = (n.get("peso") or "").split(" (")[0], (FORMA(d.get("forma")) or "").lower()
    if _pz and _fo:
        t2 = L(f"{nome_completo}: {_fo} da {_pz}, scheda e prezzo", f"{nome_completo}: {_pz} {_fo} racket, specs & price",
               f"{nome_completo}: pala {_fo} de {_pz}, ficha y precio", f"{nome_completo} : {_pz}, forme {_fo}, fiche et prix")
        if len(t2) <= 70:
            title = t2
    if len(title) > 70:
        title = L(f"{nome_completo}: scheda e opinioni", f"{nome_completo}: specs and reviews", f"{nome_completo}: ficha y opiniones", f"{nome_completo} : fiche et avis")
    qa = faq(d, n, db)
    sez_versioni, vecchi = versioni(n, db)
    if vecchi:
        anni = L(" e ", " and ", " y ", " et ").join(str(o["anno"]) for o in vecchi)
        t3 = L(f"{nome_completo} e {anni}: scheda, differenze e prezzo", f"{nome_completo} and {anni}: specs, differences, price",
               f"{nome_completo} y {anni}: ficha, diferencias y precio", f"{nome_completo} et {anni} : fiche, différences et prix")
        if len(t3) <= 72:
            title = t3
    cr_html, cr_ld = crumbs([S.home_crumb(), (L("Racchette", "Rackets", "Palas", "Raquettes"), P("racchette")), (d["marca"], P("marche", n["marca_slug"])), (p["breadcrumb"], None)])
    breve = in_breve(d, n)
    # Niente @type Product: Google lo valida come snippet prodotto e chiede offers/review/aggregateRating,
    # che non abbiamo (prezzi solo lato client e mai più vecchi di 24 ore, punteggio stimato e non una recensione).
    prod = {"@type": "Thing", "name": nome_completo, "description": p["meta_description"] if S.lang() == "it" else breve,
            "url": SITO + path, "image": [f"{SITO}/og/q/{d['slug']}.jpg", f"{SITO}/og/r/{d['slug']}.jpg"]}
    iso = d.get("aggiornato", "2026-10-24")
    agg = data_txt(data_it_to_iso(p["aggiornata"]))
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": SITO + path,
               "dateModified": iso, "inLanguage": S.lang(), "about": prod,
               "author": S.autore(), "publisher": S.editore()}
    ld = [webpage, cr_ld]
    if qa:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    avviso = f'<div class="card avviso">{loc_html(tr(p["avviso_html"]))}</div>' if p.get("avviso_html") else ""
    arts = [a for a in ARTICOLI if d["slug"] in a["racchette"] and S.lang() in a["url"]]
    leggi = (f'<div class="card"><h3 style="font-size:17px">{L("Leggi anche", "Read next", "Lee también", "À lire aussi")}</h3><ul class="clean">'
             + "".join(f'<li><a href="{a["url"][S.lang()]}">{e(a["titolo"][S.lang()])}</a></li>' for a in arts) + "</ul></div>") if arts else ""
    blocco_val = A.card(slug, sh) or (bars(p["valutazioni"]) if p.get("valutazioni") else tratti(p["tratti"]))
    recensioni = ""
    if p.get("recensioni"):
        recensioni = f"""<div class="tablebox">
<table class="rev">
<thead><tr><th>{L("Fonte", "Source", "Fuente", "Source")}</th><th>{L("Valutazione", "Rating", "Valoración", "Note")}</th><th>{L("In sintesi", "In short", "En resumen", "En bref")}</th></tr></thead>
<tbody>
{rev_rows(p["recensioni"], d)}
</tbody>
</table>
</div>"""
    per = {x["slug"]: x for x in db}
    mie = [(a if b == slug else b) for a, b in pair_set if slug in (a, b)]
    # Prima i confronti che restano indicizzati; nell'elenco solo quelli (al massimo 3 degli altri se non ce n'è nessuno)
    import indice
    buoni = [o for o in mie if indice.indicizzabile(confronto_url(slug, o))]
    mie = buoni + [o for o in mie if o not in buoni][: 0 if buoni else 3]
    if mie:
        primo = mie[0]
        conf_btn = f'<a class="btn out" href="{confronto_url(slug, primo)}">{L("Confronta con", "Compare with", "Comparar con", "Comparer avec")} {e(per[primo]["nome"])}</a>'
        conf_list = "".join(f'<li><a href="{confronto_url(slug, o)}">{e(sh)} vs {e(per[o]["nome"])}</a></li>' for o in mie)
        conf_sec = f'<div class="card"><h3 style="font-size:17px">{L("Confronti con la", "Comparisons with the", "Comparaciones con la", "Comparaisons avec la")} {e(sh)}</h3><ul class="clean">{conf_list}</ul></div>'
    else:
        conf_btn = f'<a class="btn out" href="{P("confronta")}">{L("Confronta con un'altra racchetta", "Compare with another racket", "Comparar con otra pala", "Comparer avec une autre raquette")}</a>'
        conf_sec = ""
    faq_html = ""
    if qa:
        faq_html = f'<section class="block faq"><h2>{L("Domande frequenti sulla", "Frequently asked questions about the", "Preguntas frecuentes sobre la", "Questions fréquentes sur la")} ' + e(sh) + "</h2>" + "".join(
            f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qa) + "</section>"
    nota_aff = L("I link verso i negozi possono essere link di affiliazione: se acquisti, PadelMetrix può ricevere una commissione senza costi per te.",
                 "Links to shops may be affiliate links: if you buy, PadelMetrix may receive a commission at no cost to you.",
                 "Los enlaces a las tiendas pueden ser enlaces de afiliado: si compras, PadelMetrix puede recibir una comisión sin coste para ti.", "Les liens vers les boutiques peuvent être des liens d'affiliation : si vous achetez, PadelMetrix peut toucher une commission sans frais pour vous.")
    asin = next((x.get("asin") for x in p["negozi"] if isinstance(x, dict) and x.get("amazon") and x.get("asin")), None)
    foto_attr = f' data-asin="{e(asin)}" data-alt="{e(nome_completo)}"' if asin else ""
    primo_neg = next((x for x in p["negozi"] if isinstance(x, dict) and x.get("amazon")), None) or next((x for x in p["negozi"] if isinstance(x, dict)), None)
    if primo_neg:
        bb_js = ('<script>(function(){var b=document.getElementById("buybar"),d=document.getElementById("dove");if(!b||!d||!window.IntersectionObserver)return;'
                 'new IntersectionObserver(function(e){b.classList.toggle("off",e[0].isIntersecting)}).observe(d)})();</script>')
        bb_btn = f'<a class="btn lime" href="#dove">{L("Confronta prezzi", "Compare prices", "Comparar precios", "Comparer les prix")}</a>'
        buybar = (f'<div class="buybar" id="buybar"><div class="bb-t"><b class="bb-n">{e(sh)}</b><span class="bb-pz" data-pzmin></span></div>{bb_btn}</div>'
                  + bb_js + CONFRONTO_JS.replace("PLACEHOLDER_DA", L("da", "from", "desde", "dès"))
                  .replace("PLACEHOLDER_BEST", L("il più basso", "lowest", "el más bajo", "le moins cher")))
    else:
        buybar = ""
    tatto_row = ""
    if n.get("tatto") and not any(str(k).lower() in ("tatto", "sensazione") for k, _ in p["specifiche"]):
        stima = L(" (stimato dalla gomma)", " (estimated from the core)", " (estimado por la goma)", " (estimé d'après la gomme)") if n.get("tatto_stima") else ""
        tatto_row = f'\n<div><dt>{L("Tatto", "Feel", "Tacto", "Toucher")}</dt><dd>{e(S.TATTI()[n["tatto"]] + stima)}</dd></div>'
    nota_versioni = ""
    if slug in NOTA_SU_MISURA:
        nota_versioni += f'<div class="card avviso"><p>{e(L(*NOTA_SU_MISURA[slug]))}</p></div>'
    if vecchi:
        lk = ", ".join(f'<a href="#v{o["anno"]}">{e(short_of(o["d"]))}</a>' for o in vecchi)
        nota_versioni = f'<p class="note" style="margin:0">{L("In questa pagina anche", "Also on this page", "En esta página también", "Aussi sur cette page")}: {lk}</p>'
        if slug in LINK_CONFRONTO:
            v0 = vecchi[0]
            nota_versioni += (f'<div class="card" style="margin:12px 0;padding:14px 18px"><p style="margin:0">'
                              f'<a href="#v{v0["anno"]}"><b>{L("Confronto", "Compare", "Comparativa", "Comparatif")} {e(short_of(d))} vs {v0["anno"]}</b></a>: '
                              + L("cosa cambia e quale conviene", "what changed and which to buy", "qué cambia y cuál conviene", "ce qui change et laquelle choisir")
                              + f' · <a href="{P("selettore")}"><b>{L("Trova la tua racchetta", "Find your racket", "Encuentra tu pala", "Trouvez votre raquette")}</b></a> '
                              + L("in 2 minuti", "in 2 minutes", "en 2 minutos", "en 2 minutes") + '</p></div>')
    sintesi_txt = tr(p["sintesi"])
    if generata(p["sintesi"]):
        sintesi_txt = A.testo(slug, sh) or sintesi_txt
    contro = [x for x in p["contro"] if x != "Recensioni indipendenti ancora poche"] or p["contro"]
    corpo = f"""{cr_html}

<div class="top">
<div class="photo"{foto_attr}><img class="illq" src="/og/q/{d["slug"]}.jpg" srcset="/og/q6/{d["slug"]}.webp 600w, /og/q/{d["slug"]}.jpg 1200w" sizes="(max-width: 760px) 240px, 540px" width="1200" height="1200" fetchpriority="high" alt="{e(nome_completo)}: {e(L("racchetta da padel, forma", "padel racket, shape", "pala de pádel, forma", "raquette de padel, forme"))} {e(FORMA(d.get("forma", "goccia")).lower())}"></div>
<div class="info">
<div>
<div class="eyebrow">{e(tr(p["eyebrow"]))}</div>
<h1>{e(nome_completo)}</h1>
<p class="note" style="margin-top:6px">{L("Aggiornata il", "Updated on", "Actualizada el", "Mis à jour le")} {e(agg)} · {L("dati con fonti citate", "data with cited sources", "datos con fuentes citadas", "données avec sources citées")} · <a href="{P("chi-siamo")}">{L("metodo", "method", "método", "méthode")}</a></p>
</div>
<p class="lead" style="font-weight:600;color:var(--ink)">{e(breve)}</p>
{nota_versioni}
<div class="chips">{chips(p["chips"])}</div>
<p class="lead">{e(tr(p["lead"]))}</p>
{avviso}
{blocco_val}

<div class="card" id="dove" data-slug="{e(slug)}">
<h2>{L("Confronta i prezzi della", "Compare prices for the", "Compara precios de la", "Comparer les prix de la")} {e(sh)}</h2>
<div class="stores">
{chr(10).join([riga_prezzo(s) for s in p["negozi"]] + [riga_negozio(k, nn, u) for k, nn, u in NG.offerte(slug, S.lang())])}
</div>
<p class="note">{e(tr(p["nota_prezzi"]))} {nota_aff}</p>
</div>

<div style="display:flex;flex-wrap:wrap;gap:12px">
{conf_btn}
<a class="btn out" href="{P("marche", n["marca_slug"])}">{L("Tutte le racchette", "All", "Todas las palas", "Toutes les raquettes")} {e(d["marca"])}{L("", " rackets", "", "")}</a>
</div>
</div>
</div>

<section class="block">
<h2>{L("Dati tecnici della", "Technical specs of the", "Datos técnicos de la", "Caractéristiques techniques de la")} {e(sh)}</h2>
<dl class="specs">
{specs(p["specifiche"])}{tatto_row}
</dl>
<p class="note">{loc_html(tr(p["nota_specifiche_html"]))}</p>
</section>

<section class="block">
<h2>{e(sh)}: {L("recensioni e opinioni", "reviews and opinions", "reseñas y opiniones", "tests et avis")}</h2>
<div class="card">
<p style="margin:0;font-size:16px">{e(sintesi_txt)}</p>
</div>
<div class="two">
<div class="card pros"><h3>{L("Punti di forza", "Strengths", "Puntos fuertes", "Points forts")}</h3><ul class="clean">{li(p["pro"])}</ul></div>
<div class="card cons"><h3>{L("Limiti", "Limitations", "Limitaciones", "Limites")}</h3><ul class="clean">{li(contro)}</ul></div>
</div>
<div class="two">
<div class="card"><h3 style="font-size:17px">{L(f"La {e(sh)} è adatta se", f"The {e(sh)} is right for you if", f"La {e(sh)} es para ti si", f"La {e(sh)} est faite pour vous si")}</h3><ul class="clean">{li(p["adatta"])}</ul></div>
<div class="card"><h3 style="font-size:17px">{L("Meglio un'altra racchetta se", "Better choose another racket if", "Mejor otra pala si", "Mieux vaut une autre raquette si")}</h3><ul class="clean">{li(p["non_adatta"])}</ul></div>
</div>
{recensioni}
</section>
{sez_pareri(slug, sh)}
{sez_video(slug, sh)}
<section class="block">
<h2>{L("Racchette simili alla", "Rackets similar to the", "Palas similares a la", "Raquettes similaires à la")} {e(sh)}</h2>
<div class="sim">
{sim_cards(p["simili"])}
</div>
{conf_sec}
{leggi}
</section>

{novita_2027(n, db)}
{sez_versioni}
{faq_html}
<p class="note" style="padding-bottom:24px">{L("Scheda aggiornata il", "Page updated on", "Ficha actualizada el", "Page mise à jour le")} {e(agg)}.</p>
{buybar}"""
    meta = breve + L(" Dati tecnici, opinioni e confronti.", " Specs, reviews and comparisons.", " Datos técnicos, opiniones y comparaciones.", " Fiches, avis et comparaisons.")
    if vecchi:
        meta = breve + L(f" Con la versione {anni} e le differenze.", f" Including the {anni} version and the differences.", f" Con la versión {anni} y las diferencias.", f" Avec la version {anni} et les différences.")
    if len(meta) > 165:
        meta = breve
    meta = META_SU_MISURA.get(slug, {}).get(S.lang(), meta)
    title = TITOLO_SU_MISURA.get(slug, {}).get(S.lang(), title)
    return pagina(f"{title} | PadelMetrix", meta, path, corpo, on="racchette", ld=ld, alt=alt, og=f"/og/r/{slug}.jpg")


def rinominate():
    """{slug vecchio: slug nuovo} delle schede unite o rinominate, letto da redirects_manuali.txt."""
    out = {}
    for r in (ROOT / "scripts" / "redirects_manuali.txt").read_text(encoding="utf-8").splitlines():
        a = r.split()
        if len(a) == 3 and a[0].startswith("/it/racchette/") and a[1].startswith("/it/racchette/"):
            out[a[0].split("/")[3]] = a[1].split("/")[3]
    return out


def redirect_storici(red):
    """301 per i vecchi confronti spariti e per le schede rinominate, senza passaggi intermedi.
    Destinazione: lo stesso confronto con i nomi nuovi se esiste, altrimenti la scheda della racchetta più recente."""
    from sito import confronto_slug
    ren = rinominate()
    attuale = lambda s: S.canonico(ren.get(s, s))
    for vecchio in ren:
        for l in LINGUE:
            red.setdefault(P("racchette", vecchio, l), P("racchette", attuale(vecchio), l))
    for r in (ROOT / "scripts" / "confronti_spariti.txt").read_text(encoding="utf-8").splitlines():
        if not r or r.startswith("#"):
            continue
        a, b = (attuale(x) for x in r.split("-vs-"))
        for l in LINGUE:
            p = P("confronta", r, l)
            if (ROOT / p.strip("/") / "index.html").exists():
                continue
            nuovo = P("confronta", confronto_slug(a, b), l)
            if a == b or not (ROOT / nuovo.strip("/") / "index.html").exists():
                nuovo = P("racchette", max(a, b, key=lambda s: s.rsplit("-", 1)[-1]), l)
            red.setdefault(p, nuovo)


def redirect_modelli(db):
    """301 dagli anni precedenti (e dai vecchi confronti anno su anno) alla pagina unica del modello; cancella le vecchie pagine."""
    import shutil
    from sito import confronto_slug
    red = {}
    for c, membri in S.modelli().items():
        for o in membri[1:]:
            for l in LINGUE:
                red[P("racchette", o, l)] = P("racchette", c, l)
        for i, a in enumerate(membri):
            for b in membri[i + 1:]:
                for l in LINGUE:
                    red[P("confronta", confronto_slug(a, b), l)] = P("racchette", c, l)
    for vecchio in red:
        cart = ROOT / vecchio.strip("/")
        if cart.is_dir() and (cart / "index.html").exists():
            shutil.rmtree(cart)
    redirect_storici(red)
    (ROOT / "data" / "redirect_modelli.json").write_text(json.dumps(red, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
    print(len(red), "redirect verso la pagina unica del modello")


def main():
    db = carica()
    pair_set = coppie(db)
    for l in LINGUE:
        set_lang(l)
        for n in db:
            if S.assorbita(n["slug"]):
                continue
            S.scrivi(P("racchette", n["slug"]), render(n["d"], n, db, pair_set), alt=ALT("racchette", n["slug"]))
    set_lang("it")
    redirect_modelli(db)
    (ROOT / "scripts" / "pagine_schede.json").write_text(json.dumps(S.PAGINE, indent=0), encoding="utf-8")
    print(len(db), "schede x", len(LINGUE), "lingue,", len(pair_set), "coppie di confronto")
    for l in ("en", "es"):
        if T.MANCANTI[l]:
            print("non tradotti", l, len(T.MANCANTI[l]), sorted(T.MANCANTI[l])[:20])


if __name__ == "__main__":
    main()
