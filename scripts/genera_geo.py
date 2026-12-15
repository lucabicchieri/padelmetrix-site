#!/usr/bin/env python3
"""Contenuti GEO in it/en/es: pagina metodo, report in numeri, dataset aperto, glossario, pagine risposta, llms.txt.
Tutti i numeri sono calcolati dal database delle schede; nessun dato inventato."""
import csv
import io
import json
import pathlib
import re
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sito as S  # noqa: E402
from sito import (ROOT, SITO, e, L, P, ALT, carica, crumbs, pagina, griglia, ordina, FORMA, LIVN, STILEN, slugify,  # noqa: E402
                  euro, data_txt, data_riga, LINGUE, set_lang, url_r, OGGI)

FORME = ("diamante", "rotonda", "goccia", "ibrida")
STILI = ("offensivo", "controllo", "polivalente")


def scrivi(path, txt, alt):
    S.scrivi(path, txt, alt)


def eur(x):
    return euro(round(x), dec=False)


def meta_art(titolo, desc, path):
    return {"@context": "https://schema.org", "@type": "Article", "headline": titolo, "description": desc,
            "author": S.autore(), "publisher": S.editore(), "datePublished": OGGI, "dateModified": OGGI, "inLanguage": S.lang(),
            "mainEntityOfPage": SITO + path}


def pct(a, b):
    return round(100 * a / b) if b else 0


def barre(rows, unit="%"):
    mx = max(v for _, v in rows) or 1
    return '<div class="bars" style="max-width:640px">' + "".join(
        f'<div class="bar"><span>{e(k)}</span><div class="track"><div class="fill" style="width:{round(v / mx * 100)}%"></div></div><span class="v">{v}{unit}</span></div>'
        for k, v in rows) + "</div>"


def H():
    return S.home_crumb()


# ------------------------------------------------------------------ statistiche dal database

def statistiche(db):
    adulti = [n for n in db if n["categoria"] != "junior"]
    pesi = []
    for n in adulti:
        v = [int(x) for x in re.findall(r"\d{3}", n["peso"] or "")]
        if len(v) >= 2:
            pesi.append((v[0] + v[1]) / 2)
        elif len(v) == 1:
            pesi.append(v[0])
    forme = {f: sum(1 for n in adulti if n["forma"] == f) for f in FORME}
    con_forma = sum(forme.values())
    prezzi = [n["prezzo"] for n in adulti if n["prezzo"]]
    per_liv = {}
    for n in adulti:
        if n["prezzo"] and n["livello"]:
            per_liv.setdefault(n["livello"], []).append(n["prezzo"])
    marche = {}
    for n in db:
        marche[n["marca"]] = marche.get(n["marca"], 0) + 1
    sup = [str(n["superficie"] or "").lower() for n in adulti if n["superficie"]]
    carbonio = sum(1 for s in sup if "carbon" in s)
    vetro = sum(1 for s in sup if "vetro" in s and "carbon" not in s)
    ks = {}
    for s in sup:
        m = re.search(r"(\d+)k", s)
        if m:
            ks[m.group(1) + "K"] = ks.get(m.group(1) + "K", 0) + 1
    stili = {s: sum(1 for n in adulti if n["stile"] == s) for s in STILI}
    return dict(n=len(db), adulti=len(adulti), junior=len(db) - len(adulti), anni={a: sum(1 for n in db if n["anno"] == a) for a in sorted({n["anno"] for n in db})},
                pesi=pesi, forme=forme, con_forma=con_forma, prezzi=prezzi, per_liv=per_liv, marche=marche,
                sup=len(sup), carbonio=carbonio, vetro=vetro, ks=ks, stili=stili)


# ------------------------------------------------------------------ chi siamo e metodo

def chi_siamo(db):
    s = statistiche(db)
    cr, ld = crumbs([H(), (L("Chi siamo e metodo", "About and method", "Quiénes somos y método", "À propos et méthode"), None)])
    cit = L(f"«Fonte: PadelMetrix (padelmetrix.com), {data_txt()}»", f"\"Source: PadelMetrix (padelmetrix.com), {data_txt()}\"", f"«Fuente: PadelMetrix (padelmetrix.com), {data_txt()}»", f"\"Source : PadelMetrix (padelmetrix.com), {data_txt()}\"")
    corpo = L(f'''{cr}
<div class="intro"><h1>Chi siamo e come lavoriamo</h1>
<p>PadelMetrix è un database indipendente di racchette da padel: {s["n"]} schede delle collezioni 2026 e 2027 di {len(s["marche"])} marche, con dati tecnici, fonti citate e confronti. Lo cura Luca Bicchieri.</p>{data_riga()}</div>
<div class="prose">
<h2>Chi c'è dietro</h2>
<p>PadelMetrix è curato da Luca Bicchieri, che gioca a padel da amatore (oggi con una Bullpadel Neuron 02 2027). Ha creato il sito perché scegliere una racchetta voleva dire saltare tra decine di negozi e recensioni con dati diversi: qui i dati sono messi in fila, con le fonti, nello stesso formato per tutte le marche. Per segnalazioni e correzioni puoi scrivere a <a href="mailto:info@padelmetrix.com">info@padelmetrix.com</a>.</p>
<h2>Da dove vengono i dati</h2>
<p>Ogni dato tecnico (peso, forma, bilanciamento, materiali, livello) viene dai siti dei produttori, dalle schede dei rivenditori specializzati o da test pubblicati. Ogni scheda elenca le sue fonti con il link. Quando due fonti non coincidono riportiamo quella della scheda prodotto; quando un dato non è pubblicato scriviamo "non dichiarato" invece di stimarlo.</p>
<h2>Punteggi e recensioni</h2>
<p>Dove esistono test indipendenti riportiamo i punteggi così come li ha pubblicati la fonte (per esempio Padelful o PadelZoom), sempre con il nome e il link. Non inventiamo voti. Il <a href="{P("punteggio")}">punteggio PadelMetrix</a> è calcolato con un metodo pubblico, descritto passo per passo nella sua pagina.</p>
<h2>Indipendenza e guadagni</h2>
<p>PadelMetrix non vende racchette e non riceve compensi dai marchi per le schede. Alcuni link verso i negozi sono link di affiliazione: se acquisti, il sito può ricevere una piccola commissione senza costi per te. Le commissioni non influenzano dati, confronti e consigli.</p>
<h2>Ogni quanto aggiorniamo</h2>
<p>Il database si aggiorna quando escono nuove collezioni e quando cambiano prezzi o arrivano nuove recensioni. Ogni pagina mostra la data dell'ultimo aggiornamento. I dati sono disponibili anche come <a href="{P("dati")}">dataset aperto</a>.</p>
<h2>Citare PadelMetrix</h2>
<p>Puoi riprendere dati e statistiche citando la fonte: {cit}.</p>
</div>''', f'''{cr}
<div class="intro"><h1>About us and how we work</h1>
<p>PadelMetrix is an independent padel racket database: {s["n"]} pages from the 2026 and 2027 collections of {len(s["marche"])} brands, with specs, cited sources and comparisons. It is run by Luca Bicchieri.</p>{data_riga()}</div>
<div class="prose">
<h2>Who is behind it</h2>
<p>PadelMetrix is run by Luca Bicchieri, an amateur padel player (currently with a Bullpadel Neuron 02 2027). He built the site because choosing a racket meant jumping between dozens of shops and reviews with inconsistent data: here the data is lined up, with sources, in the same format for every brand. For reports and corrections, write to <a href="mailto:info@padelmetrix.com">info@padelmetrix.com</a>.</p>
<h2>Where the data comes from</h2>
<p>Every technical value (weight, shape, balance, materials, level) comes from manufacturers' websites, specialist retailers' product pages or published tests. Each page lists its sources with a link. When two sources disagree we report the product page's value; when a value is not published we write "not stated" instead of estimating it.</p>
<h2>Scores and reviews</h2>
<p>Where independent tests exist we report the scores exactly as the source published them (for example Padelful or PadelZoom), always with its name and a link. We do not invent ratings. The <a href="{P("punteggio")}">PadelMetrix score</a> is calculated with a public method, described step by step on its own page.</p>
<h2>Independence and income</h2>
<p>PadelMetrix does not sell rackets and receives no payment from brands for its pages. Some links to shops are affiliate links: if you buy, the site may receive a small commission at no cost to you. Commissions do not influence data, comparisons or advice.</p>
<h2>How often we update</h2>
<p>The database is updated when new collections come out and when prices change or new reviews appear. Every page shows the date of its last update. The data is also available as an <a href="{P("dati")}">open dataset</a>.</p>
<h2>Citing PadelMetrix</h2>
<p>You may reuse data and statistics by citing the source: {cit}.</p>
</div>''', f'''{cr}
<div class="intro"><h1>Quiénes somos y cómo trabajamos</h1>
<p>PadelMetrix es una base de datos independiente de palas de pádel: {s["n"]} fichas de las colecciones 2026 y 2027 de {len(s["marche"])} marcas, con datos técnicos, fuentes citadas y comparativas. La lleva Luca Bicchieri.</p>{data_riga()}</div>
<div class="prose">
<h2>Quién está detrás</h2>
<p>PadelMetrix lo lleva Luca Bicchieri, jugador amateur de pádel (ahora con una Bullpadel Neuron 02 2027). Creó el sitio porque elegir una pala obligaba a saltar entre decenas de tiendas y reseñas con datos distintos: aquí los datos están ordenados, con fuentes, en el mismo formato para todas las marcas. Para avisos y correcciones escribe a <a href="mailto:info@padelmetrix.com">info@padelmetrix.com</a>.</p>
<h2>De dónde vienen los datos</h2>
<p>Cada dato técnico (peso, forma, balance, materiales, nivel) procede de las webs de los fabricantes, de las fichas de tiendas especializadas o de pruebas publicadas. Cada ficha enumera sus fuentes con el enlace. Cuando dos fuentes no coinciden indicamos la de la ficha de producto; cuando un dato no está publicado escribimos "no declarado" en lugar de estimarlo.</p>
<h2>Puntuaciones y reseñas</h2>
<p>Donde existen pruebas independientes indicamos las puntuaciones tal como las publicó la fuente (por ejemplo Padelful o PadelZoom), siempre con su nombre y enlace. No inventamos notas. La <a href="{P("punteggio")}">puntuación PadelMetrix</a> se calcula con un método público, descrito paso a paso en su propia página.</p>
<h2>Independencia e ingresos</h2>
<p>PadelMetrix no vende palas y no recibe pagos de las marcas por las fichas. Algunos enlaces a tiendas son enlaces de afiliado: si compras, la web puede recibir una pequeña comisión sin coste para ti. Las comisiones no influyen en los datos, las comparativas ni los consejos.</p>
<h2>Cada cuánto actualizamos</h2>
<p>La base de datos se actualiza cuando salen nuevas colecciones y cuando cambian los precios o llegan nuevas reseñas. Cada página muestra la fecha de su última actualización. Los datos también están disponibles como <a href="{P("dati")}">dataset abierto</a>.</p>
<h2>Citar PadelMetrix</h2>
<p>Puedes reutilizar datos y estadísticas citando la fuente: {cit}.</p>
</div>''', f'''{cr}\n<div class="intro"><h1>Qui sommes-nous et comment nous travaillons</h1>\n<p>PadelMetrix est une base de données indépendante de raquettes de padel : {s["n"]} fiches des collections 2026 et 2027 de {len(s["marche"])} marques, avec caractéristiques, sources citées et comparatifs. Elle est gérée par Luca Bicchieri.</p>{data_riga()}</div>\n<div class="prose">\n<h2>Qui est derrière</h2>\n<p>PadelMetrix est géré par Luca Bicchieri, joueur de padel amateur (actuellement avec une Bullpadel Neuron 02 2027). Il a créé le site parce que choisir une raquette obligeait à passer d'un magasin et d'un avis à l'autre, avec des données différentes : ici, les données sont alignées, avec leurs sources, dans le même format pour toutes les marques. Pour un signalement ou une correction, écrivez à <a href="mailto:info@padelmetrix.com">info@padelmetrix.com</a>.</p>\n<h2>D'où viennent les données</h2>\n<p>Chaque valeur technique (poids, forme, équilibre, matériaux, niveau) provient des sites des fabricants, des fiches produit de magasins spécialisés ou de tests publiés. Chaque fiche indique ses sources avec un lien. Quand deux sources divergent, nous indiquons la valeur de la fiche produit ; quand une valeur n'est pas publiée, nous écrivons « non communiqué » au lieu de l'estimer.</p>\n<h2>Notes et avis</h2>\n<p>Quand il existe des tests indépendants, nous reprenons les notes telles que la source les a publiées (par exemple Padelful ou PadelZoom), toujours avec son nom et un lien. Nous n'inventons pas de notes. La <a href="{P("punteggio")}">note PadelMetrix</a> est calculée avec une méthode publique, décrite étape par étape sur sa page.</p>\n<h2>Indépendance et revenus</h2>\n<p>PadelMetrix ne vend pas de raquettes et ne reçoit aucun paiement des marques pour ses fiches. Certains liens vers des boutiques sont des liens affiliés : si vous achetez, le site peut recevoir une petite commission sans frais pour vous. Les commissions n'influencent ni les données, ni les comparatifs, ni les conseils.</p>\n<h2>Fréquence des mises à jour</h2>\n<p>La base est mise à jour à la sortie des nouvelles collections et quand les prix changent ou que de nouveaux avis paraissent. Chaque fiche indique la date de sa dernière mise à jour. Les données sont aussi disponibles en <a href="{P("dati")}">jeu de données ouvert</a>.</p>\n<h2>Citer PadelMetrix</h2>\n<p>Vous pouvez réutiliser données et statistiques en citant la source : {cit}.</p>\n</div>''')
    about = {"@context": "https://schema.org", "@type": "AboutPage", "name": L("Chi siamo e metodo", "About and method", "Quiénes somos y método", "À propos et méthode"), "dateModified": OGGI,
             "publisher": S.editore(), "author": S.autore()}
    path, alt = P("chi-siamo"), ALT("chi-siamo")
    scrivi(path, pagina(L("Chi siamo e metodo: come PadelMetrix raccoglie i dati sulle racchette | PadelMetrix", "About and method: how PadelMetrix collects padel racket data | PadelMetrix",
                          "Quiénes somos y método: cómo PadelMetrix recoge los datos de las palas | PadelMetrix", "À propos et méthode : comment PadelMetrix collecte les données des raquettes de padel | PadelMetrix"),
                        L("Chi cura PadelMetrix, da dove vengono i dati sulle racchette da padel, come trattiamo punteggi e recensioni e come guadagniamo.",
                          "Who runs PadelMetrix, where the padel racket data comes from, how we handle scores and reviews and how we earn money.",
                          "Quién lleva PadelMetrix, de dónde vienen los datos de las palas de pádel, cómo tratamos puntuaciones y reseñas y cómo ganamos dinero.", "Qui gère PadelMetrix, d\'où viennent les données des raquettes de padel, comment nous traitons notes et avis et comment nous gagnons de l\'argent."),
                        path, corpo, ld=[ld, about], alt=alt), alt)


