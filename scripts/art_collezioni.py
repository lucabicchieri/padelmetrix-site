"""Articoli: le collezioni 2027 per marca (Bullpadel, Siux, Nox, Adidas), calcolati dal catalogo a ogni build.
Importato da genera_articoli."""
import collections

import sito as S
from sito import L, P, e

MARCHE = {"bullpadel": "Bullpadel", "siux": "Siux", "nox": "Nox", "adidas": "Adidas", "head": "HEAD", "babolat": "Babolat"}
# collezioni ancora in arrivo nei negozi: testo "già nel catalogo", senza dire che la collezione è tutta qui
PARZIALI = {"head", "babolat"}
# collezioni annunciate solo in parte nel catalogo: modelli dichiarati dal marchio
DICHIARATE = {"adidas": 31}
ANNO = "2027"


def slug_coll(m):
    return f"collezione-{m}-{ANNO}"


for _m in MARCHE:
    S.SLUG[slug_coll(_m)] = (f"{_m}-{ANNO}-collection", f"coleccion-{_m}-{ANNO}")
    S.SLUG_FR[slug_coll(_m)] = f"collection-{_m}-{ANNO}"

SPECIALI = {"at10": "AT10 Genius", "genius": "AT10 Genius", "ml10": "ML10 Pro Cup", "pro": "Pro Cup",
            "beat": "Beat Play", "tsunami": "Tsunami Go", "elite": "Elite W",
            "cross": "Cross IT", "arrow": "Arrow Hit"}
ORD_LIV = ["principiante", "intermedio", "intermedio-avanzato", "avanzato", "professionale"]


def linea(n):
    t = n["modello"].split()[0].lower()
    return SPECIALI.get(t, n["modello"].split()[0])


def prezzo(n):
    v = (n.get("d") or {}).get("prezzo_listino_eur")
    try:
        return float(v) if v else None
    except (TypeError, ValueError):
        return None


def eur(v):
    return (f"{v:.2f}".replace(".", ",") if S.lang() != "en" else f"{v:.2f}") + " €" if v else "–"


