#!/usr/bin/env python3
"""Sezione Premier Padel: pagina della sezione (calendario della prossima stagione + articoli) e articoli sui tornei.

Regole come nel resto del sito: risultati e date vengono dalle fonti citate in F; le racchette sono slug del
database (data/racchette) e linkano le schede. Testi in it/en/es/fr.
"""
import datetime as dt
import json
import pathlib
import sys
from collections import Counter
from urllib.parse import urlparse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sito as S  # noqa: E402
from sito import ROOT, SITO, e, L, P, ALT, LINGUE, carica, crumbs, pagina, griglia, ordina, url_r, set_lang  # noqa: E402

OGGI = dt.date.today()

F = {
    "wiki": ("Wikipedia – Premier Padel 2026", "https://en.wikipedia.org/wiki/Premier_Padel_2026"),
    "bordeaux": ("Premier Padel, Bordeaux P2", "https://premierpadel.com/en/news/icardo-jensen-win-first-crown-in-bordeaux-as-coello-tapia-extend-their-dominance"),
    "kuwait": ("El Ancasti, Kuwait Major", "https://elancasti.com.ar/deportes/tapia-y-coello-campeones-kuwait-y-numeros-uno-n625109"),
    "kuwait_w": ("Flashscore", "https://www.flashscore.es/noticias/padel-gemma-reina-golden-boys-sellan-otro-ano-en-el-trono/WK6a0L6D/"),
    "dubai": ("FIP, Dubai P1", "https://www.padelfip.com/?p=360046"),
    "mexico": ("El Ancasti, Mexico Major", "https://www.elancasti.com.ar/deportes/tapia-y-coello-ganan-su-4to-major-del-ano-y-son-record-n627151"),
    "finals": ("JustPadel, Premier Padel Finals 2026", "https://justpadel.com/en/blogs/blog/premier-padel-finals-2026-barcelona-results"),
    "iber": ("Padel Ibérico, racchette dei professionisti 2026", "https://www.padeliberico.es/blog-padeliberico/en/the-rackets-used-by-premier-padel-players-in-2026/"),
    "review27": ("PádelReview, calendario 2027", "https://padelreview.es/premier-padel/calendario-premier-padel-2027/"),
    "tonic27": ("Padel Tonic, calendario 2027", "https://padeltonic.net/padel-news/46925/premier-padel-2027-calendar-begins-to-take-shape-with-confirmed-stops-and-dates/"),
}

