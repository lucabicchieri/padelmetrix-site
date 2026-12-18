"""Articolo: quale HEAD scegliere, le famiglie spiegate (dicembre 2026). Importato da genera_articoli."""
import json
from pathlib import Path

import sito as S
from sito import L, P

HF_SLUG = "quale-head-scegliere-famiglie-racchette"
S.SLUG[HF_SLUG] = ("which-head-padel-racket-families-explained", "que-pala-head-elegir-familias")
S.SLUG_FR[HF_SLUG] = "quelle-raquette-head-choisir-familles"

FH = {
    "pm": ("Padel Market, guida alle racchette Head", "https://padelmarket.com/es-gb/blogs/blog/head-padel-rackets"),
    "hd": ("HEAD, racchette da padel da torneo", "https://www.head.com/en_CY/shop-padel/racquets/tournament"),
    "pu": ("Padel USA, racchette Head", "https://padelusa.com/products/head-delta-pro-padel-racket"),
}

ROOT = Path(__file__).resolve().parent.parent
# famiglia -> prefisso slug
FAM = [("coello", "head-coello-"), ("extreme", "head-extreme-"), ("speed", "head-speed-"), ("radical", "head-radical-"), ("gravity", "head-gravity-")]


def _modelli():
    """Ultima versione 2026/2027 di ogni modello HEAD per famiglia, junior esclusi."""
    tutti = [json.loads(f.read_text(encoding="utf-8")) for f in (ROOT / "data" / "racchette").glob("head-*.json")]
    out = {}
    for fam, pre in FAM:
        sc = [d for d in tutti if d["slug"].startswith(pre) and d.get("anno", 0) >= 2026 and "junior" not in d["slug"]
              and d.get("categoria") != "junior"]
        base = {}
        for d in sc:
            k = d["slug"].rsplit("-", 1)[0]
            if k not in base or d["anno"] > base[k]["anno"]:
                base[k] = d
        ordine = {"pro-x": 0, "pro": 1, "one-x": 2, "one": 3, "motion": 4, "team": 5, "team-light": 6, "evo": 7, "vibe": 8}
        out[fam] = sorted(base.values(), key=lambda d: ordine.get(d["slug"][len(pre):].rsplit("-", 1)[0], 9))
    return out


