"""Articoli pickleball: padel o pickleball (quale scegliere) e le racchette dei giocatori di pickleball. Importato da genera_articoli."""
import statistics as st

import sito as S
from sito import L, P, e

PS_SLUG = "padel-o-pickleball-quale-scegliere"
S.SLUG[PS_SLUG] = ("padel-or-pickleball-which-to-choose", "padel-o-pickleball-cual-elegir")
S.SLUG_FR[PS_SLUG] = "padel-ou-pickleball-lequel-choisir"
PG_SLUG = "racchette-giocatori-pickleball"
S.SLUG[PG_SLUG] = ("pickleball-pro-players-paddles", "palas-jugadores-pickleball")
S.SLUG_FR[PG_SLUG] = "raquettes-joueurs-pickleball"


def _usd(v):
    return (f"{v:.2f}".replace(".", ",") if S.lang() != "en" else f"{v:.2f}") + " $"


def _eur(v):
    return (f"{v:.0f}") + " €"


def art_padel_o_pickleball(db, fonte, faq, scrivi_articolo, tab):
    import dati_pickleball as DP
    pz_pb = [p["prezzo_usd"] for p in DP.P if p.get("prezzo_usd")]
    pz_pd = []
    for n in db:
        v = (n.get("d") or {}).get("prezzo_listino_eur")
        if str(n.get("anno")) in ("2026", "2027") and n.get("categoria") in (None, "adulto") and v:
            try:
                pz_pd.append(float(v))
            except (TypeError, ValueError):
                pass
    med_pd, med_pb, min_pb = round(st.median(pz_pd)), st.median(pz_pb), min(pz_pb)
    guida, reg_pb, reg_pd = P("articoli", "pickleball-per-chi-gioca-a-padel"), P("articoli", "regolamento-pickleball-regole-spiegate"), P("articoli", "regolamento-padel-regole-spiegate")
    princ_pb, princ_pd, sel, sez = P("articoli", "racchette-pickleball-principianti"), P("guide", "racchetta-padel-principianti"), P("selettore"), P("pickleball")
    righe = [
        (L("Campo", "Court", "Pista", "Terrain"), L("20 × 10 m, chiuso da pareti", "20 × 10 m, enclosed by walls", "20 × 10 m, cerrada con paredes", "20 × 10 m, fermé par des vitres"),
         L("13,41 × 6,10 m, aperto", "13.41 × 6.10 m, open", "13,41 × 6,10 m, abierta", "13,41 × 6,10 m, ouvert")),
        (L("Impegno fisico", "Physical effort", "Esfuerzo físico", "Effort physique"), L("Più alto: campo più grande, scambi lunghi, palla veloce", "Higher: bigger court, long rallies, fast ball",
                                                                                      "Más alto: pista más grande, puntos largos, bola rápida", "Plus élevé : terrain plus grand, échanges longs, balle rapide"),
         L("Più basso: campo piccolo, palla di plastica più lenta", "Lower: small court, slower plastic ball", "Más bajo: pista pequeña, bola de plástico más lenta", "Plus faible : petit terrain, balle en plastique plus lente")),
        (L("Prime partite", "First games", "Primeros partidos", "Premiers matchs"), L("Si gioca subito; le pareti richiedono qualche settimana", "You play right away; the walls take a few weeks",
                                                                                 "Se juega enseguida; las paredes requieren unas semanas", "On joue tout de suite ; les vitres demandent quelques semaines"),
         L("Si gioca subito; regole da imparare (kitchen, due rimbalzi, punteggio)", "You play right away; a few rules to learn (kitchen, two bounces, scoring)",
           "Se juega enseguida; hay reglas que aprender (cocina, dos botes, puntuación)", "On joue tout de suite ; quelques règles à apprendre (cuisine, deux rebonds, score)")),
        (L("Racchetta (listino mediano nel nostro catalogo)", "Racket (median list price in our catalogue)", "Pala (precio mediano en nuestro catálogo)", "Raquette (prix médian de notre catalogue)"),
         _eur(med_pd), _usd(med_pb)),
        (L("Per iniziare", "To start", "Para empezar", "Pour débuter"), L("Racchette da circa 70–100 € di listino", "Rackets from about €70–100 list price", "Palas desde unos 70–100 € de precio", "Raquettes à partir d'environ 70–100 €"),
         L(f"Set da 2 racchette da {_usd(min_pb)}", f"Two-paddle sets from {_usd(min_pb)}", f"Sets de 2 palas desde {_usd(min_pb)}", f"Lots de 2 raquettes dès {_usd(min_pb)}")),
        (L("Dove giocare in Italia", "Where to play in Italy", "Dónde jugar en Italia", "Où jouer en Italie"), L("Ovunque: centri dedicati in quasi ogni città", "Everywhere: dedicated centres in almost every town",
                                                                                                         "En todas partes: centros en casi todas las ciudades", "Partout : des centres dans presque chaque ville"),
         L("In crescita: circoli FITP, spesso su campi da tennis o padel", "Growing: FITP clubs, often on tennis or padel courts", "En crecimiento: clubes FITP, a menudo en pistas de tenis o pádel",
           "En croissance : clubs FITP, souvent sur des terrains de tennis ou de padel")),
    ]
    t = tab([L("Aspetto", "Aspect", "Aspecto", "Critère"), "Padel", "Pickleball"], righe)
    corpo = L(f'''<p><b>Scegli il padel se cerchi uno sport più intenso e vuoi trovare campi e compagni ovunque; scegli il pickleball se vuoi uno sport più tranquillo per il fisico, adatto a ogni età e che costa meno per iniziare. Si imparano entrambi in fretta e molti giocano a tutti e due.</b></p>
<h2>Le differenze che contano per scegliere</h2>{t}
<p class="note">Misure dai regolamenti ufficiali; prezzi di listino calcolati sulle racchette del nostro catalogo (padel 2026–2027 per adulti, in euro; pickleball in dollari, listino USA).</p>
<h2>Scegli il padel se…</h2>
<ul><li>vuoi fare movimento vero: si corre di più e gli scambi sono più lunghi;</li><li>ti piace il gioco con le pareti e i colpi spettacolari;</li><li>vuoi trovare partite facilmente: in Italia i centri di padel sono ovunque.</li></ul>
<h2>Scegli il pickleball se…</h2>
<ul><li>cerchi uno sport con meno impatto su ginocchia e spalle;</li><li>giochi con persone di età o livello molto diversi: il campo piccolo e la palla lenta livellano le differenze;</li><li>vuoi spendere poco per iniziare e c'è un circolo vicino che lo propone.</li></ul>
<h2>Come iniziare</h2>
<p>Per il padel: <a href="{reg_pd}">le regole spiegate semplici</a>, le <a href="{princ_pd}">racchette per principianti</a> e il <a href="{sel}">selettore di racchette</a>. Per il pickleball: <a href="{reg_pb}">il regolamento</a>, le <a href="{princ_pb}">racchette per principianti</a> e, se vieni dal padel, la guida <a href="{guida}">pickleball per chi gioca a padel</a>. Tutte le racchette da pickleball sono nella <a href="{sez}">sezione dedicata</a>.</p>''',
              f'''<p><b>Choose padel if you want a more intense sport and courts and partners everywhere; choose pickleball if you want something easier on the body, suitable for every age and cheaper to start. Both are quick to learn, and many people play both.</b></p>
<h2>The differences that matter</h2>{t}
<p class="note">Measurements from the official rulebooks; list prices calculated on the rackets in our catalogue (2026–2027 adult padel rackets in euros; pickleball paddles in dollars, US list price).</p>
<h2>Choose padel if…</h2>
<ul><li>you want a real workout: more running and longer rallies;</li><li>you enjoy playing off the walls and spectacular shots;</li><li>you want to find games easily: padel centres are everywhere in Italy and Spain.</li></ul>
<h2>Choose pickleball if…</h2>
<ul><li>you want a sport with less impact on knees and shoulders;</li><li>you play with people of very different ages or levels: the small court and slow ball even things out;</li><li>you want to spend little to start and there is a club nearby.</li></ul>
<h2>How to start</h2>
<p>For padel: <a href="{reg_pd}">the rules explained simply</a>, <a href="{princ_pd}">beginner rackets</a> and the <a href="{sel}">racket finder</a>. For pickleball: <a href="{reg_pb}">the rules</a>, <a href="{princ_pb}">beginner paddles</a> and, if you come from padel, <a href="{guida}">pickleball for padel players</a>. All pickleball paddles are in the <a href="{sez}">pickleball section</a>.</p>''',
              f'''<p><b>Elige el pádel si buscas un deporte más intenso y quieres encontrar pistas y compañeros en todas partes; elige el pickleball si quieres algo más suave para el cuerpo, apto para cualquier edad y más barato para empezar. Los dos se aprenden rápido y mucha gente juega a ambos.</b></p>
<h2>Las diferencias que importan</h2>{t}
<p class="note">Medidas de los reglamentos oficiales; precios de lista calculados sobre las palas de nuestro catálogo (pádel 2026–2027 de adulto, en euros; pickleball en dólares, precio de EE. UU.).</p>
<h2>Elige el pádel si…</h2>
<ul><li>quieres hacer ejercicio de verdad: se corre más y los puntos son más largos;</li><li>te gusta jugar con las paredes y los golpes espectaculares;</li><li>quieres encontrar partidos fácilmente: hay centros de pádel en todas partes.</li></ul>
<h2>Elige el pickleball si…</h2>
<ul><li>buscas un deporte con menos impacto en rodillas y hombros;</li><li>juegas con personas de edades o niveles muy distintos: la pista pequeña y la bola lenta igualan las diferencias;</li><li>quieres gastar poco para empezar y hay un club cerca.</li></ul>
<h2>Cómo empezar</h2>
<p>Para el pádel: <a href="{reg_pd}">las reglas explicadas</a>, las <a href="{princ_pd}">palas para principiantes</a> y el <a href="{sel}">buscador de palas</a>. Para el pickleball: <a href="{reg_pb}">el reglamento</a>, las <a href="{princ_pb}">palas para principiantes</a> y, si vienes del pádel, <a href="{guida}">pickleball para jugadores de pádel</a>. Todas las palas de pickleball están en la <a href="{sez}">sección dedicada</a>.</p>''',
              f'''<p><b>Choisissez le padel si vous voulez un sport plus intense et trouver terrains et partenaires partout ; choisissez le pickleball si vous voulez un sport plus doux pour le corps, adapté à tous les âges et moins cher pour débuter. Les deux s'apprennent vite, et beaucoup jouent aux deux.</b></p>
<h2>Les différences qui comptent</h2>{t}
<p class="note">Mesures issues des règlements officiels ; prix catalogue calculés sur les raquettes de notre catalogue (padel 2026–2027 adulte, en euros ; pickleball en dollars, prix US).</p>
<h2>Choisissez le padel si…</h2>
<ul><li>vous voulez vraiment vous dépenser : on court davantage et les échanges sont plus longs ;</li><li>vous aimez le jeu avec les vitres et les coups spectaculaires ;</li><li>vous voulez trouver des matchs facilement : les centres de padel sont partout.</li></ul>
<h2>Choisissez le pickleball si…</h2>
<ul><li>vous cherchez un sport avec moins d'impact sur les genoux et les épaules ;</li><li>vous jouez avec des personnes d'âges ou de niveaux très différents : le petit terrain et la balle lente nivellent les écarts ;</li><li>vous voulez dépenser peu pour débuter et un club est proche.</li></ul>
<h2>Pour commencer</h2>
<p>Pour le padel : <a href="{reg_pd}">les règles expliquées</a>, les <a href="{princ_pd}">raquettes pour débutants</a> et le <a href="{sel}">sélecteur de raquettes</a>. Pour le pickleball : <a href="{reg_pb}">le règlement</a>, les <a href="{princ_pb}">raquettes pour débutants</a> et, si vous venez du padel, <a href="{guida}">le pickleball pour joueurs de padel</a>. Toutes les raquettes de pickleball sont dans la <a href="{sez}">rubrique dédiée</a>.</p>''')
    qa = [(L("È meglio il padel o il pickleball?", "Is padel or pickleball better?", "¿Es mejor el pádel o el pickleball?", "Vaut-il mieux le padel ou le pickleball ?"),
           L("Dipende da cosa cerchi: il padel è più intenso e diffuso, il pickleball più tranquillo per il fisico e più economico per iniziare.", "It depends: padel is more intense and widespread, pickleball easier on the body and cheaper to start.",
             "Depende: el pádel es más intenso y está más extendido, el pickleball es más suave para el cuerpo y más barato para empezar.", "Ça dépend : le padel est plus intense et répandu, le pickleball plus doux pour le corps et moins cher pour débuter.")),
          (L("Il pickleball è più facile del padel?", "Is pickleball easier than padel?", "¿Es el pickleball más fácil que el pádel?", "Le pickleball est-il plus facile que le padel ?"),
           L("Fisicamente sì: campo più piccolo e palla più lenta. In compenso ha più regole da imparare all'inizio, come la kitchen e la regola dei due rimbalzi.", "Physically yes: smaller court and slower ball. It does have more rules to learn at first, such as the kitchen and the two-bounce rule.",
             "Físicamente sí: pista más pequeña y bola más lenta. A cambio tiene más reglas al principio, como la cocina y la regla de los dos botes.", "Physiquement oui : terrain plus petit et balle plus lente. En revanche, il y a plus de règles au début, comme la cuisine et la règle des deux rebonds."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Padel o pickleball: quale scegliere? Differenze, costi e per chi è", "Padel or pickleball: which should you choose? Differences, costs and who each suits",
               "Pádel o pickleball: ¿cuál elegir? Diferencias, costes y para quién es", "Padel ou pickleball : lequel choisir ? Différences, coûts et pour qui")
    desc = L("Padel o pickleball? Campo, impegno fisico, costi delle racchette (dal nostro catalogo) e dove giocare in Italia, per scegliere lo sport giusto per te.",
             "Padel or pickleball? Court, physical effort, racket costs (from our catalogue) and where to play, to choose the right sport for you.",
             "¿Pádel o pickleball? Pista, esfuerzo físico, coste de las palas (de nuestro catálogo) y dónde jugar, para elegir el deporte adecuado.",
             "Padel ou pickleball ? Terrain, effort physique, coût des raquettes (d'après notre catalogue) et où jouer, pour choisir le bon sport.")
    scrivi_articolo(PS_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Padel o pickleball", "Padel or pickleball", "Pádel o pickleball", "Padel ou pickleball"), corpo + faq_htm, ld_extra=[faq_ld])
    return PS_SLUG, titolo, L("Differenze, costi e per chi è: come scegliere tra padel e pickleball.", "Differences, costs and who each suits: how to choose between padel and pickleball.",
                              "Diferencias, costes y para quién es: cómo elegir entre pádel y pickleball.", "Différences, coûts et pour qui : comment choisir entre padel et pickleball.")


def art_racchette_pro_pickleball(db, fonte, faq, scrivi_articolo, tab):
    import dati_pickleball as DP
    import genera_pickleball as GP
    pro = [p for p in DP.P if p.get("giocatore")]
    per_g = {}
    for p in pro:
        per_g.setdefault(p["giocatore"], []).append(p)
    FO = {"standard": ("standard", "standard", "estándar", "standard"), "larga": ("larga", "widebody", "ancha", "large"),
          "allungata": ("allungata", "elongated", "alargada", "allongée"), "ibrida": ("ibrida", "hybrid", "híbrida", "hybride")}
    li = S.LINGUE.index(S.lang())
    righe = []
    for g, ps in per_g.items():
        for p in sorted(ps, key=lambda p: -(p.get("prezzo_usd") or 0)):
            righe.append((e(g), f'<a href="{P("pickleball", p["slug"])}">{e(GP.titolo(p))}</a>', FO.get(p.get("forma"), ("–",) * 4)[li],
                          f'{p["spessore_mm"]} mm' if p.get("spessore_mm") else "–", e(GP.g(p["faccia"])) if p.get("faccia") else "–", _usd(p["prezzo_usd"]) if p.get("prezzo_usd") else "–"))
    t = tab([L("Giocatore", "Player", "Jugador", "Joueur"), L("Racchetta", "Paddle", "Pala", "Raquette"), L("Forma", "Shape", "Forma", "Forme"),
             L("Spessore", "Thickness", "Grosor", "Épaisseur"), L("Faccia", "Face", "Cara", "Tamis"), L("Listino USA", "US list price", "Precio EE. UU.", "Prix US")], righe)
    sez, princ, scelta = P("pickleball"), P("articoli", "racchette-pickleball-principianti"), P("articoli", PS_SLUG)
    nomi = ", ".join(per_g)
    corpo = L(f'''<p><b>Nel nostro catalogo ci sono {len(pro)} racchette da pickleball firmate da giocatori: {nomi}. Ben Johns gioca con le JOOLA della serie Pro V (Perseus e Hyperion), disponibili in spessore 14 e 16 mm; per chi inizia esiste anche la sua versione più economica, la Hyperion CAS 16.</b></p>
<h2>Giocatori e racchette</h2>{t}
<p class="note">Abbinamenti dichiarati dai marchi; i professionisti cambiano spesso modello o versione durante la stagione. Prezzi di listino USA in dollari.</p>
<h2>Conviene comprare la racchetta di un professionista?</h2>
<p>Solo se hai già un buon livello. Le versioni Pro V costano intorno ai 300 $ di listino e sono pensate per chi ha un colpo pulito e regolare. Le versioni "CFS" e "CAS" della stessa linea usano la stessa forma con materiali più semplici e costano meno: sono un buon compromesso. Se inizi, guarda le <a href="{princ}">racchette da pickleball per principianti</a>; se devi ancora decidere tra i due sport, leggi <a href="{scelta}">padel o pickleball: quale scegliere</a>.</p>
<p>Tutte le {len(DP.P)} racchette con i dati completi sono nella <a href="{sez}">sezione pickleball</a>.</p>''',
              f'''<p><b>Our catalogue has {len(pro)} pickleball paddles signed by players: {nomi}. Ben Johns plays with JOOLA's Pro V series (Perseus and Hyperion), available in 14 and 16 mm; for beginners there is also his more affordable version, the Hyperion CAS 16.</b></p>
<h2>Players and paddles</h2>{t}
<p class="note">Pairings stated by the brands; pros often change model or version during the season. US list prices in dollars.</p>
<h2>Is a pro's paddle worth buying?</h2>
<p>Only if you already have a good level. Pro V versions list at around $300 and are designed for players with a clean, consistent stroke. The "CFS" and "CAS" versions of the same line use the same shape with simpler materials and cost less: a good compromise. If you are starting out, see <a href="{princ}">pickleball paddles for beginners</a>; if you are still choosing between the two sports, read <a href="{scelta}">padel or pickleball: which to choose</a>.</p>
<p>All {len(DP.P)} paddles with full data are in the <a href="{sez}">pickleball section</a>.</p>''',
              f'''<p><b>En nuestro catálogo hay {len(pro)} palas de pickleball firmadas por jugadores: {nomi}. Ben Johns juega con las JOOLA de la serie Pro V (Perseus e Hyperion), disponibles en 14 y 16 mm; para empezar existe también su versión más económica, la Hyperion CAS 16.</b></p>
<h2>Jugadores y palas</h2>{t}
<p class="note">Combinaciones declaradas por las marcas; los profesionales cambian a menudo de modelo o versión durante la temporada. Precios de lista de EE. UU. en dólares.</p>
<h2>¿Merece la pena la pala de un profesional?</h2>
<p>Solo si ya tienes buen nivel. Las versiones Pro V cuestan unos 300 $ de precio de lista y están pensadas para quien tiene un golpe limpio y regular. Las versiones "CFS" y "CAS" de la misma línea usan la misma forma con materiales más sencillos y cuestan menos: un buen término medio. Si empiezas, mira las <a href="{princ}">palas de pickleball para principiantes</a>; si aún dudas entre los dos deportes, lee <a href="{scelta}">pádel o pickleball: cuál elegir</a>.</p>
<p>Las {len(DP.P)} palas con todos los datos están en la <a href="{sez}">sección de pickleball</a>.</p>''',
              f'''<p><b>Notre catalogue compte {len(pro)} raquettes de pickleball signées par des joueurs : {nomi}. Ben Johns joue avec les JOOLA de la série Pro V (Perseus et Hyperion), disponibles en 14 et 16 mm ; pour débuter, il existe aussi sa version plus abordable, l'Hyperion CAS 16.</b></p>
<h2>Joueurs et raquettes</h2>{t}
<p class="note">Associations déclarées par les marques ; les pros changent souvent de modèle ou de version pendant la saison. Prix catalogue US en dollars.</p>
<h2>La raquette d'un pro vaut-elle le coup ?</h2>
<p>Seulement si vous avez déjà un bon niveau. Les versions Pro V coûtent environ 300 $ et sont pensées pour les joueurs au geste propre et régulier. Les versions « CFS » et « CAS » de la même gamme reprennent la même forme avec des matériaux plus simples et coûtent moins cher : un bon compromis. Si vous débutez, voyez les <a href="{princ}">raquettes de pickleball pour débutants</a> ; si vous hésitez encore entre les deux sports, lisez <a href="{scelta}">padel ou pickleball : lequel choisir</a>.</p>
<p>Les {len(DP.P)} raquettes avec toutes les données sont dans la <a href="{sez}">rubrique pickleball</a>.</p>''')
    qa = [(L("Che racchetta usa Ben Johns?", "Which paddle does Ben Johns use?", "¿Qué pala usa Ben Johns?", "Quelle raquette utilise Ben Johns ?"),
           L("Le JOOLA della serie Pro V: Perseus e Hyperion, in spessore 14 o 16 mm (listino USA 299,95 $).", "JOOLA's Pro V series: Perseus and Hyperion, in 14 or 16 mm (US list price $299.95).",
             "Las JOOLA de la serie Pro V: Perseus e Hyperion, de 14 o 16 mm (precio en EE. UU. 299,95 $).", "Les JOOLA de la série Pro V : Perseus et Hyperion, en 14 ou 16 mm (prix US 299,95 $).")),
          (L("Qual è la versione economica della racchetta di Ben Johns?", "What is the affordable version of Ben Johns' paddle?", "¿Cuál es la versión económica de la pala de Ben Johns?", "Quelle est la version abordable de la raquette de Ben Johns ?"),
           L("La JOOLA Hyperion CAS 16, con la stessa forma allungata e un listino USA di 99,95 $.", "The JOOLA Hyperion CAS 16, with the same elongated shape and a US list price of $99.95.",
             "La JOOLA Hyperion CAS 16, con la misma forma alargada y un precio en EE. UU. de 99,95 $.", "La JOOLA Hyperion CAS 16, même forme allongée, prix US 99,95 $."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Le racchette dei giocatori di pickleball: Ben Johns e gli altri professionisti", "Pro pickleball players' paddles: Ben Johns and the other pros",
               "Las palas de los jugadores de pickleball: Ben Johns y otros profesionales", "Les raquettes des joueurs de pickleball : Ben Johns et les autres pros")
    desc = L(f"Che racchetta usano Ben Johns e gli altri giocatori di pickleball: {len(pro)} modelli firmati con forma, spessore, materiali e prezzo, e le alternative più economiche.",
             f"Which paddles Ben Johns and other pickleball pros use: {len(pro)} signature models with shape, thickness, materials and price, plus cheaper alternatives.",
             f"Qué palas usan Ben Johns y otros jugadores de pickleball: {len(pro)} modelos firmados con forma, grosor, materiales y precio, y alternativas más baratas.",
             f"Quelles raquettes utilisent Ben Johns et les autres pros du pickleball : {len(pro)} modèles signés avec forme, épaisseur, matériaux et prix, et des alternatives moins chères.")
    scrivi_articolo(PG_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Racchette dei pro di pickleball", "Pro pickleball paddles", "Palas de los pros de pickleball", "Raquettes des pros de pickleball"),
                    corpo + faq_htm, ld_extra=[faq_ld])
    return PG_SLUG, titolo, L("Ben Johns e gli altri: le racchette firmate dei giocatori di pickleball.", "Ben Johns and the others: pro pickleball signature paddles.",
                              "Ben Johns y los demás: las palas firmadas de los jugadores de pickleball.", "Ben Johns et les autres : les raquettes signées des pros du pickleball.")