MESI = {"it": ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"],
        "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
        "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]}


def periodo(a, b):
    """'1–8 mar' / '29 giu–5 lug' da due date ISO."""
    m = MESI[S.lang()]
    x, y = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    if x.month == y.month:
        return f"{x.day}–{y.day} {m[y.month - 1]}"
    return f"{x.day} {m[x.month - 1]}–{y.day} {m[y.month - 1]}"


def T(it, en, es, fr):
    return {"it": it, "en": en, "es": es, "fr": fr}


def g(x):
    return x[S.lang()] if isinstance(x, dict) else x


CITTA = {"Riyadh": T("Riyadh", "Riyadh", "Riad", "Riyad"), "Bruxelles": T("Bruxelles", "Brussels", "Bruselas", "Bruxelles"),
         "Roma": T("Roma", "Rome", "Roma", "Rome"), "Valencia": T("Valencia", "Valencia", "Valencia", "Valence"),
         "Bordeaux": T("Bordeaux", "Bordeaux", "Burdeos", "Bordeaux"), "Londra": T("Londra", "London", "Londres", "Londres"),
         "Parigi": T("Parigi", "Paris", "París", "Paris"), "Rotterdam": T("Rotterdam", "Rotterdam", "Róterdam", "Rotterdam"),
         "Milano": T("Milano", "Milan", "Milán", "Milan"), "Kuwait": T("Kuwait City", "Kuwait City", "Kuwait", "Koweït"),
         "Dubai": T("Dubai", "Dubai", "Dubái", "Dubaï"), "Barcellona": T("Barcellona", "Barcelona", "Barcelona", "Barcelone"),
         "Monaco": T("Monaco di Baviera", "Munich", "Múnich", "Munich"), "Abu Dhabi": T("Abu Dhabi", "Abu Dhabi", "Abu Dabi", "Abou Dhabi"),
         "Argentina": T("Argentina (sede da definire)", "Argentina (venue tbc)", "Argentina (sede por definir)", "Argentine (lieu à définir)"),
         "Doha": T("Doha", "Doha", "Doha", "Doha"), "Giza": T("Giza", "Giza", "Guiza", "Gizeh")}


def citta(c):
    return g(CITTA[c]) if c in CITTA else c


# ---------------------------------------------------------------- stagione 2026: le finali
# (città, categoria, inizio, fine, (vincitori, finalisti, punteggio) maschile, idem femminile, fonti)
TORNEI_2026 = [
    ("Riyadh", "P1", "2026-02-07", "2026-02-14", ("Tapia/Coello", "Galán/Chingotto", "6-4 6-2"), ("Sánchez/Ustero", "Brea/Triay", "3-6 6-1 6-4"), ["wiki"]),
    ("Gijón", "P2", "2026-03-01", "2026-03-08", ("Galán/Chingotto", "Tapia/Coello", "7-5 7-6"), ("Brea/Triay", "Sánchez/Ustero", "6-4 6-7 6-3"), ["wiki"]),
    ("Cancún", "P2", "2026-03-15", "2026-03-22", ("Tapia/Coello", "Lebrón/Augsburger", "6-7 6-3 7-5"), ("Brea/Triay", "González/Josemaría", "7-6 6-1"), ["wiki"]),
    ("Miami", "P1", "2026-03-22", "2026-03-29", ("Galán/Chingotto", "Tapia/Coello", "7-5 3-6 6-3"), ("González/Josemaría", "Brea/Triay", "6-3 4-6 7-5"), ["wiki"]),
    ("Giza", "P2", "2026-04-13", "2026-04-18", ("Galán/Chingotto", "Stupaczuk/Yanguas", "6-4 6-1"), ("González/Josemaría", "Brea/Triay", "6-4 5-7 6-4"), ["wiki"]),
    ("Bruxelles", "P2", "2026-04-20", "2026-04-26", ("Lebrón/Augsburger", "Tapia/Coello", "2-6 6-3 6-3"), ("González/Josemaría", "Brea/Triay", "7-5 6-2"), ["wiki"]),
    ("Asunción", "P2", "2026-05-04", "2026-05-10", ("Galán/Chingotto", "Tapia/Coello", "6-3 7-5"), ("González/Josemaría", "Brea/Triay", "4-6 6-3 6-3"), ["wiki"]),
    ("Buenos Aires", "P1", "2026-05-11", "2026-05-17", ("Galán/Chingotto", "Tapia/Coello", "6-2 6-1"), ("González/Josemaría", "Brea/Triay", "6-3 7-5"), ["wiki"]),
    ("Roma", "Major", "2026-06-01", "2026-06-07", ("Tapia/Coello", "Galán/Chingotto", "7-5 7-6"), ("Brea/Triay", "Sánchez/Ustero", "6-1 7-5"), ["wiki"]),
    ("Valencia", "P1", "2026-06-08", "2026-06-14", ("Tapia/Coello", "Galán/Chingotto", "6-7 6-1 7-6"), ("Sánchez/Ustero", "Fernández/Araújo", "6-4 3-6 6-2"), ["wiki"]),
    ("Valladolid", "P2", "2026-06-22", "2026-06-28", ("Tapia/Coello", "Galán/Chingotto", "6-4 6-3"), ("González/Josemaría", "Sánchez/Ustero", "6-4 6-2"), ["wiki"]),
    ("Bordeaux", "P2", "2026-06-29", "2026-07-05", ("Tapia/Coello", "Galán/Chingotto", "5-7 7-6 6-2"), ("Icardo/Jensen", "Brea/Triay", "3-6 6-1 6-1"), ["wiki", "bordeaux"]),
    ("Málaga", "P1", "2026-07-13", "2026-07-19", ("Tapia/Coello", "Lebrón/Augsburger", "6-2 6-2"), ("Brea/Triay", "González/Josemaría", "7-5 3-6 7-6"), ["wiki"]),
    ("Pretoria", "P1", "2026-07-27", "2026-08-02", ("Galán/Chingotto", "Guerrero/Leal", "6-2 5-7 7-6"), ("Brea/Triay", "Fernández/Calvo", "6-2 6-7 7-6"), ["wiki"]),
    ("Londra", "P1", "2026-08-03", "2026-08-09", ("Tapia/Coello", "Galán/Chingotto", "6-3 5-7 7-5"), ("Fernández/Calvo", "Brea/Triay", "7-5 6-3"), ["wiki"]),
    ("Madrid", "P1", "2026-08-31", "2026-09-06", ("Galán/Chingotto", "Nieto/Yanguas", "6-4 5-7 6-4"), ("Brea/Triay", "González/Josemaría", "6-7 6-3 6-3"), ["wiki"]),
    ("Parigi", "Major", "2026-09-07", "2026-09-13", ("Tapia/Coello", "Galán/Chingotto", "6-3 4-6 7-6"), ("Sánchez/Ustero", "Fernández/Calvo", "6-2 6-0"), ["wiki"]),
    ("Rotterdam", "P2", "2026-09-28", "2026-10-04", ("Tapia/Coello", "Stupaczuk/Sanz", "6-3 6-2"), ("Sánchez/Ustero", "González/Josemaría", "6-4 6-4"), ["wiki"]),
    ("Düsseldorf", "P2", "2026-10-05", "2026-10-11", ("Tapia/Coello", "Stupaczuk/Sanz", "6-2 7-6"), ("Fernández/Calvo", "Sánchez/Ustero", "6-3 6-0"), ["wiki"]),
    ("Milano", "P1", "2026-10-12", "2026-10-18", ("Tapia/Coello", "Lebrón/Augsburger", "4-6 6-3 6-2"), ("Sánchez/Ustero", "González/Josemaría", "7-6 6-3"), ["wiki"]),
    ("Kuwait", "Major", "2026-10-26", "2026-10-31", ("Tapia/Coello", "Tello/Arce", "6-1 6-1"), ("Brea/Triay", "Sánchez/Ustero", "3-6 6-1 6-1"), ["kuwait", "kuwait_w"]),
    ("Dubai", "P1", "2026-11-09", "2026-11-15", ("Lebrón/Augsburger", "Libaak/Alfonso", "7-6 5-7 6-3"), ("Fernández/Calvo", "González/Josemaría", "7-5 6-1"), ["dubai"]),
    ("Acapulco", "Major", "2026-11-23", "2026-11-29", ("Tapia/Coello", "Jofre/Esbrí", "6-2 4-6 6-3"), ("González/Josemaría", "Fernández/Calvo", "6-4 6-3"), ["mexico"]),
    ("Barcellona", "Finals", "2026-12-07", "2026-12-13", ("Lebrón/Augsburger", "Tapia/Coello", "7-5 6-7 7-6"), ("González/Josemaría", "Fernández/Calvo", "6-4 6-2"), ["finals"]),
]

# Cognome -> (nome mostrato, racchette 2026 nel catalogo, articolo "chi è", fonte del modello: "iber" = usato in torneo)
GIOCATORI = {
    "Tapia": ("Agustín Tapia", ["nox-at10-luxury-genius-12k-alum-xtrem-2026"], "agustin-tapia-chi-e-e-che-racchetta-usa", "iber"),
    "Coello": ("Arturo Coello", ["head-coello-pro-2026"], "arturo-coello-chi-e-e-che-racchetta-usa", "iber"),
    "Galán": ("Ale Galán", ["adidas-metalbone-hrd-plus-2026"], "ale-galan-chi-e-e-che-racchetta-usa", "iber"),
    "Chingotto": ("Fede Chingotto", ["bullpadel-neuron-02-edge-2026"], "federico-chingotto-chi-e-e-che-racchetta-usa", "iber"),
    "Lebrón": ("Juan Lebrón", ["babolat-viper-juan-lebron-3-0-2026"], "juan-lebron-chi-e-e-che-racchetta-usa", "iber"),
    "Augsburger": ("Leo Augsburger", ["siux-fenix-pro-2026"], "leandro-augsburger-chi-e-e-che-racchetta-usa", "iber"),
    "Stupaczuk": ("Franco Stupaczuk", ["siux-electra-pro-2026"], None, "iber"),
    "Yanguas": ("Mike Yanguas", ["lok-maxx-hype-gen-2-2026"], None, "iber"),
    "Sanz": ("Jon Sanz", ["drop-shot-axion-attack-2-0-2026"], None, "firma"),
    "Nieto": ("Coki Nieto", ["kuikma-hybrid-pro-2026"], None, "firma"),
    "Guerrero": ("Fran Guerrero", [], None, None),
    "Leal": ("Javi Leal", [], None, None),
    "Libaak": ("Tino Libaak", ["siux-diablo-pro-2026"], None, "firma"),
    "Alfonso": ("Gonzalo Alfonso", [], None, None),
    "Tello": ("Juan Tello", ["bullpadel-vertex-05-2026"], None, "firma"),
    "Arce": ("Maxi Arce", [], None, None),
    "Jofre": ("Íñigo Jofre", [], None, None),
    "Esbrí": ("Juanlu Esbrí", [], None, None),
    "Sánchez": ("Ari Sánchez", ["adidas-arrow-hit-light-2026"], None, "firma"),
    "Ustero": ("Andrea Ustero", [], None, None),
    "Brea": ("Delfi Brea", ["bullpadel-vertex-05-w-2026"], None, "firma"),
    "Triay": ("Gemma Triay", ["bullpadel-elite-w-2026"], None, "firma"),
    "González": ("Bea González", ["bullpadel-pearl-2026"], None, "firma"),
    "Josemaría": ("Paula Josemaría", ["head-extreme-motion-2026"], "paula-josemaria-chi-e-e-che-racchetta-usa", "firma"),
    "Fernández": ("Claudia Fernández", ["bullpadel-wonder-2026"], None, "firma"),
    "Calvo": ("Martina Calvo", [], None, None),
    "Araújo": ("Sofía Araújo", ["siux-valkiria-pro-2026"], None, "firma"),
    "Icardo": ("Tamara Icardo", [], None, None),
    "Jensen": ("Claudia Jensen", [], None, None),
}

# ---------------------------------------------------------------- prossima stagione (2027)
# (città, categoria, inizio, fine o None, testo data se manca, stato: "ok" confermato, "voce" non ufficiale, "tbd" data da definire)
CAL_2027 = [
    ("Abu Dhabi", "P1", "2027-02-15", "2027-02-21", None, "voce"),
    ("Gijón", "P2", "2027-03-01", "2027-03-07", None, "ok"),
    ("Miami", "P1", "2027-03-22", "2027-03-28", None, "ok"),
    ("Bruxelles", "P2", "2027-04-18", "2027-04-25", None, "ok"),
    ("Argentina", "P1", "2027-05-01", None, T("maggio", "May", "mayo", "mai"), "voce"),
    ("Bordeaux", "P2", "2027-06-14", "2027-06-20", None, "voce"),
    ("Monaco", "P2", "2027-07-18", "2027-07-25", None, "ok"),
    ("Madrid", "P1", "2027-09-01", None, T("inizio settembre", "early September", "principios de septiembre", "début septembre"), "voce"),
    ("Parigi", "Major", "2027-09-05", "2027-09-12", None, "voce"),
    ("Doha", "Major", None, None, T("da definire", "tbc", "por definir", "à définir"), "tbd"),
    ("Roma", "Major", None, None, T("da definire", "tbc", "por definir", "à définir"), "tbd"),
]
STATO = {"ok": T("Confermato", "Confirmed", "Confirmado", "Confirmé"),
         "voce": T("Non ancora ufficiale", "Not yet official", "Aún no oficial", "Pas encore officiel"),
         "tbd": T("Data da definire", "Date tbc", "Fecha por definir", "Date à définir")}


def fonte(k):
    nome, u = F[k]
    return f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(nome)}</a>'


