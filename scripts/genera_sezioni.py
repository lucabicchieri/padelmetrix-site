#!/usr/bin/env python3
"""Genera le pagine di sezione in it/en/es: Racchette (con filtri), marche, confronti, guide, Bambini."""
import json
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sito as S  # noqa: E402
from sito import (ROOT, SITO, e, L, P, ALT, tr, carica, coppie, confronto_url, confronto_slug, crumbs, pagina, griglia, ordina,  # noqa: E402
                  FORMA, LIVN, STILEN, LIV, euro, numero, url_r, LINGUE, set_lang, data_riga)
import traduci as T  # noqa: E402


def scrivi(path, html_txt, alt):
    S.scrivi(path, html_txt, alt)


def H():
    return S.home_crumb()


# ---------------------------------------------------------------- Racchette (elenco con filtri)

def filtri_js():
    uno, piu = L("racchetta", "racket", "pala", "raquette"), L("racchette", "rackets", "palas", "raquettes")
    altre = L("Mostra altre", "Show more", "Mostrar más", "Afficher plus")
    return """<script>
(function(){
var q=new URLSearchParams(location.search);var f=document.getElementById('filtri');if(!f)return;
function nz(s){return (s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}
var cards=[].slice.call(document.querySelectorAll('.rgrid .rcard'));var out=document.getElementById('conta');
var K=['marca','forma','tatto','livello','stile','cat','prezzo','q'],PASSO=24,lim=PASSO;
var det=document.getElementById('fdet'),nf=document.getElementById('nf'),box=document.getElementById('altre'),btn=box&&box.querySelector('button');
K.forEach(function(k){var el=f.elements[k];if(el&&q.get(k))el.value=q.get(k);});
if(det&&(window.innerWidth>=860||K.some(function(k){return k!=='q'&&q.get(k)})))det.open=true;
function run(){var v={},att=0;K.forEach(function(k){v[k]=(f.elements[k].value||'').toLowerCase();if(k!=='q'&&v[k])att++;});
if(nf)nf.textContent=att?att:'';
var n=0;cards.forEach(function(c){var d=c.dataset,ok=true;
if(v.marca&&d.marca!==v.marca)ok=false;if(v.forma&&d.forma!==v.forma)ok=false;if(v.tatto&&d.tatto!==v.tatto)ok=false;if(v.livello&&d.livello!==v.livello)ok=false;
if(v.stile&&d.stile!==v.stile)ok=false;if(v.cat&&d.cat!==v.cat)ok=false;
if(v.prezzo&&(!d.prezzo||parseFloat(d.prezzo)>parseFloat(v.prezzo)))ok=false;if(v.q&&nz(d.nome).indexOf(nz(v.q).trim())<0)ok=false;
if(ok)n++;c.hidden=!(ok&&n<=lim);c.style.display='';});out.textContent=n+(n===1?' %s':' %s');
if(box){box.hidden=n<=lim;if(btn)btn.textContent='%s ('+(n-lim)+')';}}
function reset(){lim=PASSO;run();}
if(btn)btn.addEventListener('click',function(){lim+=PASSO*2;run();});
f.addEventListener('input',reset);f.addEventListener('change',reset);run();})();
</script>""" % (uno, piu, altre)


def opt(vals, sel_label):
    return f'<option value="">{sel_label}</option>' + "".join(f'<option value="{v}">{e(l)}</option>' for v, l in vals)


def elenco(db):
    marche = sorted({(n["marca_slug"], n["marca"]) for n in db}, key=lambda x: x[1].lower())
    tutte, tutti = L("Tutte", "All", "Todas", "Toutes"), L("Tutti", "All", "Todos", "Tous")
    prezzi = [(str(x), L(f"fino a {x} €", f"up to €{x}", f"hasta {x} €", f"jusqu'à {x} €")) for x in (100, 150, 200, 300)]
    form = f'''<form class="filtri" id="filtri" onsubmit="return false">
<label class="fq"><input name="q" type="search" placeholder="{L("Cerca modello o giocatore", "Search model or player", "Busca modelo o jugador", "Chercher un modèle ou un joueur")}" aria-label="{L("Cerca", "Search", "Buscar", "Rechercher")}"></label>
<details class="fdet" id="fdet"><summary>{L("Filtri", "Filters", "Filtros", "Filtres")} <span class="nf" id="nf"></span></summary><div class="fsel">
<label>{L("Marca", "Brand", "Marca", "Marque")}<select name="marca">{opt(marche, tutte)}</select></label>
<label>{L("Forma", "Shape", "Forma", "Forme")}<select name="forma">{opt(list(S.forme_d().items()), tutte)}</select></label>
<label>{L("Tatto", "Feel", "Tacto", "Toucher")}<select name="tatto">{opt(list(S.TATTI().items()), tutti)}</select></label>
<label>{L("Livello", "Level", "Nivel", "Niveau")}<select name="livello">{opt([(k, LIVN(k)) for k in LIV], tutti)}</select></label>
<label>{L("Stile", "Style", "Estilo", "Style")}<select name="stile">{opt(list(S.stili_d().items()), tutti)}</select></label>
<label>{L("Per chi", "For", "Para quién", "Pour qui")}<select name="cat">{opt([("adulto", L("Adulto", "Adult", "Adulto", "Adulte")), ("donna", L("Modelli femminili", "Women's models", "Modelos femeninos", "Modèles femme")), ("junior", "Junior")], tutti)}</select></label>
<label>{L("Prezzo di listino", "List price", "Precio de lista", "Prix public")}<select name="prezzo">{opt(prezzi, L("Qualsiasi", "Any", "Cualquiera", "Peu importe"))}</select></label>
</div></details>
</form>'''
    cr, ld = crumbs([H(), (L("Racchette", "Rackets", "Palas", "Raquettes"), None)])
    nm = len(marche)
    # In cima le racchette più recenti che hanno la foto, alternando le marche
    vetrina = sorted(db, key=lambda n: (-n["anno"], 0 if n.get("asin") else 1, n["nome"], n["marca"]))
    corpo = f'''{cr}
<div class="intro"><h1>{L("Racchette da padel 2026 e 2027", "Padel rackets 2026 and 2027", "Palas de pádel 2026 y 2027", "Raquettes de padel 2026 et 2027")}</h1>
<p>{L(f"{len(db)} racchette di {nm} marche con dati tecnici, sintesi delle recensioni e modelli simili. Filtra per marca, forma, tatto, livello, stile e prezzo, oppure fai il <a href=\"{P('selettore')}\">test in 2 minuti</a> o leggi le <a href=\"{P('guide')}\">guide alla scelta</a>.",
      f"{len(db)} rackets from {nm} brands with specs, review summaries and similar models. Filter by brand, shape, feel, level, style and price, or take the <a href=\"{P('selettore')}\">2-minute quiz</a> or read the <a href=\"{P('guide')}\">buying guides</a>.",
      f"{len(db)} palas de {nm} marcas con datos técnicos, resumen de reseñas y modelos similares. Filtra por marca, forma, tacto, nivel, estilo y precio, o haz el <a href=\"{P('selettore')}\">test de 2 minutos</a> o lee las <a href=\"{P('guide')}\">guías de compra</a>.", f"{len(db)} raquettes de {nm} marques avec fiches techniques, synthèse des avis et modèles similaires. Filtrez par marque, forme, toucher, niveau, style et prix, ou faites le <a href=\"{P('selettore')}\">test en 2 minutes</a> ou lisez les <a href=\"{P('guide')}\">guides d'achat</a>.")}</p></div>
<div class="marche scorri">{"".join(f'<a href="{P("marche", s)}">{e(m)}</a>' for s, m in marche)}</div>
{form}
<p class="conta" id="conta">{len(db)} {L("racchette", "rackets", "palas", "raquettes")}</p>
{griglia(vetrina, 24)}
<div class="altre" id="altre" hidden><button type="button"></button></div>
<p style="border:2px solid #C6F432;border-radius:12px;padding:16px 20px;background:#F4FBE3;margin:16px 0 24px">{L("<b>Nuovo al padel?</b> Prima di scegliere la racchetta leggi", "<b>New to padel?</b> Before choosing a racket, read", "<b>¿Nuevo en el pádel?</b> Antes de elegir la pala, lee", "<b>Nouveau au padel ?</b> Avant de choisir votre raquette, lisez")} <a href="{P("articoli", "regolamento-padel-regole-spiegate")}">{L("il regolamento del padel spiegato semplice", "the padel rules explained simply", "el reglamento del pádel explicado fácil", "les règles du padel expliquées simplement")}</a>: {L("servizio, pareti, punteggio e Star Point.", "serve, walls, scoring and Star Point.", "saque, paredes, tanteo y Star Point.", "service, vitres, score et Star Point.")}</p>
<p>{L("<b>Cerchi un regalo?</b> Vedi le", "<b>Looking for a gift?</b> See our", "<b>¿Buscas un regalo?</b> Mira nuestras", "<b>Vous cherchez un cadeau ?</b> Voir nos")} <a href="{P("articoli", "idee-regalo-natale-padel")}">{L("idee regalo per chi gioca a padel", "gift ideas for padel players", "ideas de regalo para quien juega al pádel", "idées cadeaux pour les joueurs de padel")}</a>{L(", divise per budget e per persona.", ", sorted by budget and by person.", ", por presupuesto y por persona.", ", par budget et par personne.")}</p>'''
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "numberOfItems": len(db),
                "itemListElement": [{"@type": "ListItem", "position": i, "url": SITO + url_r(n), "name": n["titolo"]} for i, n in enumerate(ordina(db), 1)]}
    path = P("racchette")
    scrivi(path, pagina(L("Racchette da padel 2026 e 2027: schede tecniche, confronti e filtri | PadelMetrix",
                          "Padel rackets 2026 and 2027: specs, comparisons and filters | PadelMetrix",
                          "Palas de pádel 2026 y 2027: fichas técnicas, comparativas y filtros | PadelMetrix", "Raquettes de padel 2026 et 2027 : fiches techniques, comparaisons et filtres | PadelMetrix"),
                        L(f"{len(db)} racchette da padel di {nm} marche: dati tecnici, opinioni e modelli simili. Filtra per livello, forma, peso, prezzo e marca.",
                          f"{len(db)} padel rackets from {nm} brands: specs, reviews and similar models. Filter by level, shape, weight, price and brand.",
                          f"{len(db)} palas de pádel de {nm} marcas: datos técnicos, opiniones y modelos similares. Filtra por nivel, forma, peso, precio y marca.", f"{len(db)} raquettes de padel de {nm} marques : fiches techniques, avis et modèles similaires. Filtrez par niveau, forme, poids, prix et marque."),
                        path, corpo, on="racchette", ld=[ld, itemlist], extra_js=filtri_js(), alt=ALT("racchette")), ALT("racchette"))


# ---------------------------------------------------------------- Marche

def e_(a):
    a = [str(x) for x in a]
    c = L(" e ", " and ", " y ", " et ")
    return a[0] if len(a) == 1 else ", ".join(a[:-1]) + c + a[-1]


def marche(db, pairs):
    per_marca = {}
    for n in db:
        per_marca.setdefault((n["marca_slug"], n["marca"]), []).append(n)
    per = {n["slug"]: n for n in db}
    voci = []
    R = L("Racchette", "Rackets", "Palas", "Raquettes")
    for (ms, m), items in sorted(per_marca.items(), key=lambda kv: -len(kv[1])):
        anni = sorted({n["anno"] for n in items}, reverse=True)
        anni_txt = e_(sorted(anni))
        forme = {}
        for n in items:
            if n["forma"]:
                forme[n["forma"]] = forme.get(n["forma"], 0) + 1
        forme_txt = ", ".join(f"{c} {FORMA(f).lower()}" for f, c in sorted(forme.items(), key=lambda kv: -kv[1]))
        gioc = sorted({n["giocatore"] for n in items if n["giocatore"] and "ispirata" not in n["giocatore"]})
        junior = [n for n in items if n["categoria"] == "junior"]
        sezioni = ""
        for a in anni:
            sub = ordina([n for n in items if n["anno"] == a])
            sezioni += f'<section class="block"><h2>{L(f"Racchette {e(m)} {a}", f"{e(m)} rackets {a}", f"Palas {e(m)} {a}", f"Raquettes {e(m)} {a}")}</h2>{griglia(sub)}</section>'
        mp = [(x, y) for x, y in pairs if per[x]["marca"] == m or per[y]["marca"] == m]
        conf = ""
        if mp:
            conf = f'<section class="block"><h2>{L("Confronti con racchette " + e(m), "Comparisons with " + e(m) + " rackets", "Comparativas con palas " + e(m), "Comparaisons avec les raquettes " + e(m))}</h2><ul class="lista-link">' + "".join(
                f'<li><a href="{confronto_url(x, y)}">{e(per[x]["nome"])} vs {e(per[y]["nome"])}</a></li>' for x, y in mp) + "</ul></section>"
        cr, ld = crumbs([H(), (R, P("racchette")), (m, None)])
        intro = L(f"Nel database ci sono {len(items)} racchette {m} delle collezioni {anni_txt}",
                  f"The database holds {len(items)} {m} rackets from the {anni_txt} collections",
                  f"En la base de datos hay {len(items)} palas {m} de las colecciones {anni_txt}", f"La base de données compte {len(items)} raquettes {m} des collections {anni_txt}")
        intro += f": {forme_txt}." if forme_txt else "."
        if gioc:
            intro += L(" Tra i modelli dei giocatori professionisti: ", " Pro player models include: ", " Entre los modelos de jugadores profesionales: ", " Parmi les modèles des joueurs professionnels : ") + ", ".join(gioc[:6]) + "."
        if junior:
            intro += " " + (L(f"{len(junior)} è un modello junior.", f"{len(junior)} is a junior model.", f"{len(junior)} es un modelo junior.", f"{len(junior)} est un modèle junior.") if len(junior) == 1
                            else L(f"{len(junior)} sono modelli junior.", f"{len(junior)} are junior models.", f"{len(junior)} son modelos junior.", f"{len(junior)} sont des modèles junior."))
        h1 = L(f"Racchette {e(m)} {anni_txt}", f"{e(m)} padel rackets {anni_txt}", f"Palas {e(m)} {anni_txt}", f"Raquettes de padel {e(m)} {anni_txt}")
        corpo = f'''{cr}
<div class="intro"><h1>{h1}</h1><p>{e(intro)} {L("Ogni scheda riporta dati tecnici, a chi è adatta e le alternative più vicine.", "Each page lists the specs, who it suits and the closest alternatives.", "Cada ficha incluye datos técnicos, para quién es y las alternativas más cercanas.", "Chaque fiche présente les caractéristiques, le profil de joueur visé et les alternatives les plus proches.")}</p></div>
{sezioni}{conf}'''
        title = L(f"Racchette {m} {anni_txt}: tutti i {len(items)} modelli a confronto | PadelMetrix",
                  f"{m} padel rackets {anni_txt}: all {len(items)} models compared | PadelMetrix",
                  f"Palas {m} {anni_txt}: los {len(items)} modelos comparados | PadelMetrix", f"Raquettes de padel {m} {anni_txt} : les {len(items)} modèles comparés | PadelMetrix")
        desc = L(f"Tutte le racchette da padel {m} {anni_txt}: {len(items)} schede con peso, forma, livello, opinioni e confronti tra modelli.",
                 f"All {m} padel rackets {anni_txt}: {len(items)} pages with weight, shape, level, reviews and model comparisons.",
                 f"Todas las palas de pádel {m} {anni_txt}: {len(items)} fichas con peso, forma, nivel, opiniones y comparativas entre modelos.", f"Toutes les raquettes de padel {m} {anni_txt} : {len(items)} fiches avec poids, forme, niveau, avis et comparaisons entre modèles.")
        path = P("marche", ms)
        scrivi(path, pagina(title, desc, path, corpo, on="racchette", ld=[ld], alt=ALT("marche", ms)), ALT("marche", ms))
        voci.append((ms, m, len(items)))
    cr, ld = crumbs([H(), (L("Marche", "Brands", "Marcas", "Marques"), None)])
    corpo = f'''{cr}<div class="intro"><h1>{L("Marche di racchette da padel", "Padel racket brands", "Marcas de palas de pádel", "Marques de raquettes de padel")}</h1><p>{L(f"Le {len(voci)} marche presenti nel database, con tutti i modelli delle collezioni 2026 e 2027.", f"The {len(voci)} brands in the database, with all models from the 2026 and 2027 collections.", f"Las {len(voci)} marcas de la base de datos, con todos los modelos de las colecciones 2026 y 2027.", f"Les {len(voci)} marques de la base de données, avec tous les modèles des collections 2026 et 2027.")}</p></div>
<ul class="lista-link">{"".join(f'<li><a href="{P("marche", s)}">{L(f"Racchette {e(m)}", f"{e(m)} rackets", f"Palas {e(m)}", f"Raquettes {e(m)}")}</a> · {c}</li>' for s, m, c in voci)}</ul>'''
    path = P("marche")
    scrivi(path, pagina(L("Marche di racchette da padel: Bullpadel, Nox, Adidas, Head e altre | PadelMetrix",
                          "Padel racket brands: Bullpadel, Nox, Adidas, Head and more | PadelMetrix",
                          "Marcas de palas de pádel: Bullpadel, Nox, Adidas, Head y más | PadelMetrix", "Marques de raquettes de padel : Bullpadel, Nox, Adidas, Head et plus | PadelMetrix"),
                        L("Tutte le marche di racchette da padel nel database PadelMetrix, con i modelli 2026 e 2027 di ciascuna.",
                          "All padel racket brands in the PadelMetrix database, with each brand's 2026 and 2027 models.",
                          "Todas las marcas de palas de pádel de la base de datos PadelMetrix, con los modelos 2026 y 2027 de cada una.", "Toutes les marques de raquettes de padel de la base PadelMetrix, avec les modèles 2026 et 2027 de chaque marque."),
                        path, corpo, on="racchette", ld=[ld], alt=ALT("marche")), ALT("marche"))