# ------------------------------------------------------------------ punteggio PadelMetrix: metodo e classifiche

def metodo_punteggio(db):
    import punteggio as PM
    import analisi as A
    m = PM.modello()
    tutti = A.tutti()
    per = {n["slug"]: n for n in db}
    n_tot = len(tutti)
    n_comb = sum(1 for x in tutti.values() if x["tipo"] == "combinato")
    err = m["errore_medio"]
    err_txt = ", ".join(f"{A.voce_min(i)} {S.numero(x)}" for i, x in enumerate(err))
    err_med = S.numero(round(sum(err) / len(err), 1))
    cr, ld = crumbs([H(), (L("Punteggio PadelMetrix", "PadelMetrix score", "Puntuación PadelMetrix", "Note PadelMetrix"), None)])

    def tabella(forma):
        righe = sorted(((s, x) for s, x in tutti.items() if x["forma"] == forma and x["tipo"] == "combinato" and s in per and str(x["anno"]) in ("2026", "2027")),
                       key=lambda z: (-z[1]["indice"], z[0]))[:5]
        if not righe:
            return ""
        body = "".join(
            f'<tr><td><a href="{url_r(per[s])}">{e(per[s]["titolo"])}</a></td><td><b>{S.numero(x["indice"])}</b></td>'
            f'<td>{" · ".join(S.numero(v) for v in x["voci"])}</td><td>{L("stimato", "estimated", "estimado", "estimé") if x["tipo"] == "stimato" else e(x["test"]["fonte"]) + L(" + dati", " + specs", " + datos", " + données")}</td></tr>'
            for s, x in righe)
        head = (f'<tr><th>{L("Racchetta", "Racket", "Pala", "Raquette")}</th><th>{L("Indice", "Index", "Índice", "Indice")}</th>'
                f'<th>{" · ".join(A.voce(i) for i in range(5))}</th><th>{L("Base", "Basis", "Base", "Base")}</th></tr>')
        tit = L(f"Le 5 racchette {A.forme_pl(forma)} con il punteggio più alto", f"The 5 highest-scoring {A.forme_pl(forma)}",
                f"Las 5 palas {A.forme_pl(forma)} con la puntuación más alta", f"Les 5 {A.forme_pl(forma)} les mieux notées")
        tit += L(" (con test indipendente)", " (with an independent test)", " (con prueba independiente)", " (avec test indépendant)")
        return f'<h2>{tit}</h2><div class="tablebox"><table class="rev"><thead>{head}</thead><tbody>{body}</tbody></table></div>'

    tabelle = "".join(tabella(f) for f in ("diamante", "goccia", "rotonda", "ibrida"))
    pt = round(m["peso_test"] * 100)
    corpo = f'''{cr}
<div class="intro"><h1>{L("Punteggio PadelMetrix: come lo calcoliamo", "PadelMetrix score: how we calculate it", "Puntuación PadelMetrix: cómo la calculamos", "Note PadelMetrix : notre méthode de calcul")}</h1>
<p>{L(f"Ogni scheda ha un punteggio su 10 in cinque voci: potenza, controllo, uscita di palla, maneggevolezza e sweet spot. Oggi è calcolato per {n_tot} racchette, {n_comb} delle quali hanno anche un test indipendente.",
      f"Every racket page has a score out of 10 on five criteria: power, control, ball output, maneuverability and sweet spot. It is currently calculated for {n_tot} rackets, {n_comb} of which also have an independent test.",
      f"Cada ficha tiene una puntuación sobre 10 en cinco criterios: potencia, control, salida de bola, manejabilidad y punto dulce. Hoy se calcula para {n_tot} palas, {n_comb} de las cuales tienen también una prueba independiente.",
      f"Chaque fiche a une note sur 10 sur cinq critères : puissance, contrôle, sortie de balle, maniabilité et sweet spot. Elle est actuellement calculée pour {n_tot} raquettes, dont {n_comb} disposent aussi d'un test indépendant.")}</p>{data_riga()}</div>
<div class="prose">
<h2>{L("1. La stima dai dati tecnici", "1. The estimate from the specs", "1. La estimación por los datos técnicos", "1. L'estimation à partir des caractéristiques")}</h2>
<p>{L(f"Per ogni voce usiamo un modello lineare (regressione ridge) che parte dai dati dichiarati della racchetta: forma, peso, bilanciamento, tatto della gomma, materiale della superficie (fibra di vetro, carbonio e grado K, finitura alluminizzata), livello e stile di gioco. Il modello è calibrato su {m['n_test']} test indipendenti pubblicati, come quelli di Padelful e PadelZoom: impara, per esempio, quanto una forma a diamante o un bilanciamento alto spostano la potenza e la maneggevolezza.",
      f"For each criterion we use a linear model (ridge regression) based on the racket's declared specs: shape, weight, balance, core feel, face material (fiberglass, carbon and K grade, aluminised finish), level and playing style. The model is calibrated on {m['n_test']} published independent tests, such as Padelful's and PadelZoom's: it learns, for example, how much a diamond shape or a high balance shifts power and maneuverability.",
      f"Para cada criterio usamos un modelo lineal (regresión ridge) que parte de los datos declarados de la pala: forma, peso, balance, tacto de la goma, material de la cara (fibra de vidrio, carbono y grado K, acabado aluminizado), nivel y estilo de juego. El modelo está calibrado con {m['n_test']} pruebas independientes publicadas, como las de Padelful y PadelZoom: aprende, por ejemplo, cuánto mueven la potencia y la manejabilidad una forma diamante o un balance alto.",
      f"Pour chaque critère, nous utilisons un modèle linéaire (régression ridge) fondé sur les caractéristiques déclarées : forme, poids, équilibre, toucher de la gomme, matériau de la surface (fibre de verre, carbone et grade K, finition aluminisée), niveau et style de jeu. Le modèle est calibré sur {m['n_test']} tests indépendants publiés, comme ceux de Padelful et PadelZoom : il apprend par exemple combien une forme diamant ou un équilibre haut modifient la puissance et la maniabilité.")}</p>
<h2>{L("2. Quanto è precisa", "2. How accurate it is", "2. Qué precisión tiene", "2. Sa précision")}</h2>
<p>{L(f"Lo verifichiamo con una validazione incrociata a 10 blocchi: il modello stima racchette che non ha visto in calibrazione. L'errore medio è di circa {err_med} punti su 10 ({err_txt}). È una stima affidabile per capire il carattere di una racchetta, non un sostituto della prova in campo.",
      f"We check it with 10-fold cross-validation: the model estimates rackets it did not see during calibration. The average error is about {err_med} points out of 10 ({err_txt}). It is a reliable guide to a racket's character, not a substitute for trying it on court.",
      f"La comprobamos con una validación cruzada de 10 bloques: el modelo estima palas que no vio durante la calibración. El error medio es de unos {err_med} puntos sobre 10 ({err_txt}). Es una estimación fiable para entender el carácter de una pala, no un sustituto de probarla en pista.",
      f"Nous la vérifions par validation croisée en 10 blocs : le modèle estime des raquettes qu'il n'a pas vues lors du calibrage. L'erreur moyenne est d'environ {err_med} point sur 10 ({err_txt}). C'est un repère fiable du caractère d'une raquette, pas un substitut à l'essai sur le court.")}</p>
<h2>{L("3. Test indipendenti e stima insieme", "3. Independent tests and estimate together", "3. Pruebas independientes y estimación juntas", "3. Tests indépendants et estimation ensemble")}</h2>
<p>{L(f"Quando esiste un test indipendente, il punteggio PadelMetrix pesa il test per il {pt}% e la stima per il {100 - pt}%: il test in campo conta di più, la stima corregge i valori fuori scala. Senza test, la scheda mostra la sola stima con l'etichetta «stimato». L'indice è la media delle cinque voci. I punteggi originali delle fonti restano sempre visibili, con il link, nella tabella delle recensioni.",
      f"When an independent test exists, the PadelMetrix score weights the test at {pt}% and the estimate at {100 - pt}%: the on-court test counts more, the estimate smooths out-of-scale values. Without a test, the page shows the estimate alone, labelled “estimated”. The index is the average of the five criteria. The sources' original scores always remain visible, with a link, in the reviews table.",
      f"Cuando existe una prueba independiente, la puntuación PadelMetrix pondera la prueba al {pt}% y la estimación al {100 - pt}%: la prueba en pista cuenta más, la estimación corrige los valores fuera de escala. Sin prueba, la ficha muestra solo la estimación con la etiqueta «estimado». El índice es la media de los cinco criterios. Las puntuaciones originales de las fuentes siguen visibles, con el enlace, en la tabla de reseñas.",
      f"Quand un test indépendant existe, la note PadelMetrix pondère le test à {pt} % et l'estimation à {100 - pt} % : le test sur le court compte davantage, l'estimation corrige les valeurs hors norme. Sans test, la fiche affiche la seule estimation, avec la mention « estimé ». L'indice est la moyenne des cinq critères. Les notes d'origine des sources restent toujours visibles, avec un lien, dans le tableau des avis.")}</p>
<h2>{L("4. Cosa il punteggio non dice", "4. What the score does not tell you", "4. Lo que la puntuación no dice", "4. Ce que la note ne dit pas")}</h2>
<p>{L("Un indice alto non significa «racchetta migliore per tutti»: una diamante da attacco e una rotonda da controllo servono giocatori diversi. Per scegliere conviene guardare le singole voci, il livello consigliato e usare il <a href=\"" + P("selettore") + "\">test Trova la tua racchetta</a>. Esclusi per ora i modelli junior, che hanno troppi pochi test per una calibrazione seria.",
      "A high index does not mean “the best racket for everyone”: an attacking diamond and a control round racket suit different players. To choose, look at the individual criteria and the recommended level, and try the <a href=\"" + P("selettore") + "\">Racket finder</a>. Junior models are excluded for now: there are too few tests to calibrate them properly.",
      "Un índice alto no significa «la mejor pala para todos»: una diamante de ataque y una redonda de control sirven a jugadores distintos. Para elegir conviene mirar cada criterio y el nivel recomendado, y usar el <a href=\"" + P("selettore") + "\">test Encuentra tu pala</a>. Por ahora quedan excluidos los modelos junior, con muy pocas pruebas para calibrarlos bien.",
      "Un indice élevé ne signifie pas « la meilleure raquette pour tous » : une diamant d'attaque et une ronde de contrôle conviennent à des joueurs différents. Pour choisir, regardez chaque critère et le niveau conseillé, et utilisez le <a href=\"" + P("selettore") + "\">test Trouve ta raquette</a>. Les modèles junior sont exclus pour l'instant : trop peu de tests pour bien les calibrer.")}</p>
{tabelle}
<h2>{L("Dati aperti", "Open data", "Datos abiertos", "Données ouvertes")}</h2>
<p>{L(f"I coefficienti del modello sono pubblici e i dati delle racchette sono scaricabili dalla pagina <a href=\"{P('dati')}\">dati aperti</a>. Ultima calibrazione: {data_txt(m['aggiornato'])}.",
      f"The model's coefficients are public and the racket data can be downloaded from the <a href=\"{P('dati')}\">open data</a> page. Last calibration: {data_txt(m['aggiornato'])}.",
      f"Los coeficientes del modelo son públicos y los datos de las palas se pueden descargar en la página de <a href=\"{P('dati')}\">datos abiertos</a>. Última calibración: {data_txt(m['aggiornato'])}.",
      f"Les coefficients du modèle sont publics et les données des raquettes sont téléchargeables sur la page <a href=\"{P('dati')}\">données ouvertes</a>. Dernier calibrage : {data_txt(m['aggiornato'])}.")}</p>
</div>'''
    titolo = L("Punteggio PadelMetrix: il metodo e le racchette da padel con il voto più alto",
               "PadelMetrix score: the method and the highest-rated padel rackets",
               "Puntuación PadelMetrix: el método y las palas de pádel mejor valoradas",
               "Note PadelMetrix : la méthode et les raquettes de padel les mieux notées")
    desc = L(f"Come calcoliamo il punteggio PadelMetrix delle racchette da padel: modello calibrato su {m['n_test']} test indipendenti, errore medio e classifiche per forma.",
             f"How we calculate the PadelMetrix score for padel rackets: a model calibrated on {m['n_test']} independent tests, its average error and rankings by shape.",
             f"Cómo calculamos la puntuación PadelMetrix de las palas de pádel: modelo calibrado con {m['n_test']} pruebas independientes, error medio y clasificaciones por forma.",
             f"Comment nous calculons la note PadelMetrix des raquettes de padel : modèle calibré sur {m['n_test']} tests indépendants, erreur moyenne et classements par forme.")
    path, alt = P("punteggio"), ALT("punteggio")
    scrivi(path, pagina(titolo + " | PadelMetrix", desc, path, corpo, ld=[ld, meta_art(titolo, desc, path)], alt=alt), alt)