def coppia(c, per, link=True):
    out = []
    for cog in c.split("/"):
        nome, rs, art, _ = GIOCATORI[cog]
        out.append(f'<a href="{P("articoli", art)}">{e(nome)}</a>' if (link and art) else e(nome))
    return " / ".join(out)


def nome_coppia(c):
    return " / ".join(GIOCATORI[x][0] for x in c.split("/"))


def tab(head, rows, cls=""):
    return (f'<div class="tablebox"><table class="tab{cls}"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def nome_torneo(t):
    c, cat = t[0], t[1]
    if cat == "Finals":
        return f"Finals – {citta(c)}"
    return f"{citta(c)} {cat}"


def faq(qa):
    htm = f'<h2>{L("Domande frequenti", "Frequently asked questions", "Preguntas frecuentes", "Questions fréquentes")}</h2><div class="faq">' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qa) + "</div>"
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    return htm, ld


# ---------------------------------------------------------------- articolo: stagione 2026

S.SLUG["premier-padel-2026-vincitori-finali-racchette"] = ("premier-padel-2026-winners-finals-rackets", "premier-padel-2026-ganadores-finales-palas")
S.SLUG_FR["premier-padel-2026-vincitori-finali-racchette"] = "premier-padel-2026-vainqueurs-finales-raquettes"
ART_2026 = "premier-padel-2026-vincitori-finali-racchette"
DATA_2026 = "2026-12-19"


def conteggi(idx):
    tit, fin = Counter(), Counter()
    for t in TORNEI_2026:
        w, l_, _ = t[idx]
        tit[w] += 1
        fin[w] += 1
        fin[l_] += 1
    return tit, fin