# ---------------------------------------------------------------- Confronti

def righe_cmp():
    return [(L("Marca", "Brand", "Marca", "Marque"), lambda n: n["marca"]), (L("Collezione", "Collection", "Colección", "Collection"), lambda n: str(n["anno"])),
            (L("Giocatore", "Player", "Jugador", "Joueur"), lambda n: n["giocatore"] if not n["giocatore"] or "ispirata" not in n["giocatore"] else tr(n["giocatore"])),
            (L("Forma", "Shape", "Forma", "Forme"), lambda n: FORMA(n["forma"])), (L("Peso", "Weight", "Peso", "Poids"), lambda n: n["peso"]),
            (L("Bilanciamento", "Balance", "Balance", "Équilibre"), lambda n: tr(n["bilanciamento"]) if isinstance(n["bilanciamento"], str) else None),
            (L("Nucleo", "Core", "Núcleo", "Noyau"), lambda n: tr(n["nucleo"]) if isinstance(n["nucleo"], str) else None),
            (L("Superficie", "Face", "Cara", "Surface"), lambda n: tr(n["superficie"])),
            (L("Tatto", "Feel", "Tacto", "Toucher"), lambda n: tr(n["sensazione"]) if isinstance(n["sensazione"], str) else None),
            (L("Livello", "Level", "Nivel", "Niveau"), lambda n: LIVN(n["livello"])),
            (L("Stile", "Style", "Estilo", "Style"), lambda n: STILEN(n["stile"])),
            (L("Prezzo di listino", "List price", "Precio de lista", "Prix public"), lambda n: euro(n["prezzo"]) if n["prezzo"] else None)]


def verdetto(a, b):
    an, bn = a["nome"], b["nome"]
    frasi = []
    if a["marca"] == b["marca"] and a["modello"] == b["modello"]:
        frasi.append(L(f"Sono due versioni dello stesso modello: la {an} e la {bn}.", f"These are two versions of the same model: the {an} and the {bn}.",
                       f"Son dos versiones del mismo modelo: la {an} y la {bn}.", f"Ce sont deux versions du même modèle : la {an} et la {bn}."))
    comune = []
    if a["forma"] and a["forma"] == b["forma"]:
        comune.append(L(f"forma {FORMA(a['forma']).lower()}", f"{FORMA(a['forma']).lower()} shape", f"forma {FORMA(a['forma']).lower()}", f"forme {FORMA(a['forma']).lower()}"))
    if a["livello"] and a["livello"] == b["livello"]:
        comune.append(L(f"livello {LIVN(a['livello']).lower()}", f"{LIVN(a['livello']).lower()} level", f"nivel {LIVN(a['livello']).lower()}", f"niveau {LIVN(a['livello']).lower()}"))
    if a["stile"] and a["stile"] == b["stile"]:
        comune.append(L(f"stile {STILEN(a['stile']).lower()}", f"{STILEN(a['stile']).lower()} style", f"estilo {STILEN(a['stile']).lower()}", f"style {STILEN(a['stile']).lower()}"))
    if comune:
        frasi.append(L("Hanno in comune ", "They share ", "Tienen en común ", "Elles ont en commun : ") + ", ".join(comune) + ".")
    diff = []
    if a["forma"] and b["forma"] and a["forma"] != b["forma"]:
        fa, fb = FORMA(a["forma"]).lower(), FORMA(b["forma"]).lower()
        diff.append(L(f"la {an} è {fa}, la {bn} {fb}", f"the {an} is {fa}, the {bn} {fb}", f"la {an} es {fa}, la {bn} {fb}", f"la {an} a une forme {fa}, la {bn} {fb}"))
    if a["peso"] and b["peso"] and a["peso"] != b["peso"]:
        diff.append(L(f"pesano {a['peso']} contro {b['peso']}", f"they weigh {a['peso']} versus {b['peso']}", f"pesan {a['peso']} frente a {b['peso']}", f"elles pèsent {a['peso']} contre {b['peso']}"))
    if a["livello"] and b["livello"] and a["livello"] != b["livello"]:
        la, lb = LIVN(a["livello"]).lower(), LIVN(b["livello"]).lower()
        diff.append(L(f"il livello indicato è {la} per la prima e {lb} per la seconda", f"the stated level is {la} for the first and {lb} for the second",
                      f"el nivel indicado es {la} para la primera y {lb} para la segunda", f"le niveau indiqué est {la} pour la première et {lb} pour la seconde"))
    if a["prezzo"] and b["prezzo"] and abs(a["prezzo"] - b["prezzo"]) >= 20:
        c = a if a["prezzo"] < b["prezzo"] else b
        lo, hi = euro(min(a["prezzo"], b["prezzo"])), euro(max(a["prezzo"], b["prezzo"]))
        diff.append(L(f"la {c['nome']} costa meno di listino ({lo} contro {hi})", f"the {c['nome']} has a lower list price ({lo} versus {hi})",
                      f"la {c['nome']} cuesta menos de lista ({lo} frente a {hi})", f"la {c['nome']} est moins chère au prix public ({lo} contre {hi})"))
    if diff:
        frasi.append(L("Le differenze principali: ", "The main differences: ", "Las principales diferencias: ", "Les principales différences : ") + "; ".join(diff) + ".")
    elif not comune:
        frasi.append(L("I dati dichiarati sono vicini: conviene guardare le schede complete.", "The declared data are close: check the full pages.",
                       "Los datos declarados son parecidos: conviene mirar las fichas completas.", "Les données déclarées sont proches : consultez les fiches complètes."))
    out = " ".join(frasi)
    return out[0].upper() + out[1:] if out else out


def barre_doppie(a, b):
    va, vb = a["val"], b["val"]
    if not (va and vb and va.get("titolo") == vb.get("titolo") and va.get("scala") == vb.get("scala")):
        return ""
    nomi = [v["nome"] for v in va["voci"]]
    righe = ""
    for nm in nomi:
        x = next((v["valore"] for v in va["voci"] if v["nome"] == nm), None)
        y = next((v["valore"] for v in vb["voci"] if v["nome"] == nm), None)
        if x is None or y is None:
            continue
        righe += f'<tr><td>{e(tr(nm))}</td><td>{numero(x)}</td><td>{numero(y)}</td></tr>'
    if not righe:
        return ""
    fonte = va["titolo"].replace("Valutazioni di ", "").replace("Valutazioni del ", "").replace("Valutazioni ", "")
    return f'''<h2>{L("Punteggi a confronto", "Scores compared", "Puntuaciones comparadas", "Notes comparées")}</h2><div class="tablebox"><table class="tab"><thead><tr><th>{e(tr(va["titolo"]))} ({L("su", "out of", "sobre", "sur")} {va["scala"]})</th><th>{e(a["nome"])}</th><th>{e(b["nome"])}</th></tr></thead><tbody>{righe}</tbody></table></div>
<p class="note">{L(f"Punteggi pubblicati da fonti esterne ({e(tr(fonte))}), riportati come sono. Il punteggio PadelMetrix arriverà con il nostro metodo di valutazione.",
                   f"Scores published by external sources ({e(tr(fonte))}), reported as they are. The PadelMetrix score will follow with our own rating method.",
                   f"Puntuaciones publicadas por fuentes externas ({e(tr(fonte))}), tal cual. La puntuación PadelMetrix llegará con nuestro método de valoración.", f"Notes publiées par des sources externes ({e(tr(fonte))}), reprises telles quelles. La note PadelMetrix arrivera avec notre propre méthode d'évaluation.")}</p>'''


def confronti(db, pairs):
    per = {n["slug"]: n for n in db}
    C = L("Confronta", "Compare", "Comparar", "Comparer")
    for x, y in pairs:
        a, b = per[x], per[y]
        righe = ""
        for lab, fn in righe_cmp():
            va, vb = fn(a), fn(b)
            if va or vb:
                cap = (lambda v: v[0].upper() + v[1:] if v and S.lang() != "it" else v)
                righe += f"<tr><td>{lab}</td><td>{e(cap(va) or '—')}</td><td>{e(cap(vb) or '—')}</td></tr>"
        pa, pb = a["d"]["pagina"], b["d"]["pagina"]

        def scelta(p, q):
            v = [t for t in p.get("adatta", []) if t not in q.get("adatta", [])] + [t for t in p.get("pro", []) if t not in q.get("pro", [])]
            return (v or p.get("adatta", []))[:3]
        ad_a, ad_b = scelta(pa, pb), scelta(pb, pa)
        altri = [(p, q) for p, q in pairs if (p, q) != (x, y) and ({p, q} & {x, y})][:8]
        altri_html = ""
        if altri:
            altri_html = f'<h2>{L("Altri confronti", "Other comparisons", "Otras comparativas", "Autres comparaisons")}</h2><ul class="lista-link">' + "".join(
                f'<li><a href="{confronto_url(p, q)}">{e(per[p]["nome"])} vs {e(per[q]["nome"])}</a></li>' for p, q in altri) + "</ul>"
        cs = confronto_slug(x, y)
        path = P("confronta", cs)
        alt = ALT("confronta", cs)
        tit = f"{a['titolo']} vs {b['titolo']}"
        cr, ld = crumbs([H(), (C, P("confronta")), (f"{a['nome']} vs {b['nome']}", None)])

        def box(n, ad):
            nm = e(n["nome"])
            return (f'<div class="card"><h2>{L(f"Scegli la {nm} se", f"Choose the {nm} if", f"Elige la {nm} si", f"Choisissez la {nm} si")}</h2><ul class="clean">{"".join(f"<li>{e(tr(t))}</li>" for t in ad)}</ul>'
                    f'<p><a href="{url_r(n)}">{L(f"Scheda completa della {nm}", f"Full page of the {nm}", f"Ficha completa de la {nm}", f"Fiche complète de la {nm}")}</a></p></div>')
        corpo = f'''{cr}
<div class="intro"><h1>{e(a["nome"])} vs {e(b["nome"])}</h1><p>{e(verdetto(a, b))}</p></div>
<div class="prose" style="max-width:none">
<h2>{L("Dati tecnici a confronto", "Specs compared", "Datos técnicos comparados", "Caractéristiques comparées")}</h2>
<div class="tablebox"><table class="tab"><thead><tr><th></th><th><a href="{url_r(a)}">{e(a["titolo"])}</a></th><th><a href="{url_r(b)}">{e(b["titolo"])}</a></th></tr></thead><tbody>{righe}</tbody></table></div>
<p class="note">{L('Dati dalle schede PadelMetrix, che citano le fonti di ogni valore. "—" indica un dato non dichiarato.', 'Data from the PadelMetrix pages, which cite the source of every value. "—" means the value is not stated.', 'Datos de las fichas PadelMetrix, que citan la fuente de cada valor. "—" indica un dato no declarado.', 'Données issues des fiches PadelMetrix, qui citent la source de chaque valeur. « — » signifie que la valeur n\'est pas déclarée.')}</p>
{barre_doppie(a, b)}
<h2>{L("Quale scegliere", "Which one to choose", "Cuál elegir", "Laquelle choisir")}</h2>
<div class="vs">
{box(a, ad_a)}
{box(b, ad_b)}
</div>
{altri_html}
</div>'''
        desc = L(f"{tit}: differenze di peso, forma, livello e prezzo, punteggi e quale scegliere in base al tuo gioco.",
                 f"{tit}: differences in weight, shape, level and price, scores and which one to choose for your game.",
                 f"{tit}: diferencias de peso, forma, nivel y precio, puntuaciones y cuál elegir según tu juego.", f"{tit} : différences de poids, de forme, de niveau et de prix, notes et laquelle choisir selon votre jeu.")
        scrivi(path, pagina(L(f"{tit}: differenze e quale scegliere | PadelMetrix", f"{tit}: differences and which to choose | PadelMetrix", f"{tit}: diferencias y cuál elegir | PadelMetrix", f"{tit} : différences et laquelle choisir | PadelMetrix"),
                            desc[:300], path, corpo, on="confronta", ld=[ld], alt=alt), alt)

    # hub con strumento
    indice = [{k: n[k] for k in ("slug", "titolo", "nome", "marca", "anno", "peso", "livello", "stile", "forma", "prezzo", "giocatore", "superficie")} for n in ordina(db)]
    for i in indice:
        i["livello"] = LIVN(i["livello"])
        i["stile"] = STILEN(i["stile"])
        i["forma"] = FORMA(i["forma"])
        i["superficie"] = tr(i["superficie"])
        i["url"] = P("racchette", i["slug"])
        i["prezzo"] = euro(i["prezzo"]) if i["prezzo"] else None
    pairkeys = [f"{x}|{y}" for x, y in pairs]
    opts = "".join(f'<option value="{n["slug"]}">{e(n["titolo"])}</option>' for n in sorted(db, key=lambda n: n["titolo"]))
    labels = [[L("Marca", "Brand", "Marca", "Marque"), "marca"], [L("Collezione", "Collection", "Colección", "Collection"), "anno"], [L("Giocatore", "Player", "Jugador", "Joueur"), "giocatore"],
              [L("Forma", "Shape", "Forma", "Forme"), "forma"], [L("Peso", "Weight", "Peso", "Poids"), "peso"], [L("Superficie", "Face", "Cara", "Surface"), "superficie"],
              [L("Livello", "Level", "Nivel", "Niveau"), "livello"], [L("Stile", "Style", "Estilo", "Style"), "stile"], [L("Prezzo di listino", "List price", "Precio de lista", "Prix public"), "prezzo"]]
    base_c = P("confronta")
    tool_js = "<script>var IDX=" + json.dumps(indice, ensure_ascii=False) + ";var PAIRS=" + json.dumps(pairkeys) + ";var LAB=" + json.dumps(labels, ensure_ascii=False) + ";var BASE=" + json.dumps(base_c) + ";var FULL=" + json.dumps(L("Confronti completi già spiegati", "Full comparisons already explained", "Comparativas completas ya explicadas", "Comparaisons complètes déjà expliquées"), ensure_ascii=False) + ";var DIFF=" + json.dumps(L("Le righe evidenziate sono quelle in cui le racchette sono diverse.", "Highlighted rows are where the rackets differ.", "Las filas resaltadas son aquellas en las que las palas son distintas.", "Les lignes surlignées sont celles où les raquettes diffèrent."), ensure_ascii=False) + """;
(function(){var sel=[1,2,3,4].map(function(i){return document.getElementById('r'+i);}),out=document.getElementById('cmp-out');
var q=new URLSearchParams(location.search).get('r');if(q){q.split(',').slice(0,4).forEach(function(v,i){if(v)sel[i].value=v;});}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function get(s){for(var i=0;i<IDX.length;i++)if(IDX[i].slug===s)return IDX[i];return null;}
function run(){var rs=[],seen={};sel.forEach(function(x){var r=get(x.value);if(r&&!seen[r.slug]){seen[r.slug]=1;rs.push(r);}});
if(rs.length<2){out.innerHTML='';if(history.replaceState)history.replaceState(null,'',location.pathname+(rs.length?'?r='+rs[0].slug:''));return;}
if(history.replaceState)history.replaceState(null,'',location.pathname+'?r='+rs.map(function(r){return r.slug;}).join(','));
var h='<div class="tablebox"><table class="tab cmp-n'+rs.length+'"><thead><tr><th></th>';rs.forEach(function(r){h+='<th><a href="'+r.url+'">'+esc(r.titolo)+'</a></th>';});h+='</tr></thead><tbody>';
LAB.forEach(function(l){var v=rs.map(function(r){return r[l[1]];});if(!v.some(function(x){return x;}))return;var d=v.some(function(x){return String(x||'')!==String(v[0]||'');});
h+='<tr'+(d?' class="diff"':'')+'><td>'+l[0]+'</td>';v.forEach(function(x){h+='<td>'+esc(x||'—')+'</td>';});h+='</tr>';});
h+='</tbody></table></div><p class="note">'+DIFF+'</p>';var links=[];
for(var a=0;a<rs.length;a++)for(var b=a+1;b<rs.length;b++){var k=[rs[a].slug,rs[b].slug].sort();if(PAIRS.indexOf(k.join('|'))>=0)links.push('<a class="btn" href="'+BASE+k.join('-vs-')+'/">'+esc(rs[a].nome)+' vs '+esc(rs[b].nome)+'</a>');}
if(links.length)h+='<p><b>'+FULL+'</b></p><p class="cmp-links">'+links.join(' ')+'</p>';
out.innerHTML=h;}
sel.forEach(function(x){x.addEventListener('change',run);});run();})();
</script>"""
    elenco_c = '<ul class="lista-link">' + "".join(
        f'<li><a href="{confronto_url(x, y)}">{e(per[x]["nome"])} vs {e(per[y]["nome"])}</a></li>'
        for x, y in sorted(pairs, key=lambda p: (per[p[0]]["marca"], per[p[0]]["nome"]))) + "</ul>"
    cr, ld = crumbs([H(), (C, None)])
    r1, r2 = L("Prima racchetta", "First racket", "Primera pala", "Première raquette"), L("Seconda racchetta", "Second racket", "Segunda pala", "Deuxième raquette")
    r3, r4 = L("Terza racchetta (facoltativa)", "Third racket (optional)", "Tercera pala (opcional)", "Troisième raquette (facultatif)"), L("Quarta racchetta (facoltativa)", "Fourth racket (optional)", "Cuarta pala (opcional)", "Quatrième raquette (facultatif)")
    corpo = f'''{cr}
<div class="intro"><h1>{L("Confronta racchette da padel", "Compare padel rackets", "Compara palas de pádel", "Comparer des raquettes de padel")}</h1><p>{L(f"Scegli da due a quattro racchette e guarda subito dove si differenziano: peso, forma, materiali, livello e prezzo. Sotto trovi i {len(pairs)} confronti più cercati, già spiegati.",
       f"Pick two to four rackets and see at once where they differ: weight, shape, materials, level and price. Below are the {len(pairs)} most searched comparisons, already explained.",
       f"Elige de dos a cuatro palas y mira enseguida en qué se diferencian: peso, forma, materiales, nivel y precio. Debajo tienes las {len(pairs)} comparativas más buscadas, ya explicadas.", f"Choisissez de deux à quatre raquettes et voyez tout de suite ce qui les distingue : poids, forme, matériaux, niveau et prix. Voici les {len(pairs)} comparaisons les plus recherchées, déjà expliquées.")}</p></div>
<form class="cmp-tool" onsubmit="return false"><select id="r1" aria-label="{r1}"><option value="">{r1}</option>{opts}</select>
<select id="r2" aria-label="{r2}"><option value="">{r2}</option>{opts}</select>
<select id="r3" aria-label="{r3}"><option value="">{r3}</option>{opts}</select>
<select id="r4" aria-label="{r4}"><option value="">{r4}</option>{opts}</select></form>
<div id="cmp-out"></div>
<section class="block"><h2>{L("Confronti più cercati", "Most searched comparisons", "Comparativas más buscadas", "Comparaisons les plus recherchées")}</h2>{elenco_c}</section>'''
    path = P("confronta")
    scrivi(path, pagina(L("Confronto racchette padel: metti a confronto fino a 4 modelli | PadelMetrix", "Padel racket comparison: compare up to 4 models side by side | PadelMetrix",
                          "Comparador de palas de pádel: compara hasta 4 modelos | PadelMetrix", "Comparateur de raquettes de padel : jusqu'à 4 modèles côte à côte | PadelMetrix"),
                        L(f"Confronta fino a quattro racchette da padel per peso, forma, materiali, livello e prezzo. {len(pairs)} confronti già spiegati tra i modelli 2026 e 2027.",
                          f"Compare up to four padel rackets by weight, shape, materials, level and price. {len(pairs)} comparisons of 2026 and 2027 models already explained.",
                          f"Compara hasta cuatro palas de pádel por peso, forma, materiales, nivel y precio. {len(pairs)} comparativas ya explicadas entre modelos 2026 y 2027.", f"Comparez jusqu'à quatre raquettes de padel par poids, forme, matériaux, niveau et prix. {len(pairs)} comparaisons de modèles 2026 et 2027 déjà expliquées."),
                        path, corpo, on="confronta", ld=[ld], extra_js=tool_js, alt=ALT("confronta")), ALT("confronta"))