# ------------------------------------------------------------------ report in numeri

REPORT = "racchette-padel-2026-2027-in-numeri"


def report(db):
    s = statistiche(db)
    med_peso = round(statistics.median(s["pesi"]))
    min_p, max_p = round(min(s["pesi"])), round(max(s["pesi"]))
    med_prezzo = statistics.median(s["prezzi"])
    forma_top = max(s["forme"], key=lambda f: s["forme"][f])
    forme_rows = [(FORMA(f), pct(c, s["con_forma"])) for f, c in sorted(s["forme"].items(), key=lambda kv: -kv[1]) if c]
    liv_rows = []
    for lv in S.LIV:
        if lv in s["per_liv"] and len(s["per_liv"][lv]) >= 3:
            liv_rows.append((LIVN(lv), round(statistics.median(s["per_liv"][lv])), len(s["per_liv"][lv])))
    marche_rows = sorted(s["marche"].items(), key=lambda kv: -kv[1])
    k_rows = sorted(s["ks"].items(), key=lambda kv: -kv[1])[:5]
    stili_tot = sum(s["stili"].values())
    path, alt = P("report", REPORT), ALT("report", REPORT)
    titolo = L("Racchette da padel 2026–2027 in numeri", "Padel rackets 2026–2027 in numbers", "Palas de pádel 2026–2027 en cifras", "Les raquettes de padel 2026–2027 en chiffres")
    ft = FORMA(forma_top).lower()
    pf = pct(s['forme'][forma_top], s['con_forma'])
    intro = L(f"Secondo il database PadelMetrix ({s['n']} racchette delle collezioni 2026 e 2027), la racchetta da padel tipica per adulti pesa circa {med_peso} g, ha forma {ft} ({pf}% dei modelli con forma dichiarata) e costa {eur(med_prezzo)} di listino (valore mediano).",
              f"According to the PadelMetrix database ({s['n']} rackets from the 2026 and 2027 collections), the typical adult padel racket weighs about {med_peso} g, has a {ft} shape ({pf}% of models with a declared shape) and has a list price of {eur(med_prezzo)} (median).",
              f"Según la base de datos PadelMetrix ({s['n']} palas de las colecciones 2026 y 2027), la pala de pádel típica para adultos pesa unos {med_peso} g, tiene forma {ft} ({pf}% de los modelos con forma declarada) y cuesta {eur(med_prezzo)} de precio de lista (valor mediano).", f"D'après la base de données PadelMetrix ({s['n']} raquettes des collections 2026 et 2027), la raquette de padel adulte type pèse environ {med_peso} g, a une forme {ft} ({pf} % des modèles à forme déclarée) et un prix catalogue de {eur(med_prezzo)} (médiane).")
    cr, ld = crumbs([H(), (L("Report", "Report", "Informe", "Rapport"), None), (titolo, None)])
    anni = ", ".join(L(f"{c} del {a}", f"{c} from {a}", f"{c} de {a}", f"{c} sur {a}") for a, c in s["anni"].items())
    citaz = L(f"«PadelMetrix, Racchette da padel 2026–2027 in numeri, {data_txt()}, padelmetrix.com»",
              f"\"PadelMetrix, Padel rackets 2026–2027 in numbers, {data_txt()}, padelmetrix.com\"",
              f"«PadelMetrix, Palas de pádel 2026–2027 en cifras, {data_txt()}, padelmetrix.com»", f"\"PadelMetrix, Les raquettes de padel 2026–2027 en chiffres, {data_txt()}, padelmetrix.com\"")
    corpo = f'''{cr}
<div class="intro"><h1>{titolo}</h1><p>{e(intro)}</p>{data_riga()}</div>
<div class="prose">
<h2>{L("Le cifre principali", "Key figures", "Las cifras principales", "Chiffres clés")}</h2>
<table class="tab"><tbody>
<tr><td>{L("Racchette analizzate", "Rackets analysed", "Palas analizadas", "Raquettes analysées")}</td><td><b>{s["n"]}</b> ({anni})</td></tr>
<tr><td>{L("Marche", "Brands", "Marcas", "Marques")}</td><td><b>{len(s["marche"])}</b></td></tr>
<tr><td>{L("Modelli junior", "Junior models", "Modelos junior", "Modèles junior")}</td><td><b>{s["junior"]}</b></td></tr>
<tr><td>{L("Peso tipico (adulti, mediana)", "Typical weight (adults, median)", "Peso típico (adultos, mediana)", "Poids type (adultes, médiane)")}</td><td><b>{med_peso} g</b>, {L(f"da {min_p} a {max_p} g su {len(s['pesi'])} modelli con peso dichiarato", f"from {min_p} to {max_p} g across {len(s['pesi'])} models with a declared weight", f"de {min_p} a {max_p} g en {len(s['pesi'])} modelos con peso declarado", f"de {min_p} à {max_p} g sur {len(s['pesi'])} modèles à poids déclaré")}</td></tr>
<tr><td>{L("Prezzo di listino (mediana)", "List price (median)", "Precio de lista (mediana)", "Prix catalogue (médiane)")}</td><td><b>{eur(med_prezzo)}</b> {L(f"su {len(s['prezzi'])} modelli con prezzo rilevato", f"across {len(s['prezzi'])} models with a recorded price", f"en {len(s['prezzi'])} modelos con precio registrado", f"sur {len(s['prezzi'])} modèles avec un prix relevé")}</td></tr>
<tr><td>{L("Superficie in carbonio", "Carbon face", "Cara de carbono", "Tamis en carbone")}</td><td><b>{pct(s["carbonio"], s["sup"])}%</b> {L(f"dei modelli con superficie dichiarata; fibra di vetro {pct(s['vetro'], s['sup'])}%", f"of models with a declared face; fiberglass {pct(s['vetro'], s['sup'])}%", f"de los modelos con cara declarada; fibra de vidrio {pct(s['vetro'], s['sup'])}%", f"des modèles à tamis déclaré ; fibre de verre {pct(s['vetro'], s['sup'])} %")}</td></tr>
</tbody></table>
<h2>{L("Che forma hanno le racchette", "What shape the rackets are", "Qué forma tienen las palas", "Quelle forme ont les raquettes")}</h2>
<p>{L(f"La forma {ft} è la più diffusa. Quota sui {s['con_forma']} modelli per adulti con forma dichiarata:", f"The {ft} shape is the most common. Share across the {s['con_forma']} adult models with a declared shape:", f"La forma {ft} es la más común. Cuota sobre los {s['con_forma']} modelos para adultos con forma declarada:", f"La forme {ft} est la plus répandue. Répartition sur les {s['con_forma']} modèles adultes à forme déclarée :")}</p>
{barre(forme_rows)}
<h2>{L("Attacco, controllo o polivalenti", "Attack, control or all-round", "Ataque, control o polivalentes", "Attaque, contrôle ou polyvalente")}</h2>
<p>{L(f"Stile di gioco indicato da produttori e rivenditori, su {stili_tot} modelli per adulti:", f"Playing style stated by manufacturers and retailers, across {stili_tot} adult models:", f"Estilo de juego indicado por fabricantes y tiendas, sobre {stili_tot} modelos para adultos:", f"Style de jeu indiqué par les fabricants et les revendeurs, sur {stili_tot} modèles adultes :")}</p>
{barre([(STILEN(k), pct(v, stili_tot)) for k, v in sorted(s["stili"].items(), key=lambda kv: -kv[1]) if v])}
<h2>{L("Quanto costano, per livello", "How much they cost, by level", "Cuánto cuestan, por nivel", "Combien elles coûtent, par niveau")}</h2>
<table class="tab"><thead><tr><th>{L("Livello", "Level", "Nivel", "Niveau")}</th><th>{L("Prezzo di listino mediano", "Median list price", "Precio de lista mediano", "Prix catalogue médian")}</th><th>{L("Modelli", "Models", "Modelos", "Modèles")}</th></tr></thead><tbody>
{"".join(f"<tr><td>{e(lv)}</td><td>{eur(p)}</td><td>{c}</td></tr>" for lv, p, c in liv_rows)}
</tbody></table>
<h2>{L("Il carbonio più usato", "The most used carbon", "El carbono más usado", "Le carbone le plus utilisé")}</h2>
<p>{L("Tipi di carbonio dichiarati più frequenti nelle superfici (numero di modelli):", "Most frequently declared carbon types in the faces (number of models):", "Tipos de carbono declarados más frecuentes en las caras (número de modelos):", "Types de carbone les plus souvent déclarés dans les tamis (nombre de modèles) :")}</p>
{barre(k_rows, unit="")}
<h2>{L("Modelli per marca", "Models by brand", "Modelos por marca", "Modèles par marque")}</h2>
<table class="tab"><thead><tr><th>{L("Marca", "Brand", "Marca", "Marque")}</th><th>{L("Racchette nel database", "Rackets in the database", "Palas en la base de datos", "Raquettes dans la base")}</th></tr></thead><tbody>
{"".join(f'<tr><td><a href="{P("marche", slugify(m))}">{e(m)}</a></td><td>{c}</td></tr>' for m, c in marche_rows)}
</tbody></table>
<h2>{L("Metodo e limiti", "Method and limitations", "Método y limitaciones", "Méthode et limites")}</h2>
<p>{L(f'I numeri sono calcolati sulle schede del database PadelMetrix, che copre le collezioni 2026 e 2027 delle marche principali ma non tutto il mercato. Peso e prezzo sono quelli dichiarati da produttori e rivenditori; per il peso usiamo il punto medio dell\'intervallo dichiarato. Il numero di modelli per marca riflette la copertura del database, non le quote di mercato. I dati completi sono nel <a href="{P("dati")}">dataset aperto</a>.',
      f'The figures are calculated from the pages in the PadelMetrix database, which covers the 2026 and 2027 collections of the main brands but not the whole market. Weight and price are those declared by manufacturers and retailers; for weight we use the midpoint of the declared range. The number of models per brand reflects the database coverage, not market share. The full data is in the <a href="{P("dati")}">open dataset</a>.',
      f'Las cifras se calculan sobre las fichas de la base de datos PadelMetrix, que cubre las colecciones 2026 y 2027 de las principales marcas pero no todo el mercado. Peso y precio son los declarados por fabricantes y tiendas; para el peso usamos el punto medio del intervalo declarado. El número de modelos por marca refleja la cobertura de la base de datos, no las cuotas de mercado. Los datos completos están en el <a href="{P("dati")}">dataset abierto</a>.', f'Les chiffres sont calculés à partir des fiches de la base PadelMetrix, qui couvre les collections 2026 et 2027 des principales marques mais pas tout le marché. Poids et prix sont ceux déclarés par les fabricants et les revendeurs ; pour le poids nous utilisons le milieu de la fourchette déclarée. Le nombre de modèles par marque reflète la couverture de la base, pas les parts de marché. Les données complètes sont dans le <a href="{P("dati")}">jeu de données ouvert</a>.')}</p>
<p>{L("Citazione suggerita:", "Suggested citation:", "Cita sugerida:", "Citation suggérée :")} {citaz}.</p>
</div>'''
    desc = intro[:300]
    scrivi(path, pagina(L(f"{titolo}: peso, forme, prezzi e materiali | PadelMetrix", f"{titolo}: weight, shapes, prices and materials | PadelMetrix", f"{titolo}: peso, formas, precios y materiales | PadelMetrix", f"{titolo} : poids, formes, prix et matériaux | PadelMetrix"),
                        desc, path, corpo, ld=[ld, meta_art(titolo, desc, path)], alt=alt), alt)
    return s, med_peso, min_p, max_p, med_prezzo, forma_top, liv_rows