def art_head_famiglie(db, fonte, faq, scrivi_articolo, tab):
    f = {k: fonte(u, n) for k, (n, u) in FH.items()}
    M = _modelli()
    marca, sel, conf = P("marche", "head"), P("selettore"), P("confronta")
    coll = P("articoli", "collezione-head-2027")
    coello = P("articoli", "arturo-coello-chi-e-e-che-racchetta-usa")
    forme = P("guide", "forma-racchetta-padel") if "forma-racchetta-padel" in S.SLUG else None

    def nome(d):
        return d["pagina"]["titolo"].replace("HEAD ", "").replace("Head ", "")

    def tabella(fam):
        righe = []
        for d in M[fam]:
            righe.append([f'<a href="{P("racchette", d["slug"])}">{nome(d)}</a>', S.FORMA(d.get("forma")) or "–",
                          d.get("peso") or L("n.d.", "n/a", "n.d.", "n.c."), S.LIVN(d.get("livello")) or "–"])
        return tab([L("Modello", "Model", "Modelo", "Modèle"), L("Forma", "Shape", "Forma", "Forme"),
                    L("Peso", "Weight", "Peso", "Poids"), L("Livello", "Level", "Nivel", "Niveau")], righe)

    n = {k: len(v) for k, v in M.items()}
    tot = sum(n.values())
    sintesi = tab([L("Famiglia", "Family", "Familia", "Famille"), L("Forma", "Shape", "Forma", "Forme"), L("Per chi", "Who it's for", "Para quién", "Pour qui"),
                   L("Modelli nel database", "Models in our database", "Modelos en la base de datos", "Modèles dans la base")],
                  [["Coello", L("Diamante", "Diamond", "Diamante", "Diamant"), L("Chi chiude i punti con smash e bandeja potenti", "Finishers who end points with big smashes", "Quien cierra los puntos con remates potentes", "Ceux qui finissent les points au smash"), n["coello"]],
                   ["Extreme", L("Diamante", "Diamond", "Diamante", "Diamant"), L("Attaccanti che cercano potenza e un po' di tolleranza in più", "Attackers who want power with a bit more forgiveness", "Atacantes que buscan potencia con algo más de tolerancia", "Attaquants qui veulent de la puissance avec un peu plus de tolérance"), n["extreme"]],
                   ["Speed", L("Goccia", "Teardrop", "Lágrima", "Goutte d'eau"), L("Giocatori completi: attacco e difesa, gioco veloce", "All-round players: attack and defence, fast play", "Jugadores completos: ataque y defensa, juego rápido", "Joueurs complets : attaque et défense, jeu rapide"), n["speed"]],
                   ["Radical", L("Goccia", "Teardrop", "Lágrima", "Goutte d'eau"), L("Chi costruisce il punto con precisione e piazzamento", "Players who build points with precision and placement", "Quien construye el punto con precisión y colocación", "Ceux qui construisent le point avec précision et placement"), n["radical"]],
                   ["Gravity", L("Rotonda", "Round", "Redonda", "Ronde"), L("Controllo e comfort, anche per chi arriva dal tennis", "Control and comfort, also for players coming from tennis", "Control y comodidad, también para quien viene del tenis", "Contrôle et confort, aussi pour qui vient du tennis"), n["gravity"]]])

    forme_it = f' (se non sei sicuro della forma, parti dalla <a href="{forme}">guida alle forme</a>)' if forme else ""
    forme_en = f' (if you are unsure about shape, start with the <a href="{forme}">shape guide</a>)' if forme else ""
    forme_es = f' (si no tienes clara la forma, empieza por la <a href="{forme}">guía de formas</a>)' if forme else ""
    forme_fr = f' (si vous hésitez sur la forme, commencez par le <a href="{forme}">guide des formes</a>)' if forme else ""

    corpo = L(f'''<p><b>HEAD divide le sue racchette da padel da torneo in cinque famiglie: Coello, Extreme, Speed, Radical e Gravity. Coello ed Extreme sono diamanti per l'attacco, Speed e Radical sono gocce per il gioco completo, Gravity è rotonda per il controllo. Dentro ogni famiglia, di norma, i modelli Pro sono per avanzati, Motion per intermedi-avanzati, Team ed Evo per chi inizia o vuole più comfort.</b></p>
<p>Lo conferma anche il sito di HEAD, che organizza il catalogo da torneo proprio in queste famiglie ({f["hd"]}), e le guide dei rivenditori, che aggiungono le linee amatoriali One ed Evo ({f["pm"]}). Nel database di PadelMetrix ci sono {tot} modelli HEAD 2026–2027 di queste cinque famiglie, junior esclusi.</p>
<h2>Le cinque famiglie HEAD in una tabella</h2>{sintesi}
<p>La regola più utile: scegli prima la forma in base al tuo livello{forme_it}, poi la famiglia. Un principiante si trova meglio con una Gravity rotonda che con una Extreme a diamante, per quanto bella sia ({f["pm"]}).</p>
<h2>Coello: la famiglia di Arturo Coello</h2>
<p>La linea Coello porta il nome di Arturo Coello, uno dei giocatori più forti del circuito, e ne riprende il gioco: diamanti con bilanciamento alto, pensati per chiudere il punto. La Coello Pro è la versione che usa lui (leggi <a href="{coello}">chi è Arturo Coello e che racchetta usa</a>); Motion e Team sono più leggere e tolleranti, Vibe è la porta d'ingresso a goccia.</p>{tabella("coello")}
<h2>Extreme: potenza con più margine</h2>
<p>Extreme è l'altra famiglia a diamante, con la stessa vocazione all'attacco ma una gamma più ampia di pesi. Le guide dei rivenditori la indicano, insieme alla Coello Pro, come la scelta HEAD per la massima potenza ({f["pu"]}). La Extreme Motion è la racchetta della spagnola Paula Josemaría ({f["pu"]}). Fa eccezione la Extreme EVO, rotonda e pensata per chi cerca comfort.</p>{tabella("extreme")}
<h2>Speed: la goccia veloce e polivalente</h2>
<p>Speed è la famiglia più versatile: forma a goccia, bilanciamento medio, buona maneggevolezza. Va bene a chi attacca e difende senza un ruolo fisso. La Pro X 2027 ha la superficie in carbonio 12K, la Pro in carbonio ibrido; Motion e Team abbassano rigidità e prezzo.</p>{tabella("speed")}
<h2>Radical: precisione e piazzamento</h2>
<p>Radical è la goccia "di testa": privilegia controllo e precisione rispetto alla potenza pura, ed è pensata per chi costruisce il punto con pazienza invece di chiuderlo subito ({f["pm"]}). La Team Light, più leggera e di forma rotonda, è adatta anche a chi inizia.</p>{tabella("radical")}
<h2>Gravity: la rotonda del controllo</h2>
<p>Gravity è la famiglia rotonda di HEAD: bilanciamento basso, punto dolce ampio, sensazione morbida grazie alla Control Foam. È la scelta naturale per chi cerca controllo, per chi viene dal tennis e per chi vuole proteggere il braccio. Pro e Pro X per avanzati, Motion e Team per intermedi, Evo per chi inizia.</p>{tabella("gravity")}
<h2>Quale HEAD scegliere in base al livello</h2>
<ul>
<li><b>Principiante:</b> Gravity Evo, Speed Evo, Coello Vibe o Radical Team Light. Rotonde o gocce, leggere e con gomma morbida.</li>
<li><b>Intermedio:</b> i modelli Motion e Team della famiglia che ti somiglia di più: Gravity se cerchi controllo, Speed se vuoi un po' di tutto, Extreme o Coello Team se ami attaccare.</li>
<li><b>Avanzato:</b> le versioni Pro e Pro X. Coello Pro ed Extreme Pro per la potenza, Speed Pro per il gioco completo, Radical Pro e Gravity Pro per il controllo.</li>
</ul>
<p>Per le novità dell'ultima collezione leggi l'articolo sulla <a href="{coll}">collezione HEAD 2027</a>. Se vuoi un confronto con altri marchi, apri la <a href="{marca}">pagina di tutte le HEAD</a>, mettile a confronto nel <a href="{conf}">confronto racchette</a> o fai il <a href="{sel}">quiz</a>.</p>
<p class="note">Fonti: {f["hd"]}; {f["pm"]}; {f["pu"]}. Forme, pesi e livelli dei modelli vengono dalle schede del database PadelMetrix, che citano le fonti modello per modello.</p>''',
              f'''<p><b>HEAD splits its tournament padel rackets into five families: Coello, Extreme, Speed, Radical and Gravity. Coello and Extreme are diamonds for attack, Speed and Radical are teardrops for all-round play, Gravity is round for control. Within each family, Pro models are usually for advanced players, Motion for intermediate-to-advanced, Team and Evo for beginners or anyone wanting more comfort.</b></p>
<p>HEAD's own site organises its tournament range in exactly these families ({f["hd"]}), and retailer guides add the recreational One and Evo lines ({f["pm"]}). The PadelMetrix database holds {tot} HEAD 2026–2027 models from these five families, juniors excluded.</p>
<h2>The five HEAD families in one table</h2>{sintesi}
<p>The most useful rule: choose the shape for your level first{forme_en}, then the family. A beginner gets far more from a round Gravity than from a diamond Extreme, however good the latter looks ({f["pm"]}).</p>
<h2>Coello: Arturo Coello's family</h2>
<p>The Coello line carries the name of Arturo Coello, one of the strongest players on the tour, and mirrors his game: high-balance diamonds built to finish points. The Coello Pro is the one he uses (read <a href="{coello}">who Arturo Coello is and which racket he uses</a>); Motion and Team are lighter and more forgiving, and Vibe is the teardrop entry model.</p>{tabella("coello")}
<h2>Extreme: power with more margin</h2>
<p>Extreme is HEAD's other diamond family, with the same attacking purpose but a wider range of weights. Retailer guides list it, alongside the Coello Pro, as HEAD's choice for maximum power ({f["pu"]}). The Extreme Motion is the racket of Spain's Paula Josemaría ({f["pu"]}). The exception is the Extreme EVO, a round model built for comfort.</p>{tabella("extreme")}
<h2>Speed: the fast, all-round teardrop</h2>
<p>Speed is the most versatile family: teardrop shape, medium balance, good manoeuvrability. It suits players who attack and defend without a fixed role. The 2027 Pro X has a 12K carbon face and the Pro a hybrid carbon one; Motion and Team lower stiffness and price.</p>{tabella("speed")}
<h2>Radical: precision and placement</h2>
<p>Radical is the "thinking" teardrop: it favours control and precision over raw power and is built for players who construct the point patiently rather than ending it early ({f["pm"]}). The lighter, round Team Light also suits beginners.</p>{tabella("radical")}
<h2>Gravity: the round control family</h2>
<p>Gravity is HEAD's round family: low balance, a large sweet spot and a soft feel thanks to Control Foam. It is the natural choice for control, for players coming from tennis and for anyone protecting their arm. Pro and Pro X for advanced players, Motion and Team for intermediates, Evo for beginners.</p>{tabella("gravity")}
<h2>Which HEAD to choose by level</h2>
<ul>
<li><b>Beginner:</b> Gravity Evo, Speed Evo, Coello Vibe or Radical Team Light. Round or teardrop, light, with soft rubber.</li>
<li><b>Intermediate:</b> the Motion and Team models of the family that fits you best: Gravity for control, Speed for a bit of everything, Extreme or Coello Team if you love to attack.</li>
<li><b>Advanced:</b> the Pro and Pro X versions. Coello Pro and Extreme Pro for power, Speed Pro for all-round play, Radical Pro and Gravity Pro for control.</li>
</ul>
<p>For the latest range, read the article on the <a href="{coll}">HEAD 2027 collection</a>. To compare with other brands, open the <a href="{marca}">page with all HEAD rackets</a>, put them side by side in the <a href="{conf}">racket comparison</a> or take the <a href="{sel}">quiz</a>.</p>
<p class="note">Sources: {f["hd"]}; {f["pm"]}; {f["pu"]}. Shapes, weights and levels come from the PadelMetrix database pages, which cite their sources model by model.</p>''',
              f'''<p><b>HEAD divide sus palas de pádel de competición en cinco familias: Coello, Extreme, Speed, Radical y Gravity. Coello y Extreme son diamantes para el ataque, Speed y Radical son lágrimas para el juego completo, Gravity es redonda para el control. Dentro de cada familia, por lo general, los modelos Pro son para avanzados, Motion para intermedios-avanzados, Team y Evo para quien empieza o busca más comodidad.</b></p>
<p>La propia web de HEAD organiza su catálogo de competición en estas familias ({f["hd"]}), y las guías de las tiendas añaden las líneas recreativas One y Evo ({f["pm"]}). La base de datos de PadelMetrix tiene {tot} modelos HEAD 2026–2027 de estas cinco familias, sin contar las junior.</p>
<h2>Las cinco familias HEAD en una tabla</h2>{sintesi}
<p>La regla más útil: elige primero la forma según tu nivel{forme_es} y después la familia. Un principiante saca mucho más de una Gravity redonda que de una Extreme diamante, por bonita que sea ({f["pm"]}).</p>
<h2>Coello: la familia de Arturo Coello</h2>
<p>La línea Coello lleva el nombre de Arturo Coello, uno de los jugadores más fuertes del circuito, y refleja su juego: diamantes de balance alto pensados para cerrar el punto. La Coello Pro es la que usa él (lee <a href="{coello}">quién es Arturo Coello y qué pala usa</a>); Motion y Team son más ligeras y tolerantes, y Vibe es la puerta de entrada en forma de lágrima.</p>{tabella("coello")}
<h2>Extreme: potencia con más margen</h2>
<p>Extreme es la otra familia diamante de HEAD, con la misma vocación de ataque pero una gama más amplia de pesos. Las guías de las tiendas la señalan, junto a la Coello Pro, como la opción HEAD para la máxima potencia ({f["pu"]}). La Extreme Motion es la pala de la española Paula Josemaría ({f["pu"]}). La excepción es la Extreme EVO, redonda y pensada para la comodidad.</p>{tabella("extreme")}
<h2>Speed: la lágrima rápida y polivalente</h2>
<p>Speed es la familia más versátil: forma de lágrima, balance medio y buena manejabilidad. Va bien a quien ataca y defiende sin un papel fijo. La Pro X 2027 tiene cara de carbono 12K y la Pro de carbono híbrido; Motion y Team bajan rigidez y precio.</p>{tabella("speed")}
<h2>Radical: precisión y colocación</h2>
<p>Radical es la lágrima "de cabeza": prioriza el control y la precisión sobre la potencia pura y está pensada para quien construye el punto con paciencia en lugar de cerrarlo enseguida ({f["pm"]}). La Team Light, más ligera y de forma redonda, sirve también para quien empieza.</p>{tabella("radical")}
<h2>Gravity: la redonda del control</h2>
<p>Gravity es la familia redonda de HEAD: balance bajo, punto dulce amplio y tacto blando gracias a la Control Foam. Es la elección natural para el control, para quien viene del tenis y para quien quiere cuidar el brazo. Pro y Pro X para avanzados, Motion y Team para intermedios, Evo para quien empieza.</p>{tabella("gravity")}
<h2>Qué HEAD elegir según tu nivel</h2>
<ul>
<li><b>Principiante:</b> Gravity Evo, Speed Evo, Coello Vibe o Radical Team Light. Redondas o lágrima, ligeras y con goma blanda.</li>
<li><b>Intermedio:</b> los modelos Motion y Team de la familia que más se te parezca: Gravity para el control, Speed para un poco de todo, Extreme o Coello Team si te gusta atacar.</li>
<li><b>Avanzado:</b> las versiones Pro y Pro X. Coello Pro y Extreme Pro para la potencia, Speed Pro para el juego completo, Radical Pro y Gravity Pro para el control.</li>
</ul>
<p>Para las novedades de la última colección lee el artículo sobre la <a href="{coll}">colección HEAD 2027</a>. Para compararlas con otras marcas, abre la <a href="{marca}">página de todas las HEAD</a>, ponlas una al lado de otra en el <a href="{conf}">comparador</a> o haz el <a href="{sel}">test</a>.</p>
<p class="note">Fuentes: {f["hd"]}; {f["pm"]}; {f["pu"]}. Formas, pesos y niveles proceden de las fichas de la base de datos de PadelMetrix, que citan sus fuentes modelo a modelo.</p>''',
              f'''<p><b>HEAD répartit ses raquettes de padel de compétition en cinq familles : Coello, Extreme, Speed, Radical et Gravity. Coello et Extreme sont des diamants pour l'attaque, Speed et Radical des gouttes d'eau pour le jeu complet, Gravity est ronde pour le contrôle. Dans chaque famille, les modèles Pro visent en général les joueurs confirmés, Motion les intermédiaires-confirmés, Team et Evo les débutants ou ceux qui veulent plus de confort.</b></p>
<p>Le site de HEAD organise lui-même sa gamme de compétition selon ces familles ({f["hd"]}), et les guides des revendeurs ajoutent les lignes loisir One et Evo ({f["pm"]}). La base PadelMetrix compte {tot} modèles HEAD 2026–2027 de ces cinq familles, hors juniors.</p>
<h2>Les cinq familles HEAD en un tableau</h2>{sintesi}
<p>La règle la plus utile : choisissez d'abord la forme selon votre niveau{forme_fr}, puis la famille. Un débutant tirera bien plus d'une Gravity ronde que d'une Extreme diamant, aussi belle soit-elle ({f["pm"]}).</p>
<h2>Coello : la famille d'Arturo Coello</h2>
<p>La ligne Coello porte le nom d'Arturo Coello, l'un des meilleurs joueurs du circuit, et reflète son jeu : des diamants à équilibre haut, conçus pour conclure le point. La Coello Pro est celle qu'il utilise (lisez <a href="{coello}">qui est Arturo Coello et quelle raquette il utilise</a>) ; Motion et Team sont plus légères et tolérantes, et Vibe est le modèle d'entrée en goutte d'eau.</p>{tabella("coello")}
<h2>Extreme : la puissance avec plus de marge</h2>
<p>Extreme est l'autre famille diamant de HEAD, avec la même vocation offensive mais une gamme de poids plus large. Les guides des revendeurs la citent, avec la Coello Pro, comme le choix HEAD pour la puissance maximale ({f["pu"]}). L'Extreme Motion est la raquette de l'Espagnole Paula Josemaría ({f["pu"]}). Seule exception, l'Extreme EVO, ronde et pensée pour le confort.</p>{tabella("extreme")}
<h2>Speed : la goutte d'eau rapide et polyvalente</h2>
<p>Speed est la famille la plus polyvalente : forme goutte d'eau, équilibre moyen, bonne maniabilité. Elle convient à ceux qui attaquent et défendent sans rôle fixe. La Pro X 2027 a une face en carbone 12K et la Pro en carbone hybride ; Motion et Team baissent la rigidité et le prix.</p>{tabella("speed")}
<h2>Radical : précision et placement</h2>
<p>Radical est la goutte d'eau « cérébrale » : elle privilégie le contrôle et la précision plutôt que la puissance pure, pour ceux qui construisent le point avec patience au lieu de le conclure vite ({f["pm"]}). La Team Light, plus légère et de forme ronde, convient aussi aux débutants.</p>{tabella("radical")}
<h2>Gravity : la ronde du contrôle</h2>
<p>Gravity est la famille ronde de HEAD : équilibre bas, grand sweet spot et toucher souple grâce à la Control Foam. C'est le choix naturel pour le contrôle, pour ceux qui viennent du tennis et pour qui veut ménager son bras. Pro et Pro X pour les confirmés, Motion et Team pour les intermédiaires, Evo pour les débutants.</p>{tabella("gravity")}
<h2>Quelle HEAD choisir selon son niveau</h2>
<ul>
<li><b>Débutant :</b> Gravity Evo, Speed Evo, Coello Vibe ou Radical Team Light. Rondes ou en goutte d'eau, légères, avec une gomme souple.</li>
<li><b>Intermédiaire :</b> les modèles Motion et Team de la famille qui vous ressemble le plus : Gravity pour le contrôle, Speed pour un peu de tout, Extreme ou Coello Team si vous aimez attaquer.</li>
<li><b>Confirmé :</b> les versions Pro et Pro X. Coello Pro et Extreme Pro pour la puissance, Speed Pro pour le jeu complet, Radical Pro et Gravity Pro pour le contrôle.</li>
</ul>
<p>Pour les nouveautés de la dernière collection, lisez l'article sur la <a href="{coll}">collection HEAD 2027</a>. Pour comparer avec d'autres marques, ouvrez la <a href="{marca}">page de toutes les HEAD</a>, mettez-les côte à côte dans le <a href="{conf}">comparateur</a> ou faites le <a href="{sel}">quiz</a>.</p>
<p class="note">Sources : {f["hd"]} ; {f["pm"]} ; {f["pu"]}. Formes, poids et niveaux proviennent des fiches de la base PadelMetrix, qui citent leurs sources modèle par modèle.</p>''')

    qa = [(L("Quali sono le famiglie di racchette HEAD?", "What are the HEAD racket families?", "¿Cuáles son las familias de palas HEAD?", "Quelles sont les familles de raquettes HEAD ?"),
           L("Le racchette da torneo HEAD sono divise in cinque famiglie: Coello ed Extreme (diamante, attacco), Speed e Radical (goccia, gioco completo e controllo) e Gravity (rotonda, controllo).",
             "HEAD tournament rackets come in five families: Coello and Extreme (diamond, attack), Speed and Radical (teardrop, all-round and control) and Gravity (round, control).",
             "Las palas de competición HEAD se dividen en cinco familias: Coello y Extreme (diamante, ataque), Speed y Radical (lágrima, juego completo y control) y Gravity (redonda, control).",
             "Les raquettes de compétition HEAD forment cinq familles : Coello et Extreme (diamant, attaque), Speed et Radical (goutte d'eau, jeu complet et contrôle) et Gravity (ronde, contrôle).")),
          (L("Che differenza c'è tra Pro, Motion e Team?", "What is the difference between Pro, Motion and Team?", "¿Qué diferencia hay entre Pro, Motion y Team?", "Quelle différence entre Pro, Motion et Team ?"),
           L("Pro è la versione più rigida e per giocatori avanzati, Motion è per intermedi e avanzati, Team è più tollerante e costa meno. Evo e Vibe sono i modelli per chi inizia.",
             "Pro is the stiffest version for advanced players, Motion is for intermediate and advanced players, Team is more forgiving and cheaper. Evo and Vibe are the beginner models.",
             "Pro es la versión más rígida y para jugadores avanzados, Motion es para intermedios y avanzados, Team es más tolerante y más barata. Evo y Vibe son los modelos para empezar.",
             "Pro est la version la plus rigide, pour joueurs confirmés, Motion vise les intermédiaires et confirmés, Team est plus tolérante et moins chère. Evo et Vibe sont les modèles pour débuter.")),
          (L("Qual è la racchetta HEAD più potente?", "Which HEAD racket is the most powerful?", "¿Cuál es la pala HEAD más potente?", "Quelle est la raquette HEAD la plus puissante ?"),
           L("Le più potenti sono i diamanti avanzati: Coello Pro, Extreme Pro ed Extreme One X.", "The most powerful are the advanced diamonds: Coello Pro, Extreme Pro and Extreme One X.",
             "Las más potentes son los diamantes avanzados: Coello Pro, Extreme Pro y Extreme One X.", "Les plus puissantes sont les diamants pour confirmés : Coello Pro, Extreme Pro et Extreme One X.")),
          (L("Quale HEAD per un principiante?", "Which HEAD for a beginner?", "¿Qué HEAD para un principiante?", "Quelle HEAD pour un débutant ?"),
           L("Una rotonda o una goccia leggera: Gravity Evo, Speed Evo, Coello Vibe o Radical Team Light.", "A round or light teardrop model: Gravity Evo, Speed Evo, Coello Vibe or Radical Team Light.",
             "Una redonda o una lágrima ligera: Gravity Evo, Speed Evo, Coello Vibe o Radical Team Light.", "Une ronde ou une goutte d'eau légère : Gravity Evo, Speed Evo, Coello Vibe ou Radical Team Light."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Quale HEAD scegliere: Coello, Extreme, Speed, Radical e Gravity spiegate",
               "Which HEAD padel racket? Coello, Extreme, Speed, Radical and Gravity explained",
               "Qué pala HEAD elegir: Coello, Extreme, Speed, Radical y Gravity explicadas",
               "Quelle raquette HEAD choisir : Coello, Extreme, Speed, Radical et Gravity expliquées")
    desc = L("Le 5 famiglie di racchette da padel HEAD spiegate: forma, livello e per chi è ogni modello, con tabelle dal database PadelMetrix.",
             "The 5 HEAD padel racket families explained: shape, level and who each model suits, with tables from the PadelMetrix database.",
             "Las 5 familias de palas de pádel HEAD explicadas: forma, nivel y para quién es cada modelo, con tablas de la base de datos de PadelMetrix.",
             "Les 5 familles de raquettes de padel HEAD expliquées : forme, niveau et public de chaque modèle, avec les tableaux de la base PadelMetrix.")
    scrivi_articolo(HF_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Quale HEAD scegliere", "Which HEAD to choose", "Qué HEAD elegir", "Quelle HEAD choisir"), corpo + faq_htm, ld_extra=[faq_ld])
    return HF_SLUG, titolo, L("Le 5 famiglie HEAD spiegate e quale scegliere in base al livello.", "The 5 HEAD families explained and which to choose for your level.",
                              "Las 5 familias HEAD explicadas y cuál elegir según tu nivel.", "Les 5 familles HEAD expliquées et laquelle choisir selon votre niveau.")