# ---------------------------------------------------------------- Guide

GUIDA_DATA = {"racchetta-padel-principianti": "2026-12-07", "racchette-padel-donna": "2026-12-07",
              "racchette-padel-giocatore-sinistra": "2026-12-26"}


def guida(slug, title, desc, h1, crumb, intro_html, corpo_html, items, on="guide", ld_extra=()):
    path, alt = P("guide", slug), ALT("guide", slug)
    cr, ld = crumbs([H(), (L("Guide", "Guides", "Guías", "Guides"), P("guide")), (crumb, None)])
    lista = f'<section class="block"><h2>{L("Le racchette del database adatte", "Suitable rackets in the database", "Las palas de la base de datos adecuadas", "Raquettes adaptées dans la base de données")} ({len(items)})</h2>{griglia(ordina(items))}</section>' if items else ""
    import illustrazioni as IL
    k = GUIDA_ILL.get(slug)
    banner = S.foto_figura("guida:" + slug) or (f'<div class="gbanner">{IL.ill(k)}</div>' if k else "")
    corpo = f'''{cr}
{banner}<div class="intro"><h1>{e(h1)}</h1>{intro_html}{data_riga(femm=True, iso=GUIDA_DATA.get(slug))}</div>
<div class="prose">{corpo_html}</div>
{lista}'''
    scrivi(path, pagina(title, desc, path, corpo, on=on, ld=[ld, *ld_extra], alt=alt), alt)


def faq_ld(qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}


def faq_html(qa):
    return f'<h2>{L("Domande frequenti", "Frequently asked questions", "Preguntas frecuentes", "Questions fréquentes")}</h2><div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qa) + "</div>"


def _grammi(n):
    import re as _re
    m = _re.search(r"\d{3}", str(n.get("peso") or ""))
    return int(m.group()) if m else None


def tab_modelli(items, extra=None, limite=None):
    """Tabella dei modelli 2026-2027: nome, (colonna extra), peso, forma, prezzo Amazon aggiornato via data-pzb."""
    xs = sorted([n for n in items if str(n["anno"]) in ("2026", "2027")],
                key=lambda n: (0 if n.get("asin") else 1, -int(n["anno"]), _grammi(n) or 999, n["marca"], n["nome"]))
    if limite:
        xs = xs[:limite]
    th = f'<th>{extra[0]}</th>' if extra else ""
    righe = "\n".join(
        f'<tr><td><a href="{url_r(n)}">{e(n["marca"])} {e(n["nome"])}</a></td>' + (f'<td>{e(extra[1](n) or "–")}</td>' if extra else "")
        + f'<td class="n">{e(n["peso"] or "–")}</td><td>{e(FORMA(n["forma"]) or "–")}</td>'
        + f'<td class="n">{f"<span class=pzb data-pzb={e(n["asin"])}>{L("su Amazon", "on Amazon", "en Amazon", "sur Amazon")}</span>" if n.get("asin") else "–"}</td></tr>'
        for n in xs)
    return len(xs), sum(1 for n in xs if n.get("asin")), (
        f'<div class="tablebox"><table class="tab"><thead><tr><th>{L("Modello", "Model", "Modelo", "Modèle")}</th>{th}<th class="n">{L("Peso", "Weight", "Peso", "Poids")}</th>'
        f'<th>{L("Forma", "Shape", "Forma", "Forme")}</th><th class="n">{L("Prezzo", "Price", "Precio", "Prix")}</th></tr></thead><tbody>\n{righe}</tbody></table></div>')


CSS_GUIDA = """<style>
.kbreve{background:#EAF5EC;border-left:5px solid var(--green);border-radius:12px;padding:14px 18px;margin:0 0 22px}
.kbreve b{display:block;margin-bottom:4px}
.tab td.n,.tab th.n{text-align:right;white-space:nowrap}
.pzb b{font-weight:700}.pzb s{opacity:.6;margin-right:4px}.pzb em{font-style:normal;color:#c8382f;margin-right:4px}
</style>"""


def tab_semplice(testa, righe):
    return ('<div class="tablebox"><table class="tab"><thead><tr>' + "".join(f"<th>{h}</th>" for h in testa) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in righe) + "</tbody></table></div>")