def art_collezione(db, m, fonte, faq, scrivi_articolo, tab):
    marca = MARCHE[m]
    X = sorted([n for n in db if n["marca_slug"] == m and str(n["anno"]) == ANNO], key=lambda n: (linea(n), n["titolo"]))
    adulti = [n for n in X if n.get("categoria") in (None, "adulto")]
    junior = [n for n in X if n.get("categoria") == "junior"]
    linee = collections.OrderedDict()
    for n in X:
        linee.setdefault(linea(n), []).append(n)
    firmate = [n for n in adulti if n.get("giocatore")]
    giocatori = list(dict.fromkeys(n["giocatore"].split(" (")[0] for n in firmate))
    prezzi = [p for p in (prezzo(n) for n in adulti) if p]
    nl = len({linea(n) for n in adulti})

    def riga(n):
        return (f'<a href="{P("racchette", n["slug"])}">{e(n["titolo"])}</a>', S.FORMA(n.get("forma")) or "–", n.get("peso") or "–",
                S.LIVN(n.get("livello")) or "–", e(n.get("giocatore") or "–"), eur(prezzo(n)))

    intest = [L("Racchetta", "Racket", "Pala", "Raquette"), L("Forma", "Shape", "Forma", "Forme"), L("Peso", "Weight", "Peso", "Poids"),
              L("Livello", "Level", "Nivel", "Niveau"), L("Giocatore", "Player", "Jugador", "Joueur"), L("Listino", "List price", "Precio", "Prix")]

    # riepilogo delle linee
    righe_l = []
    for k, v in linee.items():
        fo = ", ".join(dict.fromkeys(S.FORMA(n.get("forma")) or "–" for n in v))
        lv = sorted({n.get("livello") for n in v if n.get("livello")}, key=lambda x: ORD_LIV.index(x) if x in ORD_LIV else 9)
        lvs = S.LIVN(lv[0]) if len(lv) == 1 else f"{S.LIVN(lv[0])} → {S.LIVN(lv[-1])}" if lv else "–"
        gi = ", ".join(dict.fromkeys(n["giocatore"].split(" (")[0] for n in v if n.get("giocatore"))) or "–"
        righe_l.append((f"<b>{e(k)}</b>", str(len(v)), fo, lvs, e(gi)))
    t_linee = tab([L("Linea", "Line", "Línea", "Gamme"), L("Modelli", "Models", "Modelos", "Modèles"), L("Forme", "Shapes", "Formas", "Formes"),
                   L("Livello", "Level", "Nivel", "Niveau"), L("Giocatori", "Players", "Jugadores", "Joueurs")], righe_l)
    sezioni = "".join(f"<h3>{e(k)}</h3>" + tab(intest, [riga(n) for n in v]) for k, v in linee.items())

    # quale scegliere per livello
    def linee_per(livs):
        return ", ".join(dict.fromkeys(linea(n) for n in adulti if n.get("livello") in livs)) or "–"
    base, mid, top = linee_per({"principiante", "intermedio"}), linee_per({"intermedio-avanzato"}), linee_per({"avanzato", "professionale"})

    # confronti anno su anno che esistono
    import indice
    conf = []
    for n in adulti:
        prev = n["slug"][:-4] + "2026"
        if any(x["slug"] == prev for x in db):
            u = S.confronto_url(prev, n["slug"])
            if indice.indicizzabile(u):
                conf.append(f'<a href="{u}">{e(n["titolo"])} vs 2026</a>')
    conf_htm = ("<p>" + L("Confronti con il modello dell'anno prima: ", "Comparisons with the previous year's model: ",
                         "Comparativas con el modelo del año anterior: ", "Comparaisons avec le modèle de l'année précédente : ") + ", ".join(conf[:12]) + ".</p>") if conf else ""
    tend, marca_p = P("articoli", "tendenze-racchette-padel-2027"), P("marche", m)
    pz = (L(f" I prezzi di listino dichiarati vanno da {eur(min(prezzi))} a {eur(max(prezzi))}.", f" Stated list prices range from {eur(min(prezzi))} to {eur(max(prezzi))}.",
            f" Los precios de lista declarados van de {eur(min(prezzi))} a {eur(max(prezzi))}.", f" Les prix catalogue déclarés vont de {eur(min(prezzi))} à {eur(max(prezzi))}.")
          if prezzi else "")
    if prezzi and len(prezzi) < len(adulti):
        pz = L(f" Il prezzo di listino è dichiarato finora per {len(prezzi)} modelli su {len(adulti)}: da {eur(min(prezzi))} a {eur(max(prezzi))}.",
               f" List prices have been stated so far for {len(prezzi)} of {len(adulti)} models: from {eur(min(prezzi))} to {eur(max(prezzi))}.",
               f" El precio de lista se ha declarado hasta ahora para {len(prezzi)} de {len(adulti)} modelos: de {eur(min(prezzi))} a {eur(max(prezzi))}.",
               f" Le prix catalogue n'est déclaré pour l'instant que pour {len(prezzi)} modèles sur {len(adulti)} : de {eur(min(prezzi))} à {eur(max(prezzi))}.")
    jr = (L(f" In più ci sono {len(junior)} racchette junior.", f" There are also {len(junior)} junior rackets.", f" Además hay {len(junior)} palas junior.",
            f" Il y a aussi {len(junior)} raquettes junior.") if junior else "")
    gtxt = ", ".join(giocatori[:6])
    tot = DICHIARATE.get(m)
    if tot:
        apre = L(f"{marca} ha presentato la collezione 2027 il 1° dicembre 2026: {tot} racchette in totale. Nel database PadelMetrix ci sono già le prime {len(adulti)}, in {nl} linee, con dati verificati; {len(firmate)} sono firmate da giocatori professionisti, tra cui {gtxt}.{pz}{jr} Aggiungiamo le altre man mano che arrivano nei negozi con dati verificabili.",
                 f"{marca} unveiled its 2027 collection on 1 December 2026: {tot} rackets in total. The PadelMetrix database already has the first {len(adulti)}, in {nl} lines, with verified data; {len(firmate)} are signed by pro players, including {gtxt}.{pz}{jr} We add the others as they reach shops with verifiable data.",
                 f"{marca} presentó la colección 2027 el 1 de diciembre de 2026: {tot} palas en total. En la base de datos de PadelMetrix ya están las primeras {len(adulti)}, en {nl} líneas, con datos verificados; {len(firmate)} están firmadas por jugadores profesionales, entre ellos {gtxt}.{pz}{jr} Añadimos las demás a medida que llegan a las tiendas con datos verificables.",
                 f"{marca} a présenté sa collection 2027 le 1er décembre 2026 : {tot} raquettes au total. La base de données PadelMetrix contient déjà les {len(adulti)} premières, en {nl} gammes, avec des données vérifiées ; {len(firmate)} sont signées par des joueurs professionnels, dont {gtxt}.{pz}{jr} Nous ajoutons les autres au fur et à mesure qu'elles arrivent en magasin avec des données vérifiables.")
    elif m in PARZIALI:
        gi = (L(f"; {len(firmate)} sono firmate da giocatori professionisti, tra cui {gtxt}", f"; {len(firmate)} are signed by pro players, including {gtxt}",
                f"; {len(firmate)} están firmadas por jugadores profesionales, entre ellos {gtxt}", f" ; {len(firmate)} sont signées par des joueurs professionnels, dont {gtxt}") if firmate else "")
        apre = L(f"Le racchette {marca} 2027 già nel database PadelMetrix sono {len(adulti)}, in {nl} linee, con dati verificati{gi}.{pz}{jr} Aggiungiamo le altre man mano che arrivano nei negozi con dati verificabili.",
                 f"The PadelMetrix database already has {len(adulti)} {marca} 2027 rackets, in {nl} lines, with verified data{gi}.{pz}{jr} We add the others as they reach shops with verifiable data.",
                 f"En la base de datos de PadelMetrix ya hay {len(adulti)} palas {marca} 2027, en {nl} líneas, con datos verificados{gi}.{pz}{jr} Añadimos las demás a medida que llegan a las tiendas con datos verificables.",
                 f"La base de données PadelMetrix contient déjà {len(adulti)} raquettes {marca} 2027, en {nl} gammes, avec des données vérifiées{gi}.{pz}{jr} Nous ajoutons les autres au fur et à mesure qu'elles arrivent en magasin avec des données vérifiables.")
    else:
        apre = L(f"La collezione {marca} 2027 conta {len(adulti)} racchette per adulti in {nl} linee; {len(firmate)} sono firmate o ispirate da giocatori professionisti, tra cui {gtxt}.{pz}{jr}",
                 f"The {marca} 2027 collection has {len(adulti)} adult rackets in {nl} lines; {len(firmate)} are signed or inspired by pro players, including {gtxt}.{pz}{jr}",
                 f"La colección {marca} 2027 tiene {len(adulti)} palas de adulto en {nl} líneas; {len(firmate)} están firmadas o inspiradas por jugadores profesionales, entre ellos {gtxt}.{pz}{jr}",
                 f"La collection {marca} 2027 compte {len(adulti)} raquettes adultes réparties en {nl} gammes ; {len(firmate)} sont signées ou inspirées par des joueurs professionnels, dont {gtxt}.{pz}{jr}")
    corpo = L(
        f'''<p><b>{apre}</b> Qui trovi tutte le linee, i modelli con i dati principali e quale scegliere in base al tuo livello.</p>
<h2>Le linee in breve</h2>{t_linee}
<h2>Tutti i modelli, linea per linea</h2>{sezioni}
<p class="note">Dati dichiarati da {marca} e dai negozi, con le fonti in ogni scheda. "–" vuol dire dato non ancora dichiarato.</p>
<h2>Quale scegliere</h2>
<ul><li><b>Principiante o intermedio:</b> {e(base)}.</li><li><b>Intermedio che vuole crescere:</b> {e(mid)}.</li><li><b>Avanzato o agonista:</b> {e(top)}.</li></ul>
<p>Per capire forma e peso adatti a te usa il <a href="{P("selettore")}">selettore di racchette</a>.</p>
<h2>Cosa cambia rispetto al 2026</h2>{conf_htm}
<p>Le tendenze generali dell'anno (forme, carbonio, prezzi) sono nell'articolo <a href="{tend}">racchette 2027: le tendenze rispetto al 2026</a>. Tutti i modelli {marca}, anche degli anni precedenti, sono nella <a href="{marca_p}">pagina del marchio</a>.</p>''',
        f'''<p><b>{apre}</b> Here are all the lines, the models with their key data and which one to choose for your level.</p>
<h2>The lines at a glance</h2>{t_linee}
<h2>All models, line by line</h2>{sezioni}
<p class="note">Data stated by {marca} and shops, with sources on each racket page. "–" means not stated yet.</p>
<h2>Which one to choose</h2>
<ul><li><b>Beginner or intermediate:</b> {e(base)}.</li><li><b>Intermediate looking to progress:</b> {e(mid)}.</li><li><b>Advanced or competitive:</b> {e(top)}.</li></ul>
<p>To find the right shape and weight for you, try the <a href="{P("selettore")}">racket finder</a>.</p>
<h2>What changes from 2026</h2>{conf_htm}
<p>The overall trends of the year (shapes, carbon, prices) are in <a href="{tend}">2027 padel racket trends</a>. All {marca} models, including previous years, are on the <a href="{marca_p}">brand page</a>.</p>''',
        f'''<p><b>{apre}</b> Aquí tienes todas las líneas, los modelos con sus datos principales y cuál elegir según tu nivel.</p>
<h2>Las líneas en resumen</h2>{t_linee}
<h2>Todos los modelos, línea por línea</h2>{sezioni}
<p class="note">Datos declarados por {marca} y las tiendas, con las fuentes en cada ficha. "–" significa dato aún no declarado.</p>
<h2>Cuál elegir</h2>
<ul><li><b>Principiante o intermedio:</b> {e(base)}.</li><li><b>Intermedio que quiere progresar:</b> {e(mid)}.</li><li><b>Avanzado o competición:</b> {e(top)}.</li></ul>
<p>Para encontrar la forma y el peso adecuados, usa el <a href="{P("selettore")}">buscador de palas</a>.</p>
<h2>Qué cambia respecto a 2026</h2>{conf_htm}
<p>Las tendencias generales del año (formas, carbono, precios) están en <a href="{tend}">tendencias de las palas 2027</a>. Todos los modelos {marca}, también de años anteriores, están en la <a href="{marca_p}">página de la marca</a>.</p>''',
        f'''<p><b>{apre}</b> Voici toutes les gammes, les modèles avec leurs données principales et lequel choisir selon votre niveau.</p>
<h2>Les gammes en bref</h2>{t_linee}
<h2>Tous les modèles, gamme par gamme</h2>{sezioni}
<p class="note">Données déclarées par {marca} et les magasins, avec les sources sur chaque fiche. « – » signifie donnée pas encore déclarée.</p>
<h2>Laquelle choisir</h2>
<ul><li><b>Débutant ou intermédiaire :</b> {e(base)}.</li><li><b>Intermédiaire qui veut progresser :</b> {e(mid)}.</li><li><b>Confirmé ou compétiteur :</b> {e(top)}.</li></ul>
<p>Pour trouver la forme et le poids qui vous conviennent, utilisez le <a href="{P("selettore")}">sélecteur de raquettes</a>.</p>
<h2>Ce qui change par rapport à 2026</h2>{conf_htm}
<p>Les tendances générales de l'année (formes, carbone, prix) sont dans <a href="{tend}">tendances des raquettes 2027</a>. Tous les modèles {marca}, y compris des années précédentes, sont sur la <a href="{marca_p}">page de la marque</a>.</p>''')
    top_n = next((n for n in firmate if n.get("livello") == "professionale"), next((n for n in firmate if n.get("livello") == "avanzato"), firmate[0] if firmate else None))
    qa = [(L(f"Quante racchette ha la collezione {marca} 2027?", f"How many rackets are in the {marca} 2027 collection?", f"¿Cuántas palas tiene la colección {marca} 2027?", f"Combien de raquettes compte la collection {marca} 2027 ?"),
           (L(f"{marca} ne ha annunciate {tot} in tutto; nel nostro catalogo ci sono già le prime {len(adulti)}, in {nl} linee.{jr}", f"{marca} announced {tot} in total; our catalogue already has the first {len(adulti)}, in {nl} lines.{jr}",
              f"{marca} ha anunciado {tot} en total; en nuestro catálogo ya están las primeras {len(adulti)}, en {nl} líneas.{jr}", f"{marca} en a annoncé {tot} au total ; notre catalogue contient déjà les {len(adulti)} premières, en {nl} gammes.{jr}") if tot else
            L(f"Nel nostro catalogo {len(adulti)} racchette per adulti in {nl} linee.{jr}", f"In our catalogue, {len(adulti)} adult rackets in {nl} lines.{jr}",
             f"En nuestro catálogo, {len(adulti)} palas de adulto en {nl} líneas.{jr}", f"Dans notre catalogue, {len(adulti)} raquettes adultes en {nl} gammes.{jr}")))]
    if top_n:
        g = top_n["giocatore"].split(" (")[0]
        qa.append((L(f"Che racchetta {marca} 2027 usa {g}?", f"Which {marca} 2027 racket does {g} use?", f"¿Qué pala {marca} 2027 usa {g}?", f"Quelle raquette {marca} 2027 utilise {g} ?"),
                   L(f"La {top_n['titolo']}, {S.FORMA(top_n.get('forma')).lower()} da {top_n.get('peso')}.", f"The {top_n['titolo']}, a {top_n.get('peso')} {S.FORMA(top_n.get('forma')).lower()}.",
                     f"La {top_n['titolo']}, {S.FORMA(top_n.get('forma')).lower()} de {top_n.get('peso')}.", f"La {top_n['titolo']}, forme {S.FORMA(top_n.get('forma')).lower()}, {top_n.get('peso')}.")))
    if prezzi:
        qa.append((L(f"Quanto costano le racchette {marca} 2027?", f"How much do {marca} 2027 rackets cost?", f"¿Cuánto cuestan las palas {marca} 2027?", f"Combien coûtent les raquettes {marca} 2027 ?"),
                   L(pz.strip() + " Nei negozi i prezzi reali sono spesso più bassi.", pz.strip() + " Shop prices are often lower.", pz.strip() + " En tienda suelen ser más bajos.", pz.strip() + " En magasin ils sont souvent plus bas.") if len(prezzi) < len(adulti) else
                   L(f"I listini dichiarati vanno da {eur(min(prezzi))} a {eur(max(prezzi))}; nei negozi i prezzi reali sono spesso più bassi.", f"Stated list prices range from {eur(min(prezzi))} to {eur(max(prezzi))}; shop prices are often lower.",
                     f"Los precios de lista van de {eur(min(prezzi))} a {eur(max(prezzi))}; en tienda suelen ser más bajos.", f"Les prix catalogue vont de {eur(min(prezzi))} à {eur(max(prezzi))} ; en magasin ils sont souvent plus bas.")))
    faq_htm, faq_ld = faq(qa)
    titolo = L(f"Collezione {marca} 2027: tutte le racchette, le linee e i prezzi", f"{marca} 2027 collection: all rackets, lines and prices",
               f"Colección {marca} 2027: todas las palas, líneas y precios", f"Collection {marca} 2027 : toutes les raquettes, gammes et prix")
    desc = L(f"Le racchette {marca} 2027 già disponibili ({len(adulti)} su {tot}), in {nl} linee: forma, peso, livello, giocatori ({gtxt}) e prezzi di listino.",
             f"The {marca} 2027 rackets already out ({len(adulti)} of {tot}), in {nl} lines: shape, weight, level, players ({gtxt}) and list prices.",
             f"Las palas {marca} 2027 ya disponibles ({len(adulti)} de {tot}), en {nl} líneas: forma, peso, nivel, jugadores ({gtxt}) y precios.",
             f"Les raquettes {marca} 2027 déjà disponibles ({len(adulti)} sur {tot}), en {nl} gammes : forme, poids, niveau, joueurs ({gtxt}) et prix.") if tot else L(
             f"Le {len(adulti)} racchette {marca} 2027 già uscite, in {nl} linee: forma, peso, livello, giocatori e prezzi di listino, con quale scegliere.",
             f"The {len(adulti)} {marca} 2027 rackets already out, in {nl} lines: shape, weight, level, players and list prices, plus which one to choose.",
             f"Las {len(adulti)} palas {marca} 2027 ya disponibles, en {nl} líneas: forma, peso, nivel, jugadores y precios, y cuál elegir.",
             f"Les {len(adulti)} raquettes {marca} 2027 déjà sorties, en {nl} gammes : forme, poids, niveau, joueurs et prix, et laquelle choisir.") if m in PARZIALI else L(f"Tutte le {len(adulti)} racchette {marca} 2027 in {nl} linee: forma, peso, livello, giocatori ({gtxt}) e prezzi di listino, con quale scegliere.",
             f"All {len(adulti)} {marca} 2027 rackets in {nl} lines: shape, weight, level, players ({gtxt}) and list prices, plus which one to choose.",
             f"Las {len(adulti)} palas {marca} 2027 en {nl} líneas: forma, peso, nivel, jugadores ({gtxt}) y precios, y cuál elegir.",
             f"Les {len(adulti)} raquettes {marca} 2027 en {nl} gammes : forme, poids, niveau, joueurs ({gtxt}) et prix, et laquelle choisir.")
    scrivi_articolo(slug_coll(m), titolo + " | PadelMetrix", desc, titolo, L(f"Collezione {marca} 2027", f"{marca} 2027 collection", f"Colección {marca} 2027", f"Collection {marca} 2027"),
                    corpo + faq_htm, ld_extra=[faq_ld])
    return slug_coll(m), titolo, L(f"Tutte le racchette {marca} 2027, linea per linea, e quale scegliere.", f"All {marca} 2027 rackets, line by line, and which to choose.",
                                   f"Todas las palas {marca} 2027, línea por línea, y cuál elegir.", f"Toutes les raquettes {marca} 2027, gamme par gamme, et laquelle choisir.")