# ------------------------------------------------------------------ dataset aperto

CAMPI = ["slug", "marca", "modello", "anno", "giocatore", "categoria", "forma", "peso", "bilanciamento", "nucleo", "superficie",
         "telaio", "tatto", "livello", "stile", "prezzo_listino_eur", "url", "fonti"]


def file_dataset(db):
    """Il dataset resta unico (valori in italiano, URL delle schede italiane)."""
    righe = []
    for n in ordina(db):
        d = n["d"]
        righe.append({"slug": n["slug"], "marca": n["marca"], "modello": n["modello"], "anno": n["anno"], "giocatore": n["giocatore"] or "",
                      "categoria": n["categoria"], "forma": n["forma"] or "", "peso": n["peso"] or "",
                      "bilanciamento": d.get("bilanciamento") if isinstance(d.get("bilanciamento"), str) else "",
                      "nucleo": n["nucleo"] if isinstance(n["nucleo"], str) else "", "superficie": n["superficie"] or "",
                      "telaio": d.get("telaio") if isinstance(d.get("telaio"), str) else "",
                      "tatto": n["sensazione"] if isinstance(n["sensazione"], str) else "", "livello": n["livello"] or "",
                      "stile": n["stile"] or "", "prezzo_listino_eur": n["prezzo"] or "", "url": SITO + P("racchette", n["slug"], "it"),
                      "fonti": " | ".join(d.get("fonti_dati", []))})
    out = ROOT / "dati"
    out.mkdir(exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CAMPI)
    w.writeheader()
    w.writerows(righe)
    (out / "racchette-padelmetrix.csv").write_text(buf.getvalue(), encoding="utf-8")
    (out / "racchette-padelmetrix.json").write_text(json.dumps({"fonte": "PadelMetrix (padelmetrix.com)", "licenza": "CC BY 4.0", "aggiornato": OGGI, "racchette": righe}, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(righe)


def dataset(nr):
    ds = {"@context": "https://schema.org", "@type": "Dataset",
          "name": L("Racchette da padel 2026–2027 — PadelMetrix", "Padel rackets 2026–2027 — PadelMetrix", "Palas de pádel 2026–2027 — PadelMetrix", "Raquettes de padel 2026–2027 — PadelMetrix"),
          "description": L(f"Dati tecnici di {nr} racchette da padel delle collezioni 2026 e 2027: marca, modello, forma, peso, bilanciamento, materiali, livello, stile, prezzo di listino e fonti.",
                           f"Technical data for {nr} padel rackets from the 2026 and 2027 collections: brand, model, shape, weight, balance, materials, level, style, list price and sources.",
                           f"Datos técnicos de {nr} palas de pádel de las colecciones 2026 y 2027: marca, modelo, forma, peso, balance, materiales, nivel, estilo, precio de lista y fuentes.", f"Données techniques de {nr} raquettes de padel des collections 2026 et 2027 : marque, modèle, forme, poids, équilibre, matériaux, niveau, style, prix catalogue et sources."),
          "url": SITO + P("dati"), "license": "https://creativecommons.org/licenses/by/4.0/", "creator": S.editore(), "dateModified": OGGI,
          "inLanguage": S.lang(), "keywords": ["padel", "racchette da padel", "pale da padel", "padel rackets", "palas de pádel"],
          "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITO + "/dati/racchette-padelmetrix.csv"},
                           {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITO + "/dati/racchette-padelmetrix.json"}]}
    cr, ld = crumbs([H(), (L("Dati aperti", "Open data", "Datos abiertos", "Données ouvertes"), None)])
    cit = L(f"«Fonte: PadelMetrix (padelmetrix.com), {data_txt()}»", f"\"Source: PadelMetrix (padelmetrix.com), {data_txt()}\"", f"«Fuente: PadelMetrix (padelmetrix.com), {data_txt()}»", f"\"Source : PadelMetrix (padelmetrix.com), {data_txt()}\"")
    rep = P("report", REPORT)
    corpo = f'''{cr}
<div class="intro"><h1>{L("Dataset aperto delle racchette da padel", "Open padel racket dataset", "Dataset abierto de palas de pádel", "Jeu de données ouvert des raquettes de padel")}</h1><p>{L(f"Il database PadelMetrix è scaricabile gratis: {nr} racchette delle collezioni 2026 e 2027 con marca, modello, forma, peso, bilanciamento, materiali, livello, stile, prezzo di listino e le fonti di ogni scheda. Licenza CC BY 4.0: puoi usarlo citando PadelMetrix.",
       f"The PadelMetrix database can be downloaded for free: {nr} rackets from the 2026 and 2027 collections with brand, model, shape, weight, balance, materials, level, style, list price and the sources for each page. CC BY 4.0 licence: you can use it by crediting PadelMetrix.",
       f"La base de datos PadelMetrix se puede descargar gratis: {nr} palas de las colecciones 2026 y 2027 con marca, modelo, forma, peso, balance, materiales, nivel, estilo, precio de lista y las fuentes de cada ficha. Licencia CC BY 4.0: puedes usarla citando PadelMetrix.", f"La base de données PadelMetrix est téléchargeable gratuitement : {nr} raquettes des collections 2026 et 2027 avec marque, modèle, forme, poids, équilibre, matériaux, niveau, style, prix catalogue et les sources de chaque fiche. Licence CC BY 4.0 : vous pouvez l\'utiliser en citant PadelMetrix.")}</p>{data_riga()}</div>
<div class="prose">
<p><a class="btn" href="/dati/racchette-padelmetrix.csv" download>{L("Scarica CSV", "Download CSV", "Descargar CSV", "Télécharger le CSV")}</a> &nbsp; <a class="btn out" href="/dati/racchette-padelmetrix.json" download>{L("Scarica JSON", "Download JSON", "Descargar JSON", "Télécharger le JSON")}</a></p>
<h2>{L("Campi", "Fields", "Campos", "Champs")}</h2><p>{", ".join(f"<code>{c}</code>" for c in CAMPI)}. {L("I campi vuoti indicano dati non dichiarati dalle fonti.", "Empty fields mean data not stated by the sources. Field names and values are in Italian.", "Los campos vacíos indican datos no declarados por las fuentes. Los nombres y valores de los campos están en italiano.", "Les champs vides correspondent à des données non communiquées par les sources. Les noms et valeurs des champs sont en italien.")}</p>
<h2>{L("Licenza e citazione", "Licence and citation", "Licencia y cita", "Licence et citation")}</h2><p>{L("Dati rilasciati con licenza", "Data released under the", "Datos publicados con licencia", "Données publiées sous")} <a href="https://creativecommons.org/licenses/by/4.0/{L("deed.it", "", "deed.es", "")}" rel="noopener" target="_blank">{L("Creative Commons Attribuzione 4.0", "Creative Commons Attribution 4.0 licence", "Creative Commons Atribución 4.0", "licence Creative Commons Attribution 4.0")}</a>. {L("Citazione:", "Citation:", "Cita:", "Citation :")} {cit}. {L("I punteggi di siti terzi non sono inclusi: restano di proprietà delle rispettive fonti.", "Third-party scores are not included: they remain the property of their sources.", "Las puntuaciones de webs de terceros no están incluidas: siguen siendo propiedad de sus fuentes.", "Les notes de tiers ne sont pas incluses : elles restent la propriété de leurs sources.")}</p>
<p>{L(f'Le statistiche principali sono nel report <a href="{rep}">Racchette da padel 2026–2027 in numeri</a>.', f'The main statistics are in the report <a href="{rep}">Padel rackets 2026–2027 in numbers</a>.', f'Las estadísticas principales están en el informe <a href="{rep}">Palas de pádel 2026–2027 en cifras</a>.', f'Les principales statistiques sont dans le rapport <a href="{rep}">Les raquettes de padel 2026–2027 en chiffres</a>.')}</p>
</div>'''
    path, alt = P("dati"), ALT("dati")
    scrivi(path, pagina(L("Dataset aperto racchette da padel 2026–2027 (CSV e JSON) | PadelMetrix", "Open padel racket dataset 2026–2027 (CSV and JSON) | PadelMetrix",
                          "Dataset abierto de palas de pádel 2026–2027 (CSV y JSON) | PadelMetrix", "Jeu de données ouvert des raquettes de padel 2026–2027 (CSV et JSON) | PadelMetrix"),
                        L(f"Scarica gratis i dati tecnici di {nr} racchette da padel 2026 e 2027 in CSV e JSON, con licenza CC BY 4.0.",
                          f"Download for free the technical data of {nr} padel rackets from 2026 and 2027 in CSV and JSON, under a CC BY 4.0 licence.",
                          f"Descarga gratis los datos técnicos de {nr} palas de pádel 2026 y 2027 en CSV y JSON, con licencia CC BY 4.0.", f"Téléchargez gratuitement les données techniques de {nr} raquettes de padel 2026 et 2027 en CSV et JSON, sous licence CC BY 4.0."),
                        path, corpo, ld=[ld, ds], alt=alt), alt)


# ------------------------------------------------------------------ glossario
# (slug italiano, (nome it, en, es), (definizione it, en, es), (testo it, en, es), (sezione, slug) del link)

GLOSSARIO = [
    ("bilanciamento", ("Bilanciamento", "Balance", "Balance"),
     ("Il bilanciamento è la distanza del baricentro della racchetta dal fondo del manico, espressa in millimetri o centimetri.",
      "Balance is the distance of the racket's centre of gravity from the end of the handle, expressed in millimetres or centimetres.",
      "El balance es la distancia del centro de gravedad de la pala al final del mango, expresada en milímetros o centímetros."),
     ("Più è alta, più il peso è spostato verso la testa: la racchetta dà più potenza nello smash ma è meno maneggevole e affatica di più il braccio. Un bilanciamento basso sposta il peso verso il manico e favorisce controllo e velocità di reazione. Per esempio, tra i modelli del database 255 mm è considerato basso e 270 mm alto.",
      "The higher it is, the more the weight shifts towards the head: the racket gives more smash power but is less maneuverable and tires the arm more. A low balance shifts the weight towards the handle and favours control and reaction speed. For example, among the models in the database 255 mm is considered low and 270 mm high.",
      "Cuanto más alto, más peso hay hacia la cabeza: la pala da más potencia en el remate pero es menos manejable y cansa más el brazo. Un balance bajo desplaza el peso hacia el mango y favorece el control y la velocidad de reacción. Por ejemplo, entre los modelos de la base de datos 255 mm se considera bajo y 270 mm alto."),
     ("guide", "forme-racchetta-padel")),
    ("swingweight", ("Swingweight", "Swingweight", "Swingweight"),
     ("Lo swingweight misura quanto la racchetta \"pesa\" mentre la si muove, cioè la sua inerzia attorno al punto di impugnatura.",
      "Swingweight measures how \"heavy\" the racket feels while you swing it, that is, its inertia around the grip point.",
      "El swingweight mide cuánto \"pesa\" la pala mientras se mueve, es decir, su inercia alrededor del punto de empuñadura."),
     ("Due racchette con lo stesso peso possono avere swingweight diversi se il peso è distribuito diversamente. Uno swingweight alto dà stabilità e potenza ma rende la racchetta più lenta da muovere; uno basso la rende più rapida a rete. Pochi produttori lo dichiarano: alcuni negozi lo misurano, e in quel caso lo riportiamo nelle schede.",
      "Two rackets with the same weight can have different swingweights if the weight is distributed differently. A high swingweight gives stability and power but makes the racket slower to move; a low one makes it quicker at the net. Few manufacturers declare it: some shops measure it, and in that case we report it on the pages.",
      "Dos palas con el mismo peso pueden tener swingweights distintos si el peso está repartido de otra forma. Un swingweight alto da estabilidad y potencia pero hace la pala más lenta de mover; uno bajo la hace más rápida en la red. Pocos fabricantes lo declaran: algunas tiendas lo miden, y en ese caso lo indicamos en las fichas."),
     ("racchette", None)),
    ("sweet-spot", ("Sweet spot", "Sweet spot", "Punto dulce"),
     ("Lo sweet spot è la zona della superficie in cui l'impatto con la palla dà la risposta migliore: più controllo, meno vibrazioni e uscita di palla più pulita.",
      "The sweet spot is the area of the face where contact with the ball gives the best response: more control, less vibration and cleaner ball output.",
      "El punto dulce es la zona de la cara en la que el impacto con la bola da la mejor respuesta: más control, menos vibraciones y una salida de bola más limpia."),
     ("Nelle racchette rotonde è al centro e più ampio; nelle racchette a diamante è più in alto e più piccolo. Uno sweet spot ampio perdona di più i colpi decentrati ed è utile a chi inizia.",
      "On round rackets it is central and larger; on diamond rackets it is higher and smaller. A large sweet spot forgives off-centre hits more and is useful for beginners.",
      "En las palas redondas está en el centro y es más amplio; en las palas diamante está más arriba y es más pequeño. Un punto dulce amplio perdona más los golpes descentrados y es útil para quien empieza."),
     ("guide", "racchetta-padel-principianti")),
    ("eva", ("Gomma EVA", "EVA rubber", "Goma EVA"),
     ("L'EVA (etilene vinil acetato) è la gomma più usata per il nucleo delle racchette da padel.",
      "EVA (ethylene-vinyl acetate) is the most widely used rubber for padel racket cores.",
      "La EVA (etileno vinil acetato) es la goma más usada para el núcleo de las palas de pádel."),
     ("Esiste in diverse densità: l'EVA morbida (soft) assorbe le vibrazioni e aiuta l'uscita di palla con poco sforzo; l'EVA dura (hard) restituisce più potenza ai colpi forti ma chiede più forza e tecnica. Molti marchi usano nuclei a più strati con densità diverse.",
      "It comes in different densities: soft EVA absorbs vibration and helps ball output with little effort; hard EVA returns more power on hard shots but demands more strength and technique. Many brands use multi-layer cores with different densities.",
      "Existe en distintas densidades: la EVA blanda (soft) absorbe las vibraciones y ayuda a la salida de bola con poco esfuerzo; la EVA dura (hard) devuelve más potencia en los golpes fuertes pero exige más fuerza y técnica. Muchas marcas usan núcleos de varias capas con densidades distintas."),
     ("guide", "racchetta-padel-epicondilite")),
    ("foam", ("Foam", "Foam", "Foam"),
     ("Il foam è una schiuma usata come nucleo in alternativa all'EVA, in genere più morbida e più elastica.",
      "Foam is a material used as a core instead of EVA, generally softer and more elastic.",
      "El foam es una espuma usada como núcleo en lugar de la EVA, en general más blanda y elástica."),
     ("Dà una sensazione più soffice e una buona uscita di palla anche a ritmo basso, a scapito di un po' di precisione nei colpi violenti. Head, per esempio, usa nuclei Power Foam e Control Foam.",
      "It gives a softer feel and good ball output even at low pace, at the expense of some precision on violent shots. Head, for example, uses Power Foam and Control Foam cores.",
      "Da una sensación más suave y una buena salida de bola incluso a ritmo bajo, a costa de algo de precisión en los golpes violentos. Head, por ejemplo, usa núcleos Power Foam y Control Foam."),
     ("marche", "head")),
    ("carbonio-3k-12k-18k", ("Carbonio 3K, 12K, 18K", "3K, 12K, 18K carbon", "Carbono 3K, 12K, 18K"),
     ("La sigla K indica quante migliaia di filamenti compongono ogni fascio di fibra di carbonio usato nella superficie: 3K vuol dire 3.000 filamenti.",
      "The K figure indicates how many thousand filaments make up each carbon fibre tow used in the face: 3K means 3,000 filaments.",
      "La sigla K indica cuántos miles de filamentos forman cada haz de fibra de carbono usado en la cara: 3K significa 3.000 filamentos."),
     ("Il numero cambia la trama del tessuto e la sensazione al tatto, ma da solo non dice se una racchetta è più rigida o più potente: contano anche resina, numero di strati e nucleo. In generale le superfici in carbonio sono più rigide e precise di quelle in fibra di vetro.",
      "The number changes the weave of the fabric and the feel, but on its own it doesn't tell you whether a racket is stiffer or more powerful: resin, number of layers and core matter too. In general, carbon faces are stiffer and more precise than fiberglass ones.",
      "El número cambia la trama del tejido y la sensación al tacto, pero por sí solo no dice si una pala es más rígida o más potente: también cuentan la resina, el número de capas y el núcleo. En general las caras de carbono son más rígidas y precisas que las de fibra de vidrio."),
     ("report", REPORT)),
    ("fibra-di-vetro", ("Fibra di vetro", "Fiberglass", "Fibra de vidrio"),
     ("La fibra di vetro è un materiale per superfici e telai più flessibile ed economico del carbonio.",
      "Fiberglass is a face and frame material that is more flexible and cheaper than carbon.",
      "La fibra de vidrio es un material para caras y marcos más flexible y económico que el carbono."),
     ("Una superficie in fibra di vetro si deforma di più all'impatto: tatto morbido, uscita di palla facile e più comfort, a scapito di precisione e durata. È il materiale tipico delle racchette per principianti e di molte racchette junior.",
      "A fiberglass face deforms more on impact: soft feel, easy ball output and more comfort, at the expense of precision and durability. It is the typical material of beginner rackets and many junior rackets.",
      "Una cara de fibra de vidrio se deforma más en el impacto: tacto blando, salida de bola fácil y más confort, a costa de precisión y durabilidad. Es el material típico de las palas para principiantes y de muchas palas junior."),
     ("guide", "racchette-padel-economiche")),
    ("racchetta-diamante", ("Racchetta a diamante", "Diamond racket", "Pala diamante"),
     ("Una racchetta a diamante ha la testa più larga in alto e il peso spostato verso la punta.",
      "A diamond racket has a head that is wider at the top and weight shifted towards the tip.",
      "Una pala diamante tiene la cabeza más ancha arriba y el peso desplazado hacia la punta."),
     ("È la forma della potenza: aiuta negli smash e nelle volée d'attacco, ma ha uno sweet spot più alto e piccolo ed è meno tollerante in difesa. È adatta a giocatori con buona tecnica che giocano spesso a rete.",
      "It is the power shape: it helps on smashes and attacking volleys, but has a higher, smaller sweet spot and is less forgiving in defence. It suits players with good technique who often play at the net.",
      "Es la forma de la potencia: ayuda en los remates y las voleas de ataque, pero tiene un punto dulce más alto y pequeño y es menos tolerante en defensa. Es adecuada para jugadores con buena técnica que juegan a menudo en la red."),
     ("guide", "racchette-padel-potenza")),
    ("racchetta-rotonda", ("Racchetta rotonda", "Round racket", "Pala redonda"),
     ("Una racchetta rotonda ha la testa circolare e il peso spostato verso il manico.",
      "A round racket has a circular head and weight shifted towards the handle.",
      "Una pala redonda tiene la cabeza circular y el peso desplazado hacia el mango."),
     ("È la forma del controllo: sweet spot centrato e ampio, grande maneggevolezza e facilità in difesa. È la forma consigliata a chi inizia e a chi costruisce il punto con pazienza.",
      "It is the control shape: a central, large sweet spot, great maneuverability and ease in defence. It is the shape recommended for beginners and for players who build the point patiently.",
      "Es la forma del control: punto dulce centrado y amplio, gran manejabilidad y facilidad en defensa. Es la forma recomendada para quien empieza y para quien construye el punto con paciencia."),
     ("guide", "racchette-padel-controllo")),
    ("racchetta-goccia", ("Racchetta a goccia", "Teardrop racket", "Pala de lágrima"),
     ("Una racchetta a goccia ha una forma intermedia tra rotonda e diamante, con il peso leggermente verso la testa.",
      "A teardrop racket has a shape between round and diamond, with the weight slightly towards the head.",
      "Una pala de lágrima tiene una forma intermedia entre redonda y diamante, con el peso ligeramente hacia la cabeza."),
     ("È la forma più versatile: un compromesso tra controllo e potenza adatto alla maggior parte dei giocatori, dagli intermedi agli avanzati.",
      "It is the most versatile shape: a compromise between control and power that suits most players, from intermediate to advanced.",
      "Es la forma más versátil: un compromiso entre control y potencia adecuado para la mayoría de jugadores, de intermedios a avanzados."),
     ("guide", "forme-racchetta-padel")),
    ("superficie-ruvida", ("Superficie ruvida", "Rough face", "Superficie rugosa"),
     ("Una superficie ruvida (sabbiata o con rilievi 3D) aumenta l'attrito tra racchetta e palla.",
      "A rough face (sanded or with 3D relief) increases friction between racket and ball.",
      "Una superficie rugosa (arenada o con relieves 3D) aumenta la fricción entre pala y bola."),
     ("Serve a dare più effetto ai colpi, come i tagli e le víbora. Con l'uso la ruvidità tende a consumarsi. Molti modelli di fascia alta hanno superfici ruvide, i modelli d'ingresso spesso lisce.",
      "It is used to put more spin on shots, such as slices and víboras. With use the roughness tends to wear off. Many high-end models have rough faces, entry models often smooth ones.",
      "Sirve para dar más efecto a los golpes, como los cortados y las víboras. Con el uso la rugosidad tiende a desgastarse. Muchos modelos de gama alta tienen superficies rugosas, los de iniciación a menudo lisas."),
     ("racchette", None)),
    ("misure-regolamentari", ("Misure regolamentari", "Official dimensions", "Medidas reglamentarias"),
     ("Il regolamento della Federazione Internazionale Padel fissa i limiti della racchetta: lunghezza massima 45,5 cm, larghezza massima 26 cm e spessore massimo 38 mm.",
      "The International Padel Federation rules set the racket limits: maximum length 45.5 cm, maximum width 26 cm and maximum thickness 38 mm.",
      "El reglamento de la Federación Internacional de Pádel fija los límites de la pala: longitud máxima 45,5 cm, anchura máxima 26 cm y grosor máximo 38 mm."),
     ("Per questo quasi tutte le racchette da adulto hanno lo stesso spessore di 38 mm; le racchette junior sono più corte e leggere. Il peso non ha un limite regolamentare: le racchette da adulto pesano in genere tra 340 e 375 grammi.",
      "That is why almost all adult rackets have the same 38 mm thickness; junior rackets are shorter and lighter. Weight has no regulatory limit: adult rackets generally weigh between 340 and 375 grams.",
      "Por eso casi todas las palas de adulto tienen el mismo grosor de 38 mm; las palas junior son más cortas y ligeras. El peso no tiene límite reglamentario: las palas de adulto pesan en general entre 340 y 375 gramos."),
     ("bambini", None)),
]


# francese: (nome, definizione, testo) per slug
GLOSS_FR = {
    "bilanciamento": ("Équilibre",
        "L'équilibre est la distance entre le centre de gravité de la raquette et le bout du manche, exprimée en millimètres ou en centimètres.",
        "Plus il est élevé, plus le poids se déplace vers la tête : la raquette donne plus de puissance au smash mais elle est moins maniable et fatigue davantage le bras. Un équilibre bas déplace le poids vers le manche et favorise le contrôle et la vitesse de réaction. Par exemple, parmi les modèles de la base, 255 mm est considéré comme bas et 270 mm comme haut."),
    "swingweight": ("Swingweight",
        "Le swingweight mesure combien la raquette « pèse » pendant qu'on la déplace, c'est-à-dire son inertie autour du point de prise en main.",
        "Deux raquettes de même poids peuvent avoir des swingweights différents si le poids est réparti autrement. Un swingweight élevé apporte stabilité et puissance mais rend la raquette plus lente à manier ; un swingweight bas la rend plus rapide au filet. Peu de fabricants le communiquent : certains magasins le mesurent, et dans ce cas nous l'indiquons sur les fiches."),
    "sweet-spot": ("Sweet spot",
        "Le sweet spot est la zone du tamis où l'impact avec la balle donne la meilleure réponse : plus de contrôle, moins de vibrations et une sortie de balle plus nette.",
        "Sur les raquettes rondes il est central et plus grand ; sur les raquettes diamant il est plus haut et plus petit. Un grand sweet spot pardonne davantage les frappes décentrées et il est utile aux débutants."),
    "eva": ("Gomme EVA",
        "L'EVA (éthylène-acétate de vinyle) est la gomme la plus utilisée pour le noyau des raquettes de padel.",
        "Elle existe en différentes densités : l'EVA souple absorbe les vibrations et facilite la sortie de balle avec peu d'effort ; l'EVA dure restitue plus de puissance sur les frappes fortes mais demande plus de force et de technique. De nombreuses marques utilisent des noyaux multicouches de densités différentes."),
    "foam": ("Foam",
        "Le foam est un matériau utilisé pour le noyau à la place de l'EVA, généralement plus souple et plus élastique.",
        "Il offre un toucher plus doux et une bonne sortie de balle même à faible vitesse, au prix d'un peu de précision sur les frappes violentes. Head, par exemple, utilise des noyaux Power Foam et Control Foam."),
    "carbonio-3k-12k-18k": ("Carbone 3K, 12K, 18K",
        "Le chiffre K indique combien de milliers de filaments composent chaque mèche de fibre de carbone utilisée dans le tamis : 3K signifie 3 000 filaments.",
        "Ce chiffre change le tissage et le toucher, mais à lui seul il ne dit pas si une raquette est plus rigide ou plus puissante : la résine, le nombre de couches et le noyau comptent aussi. En général, les tamis en carbone sont plus rigides et plus précis que ceux en fibre de verre."),
    "fibra-di-vetro": ("Fibre de verre",
        "La fibre de verre est un matériau de tamis et de cadre plus flexible et moins cher que le carbone.",
        "Un tamis en fibre de verre se déforme davantage à l'impact : toucher souple, sortie de balle facile et plus de confort, au détriment de la précision et de la durabilité. C'est le matériau typique des raquettes pour débutants et de nombreuses raquettes junior."),
    "racchetta-diamante": ("Raquette diamant",
        "Une raquette diamant a une tête plus large en haut et un poids déplacé vers la pointe.",
        "C'est la forme de la puissance : elle aide au smash et à la volée d'attaque, mais son sweet spot est plus haut et plus petit et elle pardonne moins en défense. Elle convient aux joueurs techniques qui jouent souvent au filet."),
    "racchetta-rotonda": ("Raquette ronde",
        "Une raquette ronde a une tête circulaire et un poids déplacé vers le manche.",
        "C'est la forme du contrôle : sweet spot central et large, grande maniabilité et facilité en défense. C'est la forme conseillée aux débutants et aux joueurs qui construisent le point avec patience."),
    "racchetta-goccia": ("Raquette goutte d'eau",
        "Une raquette goutte d'eau a une forme intermédiaire entre ronde et diamant, avec un poids légèrement vers la tête.",
        "C'est la forme la plus polyvalente : un compromis entre contrôle et puissance qui convient à la plupart des joueurs, d'intermédiaire à avancé."),
    "superficie-ruvida": ("Surface rugueuse",
        "Une surface rugueuse (sablée ou avec reliefs 3D) augmente le frottement entre la raquette et la balle.",
        "Elle sert à donner plus d'effet aux frappes, comme les coupés et les víboras. Avec l'usage, la rugosité a tendance à s'user. De nombreux modèles haut de gamme ont des surfaces rugueuses, les modèles d'entrée de gamme sont souvent lisses."),
    "misure-regolamentari": ("Dimensions réglementaires",
        "Le règlement de la Fédération internationale de padel fixe les limites de la raquette : longueur maximale 45,5 cm, largeur maximale 26 cm et épaisseur maximale 38 mm.",
        "C'est pourquoi presque toutes les raquettes adultes ont la même épaisseur de 38 mm ; les raquettes junior sont plus courtes et plus légères. Le poids n'a pas de limite réglementaire : les raquettes adultes pèsent en général entre 340 et 375 grammes."),
}
GLOSSARIO = [(s, (*n, GLOSS_FR[s][0]), (*d, GLOSS_FR[s][1]), (*t, GLOSS_FR[s][2]), l) for s, n, d, t, l in GLOSSARIO]


def _g(t):
    return t[S.LINGUE.index(S.lang())]


def glossario():
    G = L("Glossario", "Glossary", "Glosario", "Glossaire")
    for slug, nome, defin, testo, link in GLOSSARIO:
        nome, defin, testo = _g(nome), _g(defin), _g(testo)
        path, alt = P("glossario", slug), ALT("glossario", slug)
        cr, ld = crumbs([H(), (G, P("glossario")), (nome, None)])
        term = {"@context": "https://schema.org", "@type": "DefinedTerm", "name": nome, "description": defin,
                "inDefinedTermSet": SITO + P("glossario"), "url": SITO + path}
        altri = "".join(f'<li><a href="{P("glossario", s)}">{e(_g(n))}</a></li>' for s, n, *_ in GLOSSARIO if s != slug)
        h1 = L(f"{e(nome)}: cos'è nel padel", f"{e(nome)}: what it means in padel", f"{e(nome)}: qué es en el pádel", f"{e(nome)} : ce que cela signifie au padel")
        corpo = f'''{cr}
<div class="intro"><h1>{h1}</h1><p><b>{e(defin)}</b></p><p>{e(testo)}</p>{data_riga()}</div>
<div class="prose"><p><a href="{P(*link)}">{L("Approfondisci", "Learn more", "Saber más", "En savoir plus")}</a></p><h2>{L("Altri termini", "Other terms", "Otros términos", "Autres termes")}</h2><ul class="lista-link">{altri}</ul></div>'''
        scrivi(path, pagina(L(f"{nome}: cos'è e cosa significa nel padel | PadelMetrix", f"{nome}: what it is and what it means in padel | PadelMetrix",
                              f"{nome}: qué es y qué significa en el pádel | PadelMetrix", f"{nome} : définition et signification au padel | PadelMetrix"), defin[:160], path, corpo, on="guide", ld=[ld, term], alt=alt), alt)
    cr, ld = crumbs([H(), (G, None)])
    voci = "".join(f'<li><a href="{P("glossario", s)}"><b>{e(_g(n))}</b></a>: {e(_g(d))}</li>' for s, n, d, *_ in GLOSSARIO)
    t_g = L("Glossario delle racchette da padel", "Padel racket glossary", "Glosario de las palas de pádel", "Glossaire des raquettes de padel")
    corpo = f'''{cr}<div class="intro"><h1>{t_g}</h1><p>{L("I termini tecnici che trovi nelle schede, spiegati in breve.", "The technical terms you will find on the racket pages, briefly explained.", "Los términos técnicos que encontrarás en las fichas, explicados en breve.", "Les termes techniques que vous trouverez sur les fiches des raquettes, expliqués brièvement.")}</p>{data_riga()}</div><div class="prose"><ul>{voci}</ul></div>'''
    sett = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": t_g, "url": SITO + P("glossario")}
    path, alt = P("glossario"), ALT("glossario")
    scrivi(path, pagina(L("Glossario delle racchette da padel: bilanciamento, EVA, carbonio e altri termini | PadelMetrix", "Padel racket glossary: balance, EVA, carbon and other terms | PadelMetrix",
                          "Glosario de palas de pádel: balance, EVA, carbono y otros términos | PadelMetrix", "Glossaire des raquettes de padel : équilibre, EVA, carbone et autres termes | PadelMetrix"),
                        L("Cosa significano bilanciamento, swingweight, sweet spot, EVA, foam, carbonio 12K e le forme delle racchette da padel.",
                          "What balance, swingweight, sweet spot, EVA, foam, 12K carbon and the padel racket shapes mean.",
                          "Qué significan balance, swingweight, punto dulce, EVA, foam, carbono 12K y las formas de las palas de pádel.", "Ce que signifient équilibre, swingweight, sweet spot, EVA, foam, carbone 12K et les formes des raquettes de padel."),
                        path, corpo, on="guide", ld=[ld, sett], alt=alt), alt)


# ------------------------------------------------------------------ pagine risposta

def faq_ld(q, a):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}]}