def guide(db):
    adulti = [n for n in db if n["categoria"] != "junior"]
    G = []
    pg = lambda s: P("guide", s)  # noqa: E731

    # principianti
    items = [n for n in adulti if n["livello"] in ("principiante", "principiante-intermedio")]
    nmod, nprezzo, tabm = tab_modelli(items, limite=40)
    profili = tab_semplice(
        [L("Chi sei", "Who you are", "Quién eres", "Votre profil"), L("Peso", "Weight", "Peso", "Poids"), L("Forma", "Shape", "Forma", "Forme"), L("Superficie", "Face", "Cara", "Surface"), L("Spesa", "Budget", "Presupuesto", "Budget")],
        [(L("Adulto che inizia", "Adult beginner", "Adulto que empieza", "Adulte débutant"), "355–370 g", L("Rotonda o goccia", "Round or teardrop", "Redonda o lágrima", "Ronde ou goutte d'eau"), L("Fibra di vetro o carbonio morbido", "Fibreglass or soft carbon", "Fibra de vidrio o carbono blando", "Fibre de verre ou carbone souple"), "70–150 €"),
         (L("Adulta che inizia o chi ha poca forza", "Adult woman beginner or less strength", "Adulta que empieza o con poca fuerza", "Débutante adulte ou peu de force"), "340–360 g", L("Rotonda", "Round", "Redonda", "Ronde"), L("Fibra di vetro", "Fibreglass", "Fibra de vidrio", "Fibre de verre"), "60–130 €"),
         (L("Ragazzo o ragazza dai 13 anni", "Teenager from 13", "Chico o chica desde 13 años", "Ado dès 13 ans"), "335–355 g", L("Rotonda", "Round", "Redonda", "Ronde"), L("Fibra di vetro", "Fibreglass", "Fibra de vidrio", "Fibre de verre"), "60–110 €"),
         (L("Chi viene dal tennis", "Coming from tennis", "Quien viene del tenis", "Venant du tennis"), "360–370 g", L("Goccia", "Teardrop", "Lágrima", "Goutte d'eau"), L("Carbonio morbido", "Soft carbon", "Carbono blando", "Carbone souple"), "100–180 €"),
         (L("Chi ha fastidi al gomito", "With elbow problems", "Con molestias en el codo", "Soucis au coude"), "350–365 g", L("Rotonda", "Round", "Redonda", "Ronde"), L("Tatto morbido, EVA soft", "Soft feel, soft EVA", "Tacto blando, EVA soft", "Toucher souple, EVA souple"), "80–160 €")])
    errori_p = [L("Comprare la racchetta del proprio campione preferito: le diamante da torneo sono rigide e pesanti in testa, e con una tecnica ancora incerta fanno più danni che punti.",
                  "Buying your favourite pro's racket: tournament diamonds are stiff and head-heavy, and with uncertain technique they cost more points than they win.",
                  "Comprar la pala de tu ídolo: las diamante de torneo son rígidas y pesadas en cabeza, y con una técnica todavía insegura hacen más daño que puntos.",
                  "Acheter la raquette de son joueur préféré : les diamants de tournoi sont rigides et lourdes en tête, et avec une technique encore incertaine elles coûtent plus de points qu'elles n'en rapportent."),
                L("Spendere troppo subito: oltre i 150 € si paga soprattutto carbonio e tecnologia che chi inizia non sfrutta ancora.",
                  "Spending too much straight away: above €150 you mostly pay for carbon and technology a beginner can't use yet.",
                  "Gastar demasiado de entrada: por encima de 150 € pagas sobre todo carbono y tecnología que quien empieza todavía no aprovecha.",
                  "Dépenser trop d'emblée : au-delà de 150 €, on paie surtout du carbone et de la technologie qu'un débutant n'exploite pas encore."),
                L("Scegliere solo in base al peso più leggero possibile: sotto i 340 g la racchetta vibra di più e trasmette più colpi al braccio.",
                  "Going for the lightest possible racket: below 340 g it vibrates more and passes more shock to the arm.",
                  "Elegir solo la pala más ligera posible: por debajo de 340 g vibra más y transmite más golpes al brazo.",
                  "Choisir la raquette la plus légère possible : sous 340 g, elle vibre davantage et transmet plus de chocs au bras.")]
    qa = [(L("Che forma deve avere una racchetta da padel per principianti?", "What shape should a beginner padel racket be?", "¿Qué forma debe tener una pala de pádel para principiantes?", "Quelle forme choisir pour une raquette de padel débutant ?"),
           L("Meglio rotonda o a goccia: lo sweet spot è più centrato e la racchetta perdona di più i colpi decentrati.",
             "Round or teardrop is best: the sweet spot is more central and the racket forgives off-centre hits more.",
             "Mejor redonda o de lágrima: el punto dulce está más centrado y la pala perdona más los golpes descentrados.", "Ronde ou goutte d'eau : le sweet spot est plus central et la raquette pardonne davantage les coups décentrés.")),
          (L("Quanto deve pesare la prima racchetta da padel?", "How much should your first padel racket weigh?", "¿Cuánto debe pesar la primera pala de pádel?", "Combien doit peser sa première raquette de padel ?"),
           L("Per un adulto di solito tra 350 e 365 grammi; chi ha poca forza o fastidi al braccio può scendere verso i 340.",
             "For an adult usually between 350 and 365 grams; players with less strength or arm problems can go down towards 340.",
             "Para un adulto normalmente entre 350 y 365 gramos; quien tiene poca fuerza o molestias en el brazo puede bajar hacia los 340.", "Pour un adulte, généralement entre 350 et 365 grammes ; les joueurs moins puissants ou avec des soucis au bras peuvent descendre vers 340.")),
          (L("Meglio fibra di vetro o carbonio per iniziare?", "Is fiberglass or carbon better for starting out?", "¿Mejor fibra de vidrio o carbono para empezar?", "Fibre de verre ou carbone pour débuter ?"),
           L("La fibra di vetro è più morbida ed economica e aiuta a far uscire la palla; il carbonio è più rigido e preciso, adatto quando la tecnica è più solida.",
             "Fiberglass is softer and cheaper and helps the ball come off the face; carbon is stiffer and more precise, suited to players whose technique is more solid.",
             "La fibra de vidrio es más blanda y económica y ayuda a sacar la bola; el carbono es más rígido y preciso, adecuado cuando la técnica es más sólida.", "La fibre de verre est plus souple et moins chère et aide la balle à sortir ; le carbone est plus rigide et plus précis, pour ceux dont la technique est déjà solide.")),
          (L("Quanto spendere per la prima racchetta da padel?", "How much should you spend on your first padel racket?", "¿Cuánto gastar en la primera pala de pádel?", "Combien dépenser pour sa première raquette de padel ?"),
           L("Tra 70 e 150 euro si trovano ottime racchette per iniziare. Online molti modelli costano il 20–40% in meno del prezzo di listino.",
             "Between 70 and 150 euros you can find excellent rackets to start with. Online, many models cost 20–40% less than the list price.",
             "Entre 70 y 150 euros hay palas excelentes para empezar. Online muchos modelos cuestan un 20–40% menos que el precio de lista.", "Entre 70 et 150 euros, on trouve d'excellentes raquettes pour débuter. En ligne, beaucoup de modèles coûtent 20 à 40 % de moins que le prix public.")),
          (L("Un principiante può usare una racchetta da professionista?", "Can a beginner use a pro racket?", "¿Un principiante puede usar una pala de profesional?", "Un débutant peut-il utiliser une raquette de pro ?"),
           L("Può, ma di solito non conviene: le racchette da torneo sono rigide, pesanti in testa e con uno sweet spot piccolo, quindi rendono l'apprendimento più lento e affaticano il braccio.",
             "They can, but it usually isn't worth it: tournament rackets are stiff, head-heavy and have a small sweet spot, so they slow learning down and tire the arm.",
             "Puede, pero normalmente no conviene: las palas de torneo son rígidas, pesadas en cabeza y con un punto dulce pequeño, así que frenan el aprendizaje y cansan el brazo.", "Oui, mais ce n'est généralement pas une bonne idée : les raquettes de tournoi sont rigides, lourdes en tête et ont un petit sweet spot, ce qui ralentit l'apprentissage et fatigue le bras.")),
          (L("Quando passare a una racchetta di livello intermedio?", "When should you move to an intermediate racket?", "¿Cuándo pasar a una pala de nivel intermedio?", "Quand passer à une raquette intermédiaire ?"),
           L("Di solito dopo uno o due anni di gioco regolare, quando colpisci la palla al centro con costanza e cerchi più potenza o precisione nei colpi a rete.",
             "Usually after one or two years of regular play, when you hit the ball in the centre consistently and want more power or precision at the net.",
             "Normalmente tras uno o dos años de juego regular, cuando golpeas la bola en el centro con constancia y buscas más potencia o precisión en la red.", "En général après un ou deux ans de jeu régulier, quand vous frappez la balle au centre avec constance et cherchez plus de puissance ou de précision au filet."))]
    corpo_p = CSS_GUIDA + L(
        f"""<h2>Quale racchetta per il tuo profilo</h2><p>Indicazioni generali: il peso giusto è quello che controlli fino alla fine della partita senza affaticare il braccio.</p>{profili}
<h2>I quattro criteri</h2><ol><li><b>Forma rotonda o a goccia.</b> Lo sweet spot è al centro e più ampio.</li><li><b>Peso 350–365 g.</b> Abbastanza stabile, non affatica il braccio.</li><li><b>Bilanciamento basso o medio.</b> Più maneggevole nelle volée e in difesa.</li><li><b>Fibra di vetro o carbonio morbido.</b> Tatto più confortevole e uscita di palla facile.</li></ol>
<h2>Le racchette per principianti 2026 e 2027</h2><p>{nmod} modelli delle ultime due collezioni pensati per chi inizia; per {nprezzo} c'è il prezzo su Amazon, aggiornato più volte al giorno. In cima quelli con il prezzo.</p>{tabm}
<h2>Gli errori da evitare</h2><ul>{"".join(f"<li>{x}</li>" for x in errori_p)}</ul>
<p>Vedi anche le <a href="{pg('racchette-padel-economiche')}">racchette economiche</a>, le <a href="{pg('forme-racchetta-padel')}">differenze tra le forme</a> e la guida per i <a href="{P('bambini')}">bambini</a>.</p>""",
        f"""<h2>Which racket for your profile</h2><p>General guidance: the right weight is the one you can control until the end of the match without tiring your arm.</p>{profili}
<h2>The four criteria</h2><ol><li><b>Round or teardrop shape.</b> The sweet spot is central and larger.</li><li><b>Weight 350–365 g.</b> Stable enough, without tiring the arm.</li><li><b>Low or medium balance.</b> Easier to handle on volleys and in defence.</li><li><b>Fiberglass or soft carbon.</b> A more comfortable feel and easy ball output.</li></ol>
<h2>Beginner rackets 2026 and 2027</h2><p>{nmod} models from the last two collections designed for beginners; {nprezzo} have an Amazon price, updated several times a day. Those with a price come first.</p>{tabm}
<h2>Mistakes to avoid</h2><ul>{"".join(f"<li>{x}</li>" for x in errori_p)}</ul>
<p>See also the <a href="{pg('racchette-padel-economiche')}">cheap rackets</a>, the <a href="{pg('forme-racchetta-padel')}">differences between shapes</a> and the guide for <a href="{P('bambini')}">kids</a>.</p>""",
        f"""<h2>Qué pala según tu perfil</h2><p>Indicaciones generales: el peso adecuado es el que controlas hasta el final del partido sin cansar el brazo.</p>{profili}
<h2>Los cuatro criterios</h2><ol><li><b>Forma redonda o de lágrima.</b> El punto dulce está en el centro y es más amplio.</li><li><b>Peso 350–365 g.</b> Bastante estable, sin cansar el brazo.</li><li><b>Balance bajo o medio.</b> Más manejable en las voleas y en defensa.</li><li><b>Fibra de vidrio o carbono blando.</b> Tacto más cómodo y salida de bola fácil.</li></ol>
<h2>Las palas para principiantes 2026 y 2027</h2><p>{nmod} modelos de las dos últimas colecciones pensados para quien empieza; {nprezzo} tienen precio en Amazon, actualizado varias veces al día. Primero los que tienen precio.</p>{tabm}
<h2>Los errores que hay que evitar</h2><ul>{"".join(f"<li>{x}</li>" for x in errori_p)}</ul>
<p>Mira también las <a href="{pg('racchette-padel-economiche')}">palas baratas</a>, las <a href="{pg('forme-racchetta-padel')}">diferencias entre formas</a> y la guía para <a href="{P('bambini')}">niños</a>.</p>""",
        f"""<h2>Quelle raquette selon votre profil</h2><p>Repères généraux : le bon poids est celui que vous contrôlez jusqu'à la fin du match sans fatiguer le bras.</p>{profili}
<h2>Les quatre critères</h2><ol><li><b>Forme ronde ou goutte d'eau.</b> Le sweet spot est central et plus grand.</li><li><b>Poids 350–365 g.</b> Assez stable, sans fatiguer le bras.</li><li><b>Équilibre bas ou moyen.</b> Plus maniable à la volée et en défense.</li><li><b>Fibre de verre ou carbone souple.</b> Un toucher plus confortable et une sortie de balle facile.</li></ol>
<h2>Les raquettes pour débutants 2026 et 2027</h2><p>{nmod} modèles des deux dernières collections pensés pour débuter ; {nprezzo} ont un prix sur Amazon, mis à jour plusieurs fois par jour. Ceux avec un prix en premier.</p>{tabm}
<h2>Les erreurs à éviter</h2><ul>{"".join(f"<li>{x}</li>" for x in errori_p)}</ul>
<p>Voir aussi les <a href="{pg('racchette-padel-economiche')}">raquettes pas chères</a>, les <a href="{pg('forme-racchetta-padel')}">différences entre les formes</a> et le guide pour les <a href="{P('bambini')}">enfants</a>.</p>""") + faq_html(qa)
    guida("racchetta-padel-principianti",
          L("Racchetta da padel per principianti: come sceglierla e i modelli 2027 | PadelMetrix", "Padel racket for beginners: how to choose one and the 2027 models | PadelMetrix",
            "Pala de pádel para principiantes: cómo elegirla y los modelos 2027 | PadelMetrix", "Raquette de padel débutant : comment la choisir et les modèles 2027 | PadelMetrix"),
          L("Come scegliere la prima racchetta da padel: peso e forma per il tuo profilo, i modelli 2026 e 2027 per chi inizia con prezzo aggiornato, gli errori da evitare.",
            "How to choose your first padel racket: weight and shape for your profile, the 2026 and 2027 beginner models with up-to-date prices, and mistakes to avoid.",
            "Cómo elegir la primera pala de pádel: peso y forma según tu perfil, los modelos 2026 y 2027 para principiantes con precio actualizado y los errores que hay que evitar.", "Comment choisir sa première raquette de padel : poids et forme selon votre profil, les modèles débutants 2026 et 2027 avec prix à jour, et les erreurs à éviter."),
          L("Racchetta da padel per principianti", "Padel racket for beginners", "Pala de pádel para principiantes", "Raquette de padel pour débutant"), L("Principianti", "Beginners", "Principiantes", "Débutants"),
          L("<p><b>La racchetta giusta per un principiante è rotonda o a goccia, pesa 350–365 g, ha bilanciamento basso o medio e una superficie morbida in fibra di vetro o carbonio leggero; costa in genere 70–150 €.</b> Le racchette da professionisti, rigide e pesanti in testa, rendono l'apprendimento più faticoso.</p>",
            "<p><b>The right racket for a beginner is round or teardrop, weighs 350–365 g, has a low or medium balance and a soft fiberglass or light carbon face; it usually costs €70–150.</b> Pro rackets, stiff and head-heavy, make learning harder.</p>",
            "<p><b>La pala adecuada para un principiante es redonda o de lágrima, pesa 350–365 g, tiene balance bajo o medio y una cara blanda de fibra de vidrio o carbono ligero; suele costar 70–150 €.</b> Las palas de profesionales, rígidas y pesadas en cabeza, hacen el aprendizaje más difícil.</p>", "<p><b>La bonne raquette pour débuter est ronde ou en goutte d'eau, pèse 350–365 g, a un équilibre bas ou moyen et une surface souple en fibre de verre ou en carbone léger ; elle coûte en général 70–150 €.</b> Les raquettes de pro, rigides et lourdes en tête, rendent l'apprentissage plus difficile.</p>"),
          corpo_p, items, ld_extra=[faq_ld(qa)])
    G.append(("racchetta-padel-principianti", L("Racchetta da padel per principianti", "Padel racket for beginners", "Pala de pádel para principiantes", "Raquette de padel pour débutant"), len(items)))

    # gomito
    items = [n for n in adulti if isinstance(n["sensazione"], str) and "morbid" in n["sensazione"].lower()
             and (n["forma"] != "diamante" or any(w in n["nome"].lower() for w in ("comfort", "soft", "cmf")))]
    qa = [(L("Quale racchetta da padel scegliere con l'epicondilite?", "Which padel racket should you choose with tennis elbow?", "¿Qué pala de pádel elegir con epicondilitis?", "Quelle raquette de padel choisir en cas de tennis elbow ?"),
           L("In generale si consigliano racchette dal tatto morbido, non troppo pesanti e con bilanciamento basso o medio, che trasmettono meno vibrazioni al braccio. La scelta va comunque fatta con il proprio medico o fisioterapista.",
             "In general, rackets with a soft feel, not too heavy and with a low or medium balance are recommended, as they transmit less vibration to the arm. The choice should still be made with your doctor or physiotherapist.",
             "En general se recomiendan palas de tacto blando, no demasiado pesadas y con balance bajo o medio, que transmiten menos vibraciones al brazo. En todo caso, la elección debe hacerse con tu médico o fisioterapeuta.", "En général, on conseille des raquettes au toucher souple, pas trop lourdes et avec un équilibre bas ou moyen, qui transmettent moins de vibrations au bras. Le choix doit tout de même se faire avec votre médecin ou kinésithérapeute.")),
          (L("Le racchette a diamante sono sconsigliate per il gomito?", "Are diamond rackets bad for the elbow?", "¿Las palas diamante están desaconsejadas para el codo?", "Les raquettes diamant sont-elles mauvaises pour le coude ?"),
           L("Le diamante rigide e pesanti in testa sollecitano di più l'avambraccio. Esistono versioni Comfort o Soft più morbide, ma per chi ha dolore conviene partire da rotonde o a goccia.",
             "Stiff, head-heavy diamonds put more strain on the forearm. There are softer Comfort or Soft versions, but if you are in pain it is better to start with round or teardrop rackets.",
             "Las diamante rígidas y pesadas en cabeza cargan más el antebrazo. Existen versiones Comfort o Soft más blandas, pero si tienes dolor conviene empezar por redondas o de lágrima.", "Les diamants rigides et lourdes en tête sollicitent davantage l'avant-bras. Il existe des versions plus souples Comfort ou Soft, mais en cas de douleur mieux vaut commencer par des raquettes rondes ou en goutte d'eau.")),
          (L("Il peso conta per il gomito?", "Does weight matter for the elbow?", "¿El peso influye en el codo?", "Le poids compte-t-il pour le coude ?"),
           L("Una racchetta troppo leggera vibra di più, una troppo pesante affatica: di solito si resta nella fascia media, intorno ai 350–365 grammi.",
             "A racket that is too light vibrates more, one that is too heavy tires you: usually it is best to stay in the middle range, around 350–365 grams.",
             "Una pala demasiado ligera vibra más, una demasiado pesada cansa: lo normal es quedarse en la franja media, alrededor de 350–365 gramos.", "Une raquette trop légère vibre davantage, une trop lourde fatigue : il vaut mieux rester dans la moyenne, autour de 350–365 grammes."))]
    guida("racchetta-padel-epicondilite",
          L("Racchetta da padel per epicondilite e gomito del tennista: come sceglierla | PadelMetrix", "Padel racket for tennis elbow: how to choose one | PadelMetrix",
            "Pala de pádel para epicondilitis y codo de tenista: cómo elegirla | PadelMetrix", "Raquette de padel et tennis elbow : comment la choisir | PadelMetrix"),
          L("Racchette da padel per chi soffre di epicondilite: tatto morbido, peso e bilanciamento giusti, e i modelli 2026 e 2027 più confortevoli per il braccio.",
            "Padel rackets for players with tennis elbow: soft feel, the right weight and balance, and the most arm-friendly 2026 and 2027 models.",
            "Palas de pádel para quien sufre epicondilitis: tacto blando, peso y balance adecuados, y los modelos 2026 y 2027 más cómodos para el brazo.", "Raquettes de padel pour les joueurs souffrant de tennis elbow : toucher souple, bon poids et bon équilibre, et les modèles 2026 et 2027 les plus doux pour le bras."),
          L("Racchetta da padel per epicondilite e gomito", "Padel racket for tennis elbow", "Pala de pádel para epicondilitis y codo", "Raquette de padel et tennis elbow"), L("Epicondilite e gomito", "Tennis elbow", "Epicondilitis y codo", "Tennis elbow"),
          L("<p><b>Con l'epicondilite conviene una racchetta dal tatto morbido, di 350–365 g, rotonda o a goccia e con bilanciamento basso o medio, che trasmette meno vibrazioni al braccio.</b> La racchetta non cura il gomito, ma può evitare di peggiorarlo. Questa pagina non sostituisce il parere di un medico o di un fisioterapista.</p>",
            "<p><b>With tennis elbow, choose a soft-feeling racket of 350–365 g, round or teardrop, with a low or medium balance, which transmits less vibration to the arm.</b> A racket won't cure your elbow, but it can avoid making it worse. This page is not a substitute for the advice of a doctor or physiotherapist.</p>",
            "<p><b>Con epicondilitis conviene una pala de tacto blando, de 350–365 g, redonda o de lágrima y con balance bajo o medio, que transmite menos vibraciones al brazo.</b> La pala no cura el codo, pero puede evitar que empeore. Esta página no sustituye la opinión de un médico o un fisioterapeuta.</p>", "<p><b>En cas de tennis elbow, choisissez une raquette au toucher souple de 350–365 g, ronde ou en goutte d'eau, avec un équilibre bas ou moyen, qui transmet moins de vibrations au bras.</b> Une raquette ne soignera pas votre coude, mais elle peut éviter de l'aggraver. Cette page ne remplace pas l'avis d'un médecin ou d'un kinésithérapeute.</p>"),
          L("""<h2>Cosa guardare nella scheda</h2><ul><li><b>Tatto:</b> morbido o medio-morbido. Le gomme EVA soft e le superfici in fibra di vetro assorbono più vibrazioni.</li><li><b>Forma:</b> rotonda o a goccia; le diamante concentrano il peso in testa.</li><li><b>Peso e bilanciamento:</b> 350–365 g, bilanciamento basso o medio.</li><li><b>Versioni Comfort e Soft:</b> molti marchi le propongono accanto al modello rigido, con gli stessi stampi ma materiali più morbidi.</li></ul>
<h2>Oltre alla racchetta: il tutore per il gomito</h2><p>Per il gomito del tennista viene spesso consigliato un tutore a controforza, una fascia che si porta sull'avambraccio appena sotto il gomito (<a href="https://www.msdmanuals.com/it/professionale/traumi-avvelenamento/infortuni-da-sport/epicondilite" rel="nofollow noopener" target="_blank">Manuale MSD</a>). Quale usare e per quanto tempo va deciso con il medico o il fisioterapista.</p>
<p>Tutori, fasce e bende per il gomito si trovano anche nelle farmacie online, per esempio su <a href="https://www.awin1.com/cread.php?awinmid=121176&amp;awinaffid=3179026" rel="sponsored nofollow noopener" target="_blank">DoctorQuality</a> (link di affiliazione).</p>
<p>Nell'elenco sotto trovi le racchette del database con tatto dichiarato morbido o medio-morbido.</p>""",
            """<h2>What to look for on the spec page</h2><ul><li><b>Feel:</b> soft or medium-soft. Soft EVA rubbers and fiberglass faces absorb more vibration.</li><li><b>Shape:</b> round or teardrop; diamonds concentrate the weight in the head.</li><li><b>Weight and balance:</b> 350–365 g, low or medium balance.</li><li><b>Comfort and Soft versions:</b> many brands offer them alongside the stiff model, with the same moulds but softer materials.</li></ul>
<p>The list below shows the rackets in the database with a declared soft or medium-soft feel.</p>""",
            """<h2>Qué mirar en la ficha</h2><ul><li><b>Tacto:</b> blando o medio-blando. Las gomas EVA soft y las caras de fibra de vidrio absorben más vibraciones.</li><li><b>Forma:</b> redonda o de lágrima; las diamante concentran el peso en la cabeza.</li><li><b>Peso y balance:</b> 350–365 g, balance bajo o medio.</li><li><b>Versiones Comfort y Soft:</b> muchas marcas las ofrecen junto al modelo rígido, con los mismos moldes pero materiales más blandos.</li></ul>
<p>En la lista de abajo están las palas de la base de datos con tacto declarado blando o medio-blando.</p>""", """<h2>Ce qu'il faut regarder sur la fiche</h2><ul><li><b>Toucher :</b> souple ou mi-souple. Les gommes EVA souples et les surfaces en fibre de verre absorbent davantage les vibrations.</li><li><b>Forme :</b> ronde ou goutte d'eau ; les diamants concentrent le poids dans la tête.</li><li><b>Poids et équilibre :</b> 350–365 g, équilibre bas ou moyen.</li><li><b>Versions Comfort et Soft :</b> de nombreuses marques les proposent à côté du modèle rigide, avec le même moule mais des matériaux plus souples.</li></ul>\n<p>La liste ci-dessous montre les raquettes de la base au toucher déclaré souple ou mi-souple.</p>""") + faq_html(qa),
          items, ld_extra=[faq_ld(qa)])
    G.append(("racchetta-padel-epicondilite", L("Racchetta da padel per epicondilite e gomito", "Padel racket for tennis elbow", "Pala de pádel para epicondilitis y codo", "Raquette de padel et tennis elbow"), len(items)))

    # forme
    conta = {f: [n for n in adulti if n["forma"] == f] for f in ("rotonda", "goccia", "diamante", "ibrida")}
    qa = [(L("Meglio una racchetta da padel rotonda o a diamante?", "Is a round or a diamond padel racket better?", "¿Mejor una pala de pádel redonda o diamante?", "Raquette de padel ronde ou diamant : laquelle choisir ?"),
           L("Rotonda se cerchi controllo, tolleranza e gioco da fondo campo; diamante se giochi spesso a rete e vuoi potenza nello smash, con una tecnica già solida.",
             "Round if you want control, forgiveness and baseline play; diamond if you often play at the net and want smash power, with already solid technique.",
             "Redonda si buscas control, tolerancia y juego desde el fondo; diamante si juegas a menudo en la red y quieres potencia en el remate, con una técnica ya sólida.", "Ronde si vous voulez du contrôle, de la tolérance et un jeu de fond de court ; diamant si vous jouez souvent au filet et cherchez de la puissance au smash, avec une technique déjà solide.")),
          (L("Cos'è una racchetta a goccia?", "What is a teardrop racket?", "¿Qué es una pala de lágrima?", "Qu'est-ce qu'une raquette goutte d'eau ?"),
           L("Una forma intermedia: il peso è leggermente spostato verso la testa, per un compromesso tra controllo e potenza. È la scelta più versatile.",
             "An intermediate shape: the weight is shifted slightly towards the head, for a compromise between control and power. It is the most versatile choice.",
             "Una forma intermedia: el peso está algo desplazado hacia la cabeza, para un compromiso entre control y potencia. Es la opción más versátil.", "Une forme intermédiaire : le poids est légèrement déplacé vers la tête, pour un compromis entre contrôle et puissance. C'est le choix le plus polyvalent.")),
          (L("Cosa vuol dire racchetta ibrida?", "What does hybrid racket mean?", "¿Qué significa pala híbrida?", "Que veut dire raquette hybride ?"),
           L("È il nome che molti marchi usano per stampi tra goccia e diamante, o tra goccia e rotonda: il carattere dipende dal modello.",
             "It is the name many brands use for moulds between teardrop and diamond, or between teardrop and round: the character depends on the model.",
             "Es el nombre que muchas marcas usan para moldes entre lágrima y diamante, o entre lágrima y redonda: el carácter depende del modelo.", "C'est le nom que beaucoup de marques donnent aux moules entre goutte d'eau et diamant, ou entre goutte d'eau et ronde : le caractère dépend du modèle."))]
    sez = ""
    testi = {"rotonda": L("Sweet spot centrato e peso verso il manico: la forma del controllo e della difesa, adatta a principianti e a chi costruisce il punto.",
                          "Centred sweet spot and weight towards the handle: the shape of control and defence, suited to beginners and players who build the point.",
                          "Punto dulce centrado y peso hacia el mango: la forma del control y la defensa, adecuada para principiantes y para quien construye el punto.", "Sweet spot centré et poids vers le manche : la forme du contrôle et de la défense, adaptée aux débutants et aux joueurs qui construisent le point."),
             "goccia": L("Peso leggermente in testa e sweet spot un po' più alto: la forma polivalente, buona per la maggior parte dei giocatori.",
                         "Weight slightly towards the head and a slightly higher sweet spot: the all-round shape, good for most players.",
                         "Peso ligeramente en cabeza y punto dulce algo más alto: la forma polivalente, buena para la mayoría de jugadores.", "Poids légèrement vers la tête et sweet spot un peu plus haut : la forme polyvalente, qui convient à la plupart des joueurs."),
             "diamante": L("Testa più larga in alto e bilanciamento alto: la forma dell'attacco, per chi chiude i punti a rete e ha già una buona tecnica.",
                           "Head wider at the top and high balance: the attacking shape, for players who finish points at the net and already have good technique.",
                           "Cabeza más ancha arriba y balance alto: la forma del ataque, para quien cierra los puntos en la red y ya tiene buena técnica.", "Tête plus large en haut et équilibre haut : la forme de l'attaque, pour ceux qui finissent les points au filet et ont déjà une bonne technique."),
             "ibrida": L("Stampi intermedi che ogni marca interpreta a modo suo, di solito tra goccia e diamante.",
                         "Intermediate moulds that each brand interprets in its own way, usually between teardrop and diamond.",
                         "Moldes intermedios que cada marca interpreta a su manera, normalmente entre lágrima y diamante.", "Des moules intermédiaires que chaque marque interprète à sa façon, en général entre goutte d'eau et diamant.")}
    for f, its in conta.items():
        fo = FORMA(f).lower()
        sez += L(f'<h2>Racchette {fo} ({len(its)} nel database)</h2><p>{testi[f]} <a href="{P("racchette")}?forma={f}">Vedi tutte le racchette {fo}</a>.</p>',
                 f'<h2>{FORMA(f)} rackets ({len(its)} in the database)</h2><p>{testi[f]} <a href="{P("racchette")}?forma={f}">See all {fo} rackets</a>.</p>',
                 f'<h2>Palas {fo} ({len(its)} en la base de datos)</h2><p>{testi[f]} <a href="{P("racchette")}?forma={f}">Ver todas las palas {fo}</a>.</p>', f'<h2>Raquettes {FORMA(f).lower()} ({len(its)} dans la base)</h2><p>{testi[f]} <a href="{P("racchette")}?forma={f}">Voir toutes les raquettes de forme {fo}</a>.</p>')
    guida("forme-racchetta-padel",
          L("Racchetta da padel rotonda, a goccia o a diamante: differenze e come scegliere | PadelMetrix", "Round, teardrop or diamond padel racket: differences and how to choose | PadelMetrix",
            "Pala de pádel redonda, lágrima o diamante: diferencias y cómo elegir | PadelMetrix", "Raquette de padel ronde, goutte d'eau ou diamant : différences et comment choisir | PadelMetrix"),
          L("Differenze tra racchetta da padel rotonda, a goccia, a diamante e ibrida: controllo, potenza, sweet spot e quale scegliere per il tuo livello.",
            "Differences between round, teardrop, diamond and hybrid padel rackets: control, power, sweet spot and which to choose for your level.",
            "Diferencias entre pala de pádel redonda, de lágrima, diamante e híbrida: control, potencia, punto dulce y cuál elegir según tu nivel.", "Différences entre raquettes de padel rondes, goutte d'eau, diamant et hybrides : contrôle, puissance, sweet spot et laquelle choisir selon votre niveau."),
          L("Racchetta rotonda, a goccia o a diamante?", "Round, teardrop or diamond racket?", "¿Pala redonda, de lágrima o diamante?", "Raquette ronde, goutte d'eau ou diamant ?"), L("Forme delle racchette", "Racket shapes", "Formas de las palas", "Formes de raquette"),
          L("<p><b>La racchetta rotonda dà controllo e tolleranza, quella a diamante potenza nello smash, quella a goccia sta in mezzo ed è la più versatile.</b> La forma decide dove sta lo sweet spot e come è distribuito il peso, e quindi il carattere della racchetta.</p>",
            "<p><b>A round racket gives control and forgiveness, a diamond gives smash power, and a teardrop sits in between and is the most versatile.</b> The shape decides where the sweet spot is and how the weight is distributed, and therefore the racket's character.</p>",
            "<p><b>La pala redonda da control y tolerancia, la diamante potencia en el remate y la de lágrima está en medio y es la más versátil.</b> La forma decide dónde está el punto dulce y cómo se reparte el peso, y por tanto el carácter de la pala.</p>", "<p><b>Une raquette ronde apporte contrôle et tolérance, une diamant donne de la puissance au smash, et une goutte d'eau se place entre les deux : c'est la plus polyvalente.</b> La forme détermine où se trouve le sweet spot et comment le poids est réparti, donc le caractère de la raquette.</p>"),
          sez + faq_html(qa), [], ld_extra=[faq_ld(qa)])
    G.append(("forme-racchetta-padel", L("Racchetta rotonda, a goccia o a diamante?", "Round, teardrop or diamond racket?", "¿Pala redonda, de lágrima o diamante?", "Raquette ronde, goutte d'eau ou diamant ?"), None))

    # donna
    items = [n for n in adulti if n["donna"]]
    firmate = sorted([n for n in items if n.get("giocatore") and str(n["anno"]) in ("2026", "2027") and n["marca"] != "Kombat"],
                     key=lambda n: (n["giocatore"], -int(n["anno"])))
    visti, firm = set(), []
    for n in firmate:
        if n["giocatore"] not in visti:
            visti.add(n["giocatore"]); firm.append(n)
    tab_firm = tab_semplice([L("Giocatrice", "Player", "Jugadora", "Joueuse"), L("Racchetta", "Racket", "Pala", "Raquette"), L("Peso", "Weight", "Peso", "Poids"), L("Forma", "Shape", "Forma", "Forme")],
                            [(e(n["giocatore"]), f'<a href="{url_r(n)}">{e(n["marca"])} {e(n["nome"])}</a>', e(n["peso"] or "–"), e(FORMA(n["forma"]) or "–")) for n in firm])
    nmod, nprezzo, tabm = tab_modelli(items)
    pesi = tab_semplice([L("Livello", "Level", "Nivel", "Niveau"), L("Peso", "Weight", "Peso", "Poids"), L("Forma", "Shape", "Forma", "Forme"), L("Tatto", "Feel", "Tacto", "Toucher")],
                        [(L("Principiante", "Beginner", "Principiante", "Débutante"), "340–355 g", L("Rotonda", "Round", "Redonda", "Ronde"), L("Morbido", "Soft", "Blando", "Souple")),
                         (L("Intermedia", "Intermediate", "Intermedia", "Intermédiaire"), "345–360 g", L("Rotonda o goccia", "Round or teardrop", "Redonda o lágrima", "Ronde ou goutte d'eau"), L("Morbido o medio", "Soft or medium", "Blando o medio", "Souple ou moyen")),
                         (L("Avanzata", "Advanced", "Avanzada", "Confirmée"), "350–365 g", L("Goccia o diamante", "Teardrop or diamond", "Lágrima o diamante", "Goutte d'eau ou diamant"), L("Medio o duro", "Medium or hard", "Medio o duro", "Moyen ou dur"))])
    qa = [(L("Le racchette da padel da donna sono diverse da quelle da uomo?", "Are women's padel rackets different from men's?", "¿Las palas de pádel de mujer son distintas de las de hombre?", "Les raquettes de padel femme sont-elles différentes de celles pour homme ?"),
           L("Nella maggior parte dei casi cambiano soprattutto il peso, di solito 5–15 grammi in meno, e la grafica. Forma, materiali e tecnologie sono spesso gli stessi del modello maschile.",
             "In most cases the main differences are weight, usually 5–15 grams less, and the graphics. Shape, materials and technology are often the same as the men's model.",
             "En la mayoría de los casos cambian sobre todo el peso, normalmente 5–15 gramos menos, y el diseño. Forma, materiales y tecnologías suelen ser los mismos que en el modelo masculino.", "Dans la plupart des cas, ce sont surtout le poids, en général 5 à 15 grammes de moins, et le graphisme qui changent. Forme, matériaux et technologies sont souvent les mêmes que sur le modèle homme.")),
          (L("Quanto deve pesare una racchetta da padel da donna?", "How much should a women's padel racket weigh?", "¿Cuánto debe pesar una pala de pádel de mujer?", "Combien doit peser une raquette de padel femme ?"),
           L("Di solito tra 340 e 360 grammi. Chi inizia o ha fastidi al braccio resta verso i 340–355, le giocatrici avanzate arrivano anche a 360–365.",
             "Usually between 340 and 360 grams. Beginners or players with arm problems stay around 340–355, advanced players go up to 360–365.",
             "Normalmente entre 340 y 360 gramos. Quien empieza o tiene molestias en el brazo se queda en 340–355, las jugadoras avanzadas llegan a 360–365.", "En général entre 340 et 360 grammes. Les débutantes ou celles qui ont des soucis au bras restent vers 340–355, les joueuses confirmées montent jusqu'à 360–365.")),
          (L("Una donna può usare una racchetta da uomo?", "Can a woman use a men's racket?", "¿Una mujer puede usar una pala de hombre?", "Une femme peut-elle utiliser une raquette homme ?"),
           L("Sì: conta il peso che riesci a gestire senza affaticarti. Molte professioniste giocano con modelli non specifici per donna, scegliendo il peso giusto.",
             "Yes: what matters is the weight you can handle without tiring. Many pros play with models that are not specific to women, choosing the right weight.",
             "Sí: cuenta el peso que puedes manejar sin cansarte. Muchas profesionales juegan con modelos no específicos de mujer, eligiendo el peso adecuado.", "Oui : ce qui compte, c'est le poids que vous maniez sans vous fatiguer. Beaucoup de professionnelles jouent avec des modèles non spécifiques aux femmes, en choisissant le bon poids.")),
          (L("Quale forma scegliere?", "Which shape should you choose?", "¿Qué forma elegir?", "Quelle forme choisir ?"),
           L("Rotonda per controllo e tolleranza, a goccia per un buon equilibrio tra controllo e potenza, a diamante solo con una tecnica solida e un gioco d'attacco.",
             "Round for control and forgiveness, teardrop for a good balance of control and power, diamond only with solid technique and an attacking game.",
             "Redonda para control y tolerancia, de lágrima para un buen equilibrio entre control y potencia, diamante solo con técnica sólida y juego de ataque.", "Ronde pour le contrôle et la tolérance, goutte d'eau pour un bon équilibre entre contrôle et puissance, diamant seulement avec une technique solide et un jeu d'attaque.")),
          (L("Con che racchetta giocano le professioniste?", "Which rackets do the pros play with?", "¿Con qué pala juegan las profesionales?", "Avec quelle raquette jouent les professionnelles ?"),
           L("Nella tabella sopra trovi la racchetta firmata di ogni giocatrice nel nostro database, con peso e forma; la scheda di ogni modello ha tutti i dati tecnici.",
             "The table above shows each player's signature racket in our database, with weight and shape; each model's page has the full specs.",
             "En la tabla de arriba está la pala firmada de cada jugadora de nuestra base de datos, con peso y forma; la ficha de cada modelo tiene todos los datos técnicos.", "Le tableau ci-dessus présente la raquette signature de chaque joueuse de notre base, avec poids et forme ; la fiche de chaque modèle contient toutes les données techniques."))]
    corpo_d = CSS_GUIDA + L(
        f"""<div class="kbreve"><b>In breve</b>Per la maggior parte delle giocatrici va bene una racchetta tra 340 e 360 g. Le versioni da donna sono spesso il modello maschile alleggerito: conta il peso che controlli senza affaticare il braccio, non l'etichetta.</div>
<h2>Peso e forma per livello</h2><p>Indicazioni generali, da adattare alla tua forza e al tuo gioco.</p>{pesi}
<h2>Le racchette delle professioniste</h2><p>La racchetta firmata più recente di ogni giocatrice nel nostro database.</p>{tab_firm}
<h2>Le racchette da donna 2026 e 2027</h2><p>{nmod} modelli femminili delle ultime due collezioni; per {nprezzo} c'è il prezzo su Amazon, aggiornato più volte al giorno. In cima quelli con il prezzo.</p>{tabm}
<p>Se cerchi una racchetta leggera senza limitarti ai modelli femminili, usa i filtri della <a href="{P('racchette')}">pagina Racchette</a> o leggi la <a href="{pg('racchetta-padel-principianti')}">guida per principianti</a>.</p>""",
        f"""<div class="kbreve"><b>In short</b>Most women players do well with a racket between 340 and 360 g. Women's versions are often the men's model made lighter: what matters is the weight you control without tiring your arm, not the label.</div>
<h2>Weight and shape by level</h2><p>General guidance, to adapt to your strength and game.</p>{pesi}
<h2>The pros' rackets</h2><p>The latest signature racket of each player in our database.</p>{tab_firm}
<h2>Women's rackets 2026 and 2027</h2><p>{nmod} women's models from the last two collections; {nprezzo} have an Amazon price, updated several times a day. Those with a price come first.</p>{tabm}
<p>If you want a light racket without limiting yourself to women's models, use the filters on the <a href="{P('racchette')}">Rackets page</a> or read the <a href="{pg('racchetta-padel-principianti')}">beginner's guide</a>.</p>""",
        f"""<div class="kbreve"><b>En resumen</b>A la mayoría de las jugadoras les va bien una pala de entre 340 y 360 g. Las versiones de mujer suelen ser el modelo masculino aligerado: cuenta el peso que controlas sin cansar el brazo, no la etiqueta.</div>
<h2>Peso y forma según el nivel</h2><p>Indicaciones generales, para adaptar a tu fuerza y a tu juego.</p>{pesi}
<h2>Las palas de las profesionales</h2><p>La pala firmada más reciente de cada jugadora de nuestra base de datos.</p>{tab_firm}
<h2>Las palas de mujer 2026 y 2027</h2><p>{nmod} modelos femeninos de las dos últimas colecciones; {nprezzo} tienen precio en Amazon, actualizado varias veces al día. Primero los que tienen precio.</p>{tabm}
<p>Si buscas una pala ligera sin limitarte a los modelos femeninos, usa los filtros de la <a href="{P('racchette')}">página Palas</a> o lee la <a href="{pg('racchetta-padel-principianti')}">guía para principiantes</a>.</p>""",
        f"""<div class="kbreve"><b>En bref</b>Pour la plupart des joueuses, une raquette entre 340 et 360 g convient. Les versions femme sont souvent le modèle homme allégé : ce qui compte, c'est le poids que vous contrôlez sans fatiguer le bras, pas l'étiquette.</div>
<h2>Poids et forme selon le niveau</h2><p>Repères généraux, à adapter à votre force et à votre jeu.</p>{pesi}
<h2>Les raquettes des professionnelles</h2><p>La raquette signature la plus récente de chaque joueuse de notre base.</p>{tab_firm}
<h2>Les raquettes femme 2026 et 2027</h2><p>{nmod} modèles femme des deux dernières collections ; {nprezzo} ont un prix sur Amazon, mis à jour plusieurs fois par jour. Ceux avec un prix en premier.</p>{tabm}
<p>Si vous voulez une raquette légère sans vous limiter aux modèles femme, utilisez les filtres de la <a href="{P('racchette')}">page Raquettes</a> ou lisez le <a href="{pg('racchetta-padel-principianti')}">guide pour débutants</a>.</p>""") + faq_html(qa)
    guida("racchette-padel-donna",
          L("Racchette da padel da donna 2027: peso, forma e modelli delle professioniste | PadelMetrix", "Women's padel rackets 2027: weight, shape and the pros' models | PadelMetrix",
            "Palas de pádel de mujer 2027: peso, forma y modelos de las profesionales | PadelMetrix", "Raquettes de padel femme 2027 : poids, forme et modèles des pros | PadelMetrix"),
          L("Che racchetta da padel per una donna? Peso e forma per livello, le racchette delle professioniste e i modelli femminili 2026 e 2027 con prezzo aggiornato.",
            "Which padel racket for a woman? Weight and shape by level, the pros' rackets and the 2026 and 2027 women's models with up-to-date prices.",
            "¿Qué pala de pádel para una mujer? Peso y forma según el nivel, las palas de las profesionales y los modelos femeninos 2026 y 2027 con precio actualizado.", "Quelle raquette de padel pour une femme ? Poids et forme selon le niveau, les raquettes des pros et les modèles femme 2026 et 2027 avec prix à jour."),
          L("Racchette da padel da donna", "Women's padel rackets", "Palas de pádel de mujer", "Raquettes de padel femme"), L("Racchette da donna", "Women's rackets", "Palas de mujer", "Raquettes femme"),
          L("<p>Le racchette femminili sono in genere più leggere (spesso 340–360 g) e più maneggevoli, ma non sono obbligatorie: conta il peso che riesci a gestire senza affaticare il braccio. Qui trovi come scegliere, le racchette delle giocatrici professioniste e tutti i modelli femminili delle ultime collezioni.</p>",
            "<p>Women's rackets are generally lighter (often 340–360 g) and easier to handle, but they are not compulsory: what matters is the weight you can manage without tiring your arm. Here is how to choose, the pro players' rackets and all the women's models from the latest collections.</p>",
            "<p>Las palas femeninas suelen ser más ligeras (a menudo 340–360 g) y manejables, pero no son obligatorias: lo que cuenta es el peso que puedes manejar sin cansar el brazo. Aquí tienes cómo elegir, las palas de las jugadoras profesionales y todos los modelos femeninos de las últimas colecciones.</p>", "<p>Les raquettes femme sont en général plus légères (souvent 340–360 g) et plus maniables, mais elles ne sont pas obligatoires : ce qui compte, c'est le poids que vous pouvez manier sans fatiguer le bras. Voici comment choisir, les raquettes des joueuses professionnelles et tous les modèles femme des dernières collections.</p>"),
          corpo_d, items, ld_extra=[faq_ld(qa)])
    G.append(("racchette-padel-donna", L("Racchette da padel da donna", "Women's padel rackets", "Palas de pádel de mujer", "Raquettes de padel femme"), len(items)))

    # economiche
    items = [n for n in adulti if n["prezzo"] and n["prezzo"] <= 130]
    guida("racchette-padel-economiche",
          L("Racchette da padel economiche sotto 130 euro: modelli 2026 e 2027 | PadelMetrix", "Cheap padel rackets under €130: 2026 and 2027 models | PadelMetrix",
            "Palas de pádel baratas por menos de 130 euros: modelos 2026 y 2027 | PadelMetrix", "Raquettes de padel pas chères à moins de 130 € : modèles 2026 et 2027 | PadelMetrix"),
          L("Racchette da padel economiche con prezzo di listino fino a 130 euro: modelli per principianti e intermedi delle marche principali.",
            "Cheap padel rackets with a list price up to €130: models for beginners and intermediates from the main brands.",
            "Palas de pádel baratas con precio de lista de hasta 130 euros: modelos para principiantes e intermedios de las principales marcas.", "Raquettes de padel pas chères avec un prix public jusqu'à 130 € : modèles pour débutants et intermédiaires des principales marques."),
          L("Racchette da padel economiche (fino a 130 € di listino)", "Cheap padel rackets (list price up to €130)", "Palas de pádel baratas (hasta 130 € de precio de lista)", "Raquettes de padel pas chères (prix public jusqu'à 130 €)"),
          L("Racchette economiche", "Cheap rackets", "Palas baratas", "Raquettes pas chères"),
          L("<p>Il prezzo di listino è solo un riferimento: online molte racchette costano il 20–40% in meno, quindi anche modelli con listino più alto possono rientrare nel tuo budget. Qui trovi quelle con listino fino a 130 €.</p>",
            "<p>The list price is only a reference: online, many rackets cost 20–40% less, so models with a higher list price may also fit your budget. Here are those with a list price up to €130.</p>",
            "<p>El precio de lista es solo una referencia: online muchas palas cuestan un 20–40% menos, así que también modelos con precio de lista más alto pueden entrar en tu presupuesto. Aquí están las de hasta 130 € de lista.</p>", "<p>Le prix public n'est qu'une référence : en ligne, beaucoup de raquettes coûtent 20 à 40 % de moins, donc des modèles au prix public plus élevé peuvent aussi entrer dans votre budget. Voici ceux dont le prix public va jusqu'à 130 €.</p>"),
          L(f"<p>A questo prezzo prevalgono superfici in fibra di vetro e forme rotonde o a goccia: ottime per iniziare e per giocare con regolarità. Vedi anche la <a href=\"{pg('racchetta-padel-principianti')}\">guida per principianti</a>.</p>",
            f"<p>At this price fiberglass faces and round or teardrop shapes dominate: great for starting out and playing regularly. See also the <a href=\"{pg('racchetta-padel-principianti')}\">beginner's guide</a>.</p>",
            f"<p>A este precio predominan las caras de fibra de vidrio y las formas redondas o de lágrima: perfectas para empezar y jugar con regularidad. Mira también la <a href=\"{pg('racchetta-padel-principianti')}\">guía para principiantes</a>.</p>", f"<p>À ce prix dominent les surfaces en fibre de verre et les formes rondes ou goutte d'eau : idéal pour débuter et jouer régulièrement. Voir aussi le <a href=\"{pg('racchetta-padel-principianti')}\">guide pour débutants</a>.</p>"), items)
    G.append(("racchette-padel-economiche", L("Racchette da padel economiche", "Cheap padel rackets", "Palas de pádel baratas", "Raquettes de padel pas chères"), len(items)))

    # controllo / potenza
    for st, slug, h1, txt in (("controllo", "racchette-padel-controllo", L("Racchette da padel di controllo", "Control padel rackets", "Palas de pádel de control", "Raquettes de padel de contrôle"),
                               L("Le racchette di controllo privilegiano precisione, sweet spot ampio e maneggevolezza. Di solito sono rotonde o a goccia con bilanciamento basso: ideali per chi gioca da fondo campo e costruisce il punto.",
                                 "Control rackets prioritise precision, a large sweet spot and maneuverability. They are usually round or teardrop with a low balance: ideal for players who play from the back and build the point.",
                                 "Las palas de control priorizan la precisión, un punto dulce amplio y la manejabilidad. Suelen ser redondas o de lágrima con balance bajo: ideales para quien juega desde el fondo y construye el punto.", "Les raquettes de contrôle privilégient la précision, un grand sweet spot et la maniabilité. Elles sont en général rondes ou en goutte d'eau avec un équilibre bas : idéales pour ceux qui jouent du fond et construisent le point.")),
                              ("offensivo", "racchette-padel-potenza", L("Racchette da padel di potenza", "Power padel rackets", "Palas de pádel de potencia", "Raquettes de padel de puissance"),
                               L("Le racchette di potenza hanno il peso spostato in testa e una superficie più rigida: aiutano a chiudere i punti con smash e volée, ma chiedono tecnica e sono meno tolleranti in difesa.",
                                 "Power rackets have the weight shifted towards the head and a stiffer face: they help finish points with smashes and volleys, but demand technique and are less forgiving in defence.",
                                 "Las palas de potencia tienen el peso desplazado hacia la cabeza y una cara más rígida: ayudan a cerrar los puntos con remates y voleas, pero exigen técnica y son menos tolerantes en defensa.", "Les raquettes de puissance ont le poids déplacé vers la tête et une surface plus rigide : elles aident à conclure les points au smash et à la volée, mais demandent de la technique et pardonnent moins en défense."))):
        items = [n for n in adulti if n["stile"] == st]
        guida(slug, L(f"{h1} 2026 e 2027: come sceglierle e i modelli | PadelMetrix", f"{h1} 2026 and 2027: how to choose and the models | PadelMetrix", f"{h1} 2026 y 2027: cómo elegirlas y los modelos | PadelMetrix", f"{h1} 2026 et 2027 : comment choisir et les modèles | PadelMetrix"),
              L(f"{h1}: caratteristiche, a chi sono adatte e tutti i modelli 2026 e 2027 nel database PadelMetrix.", f"{h1}: features, who they suit and all the 2026 and 2027 models in the PadelMetrix database.",
                f"{h1}: características, para quién son y todos los modelos 2026 y 2027 de la base de datos PadelMetrix.", f"{h1} : caractéristiques, à qui elles conviennent et tous les modèles 2026 et 2027 de la base PadelMetrix."),
              h1, h1, f"<p>{txt}</p>",
              L(f'<p>Non sai quale stile fa per te? Leggi la guida alle <a href="{pg("forme-racchetta-padel")}">forme delle racchette</a>. Giochi a sinistra? Ecco le <a href="{pg("racchette-padel-giocatore-sinistra")}">racchette per il giocatore di sinistra</a>.</p>',
                f'<p>Not sure which style suits you? Read the guide to <a href="{pg("forme-racchetta-padel")}">racket shapes</a>. Do you play on the left? See the <a href="{pg("racchette-padel-giocatore-sinistra")}">rackets for left-side players</a>.</p>',
                f'<p>¿No sabes qué estilo es para ti? Lee la guía de las <a href="{pg("forme-racchetta-padel")}">formas de las palas</a>. ¿Juegas de revés? Mira las <a href="{pg("racchette-padel-giocatore-sinistra")}">palas para jugadores de revés</a>.</p>', f'<p>Vous ne savez pas quel style vous convient ? Lisez le guide des <a href="{pg("forme-racchetta-padel")}">formes de raquette</a>. Vous jouez à gauche ? Voici les <a href="{pg("racchette-padel-giocatore-sinistra")}">raquettes pour joueurs de gauche</a>.</p>'), items)
        G.append((slug, h1, len(items)))

    # giocatore di sinistra (tabelle calcolate dal database: scripts/guida_lato.py)
    import guida_lato as GL
    gr = GL.gruppi(db)
    qa = GL.domande()
    guida(GL.SLUG, L("Racchette padel giocatore di sinistra: le migliori 2026-2027 | PadelMetrix", "Best padel rackets for left-side players 2026-2027 | PadelMetrix",
                     "Mejores palas de pádel para jugador de revés 2026-2027 | PadelMetrix", "Raquettes padel joueur de gauche : le top 2026-2027 | PadelMetrix"),
          L("Quale racchetta da padel scegliere se giochi a sinistra: modelli 2026 e 2027 con potenza e controllo, divisi per livello, con voti e metodo spiegato.",
            "Which padel racket to choose if you play on the left side: 2026 and 2027 models with power and control, by level, with scores and a clear method.",
            "Qué pala de pádel elegir si juegas de revés: modelos 2026 y 2027 con potencia y control, por nivel, con notas y método explicado.",
            "Quelle raquette de padel choisir si vous jouez à gauche : modèles 2026 et 2027 puissants et précis, par niveau, avec notes et méthode expliquée."),
          GL.titolo(), GL.breve(), GL.intro(), CSS_GUIDA + GL.corpo(*gr) + faq_html(qa), [], ld_extra=[faq_ld(qa)])
    G.append((GL.SLUG, GL.titolo(), sum(len(x) for x in gr)))

    # giocatori
    gioc = {}
    for n in db:
        g = n["giocatore"]
        if g and "ispirata" not in g:
            gioc.setdefault(g, []).append(n)
    from dati_giocatori import url_articolo
    _nm = lambda g: f'<a href="{url_articolo(g)}">{e(g)}</a>' if url_articolo(g) else e(g)  # noqa: E731
    righe = "".join(f'<tr><td>{_nm(g)}</td><td>{", ".join(f"<a href=\"{url_r(n)}\">{e(n["titolo"])}</a>" for n in ordina(its))}</td></tr>'
                    for g, its in sorted(gioc.items(), key=lambda kv: kv[0]))
    slug = "racchette-giocatori-professionisti"
    t_pro = L("Le racchette dei giocatori professionisti", "The rackets of professional players", "Las palas de los jugadores profesionales", "Les raquettes des joueurs professionnels")
    cr, ld = crumbs([H(), (L("Guide", "Guides", "Guías", "Guides"), P("guide")), (L("Racchette dei professionisti", "Pro players' rackets", "Palas de los profesionales", "Raquettes des joueurs pro"), None)])
    corpo = f'''{cr}<div class="intro"><h1>{t_pro}</h1><p>{L("Con che racchetta giocano Tapia, Coello, Galán, Lebrón, Chingotto e gli altri: i modelli firmati dai professionisti nelle collezioni 2026 e 2027. Le versioni in vendita sono quelle dei negozi; i professionisti possono usare racchette personalizzate.",
       "Which racket Tapia, Coello, Galán, Lebrón, Chingotto and the others play with: the models signed by professionals in the 2026 and 2027 collections. The versions on sale are the shop versions; professionals may use customised rackets.",
       "Con qué pala juegan Tapia, Coello, Galán, Lebrón, Chingotto y los demás: los modelos firmados por los profesionales en las colecciones 2026 y 2027. Las versiones a la venta son las de las tiendas; los profesionales pueden usar palas personalizadas.", "Avec quelle raquette jouent Tapia, Coello, Galán, Lebrón, Chingotto et les autres : les modèles signés par les professionnels dans les collections 2026 et 2027. Les versions en vente sont celles des boutiques ; les professionnels peuvent utiliser des raquettes personnalisées.")}</p></div>
<div class="tablebox"><table class="tab"><thead><tr><th>{L("Giocatore", "Player", "Jugador", "Joueur")}</th><th>{L("Racchetta", "Racket", "Pala", "Raquette")}</th></tr></thead><tbody>{righe}</tbody></table></div>'''
    path, alt = P("guide", slug), ALT("guide", slug)
    scrivi(path, pagina(L("Con che racchetta giocano i professionisti del padel? Modelli 2026 e 2027 | PadelMetrix", "What rackets do padel pros use? 2026 and 2027 models | PadelMetrix",
                          "¿Con qué pala juegan los profesionales del pádel? Modelos 2026 y 2027 | PadelMetrix", "Quelles raquettes utilisent les pros du padel ? Modèles 2026 et 2027 | PadelMetrix"),
                        L("Le racchette firmate dai giocatori professionisti di padel: Agustín Tapia, Arturo Coello, Ale Galán, Juan Lebrón, Fede Chingotto e altri.",
                          "The rackets signed by professional padel players: Agustín Tapia, Arturo Coello, Ale Galán, Juan Lebrón, Fede Chingotto and others.",
                          "Las palas firmadas por los jugadores profesionales de pádel: Agustín Tapia, Arturo Coello, Ale Galán, Juan Lebrón, Fede Chingotto y otros.", "Les raquettes signées par les joueurs professionnels de padel : Agustín Tapia, Arturo Coello, Ale Galán, Juan Lebrón, Fede Chingotto et d'autres."),
                        path, corpo, on="guide", ld=[ld], alt=alt), alt)
    G.append((slug, t_pro, None))

    # hub guide
    guide_hub(G)