def stagione_2026(db):
    per = {n["slug"]: n for n in db}
    n_t = len(TORNEI_2026)
    tm, fm = conteggi(4)
    tw, fw = conteggi(5)
    majors = [t for t in TORNEI_2026 if t[1] == "Major"]
    tc_major = sum(1 for t in majors if t[4][0] == "Tapia/Coello")
    (m1, m1n), (m2, m2n), (m3, m3n) = tm.most_common(3)
    w_ord = tw.most_common()
    fin = TORNEI_2026[-1]

    def righe_tit(tit, fini):
        coppie = sorted(fini, key=lambda c: (-tit[c], -fini[c]))
        return [(coppia(c, per), str(tit[c]), str(fini[c])) for c in coppie if fini[c] >= 2 or tit[c]]

    h_tit = [L("Coppia", "Pair", "Pareja", "Paire"), L("Titoli", "Titles", "Títulos", "Titres"), L("Finali giocate", "Finals played", "Finales jugadas", "Finales jouées")]
    t_tit_m = tab(h_tit, righe_tit(tm, fm))
    t_tit_w = tab(h_tit, righe_tit(tw, fw))
    h_fin = [L("Torneo", "Tournament", "Torneo", "Tournoi"), L("Date", "Dates", "Fechas", "Dates"), L("Vincitori", "Winners", "Ganadores", "Vainqueurs"),
             L("Finalisti", "Runners-up", "Finalistas", "Finalistes"), L("Risultato", "Score", "Resultado", "Score")]
    t_m = tab(h_fin, [(e(nome_torneo(t)), periodo(t[2], t[3]), f"<b>{coppia(t[4][0], per)}</b>", coppia(t[4][1], per), t[4][2].replace(" ", ", ")) for t in TORNEI_2026])
    t_w = tab(h_fin, [(e(nome_torneo(t)), periodo(t[2], t[3]), f"<b>{coppia(t[5][0], per)}</b>", coppia(t[5][1], per), t[5][2].replace(" ", ", ")) for t in TORNEI_2026])

    # racchette dei finalisti
    finalisti_m = Counter(x for t in TORNEI_2026 for c in t[4][:2] for x in c.split("/"))
    finalisti_w = Counter(x for t in TORNEI_2026 for c in t[5][:2] for x in c.split("/"))
    tit_g = Counter()
    for t in TORNEI_2026:
        for idx in (4, 5):
            for x in t[idx][0].split("/"):
                tit_g[x] += 1
    nd = L("non ancora nel nostro catalogo", "not yet in our catalogue", "aún no está en nuestro catálogo", "pas encore dans notre catalogue")
    items = []

    def righe_r(fin_c):
        out = []
        for cog, _ in sorted(fin_c.items(), key=lambda x: (-tit_g[x[0]], -x[1], x[0])):
            nome, rs, art, src = GIOCATORI[cog]
            rr = [per[s] for s in rs if s in per]
            items.extend(r for r in rr if r not in items)
            racc = " · ".join(f'<a href="{url_r(r)}">{e(r["titolo"])}</a>' for r in rr) or f'<span class="note">{nd}</span>'
            if rr and src == "firma":
                racc += " *"
            nm = f'<a href="{P("articoli", art)}">{e(nome)}</a>' if art else e(nome)
            out.append((nm, racc, str(tit_g[cog]), str(fin_c[cog])))
        return out
    h_r = [L("Giocatore", "Player", "Jugador", "Joueur"), L("Racchetta 2026", "2026 racket", "Pala 2026", "Raquette 2026"),
           L("Titoli", "Titles", "Títulos", "Titres"), L("Finali", "Finals", "Finales", "Finales")]
    t_rm = tab(h_r, righe_r(finalisti_m))
    t_rw = tab(h_r, righe_r(finalisti_w))

    wa, wan = w_ord[0]
    wb, wbn = w_ord[1]
    wc, wcn = w_ord[2]
    cal = P("premier")
    pro = P("guide", "racchette-giocatori-professionisti")
    fonti_ris = ", ".join(fonte(k) for k in ("wiki", "bordeaux", "kuwait", "kuwait_w", "dubai", "mexico", "finals"))
    nota_r = L(f'Per i primi otto giocatori del circuito il modello usato in torneo nel 2026 viene da {fonte("iber")}. Con * indichiamo la racchetta firmata dal giocatore per il 2026 presente nel nostro catalogo, con le fonti nella scheda. I giocatori cambiano spesso modello o sponsor a fine anno: qui parliamo della stagione 2026.',
               f'For the top eight players on the tour, the model used in competition in 2026 comes from {fonte("iber")}. * marks the player\'s 2026 signature racket in our catalogue, with sources on its page. Players often change model or sponsor at the end of the year: this table covers the 2026 season.',
               f'Para los ocho primeros jugadores del circuito, el modelo usado en torneo en 2026 viene de {fonte("iber")}. Con * marcamos la pala firmada por el jugador para 2026 que está en nuestro catálogo, con las fuentes en la ficha. Los jugadores cambian a menudo de modelo o de patrocinador a final de año: aquí hablamos de la temporada 2026.',
               f'Pour les huit premiers joueurs du circuit, le modèle utilisé en tournoi en 2026 vient de {fonte("iber")}. L\'astérisque * indique la raquette signée du joueur pour 2026 présente dans notre catalogue, avec les sources sur sa fiche. Les joueurs changent souvent de modèle ou de sponsor en fin d\'année : ce tableau concerne la saison 2026.')
    def A(c):
        a, b = [GIOCATORI[x][0] for x in c.split("/")]
        return f"{a} {L('e', 'and', 'y', 'et')} {b}"
    corpo = L(
        f'''<p><b>Nel 2026 il Premier Padel ha giocato {n_t} tornei: il Major del Qatar è stato annullato e il Kuwait ha preso il suo posto. Tra gli uomini hanno dominato {A(m1)} con {m1n} titoli, compresi tutti e {tc_major} i Major: nessuna coppia ci era mai riuscita. Tra le donne la stagione è stata più aperta: {wan} titoli per {A(wa)}, {wbn} per {A(wb)} e {wcn} per {A(wc)}.</b></p>
<p>Qui trovi tutte le finali del 2026, torneo per torneo, e la racchetta con cui hanno giocato i finalisti, con il link alla scheda tecnica. Il calendario della prossima stagione è nella pagina <a href="{cal}">Premier Padel</a>.</p>
<h2>I numeri della stagione maschile</h2>{t_tit_m}
<p>{A(m1)} hanno chiuso l'anno al numero 1 per la quarta stagione di fila. {A(m2)} hanno vinto {m2n} tornei, {A(m3)} {m3n}, comprese le Finals di Barcellona contro {A(fin[4][1])}.</p>
<h2>I numeri della stagione femminile</h2>{t_tit_w}
<p>Le Finals di Barcellona le hanno vinte {A(fin[5][0])} contro {A(fin[5][1])}. A Bordeaux {A("Icardo/Jensen")} hanno vinto il loro primo titolo Premier Padel insieme.</p>
<h2>Tutte le finali maschili 2026</h2>{t_m}
<h2>Tutte le finali femminili 2026</h2>{t_w}
<p class="note">Fonti dei risultati: {fonti_ris}. Le date sono quelle dell'intero torneo, finale compresa.</p>
<h2>Con che racchetta hanno giocato i finalisti</h2>
<p>Ogni giocatore arrivato almeno una volta in finale, con la racchetta 2026 e il link alla nostra scheda: dati tecnici, punteggio PadelMetrix e prezzi dei negozi.</p>
<h3>Uomini</h3>{t_rm}
<h3>Donne</h3>{t_rw}
<p class="note">{nota_r}</p>
<p>Le racchette firmate dai professionisti sono pensate per chi gioca a livello avanzato: pesano di più e hanno un tatto più rigido. Se stai scegliendo la tua, guarda anche la guida <a href="{pro}">con che racchetta giocano i professionisti</a>.</p>
<h2>E il 2027?</h2>
<p>Il calendario ufficiale 2027 non è ancora uscito. Le date già note, confermate o meno, sono nella pagina <a href="{cal}">Premier Padel</a>, che aggiorneremo torneo dopo torneo.</p>''',
        f'''<p><b>In 2026 Premier Padel played {n_t} tournaments: the Qatar Major was cancelled and Kuwait took its place. In the men's draw {A(m1)} dominated with {m1n} titles, including all {tc_major} Majors: no pair had ever done that. The women's season was more open: {wan} titles for {A(wa)}, {wbn} for {A(wb)} and {wcn} for {A(wc)}.</b></p>
<p>Here are all the 2026 finals, tournament by tournament, and the racket each finalist played with, linked to its spec page. Next season's calendar is on the <a href="{cal}">Premier Padel</a> page.</p>
<h2>The men's season in numbers</h2>{t_tit_m}
<p>{A(m1)} finished the year as number 1 for the fourth season in a row. {A(m2)} won {m2n} tournaments and {A(m3)} {m3n}, including the Barcelona Finals against {A(fin[4][1])}.</p>
<h2>The women's season in numbers</h2>{t_tit_w}
<p>The Barcelona Finals went to {A(fin[5][0])}, who beat {A(fin[5][1])}. In Bordeaux {A("Icardo/Jensen")} won their first Premier Padel title together.</p>
<h2>All 2026 men's finals</h2>{t_m}
<h2>All 2026 women's finals</h2>{t_w}
<p class="note">Sources for the results: {fonti_ris}. Dates cover the whole tournament, final included.</p>
<h2>Which rackets the finalists played with</h2>
<p>Every player who reached at least one final, with their 2026 racket and a link to our spec page: specs, PadelMetrix score and shop prices.</p>
<h3>Men</h3>{t_rm}
<h3>Women</h3>{t_rw}
<p class="note">{nota_r}</p>
<p>Pro signature rackets are designed for advanced players: they are heavier and stiffer. If you are choosing your own, see also the guide <a href="{pro}">which rackets the pros use</a>.</p>
<h2>What about 2027?</h2>
<p>The official 2027 calendar has not been published yet. The dates known so far, confirmed or not, are on the <a href="{cal}">Premier Padel</a> page, which we will update tournament by tournament.</p>''',
        f'''<p><b>En 2026 Premier Padel jugó {n_t} torneos: el Major de Catar se canceló y Kuwait ocupó su lugar. En el cuadro masculino dominaron {A(m1)} con {m1n} títulos, incluidos los {tc_major} Major: ninguna pareja lo había conseguido nunca. La temporada femenina fue más abierta: {wan} títulos para {A(wa)}, {wbn} para {A(wb)} y {wcn} para {A(wc)}.</b></p>
<p>Aquí tienes todas las finales de 2026, torneo a torneo, y la pala con la que jugaron los finalistas, con el enlace a su ficha técnica. El calendario de la próxima temporada está en la página <a href="{cal}">Premier Padel</a>.</p>
<h2>La temporada masculina en cifras</h2>{t_tit_m}
<p>{A(m1)} terminaron el año como número 1 por cuarta temporada seguida. {A(m2)} ganaron {m2n} torneos y {A(m3)} {m3n}, incluidas las Finals de Barcelona frente a {A(fin[4][1])}.</p>
<h2>La temporada femenina en cifras</h2>{t_tit_w}
<p>Las Finals de Barcelona fueron para {A(fin[5][0])}, que ganaron a {A(fin[5][1])}. En Burdeos {A("Icardo/Jensen")} ganaron su primer título Premier Padel juntas.</p>
<h2>Todas las finales masculinas de 2026</h2>{t_m}
<h2>Todas las finales femeninas de 2026</h2>{t_w}
<p class="note">Fuentes de los resultados: {fonti_ris}. Las fechas son las de todo el torneo, final incluida.</p>
<h2>Con qué pala jugaron los finalistas</h2>
<p>Todos los jugadores que llegaron al menos a una final, con su pala 2026 y el enlace a nuestra ficha: datos técnicos, puntuación PadelMetrix y precios de las tiendas.</p>
<h3>Hombres</h3>{t_rm}
<h3>Mujeres</h3>{t_rw}
<p class="note">{nota_r}</p>
<p>Las palas firmadas por los profesionales están pensadas para jugadores avanzados: pesan más y tienen un tacto más rígido. Si estás eligiendo la tuya, mira también la guía <a href="{pro}">con qué pala juegan los profesionales</a>.</p>
<h2>¿Y en 2027?</h2>
<p>El calendario oficial de 2027 aún no se ha publicado. Las fechas conocidas, confirmadas o no, están en la página <a href="{cal}">Premier Padel</a>, que actualizaremos torneo a torneo.</p>''',
        f'''<p><b>En 2026, le Premier Padel a disputé {n_t} tournois : le Major du Qatar a été annulé et le Koweït l'a remplacé. Chez les hommes, {A(m1)} ont dominé avec {m1n} titres, dont les {tc_major} Majors : aucune paire n'y était jamais parvenue. La saison féminine a été plus ouverte : {wan} titres pour {A(wa)}, {wbn} pour {A(wb)} et {wcn} pour {A(wc)}.</b></p>
<p>Voici toutes les finales 2026, tournoi par tournoi, et la raquette des finalistes, avec le lien vers sa fiche technique. Le calendrier de la prochaine saison est sur la page <a href="{cal}">Premier Padel</a>.</p>
<h2>La saison masculine en chiffres</h2>{t_tit_m}
<p>{A(m1)} ont terminé l'année numéro 1 pour la quatrième saison d'affilée. {A(m2)} ont gagné {m2n} tournois et {A(m3)} {m3n}, dont les Finals de Barcelone face à {A(fin[4][1])}.</p>
<h2>La saison féminine en chiffres</h2>{t_tit_w}
<p>Les Finals de Barcelone sont revenues à {A(fin[5][0])}, victorieuses de {A(fin[5][1])}. À Bordeaux, {A("Icardo/Jensen")} ont gagné leur premier titre Premier Padel ensemble.</p>
<h2>Toutes les finales masculines 2026</h2>{t_m}
<h2>Toutes les finales féminines 2026</h2>{t_w}
<p class="note">Sources des résultats : {fonti_ris}. Les dates sont celles de tout le tournoi, finale comprise.</p>
<h2>Avec quelle raquette ont joué les finalistes</h2>
<p>Tous les joueurs arrivés au moins une fois en finale, avec leur raquette 2026 et le lien vers notre fiche : caractéristiques, note PadelMetrix et prix des boutiques.</p>
<h3>Hommes</h3>{t_rm}
<h3>Femmes</h3>{t_rw}
<p class="note">{nota_r}</p>
<p>Les raquettes signées des pros sont pensées pour les joueurs avancés : elles sont plus lourdes et plus rigides. Si vous choisissez la vôtre, consultez aussi le guide <a href="{pro}">quelles raquettes utilisent les pros</a>.</p>
<h2>Et en 2027 ?</h2>
<p>Le calendrier officiel 2027 n'est pas encore publié. Les dates connues, confirmées ou non, sont sur la page <a href="{cal}">Premier Padel</a>, que nous mettrons à jour tournoi après tournoi.</p>''')
    tap, coe = per["nox-at10-luxury-genius-12k-alum-xtrem-2026"]["titolo"], per["head-coello-pro-2026"]["titolo"]
    qa = [(L("Chi ha vinto più tornei di Premier Padel nel 2026?", "Who won the most Premier Padel tournaments in 2026?", "¿Quién ganó más torneos de Premier Padel en 2026?", "Qui a gagné le plus de tournois Premier Padel en 2026 ?"),
           L(f"Tra gli uomini {A(m1)} con {m1n} titoli su {n_t}, compresi tutti i Major; tra le donne {A(wa)} con {wan} titoli.",
             f"In the men's draw {A(m1)} with {m1n} titles out of {n_t}, including every Major; in the women's draw {A(wa)} with {wan} titles.",
             f"En el cuadro masculino {A(m1)} con {m1n} títulos de {n_t}, incluidos todos los Major; en el femenino {A(wa)} con {wan} títulos.",
             f"Chez les hommes, {A(m1)} avec {m1n} titres sur {n_t}, dont tous les Majors ; chez les femmes, {A(wa)} avec {wan} titres.")),
          (L("Chi ha vinto le Premier Padel Finals 2026?", "Who won the 2026 Premier Padel Finals?", "¿Quién ganó las Premier Padel Finals 2026?", "Qui a gagné les Premier Padel Finals 2026 ?"),
           L(f"A Barcellona hanno vinto {A(fin[4][0])} tra gli uomini ({fin[4][2].replace(' ', ', ')} contro {A(fin[4][1])}) e {A(fin[5][0])} tra le donne ({fin[5][2].replace(' ', ', ')} contro {A(fin[5][1])}).",
             f"In Barcelona {A(fin[4][0])} won the men's title ({fin[4][2].replace(' ', ', ')} against {A(fin[4][1])}) and {A(fin[5][0])} the women's ({fin[5][2].replace(' ', ', ')} against {A(fin[5][1])}).",
             f"En Barcelona ganaron {A(fin[4][0])} en hombres ({fin[4][2].replace(' ', ', ')} frente a {A(fin[4][1])}) y {A(fin[5][0])} en mujeres ({fin[5][2].replace(' ', ', ')} frente a {A(fin[5][1])}).",
             f"À Barcelone, {A(fin[4][0])} ont gagné chez les hommes ({fin[4][2].replace(' ', ', ')} face à {A(fin[4][1])}) et {A(fin[5][0])} chez les femmes ({fin[5][2].replace(' ', ', ')} face à {A(fin[5][1])}).")),
          (L("Con che racchetta hanno giocato Tapia e Coello nel 2026?", "Which rackets did Tapia and Coello use in 2026?", "¿Con qué pala jugaron Tapia y Coello en 2026?", "Avec quelles raquettes Tapia et Coello ont-ils joué en 2026 ?"),
           L(f"Agustín Tapia con la {tap}, Arturo Coello con la {coe}.", f"Agustín Tapia with the {tap}, Arturo Coello with the {coe}.",
             f"Agustín Tapia con la {tap}, Arturo Coello con la {coe}.", f"Agustín Tapia avec la {tap}, Arturo Coello avec la {coe}.")),
          (L("Quando inizia la stagione 2027 del Premier Padel?", "When does the 2027 Premier Padel season start?", "¿Cuándo empieza la temporada 2027 de Premier Padel?", "Quand commence la saison 2027 du Premier Padel ?"),
           L("Il calendario ufficiale non è ancora uscito. Il primo torneo confermato dagli organizzatori è il P2 di Gijón, dall'1 al 7 marzo 2027; si parla di un P1 ad Abu Dhabi a metà febbraio, non ancora ufficiale.",
             "The official calendar is not out yet. The first tournament confirmed by its organisers is the Gijón P2, 1–7 March 2027; a P1 in Abu Dhabi in mid-February has been reported but is not yet official.",
             "El calendario oficial aún no se ha publicado. El primer torneo confirmado por sus organizadores es el P2 de Gijón, del 1 al 7 de marzo de 2027; se habla de un P1 en Abu Dabi a mediados de febrero, aún no oficial.",
             "Le calendrier officiel n'est pas encore publié. Le premier tournoi confirmé par ses organisateurs est le P2 de Gijón, du 1er au 7 mars 2027 ; un P1 à Abou Dhabi mi-février a été évoqué mais n'est pas encore officiel."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Premier Padel 2026: tutti i vincitori, le finali e le racchette dei campioni", "Premier Padel 2026: every winner, every final and the champions' rackets",
               "Premier Padel 2026: todos los ganadores, las finales y las palas de los campeones", "Premier Padel 2026 : tous les vainqueurs, les finales et les raquettes des champions")
    desc = L(f"Le {n_t} finali del Premier Padel 2026 torneo per torneo, i titoli di ogni coppia e la racchetta di ogni finalista, con il link alla scheda.",
             f"All {n_t} Premier Padel 2026 finals tournament by tournament, each pair's titles and every finalist's racket, linked to its spec page.",
             f"Las {n_t} finales de Premier Padel 2026 torneo a torneo, los títulos de cada pareja y la pala de cada finalista, con enlace a su ficha.",
             f"Les {n_t} finales du Premier Padel 2026 tournoi par tournoi, les titres de chaque paire et la raquette de chaque finaliste, avec lien vers sa fiche.")
    sommario = L(f"Tutte le finali 2026, i titoli di ogni coppia ({A(m1)} {m1n} su {n_t}) e le racchette dei finalisti.",
                 f"Every 2026 final, each pair's titles ({A(m1)} {m1n} of {n_t}) and the finalists' rackets.",
                 f"Todas las finales de 2026, los títulos de cada pareja ({A(m1)} {m1n} de {n_t}) y las palas de los finalistas.",
                 f"Toutes les finales 2026, les titres de chaque paire ({A(m1)} {m1n} sur {n_t}) et les raquettes des finalistes.")
    scrivi_articolo(ART_2026, titolo, desc, corpo + faq_htm, DATA_2026, items, [faq_ld], L("Stagione 2026", "2026 season", "Temporada 2026", "Saison 2026"))
    return ART_2026, titolo, sommario, DATA_2026


def scrivi_articolo(slug, h1, desc, corpo_html, data, items, ld_extra, crumb):
    path, alt = P("premier", slug), ALT("premier", slug)
    cr, ld = crumbs([S.home_crumb(), ("Premier Padel", P("premier")), (crumb, None)])
    lista = (f'<section class="block"><h2>{L("Le racchette dei finalisti", "The finalists\' rackets", "Las palas de los finalistas", "Les raquettes des finalistes")} ({len(items)})</h2>{griglia(ordina(items))}</section>'
             if items else "")
    corpo = f'''{cr}
<div class="intro"><div class="eyebrow">Premier Padel</div><h1>{e(h1)}</h1><p class="note">{L("Pubblicato il ", "Published on ", "Publicado el ", "Publié le ")}{S.data_txt(data)} · {L("a cura di", "by", "por", "par")} <a href="{P("autore")}">Luca Bicchieri, PadelMetrix</a></p></div>
<div class="prose">{corpo_html}<p class="note" style="margin:28px 0 56px">{L("Ti è stato utile? Seguici per i prossimi tornei:", "Found this useful? Follow us for the next tournaments:", "¿Te ha sido útil? Síguenos para los próximos torneos:", "Cet article vous a été utile ? Suivez-nous pour les prochains tournois :")} {S.social_links()}</p></div>
{lista}'''
    art = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "inLanguage": S.lang(), "datePublished": data, "dateModified": data,
           "author": S.autore(), "publisher": S.editore(), "mainEntityOfPage": SITO + path}
    S.scrivi(path, pagina(f"{h1} | PadelMetrix", desc, path, corpo, on="premier", ld=[ld, art, *ld_extra], alt=alt), alt)


# ---------------------------------------------------------------- pagina della sezione

def indice(arts):
    path, alt = P("premier"), ALT("premier")
    cr, ld = crumbs([S.home_crumb(), ("Premier Padel", None)])
    oggi = OGGI.isoformat()
    righe, prossimo = [], None
    for c, cat, a, b, txt, st in CAL_2027:
        quando = periodo(a, b) if (a and b) else g(txt)
        col = {"ok": "background:#C6F432;color:#0F3D2E", "voce": "background:#EAF0E6;color:#0F3D2E", "tbd": "background:#f1f1ee;color:#555"}[st]
        righe.append((f"<b>{e(citta(c))}</b>", cat, e(quando), f'<span style="{col};padding:2px 8px;border-radius:10px;font-size:.85em;white-space:nowrap">{e(g(STATO[st]))}</span>'))
        if prossimo is None and st == "ok" and a and a >= oggi:
            prossimo = (c, cat, a, b)
    t_cal = tab([L("Torneo", "Tournament", "Torneo", "Tournoi"), L("Categoria", "Category", "Categoría", "Catégorie"), "2027", L("Stato", "Status", "Estado", "Statut")], righe)
    box = ""
    if prossimo:
        c, cat, a, b = prossimo
        box = (f'<div class="dati-rapidi"><div class="dr-tit">{L("Prossimo torneo confermato", "Next confirmed tournament", "Próximo torneo confirmado", "Prochain tournoi confirmé")}</div>'
               f'<p style="margin:6px 0 0"><b>{e(citta(c))} {cat}</b> · {periodo(a, b)} 2027</p></div>')
    cards = "".join(
        f'<a class="acard" href="{P("premier", s)}"><div class="acov c-giocatori" aria-hidden="true"></div><div class="ab"><span class="acat">Premier Padel</span>'
        f'<b>{e(t)}</b><span class="ad">{e(d)}</span><span class="dt">{S.data_txt(dd)}</span></div></a>' for s, t, d, dd in sorted(arts, key=lambda x: x[3], reverse=True))
    fonti_cal = ", ".join(fonte(k) for k in ("review27", "tonic27"))
    corpo = f'''{cr}
<div class="intro"><h1>Premier Padel</h1><p>{L(
        "Il circuito professionistico di padel: i tornei della stagione, le finali commentate con i numeri e le racchette con cui giocano i campioni, collegate alle nostre schede.",
        "The professional padel tour: the season's tournaments, the finals analysed with numbers and the rackets the champions play with, linked to our spec pages.",
        "El circuito profesional de pádel: los torneos de la temporada, las finales analizadas con cifras y las palas con las que juegan los campeones, enlazadas a nuestras fichas.",
        "Le circuit professionnel de padel : les tournois de la saison, les finales analysées avec des chiffres et les raquettes des champions, reliées à nos fiches.")}</p></div>
<div class="prose">
{box}
<h2>{L("Calendario 2027", "2027 calendar", "Calendario 2027", "Calendrier 2027")}</h2>
<p>{L("Il calendario ufficiale 2027 non è ancora stato pubblicato. Queste sono le date già note: alcune confermate dagli organizzatori, altre anticipate dalla stampa specializzata. Le aggiorniamo appena escono quelle ufficiali.",
      "The official 2027 calendar has not been published yet. These are the dates known so far: some confirmed by the organisers, others reported by the specialist press. We will update them as soon as the official ones are out.",
      "El calendario oficial de 2027 aún no se ha publicado. Estas son las fechas conocidas: algunas confirmadas por los organizadores, otras adelantadas por la prensa especializada. Las actualizaremos en cuanto salgan las oficiales.",
      "Le calendrier officiel 2027 n'est pas encore publié. Voici les dates connues : certaines confirmées par les organisateurs, d'autres annoncées par la presse spécialisée. Nous les mettrons à jour dès la sortie des dates officielles.")}</p>
{t_cal}
<p class="note">{L("Fonti", "Sources", "Fuentes", "Sources")}: {fonti_cal}. {L("La Hexagon Cup di Madrid (21–24 gennaio) è una competizione a squadre e non fa parte del circuito Premier Padel.", "The Hexagon Cup in Madrid (21–24 January) is a team competition and is not part of the Premier Padel tour.", "La Hexagon Cup de Madrid (21–24 de enero) es una competición por equipos y no forma parte del circuito Premier Padel.", "La Hexagon Cup de Madrid (21–24 janvier) est une compétition par équipes et ne fait pas partie du circuit Premier Padel.")}</p>
<h2>{L("Articoli sui tornei", "Tournament articles", "Artículos sobre los torneos", "Articles sur les tournois")}</h2>
</div>
<div class="agrid">{cards}</div>'''
    ev = [{"@type": "SportsEvent", "name": f"Premier Padel {citta(c)} {cat} 2027", "startDate": a, "endDate": b, "sport": "Padel",
           "location": {"@type": "Place", "name": citta(c)}, "eventStatus": "https://schema.org/EventScheduled"}
          for c, cat, a, b, _, st in CAL_2027 if st == "ok" and a and b]
    ld_ev = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "item": x} for i, x in enumerate(ev, 1)]}
    S.scrivi(path, pagina(L("Premier Padel: calendario 2027, risultati e racchette dei campioni | PadelMetrix", "Premier Padel: 2027 calendar, results and the champions' rackets | PadelMetrix",
                            "Premier Padel: calendario 2027, resultados y palas de los campeones | PadelMetrix", "Premier Padel : calendrier 2027, résultats et raquettes des champions | PadelMetrix"),
                          L("Il calendario Premier Padel 2027 con le date già note, le finali della stagione commentate e le racchette dei campioni.",
                            "The Premier Padel 2027 calendar with the dates known so far, the season's finals analysed and the champions' rackets.",
                            "El calendario Premier Padel 2027 con las fechas conocidas, las finales de la temporada analizadas y las palas de los campeones.",
                            "Le calendrier Premier Padel 2027 avec les dates connues, les finales de la saison analysées et les raquettes des champions."),
                          path, corpo, on="premier", ld=[ld, ld_ev], alt=alt), alt)


def main():
    db = carica()
    S.PAGINE.clear()
    for l in LINGUE:
        set_lang(l)
        arts = [stagione_2026(db)]
        indice(arts)
    set_lang("it")
    (ROOT / "scripts" / "pagine_premier.json").write_text(json.dumps(S.PAGINE, indent=0), encoding="utf-8")
    print(len(S.PAGINE), "pagine Premier Padel generate")


if __name__ == "__main__":
    main()