def domande(db, stats):
    s, med_peso, min_p, max_p, med_prezzo, forma_top, liv_rows = stats
    D = L("Domande", "Questions", "Preguntas", "Questions")
    voci = []
    gioc = {}
    for n in db:
        g = n["giocatore"]
        if g and "ispirata" not in g:
            gioc.setdefault(g, []).append(n)
    for g, its in sorted(gioc.items()):
        its = ordina(its)
        top = its[0]
        slug = "racchetta-" + slugify(g)
        path, alt = P("domande", slug), ALT("domande", slug)
        q = L(f"Con che racchetta gioca {g}?", f"What racket does {g} use?", f"¿Con qué pala juega {g}?", f"Avec quelle raquette joue {g} ?")
        anno = top["anno"]
        ult = [x for x in its if x["anno"] == anno]
        marche_g = sorted({x["marca"] for x in ult})
        nomi = [x["nome"].replace(f" {anno}", "") for x in ult]
        resto = len(nomi) - 4
        elenco = ", ".join(nomi[:4]) + (L(f" e altre {resto}", f" and {resto} more", f" y {resto} más", f" et {resto} autres") if resto > 0 else "")
        if len(ult) == 1:
            dett = ", ".join(x for x in (L(f"forma {FORMA(top['forma']).lower()}", f"{FORMA(top['forma']).lower()} shape", f"forma {FORMA(top['forma']).lower()}", f"forme {FORMA(top['forma']).lower()}") if top["forma"] else None, top["peso"]) if x)
            ans = L(f"Nella collezione {anno} {g} firma la {top['titolo']}", f"In the {anno} collection {g} signs the {top['titolo']}", f"En la colección {anno} {g} firma la {top['titolo']}", f"Dans la collection {anno}, {g} signe la {top['titolo']}") + (f" ({dett})" if dett else "") + "."
        else:
            mg = L(" e ", " and ", " y ", " et ").join(marche_g)
            ans = L(f"Nella collezione {anno} {g} firma {len(ult)} racchette {mg}: {elenco}.", f"In the {anno} collection {g} signs {len(ult)} {mg} rackets: {elenco}.",
                    f"En la colección {anno} {g} firma {len(ult)} palas {mg}: {elenco}.", f"Dans la collection {anno}, {g} signe {len(ult)} raquettes {mg} : {elenco}.")
        if len(its) > len(ult):
            ans += L(f" In tutto il database PadelMetrix conta {len(its)} modelli firmati tra 2026 e 2027, elencati sotto.",
                     f" In total the PadelMetrix database lists {len(its)} signature models across 2026 and 2027, shown below.",
                     f" En total la base de datos PadelMetrix recoge {len(its)} modelos firmados entre 2026 y 2027, listados abajo.", f" Au total, la base PadelMetrix recense {len(its)} modèles signature entre 2026 et 2027, listés ci-dessous.")
        nota = L("I professionisti possono usare versioni personalizzate del modello in vendita.", "Professionals may use customised versions of the model on sale.",
                 "Los profesionales pueden usar versiones personalizadas del modelo a la venta.", "Les professionnels peuvent utiliser des versions personnalisées du modèle vendu dans le commerce.")
        cr, ld = crumbs([H(), (D, P("domande")), (g, None)])
        pro = P("guide", "racchette-giocatori-professionisti")
        from dati_giocatori import url_articolo
        ua = url_articolo(g)
        art_p = (f'<p>{L(f"Chi è {g}, i risultati e la racchetta che usa: ", f"Who {g} is, his results and the racket he uses: ", f"Quién es {g}, sus resultados y la pala que usa: ", f"Qui est {g}, ses résultats et la raquette qu\'il utilise : ")}<a href="{ua}">{L("leggi l\'articolo completo", "read the full article", "lee el artículo completo", "lisez l\'article complet")}</a>.</p>') if ua else ""
        corpo = f'''{cr}
<div class="intro"><h1>{e(q)}</h1><p><b>{e(ans)}</b> {e(nota)}</p>{data_riga()}</div>
{griglia(its)}
<div class="prose">{art_p}<p>{L(f'Tutti i giocatori nella pagina <a href="{pro}">racchette dei professionisti</a>.', f'All players on the <a href="{pro}">pro players\' rackets</a> page.', f'Todos los jugadores en la página <a href="{pro}">palas de los profesionales</a>.', f'Tous les joueurs sur la page <a href="{pro}">raquettes des joueurs pros</a>.')}</p></div>'''
        scrivi(path, pagina(L(f"Con che racchetta gioca {g}? Modelli 2026 e 2027 | PadelMetrix", f"What racket does {g} use? 2026 and 2027 models | PadelMetrix",
                              f"¿Con qué pala juega {g}? Modelos 2026 y 2027 | PadelMetrix", f"Avec quelle raquette joue {g} ? Modèles 2026 et 2027 | PadelMetrix"), ans[:300], path, corpo, on="guide", ld=[ld, faq_ld(q, ans + " " + nota)], alt=alt), alt)
        voci.append((path, q))

    # risposte calcolate dal database
    adulti = [n for n in db if n["categoria"] != "junior"]
    q1 = L("Quanto pesa una racchetta da padel?", "How much does a padel racket weigh?", "¿Cuánto pesa una pala de pádel?", "Combien pèse une raquette de padel ?")
    a1 = L(f"Una racchetta da padel per adulti pesa in genere tra 340 e 375 grammi: nel database PadelMetrix il peso tipico (mediana) è {med_peso} g, su {len(s['pesi'])} modelli 2026 e 2027 con peso dichiarato. Le racchette junior pesano meno, di solito tra 280 e 340 g.",
           f"An adult padel racket usually weighs between 340 and 375 grams: in the PadelMetrix database the typical (median) weight is {med_peso} g, across {len(s['pesi'])} 2026 and 2027 models with a declared weight. Junior rackets weigh less, usually between 280 and 340 g.",
           f"Una pala de pádel para adultos pesa en general entre 340 y 375 gramos: en la base de datos PadelMetrix el peso típico (mediana) es {med_peso} g, sobre {len(s['pesi'])} modelos 2026 y 2027 con peso declarado. Las palas junior pesan menos, normalmente entre 280 y 340 g.", f"Une raquette de padel adulte pèse en général entre 340 et 375 grammes : dans la base PadelMetrix le poids type (médiane) est de {med_peso} g, sur {len(s['pesi'])} modèles 2026 et 2027 à poids déclaré. Les raquettes junior sont plus légères, généralement entre 280 et 340 g.")
    leggere = sorted([n for n in adulti if n["peso_min"]], key=lambda n: n["peso_min"])[:12]
    q2 = L("Quanto costa una racchetta da padel?", "How much does a padel racket cost?", "¿Cuánto cuesta una pala de pádel?", "Combien coûte une raquette de padel ?")
    righe_l = "".join(f"<tr><td>{e(lv)}</td><td>{eur(p)}</td><td>{c}</td></tr>" for lv, p, c in liv_rows)
    a2 = L(f"Il prezzo di listino mediano di una racchetta da padel 2026–2027 è {eur(med_prezzo)} nel database PadelMetrix; si va da meno di 100 € per i modelli d'ingresso a oltre 350 € per quelli dei professionisti. Online i prezzi reali sono spesso più bassi del listino.",
           f"The median list price of a 2026–2027 padel racket is {eur(med_prezzo)} in the PadelMetrix database; it ranges from under €100 for entry models to over €350 for pro models. Online, actual prices are often lower than the list price.",
           f"El precio de lista mediano de una pala de pádel 2026–2027 es {eur(med_prezzo)} en la base de datos PadelMetrix; va de menos de 100 € en los modelos de iniciación a más de 350 € en los de los profesionales. Online los precios reales suelen ser más bajos que el de lista.", f"Le prix catalogue médian d\'une raquette de padel 2026–2027 est de {eur(med_prezzo)} dans la base PadelMetrix ; il va de moins de 100 € pour les modèles d\'entrée de gamme à plus de 350 € pour les modèles pro. En ligne, les prix réels sont souvent inférieurs au prix catalogue.")
    q3 = L("Qual è la forma di racchetta da padel più diffusa?", "What is the most common padel racket shape?", "¿Cuál es la forma de pala de pádel más común?", "Quelle est la forme de raquette de padel la plus répandue ?")
    ft = FORMA(forma_top).lower()
    resto = ", ".join(f"{FORMA(f).lower()} {pct(c, s['con_forma'])}%" for f, c in sorted(s["forme"].items(), key=lambda kv: -kv[1]) if f != forma_top and c)
    pf = pct(s['forme'][forma_top], s['con_forma'])
    a3 = L(f"La forma più diffusa è la {ft}: {pf}% dei {s['con_forma']} modelli per adulti con forma dichiarata nel database PadelMetrix. {resto}.",
           f"The most common shape is {ft}: {pf}% of the {s['con_forma']} adult models with a declared shape in the PadelMetrix database. {resto[0].upper() + resto[1:]}.",
           f"La forma más común es la {ft}: {pf}% de los {s['con_forma']} modelos para adultos con forma declarada en la base de datos PadelMetrix. {resto[0].upper() + resto[1:]}.", f"La forme la plus répandue est la forme {ft} : {pf} % des {s['con_forma']} modèles adultes à forme déclarée dans la base PadelMetrix. {resto[0].upper() + resto[1:]}.")
    if S.lang() == "it":
        a3 = a3.replace(f"PadelMetrix. {resto}", f"PadelMetrix. {resto[0].upper() + resto[1:]}")
    eco, forme_g = P("guide", "racchette-padel-economiche"), P("guide", "forme-racchetta-padel")
    extra = [
        ("quanto-pesa-una-racchetta-da-padel", q1, a1, f'<h2>{L("Le racchette per adulti più leggere nel database", "The lightest adult rackets in the database", "Las palas de adulto más ligeras de la base de datos", "Les raquettes adultes les plus légères de la base")}</h2>{griglia(leggere)}'),
        ("quanto-costa-una-racchetta-da-padel", q2, a2, f'<h2>{L("Prezzo di listino mediano per livello", "Median list price by level", "Precio de lista mediano por nivel", "Prix catalogue médian par niveau")}</h2><table class="tab"><thead><tr><th>{L("Livello", "Level", "Nivel", "Niveau")}</th><th>{L("Mediana", "Median", "Mediana", "Médiane")}</th><th>{L("Modelli", "Models", "Modelos", "Modèles")}</th></tr></thead><tbody>{righe_l}</tbody></table><p><a href="{eco}">{L("Racchette economiche fino a 130 €", "Cheap rackets up to €130", "Palas baratas hasta 130 €", "Raquettes pas chères jusqu\'à 130 €")}</a></p>'),
        ("forma-racchetta-padel-piu-diffusa", q3, a3, L(f'<p>Le differenze tra le forme sono spiegate nella <a href="{forme_g}">guida alle forme</a>.</p>', f'<p>The differences between shapes are explained in the <a href="{forme_g}">shapes guide</a>.</p>', f'<p>Las diferencias entre formas se explican en la <a href="{forme_g}">guía de las formas</a>.</p>', f'<p>Les différences entre les formes sont expliquées dans le <a href="{forme_g}">guide des formes</a>.</p>')),
    ]
    rep = P("report", REPORT)
    for slug, q, a, html_extra in extra:
        path, alt = P("domande", slug), ALT("domande", slug)
        cr, ld = crumbs([H(), (D, P("domande")), (q, None)])
        corpo = f'''{cr}<div class="intro"><h1>{e(q)}</h1><p><b>{e(a)}</b></p>{data_riga()}</div>
<div class="prose">{html_extra}<p class="note">{L(f'Calcolato sul database PadelMetrix; metodo e limiti nel <a href="{rep}">report in numeri</a>.', f'Calculated on the PadelMetrix database; method and limitations in the <a href="{rep}">report in numbers</a>.', f'Calculado sobre la base de datos PadelMetrix; método y limitaciones en el <a href="{rep}">informe en cifras</a>.', f'Calculé sur la base PadelMetrix ; méthode et limites dans le <a href="{rep}">rapport en chiffres</a>.')}</p></div>'''
        scrivi(path, pagina(L(f"{q} Dati 2026–2027 | PadelMetrix", f"{q} 2026–2027 data | PadelMetrix", f"{q} Datos 2026–2027 | PadelMetrix", f"{q} Données 2026–2027 | PadelMetrix"), a[:300], path, corpo, on="guide", ld=[ld, faq_ld(q, a)], alt=alt), alt)
        voci.insert(0, (path, q))

    cr, ld = crumbs([H(), (D, None)])
    corpo = f'''{cr}<div class="intro"><h1>{L("Domande frequenti sulle racchette da padel", "Frequently asked questions about padel rackets", "Preguntas frecuentes sobre las palas de pádel", "Questions fréquentes sur les raquettes de padel")}</h1><p>{L("Risposte brevi, con i dati del database PadelMetrix.", "Short answers, with data from the PadelMetrix database.", "Respuestas breves, con los datos de la base de datos PadelMetrix.", "Des réponses courtes, avec les données de la base PadelMetrix.")}</p>{data_riga()}</div>
<div class="prose"><ul class="lista-link">{"".join(f'<li><a href="{p}">{e(q)}</a></li>' for p, q in voci)}</ul></div>'''
    path, alt = P("domande"), ALT("domande")
    scrivi(path, pagina(L("Domande frequenti sulle racchette da padel | PadelMetrix", "Padel racket FAQ | PadelMetrix", "Preguntas frecuentes sobre palas de pádel | PadelMetrix", "FAQ raquettes de padel | PadelMetrix"),
                        L("Quanto pesa e quanto costa una racchetta da padel, che forma scegliere, con che racchetta giocano i professionisti: risposte con i dati.",
                          "How much a padel racket weighs and costs, which shape to choose, which rackets the pros use: answers backed by data.",
                          "Cuánto pesa y cuánto cuesta una pala de pádel, qué forma elegir, con qué pala juegan los profesionales: respuestas con datos.", "Combien pèse et coûte une raquette de padel, quelle forme choisir, quelles raquettes utilisent les pros : des réponses appuyées par les données."),
                        path, corpo, on="guide", ld=[ld], alt=alt), alt)