GUIDA_ILL = {"racchetta-padel-principianti": "principianti", "racchetta-padel-epicondilite": "epicondilite", "forme-racchetta-padel": "forme",
             "racchette-padel-donna": "donna", "racchette-padel-economiche": "economiche", "racchette-padel-controllo": "controllo",
             "racchette-padel-potenza": "potenza", "racchette-padel-giocatore-sinistra": "potenza", "racchette-giocatori-professionisti": "pro"}


def guide_hub(G):
    import guida_lato as GL
    import illustrazioni as IL
    arts = {a["slug"]: a for a in json.loads((ROOT / "data" / "articoli.json").read_text(encoding="utf-8"))}
    lg = S.lang()
    CAT = [("inizia", L("Per iniziare", "Getting started", "Para empezar", "Pour commencer")), ("stile", L("Stile di gioco", "Playing style", "Estilo de juego", "Style de jeu")),
           ("chi", L("Per chi", "Who it's for", "Para quién", "Pour qui")), ("budget", L("Budget", "Budget", "Presupuesto", "Budget")),
           ("tecnica", L("Materiali e tecnica", "Materials and tech", "Materiales y técnica", "Matériaux et technique"))]
    cat_n = dict(CAT)
    D = {"racchetta-padel-principianti": ("inizia", L("Forma, peso e materiali per la prima racchetta, senza spendere troppo.", "Shape, weight and materials for your first racket, without overspending.", "Forma, peso y materiales para tu primera pala, sin gastar de más.", "Forme, poids et matériaux pour votre première raquette, sans trop dépenser.")),
         "racchetta-padel-epicondilite": ("chi", L("Le racchette più morbide e leggere per chi ha male al gomito.", "The softest, lightest rackets for players with elbow pain.", "Las palas más blandas y ligeras para quien tiene dolor de codo.", "Les raquettes les plus douces et légères pour ceux qui ont mal au coude.")),
         "forme-racchetta-padel": ("inizia", L("Rotonda, goccia o diamante: cosa cambia e quale fa per te.", "Round, teardrop or diamond: what changes and which suits you.", "Redonda, lágrima o diamante: qué cambia y cuál te va.", "Ronde, goutte d'eau ou diamant : ce qui change et laquelle vous convient.")),
         "racchette-padel-donna": ("chi", L("Modelli leggeri e maneggevoli, anche firmati dalle giocatrici pro.", "Light, manoeuvrable models, including those signed by pro players.", "Modelos ligeros y manejables, también firmados por las jugadoras pro.", "Des modèles légers et maniables, y compris ceux signés par les joueuses pro.")),
         "racchette-padel-economiche": ("budget", L("Le migliori racchette sotto i 100 € e sotto i 150 €.", "The best rackets under €100 and under €150.", "Las mejores palas por debajo de 100 € y de 150 €.", "Les meilleures raquettes à moins de 100 € et de 150 €.")),
         "racchette-padel-controllo": ("stile", L("Per chi costruisce il punto: forme rotonde e punto dolce centrale.", "For players who build the point: round shapes and a central sweet spot.", "Para quien construye el punto: formas redondas y punto dulce central.", "Pour ceux qui construisent le point : formes rondes et sweet spot central.")),
         "racchette-padel-potenza": ("stile", L("Diamante e bilanciamento alto per chi chiude con lo smash.", "Diamond shape and high balance for players who finish with the smash.", "Diamante y balance alto para quien cierra con el remate.", "Forme diamant et équilibre haut pour ceux qui finissent au smash.")),
         "racchette-padel-giocatore-sinistra": ("chi", GL.descrizione_hub()),
         "racchette-giocatori-professionisti": ("stile", L("Con che racchetta giocano Tapia, Coello, Galán e gli altri.", "Which racket Tapia, Coello, Galán and the others play with.", "Con qué pala juegan Tapia, Coello, Galán y los demás.", "Avec quelle raquette jouent Tapia, Coello, Galán et les autres."))}
    n_r = L("racchette", "rackets", "palas", "raquettes")
    voci = []
    for sl, t, c in G:
        cat, d = D.get(sl, ("inizia", ""))
        voci.append((GUIDA_ILL.get(sl, "forme"), cat, t, d, P("guide", sl), f"{c} {n_r}" if c else "", L("Guida", "Guide", "Guía", "Guide")))
    voci.append(("bambini", "chi", L("Racchette da padel per bambini e ragazzi", "Padel rackets for kids and teenagers", "Palas de pádel para niños y jóvenes", "Raquettes de padel pour enfants et ados"),
                 L("Peso e misura giusti per età e altezza, e i modelli junior.", "The right weight and size by age and height, plus junior models.", "Peso y medida adecuados según edad y altura, y los modelos junior.", "Le bon poids et la bonne taille selon l'âge et la taille, et les modèles junior."),
                 P("bambini"), "", L("Guida", "Guide", "Guía", "Guide")))
    voci.append(("offerte", "budget", L("Le offerte di oggi su Amazon", "Today's deals on Amazon", "Las ofertas de hoy en Amazon", "Les offres du jour sur Amazon"),
                 L("Le racchette scontate oggi, con il prezzo aggiornato due volte al giorno.", "Today's discounted rackets, with prices updated twice a day.", "Las palas rebajadas hoy, con el precio actualizado dos veces al día.", "Les raquettes remisées aujourd'hui, avec les prix mis à jour deux fois par jour."),
                 P("offerte"), "", L("Offerte", "Deals", "Ofertas", "Offres")))
    for sl, k, cat in (("peso-racchetta-padel-quale-scegliere", "peso", "inizia"), ("regolamento-padel-regole-spiegate", "regole", "inizia"),
                       ("metalbone-vs-vertex-confronto-racchette", "confronto", "stile"), ("padel-over-50-racchetta-consigli", "over50", "chi"),
                       ("carbonio-3k-12k-18k-racchetta-padel", "carbonio", "tecnica"), ("quanto-dura-racchetta-padel-quando-cambiarla", "durata", "tecnica"),
                       ("scarpe-padel-come-sceglierle", "scarpe", "tecnica")):
        a = arts.get(sl)
        if a:
            voci.append((k, cat, a["titolo"][lg], a["desc"][lg], P("articoli", sl), "", L("Articolo", "Article", "Artículo", "Article")))
    ordine = {c: i for i, (c, _) in enumerate(CAT)}
    voci.sort(key=lambda v: ordine[v[1]])
    carte = "".join(f'''<a class="gcard" href="{u}" data-cat="{cat}"><div class="gill">{IL.ill(k)}</div><div class="gtx"><span class="gk">{e(cat_n[cat])} · {e(tipo)}</span><b>{e(t)}</b><p>{e(d)}</p>{f'<span class="gn">{e(n)}</span>' if n else ""}</div></a>'''
                    for k, cat, t, d, u, n, tipo in voci)
    tabs = f'<button type="button" role="tab" aria-selected="true" class="on" data-c="">{L("Tutte", "All", "Todas", "Toutes")} <i>{len(voci)}</i></button>' + "".join(
        f'<button type="button" role="tab" aria-selected="false" data-c="{c}">{e(n)} <i>{sum(1 for v in voci if v[1] == c)}</i></button>' for c, n in CAT)
    css = """<style>
.ghero{display:grid;grid-template-columns:1.1fr .9fr;gap:24px;align-items:center;background:var(--green);color:#fff;border-radius:22px;padding:30px 32px;margin:6px 0 22px;overflow:hidden}
.ghero h1{color:#fff;margin:0 0 12px}.ghero p{color:#EAF5EC;margin:0 0 18px;max-width:560px}.ghero .k{color:var(--lime);font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px;margin-bottom:8px}
.ghero svg{width:100%;height:auto;display:block}
.gquiz{display:flex;gap:18px;align-items:center;background:var(--lime);border-radius:18px;padding:18px 22px;margin:0 0 24px;text-decoration:none;color:var(--green)}
.gquiz .qi{flex:0 0 150px;border-radius:12px;overflow:hidden}.gquiz .qi svg{display:block;width:100%;height:auto}
.gquiz b{font-family:'Space Grotesk',sans-serif;font-size:22px;display:block}.gquiz span{font-size:15px}.gquiz u{font-weight:700;white-space:nowrap}
.gtabs{display:flex;gap:8px;overflow-x:auto;padding:2px 0 8px;margin:0 0 14px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.gtabs::-webkit-scrollbar{display:none}
.gtabs button{flex:0 0 auto;font:inherit;font-size:15px;font-weight:600;padding:9px 16px;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink2);cursor:pointer}
.gtabs button i{font-style:normal;opacity:.6;margin-left:4px;font-size:13px}.gtabs button.on{background:var(--green);border-color:var(--green);color:#fff}
.ggrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px;margin-bottom:30px}
.gcard{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}
.gcard:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(15,61,46,.12)}
.gill{aspect-ratio:16/9;overflow:hidden}.gill svg{display:block;width:100%;height:100%}
.gtx{padding:14px 16px 16px;display:flex;flex-direction:column;flex:1}
.gk{font-family:'Space Grotesk',sans-serif;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.gtx b{font-family:'Space Grotesk',sans-serif;font-size:19px;line-height:1.25;margin:6px 0 6px}
.gtx p{font-size:15px;line-height:1.45;color:var(--ink2);margin:0;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.gn{margin-top:auto;padding-top:12px;font-size:13px;font-weight:600;color:var(--green)}
.gcard[hidden]{display:none}
@media (max-width:800px){.ghero{grid-template-columns:1fr;padding:24px 20px}.ghero .gart{order:-1;max-width:420px}.gquiz{flex-direction:column;align-items:flex-start}.gquiz .qi{flex-basis:auto;width:100%;max-width:260px}}
</style>"""
    js = """<script>(function(){var t=document.querySelector('.gtabs');if(!t)return;t.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
t.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b?'true':'false')});var c=b.getAttribute('data-c');
document.querySelectorAll('.gcard').forEach(function(g){g.hidden=!!c&&g.getAttribute('data-cat')!==c})})})();</script>"""
    cr, ld = crumbs([H(), (L("Guide", "Guides", "Guías", "Guides"), None)])
    corpo = f'''{css}{cr}
<div class="ghero"><div><div class="k">{L("Guide PadelMetrix", "PadelMetrix guides", "Guías PadelMetrix", "Guides PadelMetrix")}</div>
<h1>{L("Guide alla scelta della racchetta da padel", "Guides to choosing a padel racket", "Guías para elegir pala de pádel", "Guides pour choisir une raquette de padel")}</h1>
<p>{L(f"{len(voci)} guide pratiche per trovare la racchetta giusta in base a livello, stile di gioco, budget e problemi fisici. Ogni guida rimanda alle schede dei modelli adatti.",
       f"{len(voci)} practical guides to finding the right racket for your level, playing style, budget and physical issues. Each guide links to the pages of suitable models.",
       f"{len(voci)} guías prácticas para encontrar la pala adecuada según tu nivel, estilo de juego, presupuesto y problemas físicos. Cada guía enlaza a las fichas de los modelos adecuados.",
       f"{len(voci)} guides pratiques pour trouver la bonne raquette selon votre niveau, votre style de jeu, votre budget et vos soucis physiques. Chaque guide renvoie aux fiches des modèles adaptés.")}</p></div>
<div class="gart">{IL.eroe()}</div></div>
<a class="gquiz" href="{P("selettore")}"><div class="qi">{IL.ill("quiz")}</div><div><b>{L("Non sai da dove partire?", "Not sure where to start?", "¿No sabes por dónde empezar?", "Vous ne savez pas par où commencer ?")}</b>
<span>{L("Rispondi a 9 domande e ti proponiamo le 3 racchette più adatte a te.", "Answer 9 questions and we'll suggest the 3 rackets that suit you best.", "Responde a 9 preguntas y te proponemos las 3 palas que mejor te van.", "Répondez à 9 questions et nous vous proposons les 3 raquettes qui vous conviennent le mieux.")}</span>
<u>{L("Fai il test in 2 minuti →", "Take the 2-minute quiz →", "Haz el test en 2 minutos →", "Faites le test en 2 minutes →")}</u></div></a>
<div class="gtabs" role="tablist">{tabs}</div>
<div class="ggrid">{carte}</div>'''
    path = P("guide")
    scrivi(path, pagina(L("Guide alla scelta della racchetta da padel | PadelMetrix", "Padel racket buying guides | PadelMetrix", "Guías para elegir pala de pádel | PadelMetrix", "Guides d'achat de raquettes de padel | PadelMetrix"),
                        L("Come scegliere la racchetta da padel: guide per principianti, epicondilite, forme, donne, bambini, over 50, budget, materiali e racchette dei professionisti.",
                          "How to choose a padel racket: guides for beginners, tennis elbow, shapes, women, kids, over-50s, budget, materials and pro players' rackets.",
                          "Cómo elegir pala de pádel: guías para principiantes, epicondilitis, formas, mujeres, niños, mayores de 50, presupuesto, materiales y palas de los profesionales.", "Comment choisir une raquette de padel : guides pour débutants, tennis elbow, formes, femmes, enfants, plus de 50 ans, budget, matériaux et raquettes des joueurs pro."),
                        path, corpo, on="guide", ld=[ld], alt=ALT("guide"), extra_js=js), ALT("guide"))