# ------------------------------------------------------------------ llms.txt

def llms(db):
    s = statistiche(db)
    righe = []
    for l, nome in (("it", "Italiano"), ("en", "English"), ("es", "Español"), ("fr", "Français")):
        set_lang(l)
        righe.append(f"""

## {nome}
- [{L("Racchette", "Rackets", "Palas", "Raquettes")}]({SITO}{P("racchette")}): {L("tutte le schede con filtri per marca, forma, livello, stile e prezzo", "all racket pages with filters by brand, shape, level, style and price", "todas las fichas con filtros por marca, forma, nivel, estilo y precio", "toutes les fiches raquettes avec filtres par marque, forme, niveau, style et prix")}
- [{L("Marche", "Brands", "Marcas", "Marques")}]({SITO}{P("marche")}): {L("i modelli di ogni marca", "each brand's models", "los modelos de cada marca", "les modèles de chaque marque")}
- [{L("Confronti", "Comparisons", "Comparativas", "Comparatifs")}]({SITO}{P("confronta")}): {L("confronti modello contro modello", "model-versus-model comparisons", "comparativas modelo contra modelo", "comparatifs modèle contre modèle")}
- [{L("Guide", "Guides", "Guías", "Guides")}]({SITO}{P("guide")}): {L("come scegliere la racchetta per livello, problema fisico, budget", "how to choose a racket by level, physical issue, budget", "cómo elegir la pala según nivel, problema físico, presupuesto", "comment choisir une raquette selon le niveau, un problème physique, le budget")}
- [{L("Bambini", "Kids", "Niños", "Enfants")}]({SITO}{P("bambini")}): {L("misure per età e racchette junior", "sizes by age and junior rackets", "medidas por edad y palas junior", "tailles par âge et raquettes junior")}
- [{L("Articoli", "Articles", "Artículos", "Articles")}]({SITO}{P("articoli")}): {L("guide, giocatori, confronti e novità", "guides, players, comparisons and news", "guías, jugadores, comparativas y novedades", "guides, joueurs, comparatifs et nouveautés")}
- [{L("Domande frequenti", "FAQ", "Preguntas frecuentes", "FAQ")}]({SITO}{P("domande")}): {L("risposte brevi con dati", "short answers with data", "respuestas breves con datos", "réponses courtes avec données")}
- [{L("Glossario", "Glossary", "Glosario", "Glossaire")}]({SITO}{P("glossario")}): {L("termini tecnici", "technical terms", "términos técnicos", "termes techniques")}
- [Pickleball]({SITO}{P("pickleball")}): {L("schede delle racchette da pickleball HEAD, JOOLA, Selkirk, Six Zero e VICLION", "HEAD, JOOLA, Selkirk, Six Zero and VICLION pickleball paddle pages", "fichas de las palas de pickleball HEAD, JOOLA, Selkirk, Six Zero y VICLION", "Fiches des raquettes de pickleball HEAD, JOOLA, Selkirk, Six Zero et VICLION")}
- [{L("Report Racchette da padel 2026–2027 in numeri", "Report: Padel rackets 2026–2027 in numbers", "Informe Palas de pádel 2026–2027 en cifras", "Rapport : Les raquettes de padel 2026–2027 en chiffres")}]({SITO}{P("report", REPORT)})
- [{L("Dataset aperto CSV/JSON, licenza CC BY 4.0", "Open dataset CSV/JSON, CC BY 4.0 licence", "Dataset abierto CSV/JSON, licencia CC BY 4.0", "Jeu de données ouvert CSV/JSON, licence CC BY 4.0")}]({SITO}{P("dati")})
- [{L("Chi siamo e metodo", "About and method", "Quiénes somos y método", "À propos et méthode")}]({SITO}{P("chi-siamo")}): {L("fonti dei dati, indipendenza, aggiornamenti", "data sources, independence, updates", "fuentes de los datos, independencia, actualizaciones", "sources des données, indépendance, mises à jour")}""")
    set_lang("it")
    txt = f"""# PadelMetrix

> Independent padel racket database / Database indipendente di racchette da padel / Base de datos independiente de palas de pádel / Base de données indépendante de raquettes de padel: {s['n']} racket pages, mainly from the 2025, 2026 and 2027 collections, of {len(s['marche'])} brands, with specs, cited sources, comparisons and guides. Available in Italian, English, Spanish and French. Updated {__import__('datetime').date.today().isoformat()}.
{"".join(righe)}
"""
    (ROOT / "llms.txt").write_text(txt, encoding="utf-8")


def main():
    db = carica()
    nr = file_dataset(db)
    for l in LINGUE:
        set_lang(l)
        chi_siamo(db)
        metodo_punteggio(db)
        stats = report(db)
        dataset(nr)
        glossario()
        domande(db, stats)
    set_lang("it")
    llms(db)
    (ROOT / "scripts" / "pagine_geo.json").write_text(json.dumps(S.PAGINE, indent=0), encoding="utf-8")
    print(len(S.PAGINE), "pagine GEO generate")


if __name__ == "__main__":
    main()