# ---------------------------------------------------------------- Bambini

def bambini(db):
    import re as _re
    items = [n for n in db if n["categoria"] == "junior"]

    def grammi(n):
        m = _re.search(r"\d{3}", str(n.get("peso") or ""))
        return int(m.group()) if m else None

    def eta(g):
        if g is None:
            return "–"
        if g < 295:
            return L("5–8 anni", "5–8 years", "5–8 años", "5–8 ans")
        if g < 318:
            return L("7–10 anni", "7–10 years", "7–10 años", "7–10 ans")
        if g < 336:
            return L("9–12 anni", "9–12 years", "9–12 años", "9–12 ans")
        return L("11–14 anni", "11–14 years", "11–14 años", "11–14 ans")

    recenti = sorted([n for n in items if str(n["anno"]) in ("2026", "2027")], key=lambda n: (-int(n["anno"]), grammi(n) or 999, n["nome"]))
    righe_j = "\n".join(
        f'<tr><td><a href="{url_r(n)}">{e(n["marca"])} {e(n["nome"])}</a></td><td>{eta(grammi(n))}</td><td class="n">{e(n["peso"] or "–")}</td>'
        f'<td class="n">{f"<span class=pzb data-pzb={e(n["asin"])}>{L("su Amazon", "on Amazon", "en Amazon", "sur Amazon")}</span>" if n.get("asin") else "–"}</td><td>{e(FORMA(n["forma"]) or "–")}</td></tr>'
        for n in recenti)
    tab_j = (f'<table class="tab"><thead><tr><th>{L("Modello", "Model", "Modelo", "Modèle")}</th><th>{L("Età", "Age", "Edad", "Âge")}</th><th class="n">{L("Peso", "Weight", "Peso", "Poids")}</th>'
             f'<th class="n">{L("Prezzo", "Price", "Precio", "Prix")}</th><th>{L("Forma", "Shape", "Forma", "Forme")}</th></tr></thead><tbody>\n{righe_j}</tbody></table>')
    con_prezzo = sum(1 for n in recenti if n.get("asin"))

    rows = [(L("3–5 anni", "3–5 years", "3–5 años", "3–5 ans"), L("sotto 1,10 m", "under 1.10 m", "menos de 1,10 m", "moins de 1,10 m"), L("sotto 40 cm", "under 40 cm", "menos de 40 cm", "moins de 40 cm"), L("sotto 280 g", "under 280 g", "menos de 280 g", "moins de 280 g"), L("Rotonda", "Round", "Redonda", "Ronde"), L("Mini junior", "Mini junior", "Mini junior", "Mini junior")),
            (L("6–8 anni", "6–8 years", "6–8 años", "6–8 ans"), "1,10–1,30 m", "40–42 cm", "280–300 g", L("Rotonda", "Round", "Redonda", "Ronde"), "Junior"),
            (L("9–11 anni", "9–11 years", "9–11 años", "9–11 ans"), "1,30–1,45 m", "42–44 cm", "300–320 g", L("Rotonda", "Round", "Redonda", "Ronde"), "Junior"),
            (L("12–13 anni", "12–13 years", "12–13 años", "12–13 ans"), "1,45–1,60 m", "44–45,5 cm", "320–340 g", L("Rotonda o goccia", "Round or teardrop", "Redonda o lágrima", "Ronde ou goutte d'eau"), L("Junior grande o adulto leggera", "Large junior or light adult", "Junior grande o adulto ligera", "Grande junior ou adulte légère")),
            (L("14 anni e oltre", "14 and over", "14 años o más", "14 ans et plus"), L("oltre 1,60 m", "over 1.60 m", "más de 1,60 m", "plus de 1,60 m"), "45,5 cm", "340–360 g", L("Rotonda o goccia", "Round or teardrop", "Redonda o lágrima", "Ronde ou goutte d'eau"), L("Adulto per principianti", "Adult beginner's racket", "Adulto para principiantes", "Adulte pour débutants"))]
    rows = [(a, b.replace(",", ".") if S.lang() == "en" else b, c.replace(",", ".") if S.lang() == "en" else c, d, f, g) for a, b, c, d, f, g in rows]
    tab = (f'<table class="tab"><thead><tr><th>{L("Età", "Age", "Edad", "Âge")}</th><th>{L("Altezza", "Height", "Altura", "Taille")}</th><th>{L("Lunghezza", "Length", "Longitud", "Longueur")}</th>'
           f'<th>{L("Peso", "Weight", "Peso", "Poids")}</th><th>{L("Forma", "Shape", "Forma", "Forme")}</th><th>{L("Tipo", "Type", "Tipo", "Type")}</th></tr></thead><tbody>\n'
           + "\n".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{f}</td><td>{g}</td></tr>" for a, b, c, d, f, g in rows) + "</tbody></table>")

    passi = [L("Misura il bambino: l'altezza conta più dell'età. Se è molto più alto o più basso dei coetanei, scegli la fascia successiva o precedente.",
               "Measure your child: height matters more than age. If they are much taller or shorter than their peers, go up or down one band.",
               "Mide al niño: la altura cuenta más que la edad. Si es mucho más alto o más bajo que sus compañeros, elige la franja siguiente o la anterior.",
               "Mesurez l'enfant : la taille compte plus que l'âge. S'il est bien plus grand ou plus petit que les enfants de son âge, prenez la tranche au-dessus ou en dessous."),
             L("Scegli peso e lunghezza dalla tabella: una racchetta troppo pesante affatica polso e spalla, una troppo piccola rallenta i progressi.",
               "Pick weight and length from the table: a racket that is too heavy strains wrist and shoulder, one that is too small slows progress.",
               "Elige peso y longitud con la tabla: una pala demasiado pesada carga muñeca y hombro, una demasiado pequeña frena el progreso.",
               "Choisissez poids et longueur avec le tableau : une raquette trop lourde fatigue poignet et épaule, une trop petite freine les progrès."),
             L("Preferisci la forma rotonda: il punto dolce è più grande e basso, quindi la palla esce bene anche se il colpo non è centrato.",
               "Go for a round shape: the sweet spot is larger and lower, so the ball comes off well even on off-centre hits.",
               "Elige forma redonda: el punto dulce es más grande y bajo, así que la bola sale bien aunque el golpe no sea centrado.",
               "Préférez la forme ronde : le sweet spot est plus grand et plus bas, la balle part bien même sur un coup décentré."),
             L("Cerca un nucleo morbido e fibra di vetro: perdonano gli errori e trasmettono meno vibrazioni del carbonio rigido.",
               "Look for a soft core and fibreglass: they forgive mistakes and transmit fewer vibrations than stiff carbon.",
               "Busca núcleo blando y fibra de vidrio: perdonan los errores y transmiten menos vibraciones que el carbono rígido.",
               "Cherchez un noyau souple et de la fibre de verre : ils pardonnent les erreurs et transmettent moins de vibrations que le carbone rigide.")]
    errori = [L("Dare al bambino la racchetta di un genitore: pesa 360–375 g ed è lunga 45,5 cm, troppo per chi è sotto 1,50 m.",
                "Handing a child a parent's racket: it weighs 360–375 g and is 45.5 cm long, too much for anyone under 1.50 m.",
                "Darle al niño la pala de un padre: pesa 360–375 g y mide 45,5 cm, demasiado para quien mide menos de 1,50 m.",
                "Donner à l'enfant la raquette d'un parent : elle pèse 360–375 g et mesure 45,5 cm, trop pour un enfant de moins de 1,50 m."),
              L("Comprare una racchetta più grande \"così dura di più\": il bambino compensa con movimenti sbagliati che poi è difficile correggere.",
                "Buying a bigger racket \"so it lasts longer\": the child compensates with wrong movements that are hard to fix later.",
                "Comprar una pala más grande \"para que dure más\": el niño compensa con movimientos incorrectos que luego cuesta corregir.",
                "Acheter une raquette plus grande « pour qu'elle dure plus » : l'enfant compense avec de mauvais gestes, difficiles à corriger ensuite."),
              L("Scegliere una diamante da attacco perché è quella del campione preferito: ha il peso alto e un punto dolce piccolo, poco adatti a chi impara.",
                "Choosing an attacking diamond because their favourite pro uses one: the weight sits high and the sweet spot is small, not ideal for learners.",
                "Elegir una diamante de ataque porque es la de su ídolo: tiene el peso arriba y un punto dulce pequeño, poco adecuados para aprender.",
                "Choisir une diamant d'attaque parce que c'est celle de son joueur préféré : le poids est haut et le sweet spot petit, peu adaptés à l'apprentissage.")]

    qa = [(L("Da che età un bambino può giocare a padel?", "At what age can a child play padel?", "¿A qué edad puede un niño jugar al pádel?", "À partir de quel âge un enfant peut-il jouer au padel ?"),
           L("Appena riesce a tenere la racchetta: HEAD indica che i primi colpi si possono fare già dai 3 anni. Tra i 5 e i 7 anni molti circoli propongono i primi corsi.",
             "As soon as they can hold the racket: HEAD says first strokes are possible from about age 3. Many clubs start courses between 5 and 7.",
             "En cuanto puede sujetar la pala: HEAD indica que los primeros golpes se pueden dar desde los 3 años. Muchos clubes empiezan los cursos entre los 5 y los 7.",
             "Dès qu'il peut tenir la raquette : HEAD indique que les premiers coups sont possibles dès 3 ans. Beaucoup de clubs proposent des cours entre 5 et 7 ans.")),
          (L("Che racchetta da padel per un bambino di 8 anni?", "What padel racket for an 8-year-old?", "¿Qué pala de pádel para un niño de 8 años?", "Quelle raquette de padel pour un enfant de 8 ans ?"),
           L("Una junior rotonda tra 280 e 300 grammi, lunga 40–42 cm. Se è alto più di 1,30 m va bene anche una junior da 300–310 g.",
             "A round junior between 280 and 300 grams, 40–42 cm long. If they are taller than 1.30 m, a 300–310 g junior also works.",
             "Una junior redonda de entre 280 y 300 gramos, de 40–42 cm. Si mide más de 1,30 m también sirve una junior de 300–310 g.",
             "Une junior ronde entre 280 et 300 grammes, longue de 40–42 cm. S'il mesure plus de 1,30 m, une junior de 300–310 g convient aussi.")),
          (L("Che racchetta per un ragazzo di 10–11 anni?", "What racket for a 10–11-year-old?", "¿Qué pala para un chico de 10–11 años?", "Quelle raquette pour un enfant de 10–11 ans ?"),
           L("Una junior da 300–320 grammi e 42–44 cm, rotonda o a goccia. È la fascia con più modelli: Bullpadel, HEAD, Nox, Wilson e adidas hanno tutti una junior in questo peso.",
             "A 300–320 g junior, 42–44 cm, round or teardrop. This is the band with the most models: Bullpadel, HEAD, Nox, Wilson and adidas all make a junior at this weight.",
             "Una junior de 300–320 gramos y 42–44 cm, redonda o de lágrima. Es la franja con más modelos: Bullpadel, HEAD, Nox, Wilson y adidas tienen una junior con este peso.",
             "Une junior de 300–320 g et 42–44 cm, ronde ou goutte d'eau. C'est la tranche avec le plus de modèles : Bullpadel, HEAD, Nox, Wilson et adidas ont tous une junior à ce poids.")),
          (L("Da che età si passa alla racchetta da adulto?", "At what age do you move to an adult racket?", "¿A qué edad se pasa a la pala de adulto?", "À quel âge passer à une raquette adulte ?"),
           L("In genere verso i 12–13 anni, quando il ragazzo controlla bene la junior e supera 1,50–1,55 m. Meglio una racchetta da adulto leggera, sotto 345 g, per non sentire troppo il salto di peso.",
             "Usually around 12–13, when the child handles the junior well and is taller than 1.50–1.55 m. A light adult racket under 345 g is best, so the jump in weight is not too noticeable.",
             "Normalmente hacia los 12–13 años, cuando el chico controla bien la junior y supera 1,50–1,55 m. Mejor una pala de adulto ligera, por debajo de 345 g, para no notar demasiado el salto de peso.",
             "Généralement vers 12–13 ans, quand l'enfant maîtrise bien la junior et dépasse 1,50–1,55 m. Mieux vaut une raquette adulte légère, sous 345 g, pour ne pas trop sentir le saut de poids.")),
          (L("Quanto spendere per una racchetta da padel per bambini?", "How much should you spend on a kids' padel racket?", "¿Cuánto gastar en una pala de pádel para niños?", "Combien dépenser pour une raquette de padel enfant ?"),
           L("Le junior delle marche principali costano in genere tra 60 e 100 euro. Per un bambino che inizia non serve di più: crescendo cambierà misura ogni uno o due anni.",
             "Juniors from the main brands usually cost between 60 and 100 euros. A child who is starting out needs nothing more: they will change size every year or two as they grow.",
             "Las junior de las marcas principales suelen costar entre 60 y 100 euros. Para un niño que empieza no hace falta más: al crecer cambiará de medida cada uno o dos años.",
             "Les junior des grandes marques coûtent en général entre 60 et 100 euros. Pour un enfant qui débute, inutile de dépenser plus : il changera de taille tous les un ou deux ans.")),
          (L("Meglio una racchetta junior o una da adulto leggera?", "Junior racket or light adult racket?", "¿Mejor una pala junior o una de adulto ligera?", "Raquette junior ou raquette adulte légère ?"),
           L("Sotto 1,45 m una junior, perché è più corta oltre che più leggera. Sopra 1,50 m, una racchetta da adulto leggera è spesso la scelta migliore e dura di più.",
             "Under 1.45 m a junior, because it is shorter as well as lighter. Over 1.50 m, a light adult racket is often the best choice and lasts longer.",
             "Por debajo de 1,45 m una junior, porque además de ligera es más corta. Por encima de 1,50 m, una pala de adulto ligera suele ser la mejor opción y dura más.",
             "Sous 1,45 m une junior, car elle est plus courte en plus d'être plus légère. Au-dessus de 1,50 m, une raquette adulte légère est souvent le meilleur choix et dure plus longtemps.")),
          (L("Un adulto può usare una racchetta junior?", "Can an adult use a junior racket?", "¿Un adulto puede usar una pala junior?", "Un adulte peut-il utiliser une raquette junior ?"),
           L("È sconsigliato: le junior sono più corte e leggere e non reggono la forza di un adulto. Chi cerca leggerezza trova racchette da adulto da 340–350 g.",
             "Not recommended: juniors are shorter and lighter and are not built for an adult's power. Anyone wanting a light racket can find adult models at 340–350 g.",
             "No se recomienda: las junior son más cortas y ligeras y no están hechas para la fuerza de un adulto. Quien busque ligereza tiene palas de adulto de 340–350 g.",
             "C'est déconseillé : les junior sont plus courtes et légères et ne sont pas faites pour la force d'un adulte. Pour la légèreté, il existe des raquettes adultes de 340–350 g."))]

    fonti = (f'{L("Fasce indicative basate sulle guide di", "Indicative bands based on the guides by", "Franjas orientativas basadas en las guías de", "Tranches indicatives basées sur les guides de")} '
             f'<a href="https://www.decathlon.it/c/htc/come-scegliere-la-racchetta-da-padel-modello-bambino_1f3bf60e-715b-46bf-8f52-a283d33bfa48" rel="nofollow noopener" target="_blank">Decathlon</a>, '
             f'<a href="https://www.head.com/en/rs/stories/how-to-choose-a-padel-racquet-for-kids" rel="nofollow noopener" target="_blank">HEAD</a> {L("e", "and", "y", "et")} '
             f'<a href="https://padelshop.com/en-it/collections/padel-racket-kids" rel="nofollow noopener" target="_blank">Padelshop</a>{L("; i pesi dei modelli sono quelli dichiarati dai marchi.", "; model weights are as stated by the brands.", "; los pesos de los modelos son los declarados por las marcas.", " ; les poids des modèles sont ceux annoncés par les marques.")}')
    css = """<style>
.kbreve{background:#EAF5EC;border-left:5px solid var(--green);border-radius:12px;padding:14px 18px;margin:0 0 22px}
.kbreve b{display:block;margin-bottom:4px}
.kpassi{counter-reset:p;list-style:none;padding:0;margin:0 0 10px}
.kpassi li{counter-increment:p;position:relative;padding:0 0 12px 44px}
.kpassi li::before{content:counter(p);position:absolute;left:0;top:-2px;width:30px;height:30px;border-radius:50%;background:var(--green);color:#fff;font-weight:700;display:grid;place-items:center}
.tab td.n,.tab th.n{text-align:right;white-space:nowrap}
.pzb b{font-weight:700}.pzb s{opacity:.6;margin-right:4px}.pzb em{font-style:normal;color:#c8382f;margin-right:4px}
</style>"""
    cr, ld = crumbs([H(), (L("Bambini", "Kids", "Niños", "Enfants"), None)])
    corpo = f'''{css}{cr}
{S.foto_figura("bambini")}<div class="intro"><h1>{L("Racchetta da padel per bambini: come sceglierla per età e altezza", "Padel racket for kids: how to choose by age and height", "Pala de pádel para niños: cómo elegirla según edad y altura", "Raquette de padel enfant : comment la choisir selon l'âge et la taille")}</h1>
<p>{L("Una racchetta troppo pesante o troppo lunga rovina la tecnica e affatica il braccio. Qui trovi la misura giusta per ogni fascia di età e altezza, le racchette junior 2026 e 2027 con il prezzo e le risposte alle domande più frequenti dei genitori.",
       "A racket that is too heavy or too long ruins technique and tires the arm. Here is the right size for each age and height band, the 2026 and 2027 junior rackets with prices, and answers to parents' most common questions.",
       "Una pala demasiado pesada o larga estropea la técnica y cansa el brazo. Aquí tienes la medida adecuada para cada franja de edad y altura, las palas junior 2026 y 2027 con su precio y las respuestas a las preguntas más frecuentes de los padres.",
       "Une raquette trop lourde ou trop longue gâche la technique et fatigue le bras. Voici la bonne taille pour chaque tranche d'âge et de taille, les raquettes junior 2026 et 2027 avec leur prix, et les réponses aux questions les plus fréquentes des parents.")}</p></div>
<div class="prose">
<div class="kbreve"><b>{L("In breve", "In short", "En resumen", "En bref")}</b>{L("Sotto i 9 anni una junior rotonda sotto 300 g e sotto 42 cm; tra 9 e 11 anni una junior da 300–320 g; dai 12–13 anni, sopra 1,50 m, una racchetta da adulto leggera. Conta più l'altezza dell'età.",
   "Under 9, a round junior under 300 g and under 42 cm; from 9 to 11, a 300–320 g junior; from 12–13, above 1.50 m, a light adult racket. Height matters more than age.",
   "Por debajo de los 9 años, una junior redonda de menos de 300 g y menos de 42 cm; entre 9 y 11 años, una junior de 300–320 g; desde los 12–13 años, por encima de 1,50 m, una pala de adulto ligera. Cuenta más la altura que la edad.",
   "Avant 9 ans, une junior ronde de moins de 300 g et moins de 42 cm ; de 9 à 11 ans, une junior de 300–320 g ; dès 12–13 ans, au-dessus de 1,50 m, une raquette adulte légère. La taille compte plus que l'âge.")}</div>
<h2>{L("La misura giusta per età e altezza", "The right size by age and height", "La medida adecuada según edad y altura", "La bonne taille selon l'âge et la taille")}</h2><div class="tablebox">{tab}</div>
<p class="note">{fonti}</p>
<h2>{L("Le racchette junior 2026 e 2027", "The 2026 and 2027 junior rackets", "Las palas junior 2026 y 2027", "Les raquettes junior 2026 et 2027")}</h2>
<p>{L(f"{len(recenti)} modelli junior delle ultime due collezioni, dal più leggero al più pesante; per {con_prezzo} c'è il prezzo su Amazon, aggiornato più volte al giorno. L'età indicativa è calcolata dal peso dichiarato.",
       f"{len(recenti)} junior models from the last two collections, from lightest to heaviest; {con_prezzo} have an Amazon price, updated several times a day. The approximate age is worked out from the stated weight.",
       f"{len(recenti)} modelos junior de las dos últimas colecciones, del más ligero al más pesado; {con_prezzo} tienen precio en Amazon, actualizado varias veces al día. La edad orientativa se calcula a partir del peso declarado.",
       f"{len(recenti)} modèles junior des deux dernières collections, du plus léger au plus lourd ; {con_prezzo} ont un prix sur Amazon, mis à jour plusieurs fois par jour. L'âge indicatif est calculé à partir du poids annoncé.")}</p>
<div class="tablebox">{tab_j}</div>
<h2>{L("Come scegliere in 4 passi", "How to choose in 4 steps", "Cómo elegir en 4 pasos", "Comment choisir en 4 étapes")}</h2>
<ol class="kpassi">{"".join(f"<li>{p}</li>" for p in passi)}</ol>
<h2>{L("Gli errori da evitare", "Mistakes to avoid", "Los errores que hay que evitar", "Les erreurs à éviter")}</h2>
<ul>{"".join(f"<li>{x}</li>" for x in errori)}</ul>
{faq_html(qa)}</div>
<section class="block"><h2>{L("Tutte le racchette junior nel database", "All junior rackets in the database", "Todas las palas junior de la base de datos", "Toutes les raquettes junior de la base")} ({len(items)})</h2>{griglia(ordina(items))}
<p class="note">{L(f"Per i ragazzi che passano alla racchetta da adulto vedi la <a href=\"{P('guide', 'racchetta-padel-principianti')}\">guida per principianti</a> e le <a href=\"{P('guide', 'racchette-padel-donna')}\">racchette leggere femminili</a>.",
                   f"For teenagers moving to an adult racket see the <a href=\"{P('guide', 'racchetta-padel-principianti')}\">beginner's guide</a> and the <a href=\"{P('guide', 'racchette-padel-donna')}\">light women's rackets</a>.",
                   f"Para los chicos que pasan a la pala de adulto mira la <a href=\"{P('guide', 'racchetta-padel-principianti')}\">guía para principiantes</a> y las <a href=\"{P('guide', 'racchette-padel-donna')}\">palas ligeras femeninas</a>.", f"Pour les ados qui passent à une raquette adulte, voir le <a href=\"{P('guide', 'racchetta-padel-principianti')}\">guide pour débutants</a> et les <a href=\"{P('guide', 'racchette-padel-donna')}\">raquettes femme légères</a>.")}</p>
<p>{L(f"Cerchi un regalo? Vedi i <a href=\"{P('articoli', 'regali-padel-bambini-ragazzi')}\">regali di padel per bambini e ragazzi</a> e tutte le <a href=\"{P('articoli', 'idee-regalo-natale-padel')}\">idee regalo per chi gioca a padel</a>.",
       f"Looking for a gift? See the <a href=\"{P('articoli', 'regali-padel-bambini-ragazzi')}\">padel gifts for kids and teenagers</a> and all our <a href=\"{P('articoli', 'idee-regalo-natale-padel')}\">gift ideas for padel players</a>.",
       f"¿Buscas un regalo? Mira los <a href=\"{P('articoli', 'regali-padel-bambini-ragazzi')}\">regalos de pádel para niños y jóvenes</a> y todas las <a href=\"{P('articoli', 'idee-regalo-natale-padel')}\">ideas de regalo para quien juega al pádel</a>.",
       f"Vous cherchez un cadeau ? Voir les <a href=\"{P('articoli', 'regali-padel-bambini-ragazzi')}\">cadeaux padel pour enfants et ados</a> et toutes nos <a href=\"{P('articoli', 'idee-regalo-natale-padel')}\">idées cadeaux pour les joueurs de padel</a>.")}</p></section>'''
    path = P("bambini")
    scrivi(path, pagina(L("Racchetta da padel per bambini: misura per età e altezza | PadelMetrix", "Padel racket for kids: size by age and height | PadelMetrix",
                          "Pala de pádel para niños: medida según edad y altura | PadelMetrix", "Raquette de padel enfant : taille selon l'âge | PadelMetrix"),
                        L("Che racchetta da padel per un bambino? Tabella di peso e lunghezza per età e altezza, le junior 2026 e 2027 con prezzo e le risposte alle domande dei genitori.",
                          "Which padel racket for a child? Weight and length chart by age and height, the 2026 and 2027 juniors with prices, and answers to parents' questions.",
                          "¿Qué pala de pádel para un niño? Tabla de peso y longitud por edad y altura, las junior 2026 y 2027 con precio y respuestas a las preguntas de los padres.",
                          "Quelle raquette de padel pour un enfant ? Tableau poids et longueur selon l'âge et la taille, les junior 2026 et 2027 avec prix, et réponses aux questions des parents."),
                        path, corpo, on="bambini", ld=[ld, faq_ld(qa)], alt=ALT("bambini")), ALT("bambini"))


def main():
    db = carica()
    pairs = coppie(db)
    for l in LINGUE:
        set_lang(l)
        elenco(db)
        marche(db, pairs)
        confronti(db, pairs)
        guide(db)
        bambini(db)
    set_lang("it")
    (ROOT / "scripts" / "pagine_sezioni.json").write_text(json.dumps(S.PAGINE, indent=0), encoding="utf-8")
    print(len(S.PAGINE), "pagine di sezione generate")
    for l in ("en", "es"):
        if T.MANCANTI[l]:
            print("non tradotti", l, len(T.MANCANTI[l]), sorted(T.MANCANTI[l])[:20])


if __name__ == "__main__":
    main()
