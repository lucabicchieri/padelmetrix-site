"""Guida "racchette per chi gioca a sinistra" (26 dicembre 2026).

Le tabelle sono calcolate a ogni generazione dal database: solo modelli 2026-2027 con un punteggio esterno pubblicato
(tipo "combinato"), un modello per pagina, ordinati con INDICE = 50% potenza + 30% controllo + 20% sweet spot.
"""
import punteggio as PU
import sito as S
from sito import L, P, FORMA, LIVN, e, url_r

SLUG = "racchette-padel-giocatore-sinistra"
PESI = (.5, .3, .2)
_T = {}


def _voci(n):
    if not _T:
        _T.update(PU.tutti())
    return _T[n["slug"]]["voci"]


def indice(n):
    v = _voci(n)
    return PESI[0] * v[0] + PESI[1] * v[1] + PESI[2] * v[4]


def _candidate(db):
    if not _T:
        _T.update(PU.tutti())
    return [n for n in db if n["categoria"] != "junior" and int(n["anno"]) >= 2026 and not S.assorbita(n["slug"])
            and n["forma"] and n["livello"] and _T.get(n["slug"], {}).get("tipo") == "combinato"]


def gruppi(db, quanti=8):
    """(equilibrio, attacco, facili): tre selezioni senza doppioni."""
    c = _candidate(db)
    usate = set()

    def prendi(cond):
        x = sorted([n for n in c if n["slug"] not in usate and cond(n, _voci(n))], key=lambda n: (-indice(n), n["slug"]))[:quanti]
        usate.update(n["slug"] for n in x)
        return x
    eq = prendi(lambda n, v: n["livello"] in ("intermedio", "intermedio-avanzato") and v[0] >= 8.5 and v[1] >= 8.5 and v[4] >= 8)
    at = prendi(lambda n, v: n["livello"] in ("avanzato", "professionale") and n["stile"] == "offensivo" and v[0] >= 9)
    fa = prendi(lambda n, v: n["livello"] in ("intermedio", "intermedio-avanzato", "avanzato") and n["forma"] in ("goccia", "ibrida")
                and v[0] >= 8 and v[1] >= 8.5 and v[3] >= 8.2 and v[4] >= 8.5)
    return eq, at, fa


def _num(x):
    s = f"{x:.1f}"
    return s if S.lang() == "en" else s.replace(".", ",")


def tabella(items):
    th = [L("Modello", "Model", "Modelo", "Modèle"),
          L("Potenza", "Power", "Potencia", "Puissance"), L("Controllo", "Control", "Control", "Contrôle"),
          L("Maneggevolezza", "Handling", "Manejabilidad", "Maniabilité"), "Sweet spot",
          L("Forma", "Shape", "Forma", "Forme"), L("Livello", "Level", "Nivel", "Niveau")]
    r = ""
    for n in items:
        v = _voci(n)
        r += (f'<tr><td><a href="{url_r(n)}">{e(n["marca"])} {e(n["nome"])}</a></td>'
              + "".join(f'<td class="n">{_num(v[i])}</td>' for i in (0, 1, 3, 4)) + f'<td>{e(FORMA(n["forma"]))}</td><td>{e(LIVN(n["livello"]))}</td></tr>\n')
    return ('<div class="tablebox"><table class="tab"><thead><tr>' + "".join(f'<th{" class=n" if 1 <= i <= 4 else ""}>{x}</th>' for i, x in enumerate(th))
            + f"</tr></thead><tbody>\n{r}</tbody></table></div>")


def titolo():
    return L("Racchette da padel per chi gioca a sinistra", "Padel rackets for left-side players", "Palas de pádel para jugadores de revés",
             "Raquettes de padel pour joueurs de gauche")


def breve():
    return L("Giocatore di sinistra", "Left-side players", "Jugador de revés", "Joueur de gauche")


def descrizione_hub():
    return L("Potenza per chiudere il punto senza perdere controllo: i modelli per livello.", "Power to finish the point without losing control: models by level.",
             "Potencia para cerrar el punto sin perder control: los modelos por nivel.", "De la puissance pour conclure sans perdre le contrôle : les modèles par niveau.")


def domande():
    return [
        (L("Che racchetta serve a chi gioca a sinistra nel padel?", "Which racket suits a left-side padel player?", "¿Qué pala necesita un jugador de revés en pádel?", "Quelle raquette pour un joueur de gauche au padel ?"),
         L("Di solito una racchetta offensiva: diamante, goccia o ibrida, con bilanciamento medio-alto. Chi ha una tecnica solida e chiude spesso di smash può scegliere la diamante; chi vuole anche controllo parte meglio da una goccia o da un'ibrida.",
           "Usually an attacking racket: diamond, teardrop or hybrid, with a medium-high balance. Players with solid technique who often finish with the smash can choose a diamond; those who also want control are better off starting with a teardrop or hybrid.",
           "Normalmente una pala ofensiva: diamante, lágrima o híbrida, con balance medio-alto. Quien tiene una técnica sólida y remata a menudo puede elegir la diamante; quien también quiere control hace mejor en empezar por una lágrima o una híbrida.",
           "En général une raquette offensive : diamant, goutte d'eau ou hybride, avec un équilibre moyen-haut. Avec une technique solide et beaucoup de smashs, on peut choisir un diamant ; si l'on veut aussi du contrôle, mieux vaut commencer par une goutte d'eau ou une hybride.")),
        (L("Giocatore di sinistra e mancino sono la stessa cosa?", "Are a left-side player and a left-handed player the same thing?", "¿Jugador de revés y zurdo son lo mismo?", "Joueur de gauche et gaucher, est-ce la même chose ?"),
         L("No. Il giocatore di sinistra occupa la metà sinistra del campo, qualunque mano usi. Un mancino gioca spesso a destra, perché da lì ha il dritto verso il centro.",
           "No. A left-side player covers the left half of the court, whichever hand they use. A left-hander often plays on the right, because the forehand is then towards the middle.",
           "No. El jugador de revés ocupa la mitad izquierda de la pista, use la mano que use. Un zurdo suele jugar en la derecha, porque así tiene la derecha hacia el centro.",
           "Non. Le joueur de gauche occupe la moitié gauche du terrain, quelle que soit sa main. Un gaucher joue souvent à droite, car son coup droit est alors vers le centre.")),
        (L("A sinistra serve per forza una racchetta a diamante?", "Do you need a diamond racket on the left side?", "¿En el lado de revés hace falta una pala diamante?", "Faut-il forcément un diamant pour jouer à gauche ?"),
         L("No. La diamante aiuta nello smash, ma ha lo sweet spot più in alto e perdona meno in difesa. A livello intermedio una goccia o un'ibrida spesso fanno vincere più punti, perché si sbaglia meno.",
           "No. A diamond helps on the smash, but its sweet spot sits higher and it forgives less in defence. At intermediate level a teardrop or hybrid often wins more points, because you miss less.",
           "No. La diamante ayuda en el remate, pero tiene el punto dulce más arriba y perdona menos en defensa. A nivel intermedio, una lágrima o una híbrida suelen dar más puntos, porque se falla menos.",
           "Non. Le diamant aide au smash, mais son sweet spot est plus haut et il pardonne moins en défense. Au niveau intermédiaire, une goutte d'eau ou une hybride rapporte souvent plus de points, car on fait moins de fautes.")),
        (L("Sono alto: devo scegliere una racchetta diversa?", "I'm tall: should I choose a different racket?", "Soy alto: ¿debo elegir una pala distinta?", "Je suis grand : dois-je choisir une autre raquette ?"),
         L("L'altezza aiuta già a colpire dall'alto, quindi non obbliga a prendere la racchetta più potente. Contano di più la tecnica, la forza del braccio e quanto riesci a muoverla veloce fino a fine partita.",
           "Height already helps you hit from above, so it doesn't force you to buy the most powerful racket. Technique, arm strength and how fast you can still move it at the end of the match matter more.",
           "La altura ya ayuda a golpear desde arriba, así que no obliga a comprar la pala más potente. Cuentan más la técnica, la fuerza del brazo y lo rápido que puedas moverla hasta el final del partido.",
           "La taille aide déjà à frapper de haut, donc elle n'oblige pas à prendre la raquette la plus puissante. La technique, la force du bras et la vitesse à laquelle vous la maniez encore en fin de match comptent davantage."))]


def corpo(eq, at, fa):
    g = lambda s: P("guide", s)  # noqa: E731
    met, forme, gom, sel, pot = P("punteggio"), g("forme-racchetta-padel"), g("racchetta-padel-epicondilite"), P("selettore"), g("racchette-padel-potenza")
    te, ta, tf = tabella(eq), tabella(at), tabella(fa)
    return L(
        f"""<h2>Quale profilo sei</h2><ul><li><b>Spingi, ma vuoi controllo (livello intermedio o intermedio alto):</b> parti dalla prima tabella. Prova anche una goccia o un'ibrida prima di passare alla diamante.</li><li><b>Chiudi spesso di smash e hai tecnica solida:</b> seconda tabella, racchette d'attacco per avanzati.</li><li><b>Difendi molto o giochi su entrambi i lati:</b> terza tabella, gocce e ibride più facili da muovere.</li><li><b>Hai fastidi al braccio:</b> guarda prima la <a href="{gom}">guida per il gomito</a>.</li></ul>
<h2>Potenza con controllo: livello intermedio e intermedio alto</h2><p>Almeno 8,5 in potenza e controllo e almeno 8 di sweet spot, per non pagare troppo i colpi decentrati.</p>{te}
<h2>Per chi chiude il punto: livello avanzato</h2><p>Più potenza, ma meno tolleranza: sono racchette esigenti in difesa.</p>{ta}
<h2>Più facili da gestire: gocce e ibride</h2>{tf}
<h2>Come abbiamo scelto</h2><p>Entrano solo modelli 2026 e 2027 del nostro database che hanno anche un punteggio esterno pubblicato, non quelli valutati soltanto sui dati tecnici. L'ordine pesa la potenza al 50%, il controllo al 30% e lo sweet spot al 20%. I voti vanno da 0 a 10 e il calcolo è spiegato nella pagina sul <a href="{met}">punteggio PadelMetrix</a>. Differenze di pochi decimi non si sentono in campo: se puoi, prova la racchetta prima di comprarla.</p>
<p>Vedi anche le <a href="{forme}">differenze tra le forme</a>, tutte le <a href="{pot}">racchette di potenza</a> e il <a href="{sel}">test per trovare la tua racchetta</a>.</p>""",
        f"""<h2>Which profile are you</h2><ul><li><b>You hit hard but want control (intermediate or upper intermediate):</b> start with the first table. Try a teardrop or hybrid too before moving to a diamond.</li><li><b>You often finish with the smash and have solid technique:</b> second table, attacking rackets for advanced players.</li><li><b>You defend a lot or play both sides:</b> third table, teardrops and hybrids that are easier to move.</li><li><b>Your arm hurts:</b> read the <a href="{gom}">tennis elbow guide</a> first.</li></ul>
<h2>Power with control: intermediate and upper intermediate</h2><p>At least 8.5 for power and control and at least 8 for sweet spot, so off-centre hits don't cost you too much.</p>{te}
<h2>For point finishers: advanced level</h2><p>More power but less forgiveness: these rackets are demanding in defence.</p>{ta}
<h2>Easier to handle: teardrops and hybrids</h2>{tf}
<h2>How we chose</h2><p>We only include 2026 and 2027 models from our database that also have a published external score, not those rated on specs alone. The order weighs power at 50%, control at 30% and sweet spot at 20%. Scores run from 0 to 10 and the method is explained on the <a href="{met}">PadelMetrix score</a> page. You won't feel differences of a few tenths on court: if you can, try the racket before buying.</p>
<p>See also the <a href="{forme}">differences between shapes</a>, all <a href="{pot}">power rackets</a> and the <a href="{sel}">quiz to find your racket</a>.</p>""",
        f"""<h2>Qué perfil tienes</h2><ul><li><b>Pegas fuerte, pero quieres control (nivel intermedio o intermedio alto):</b> empieza por la primera tabla. Prueba también una lágrima o una híbrida antes de pasar a la diamante.</li><li><b>Cierras a menudo con el remate y tienes técnica sólida:</b> segunda tabla, palas de ataque para avanzados.</li><li><b>Defiendes mucho o juegas en los dos lados:</b> tercera tabla, lágrimas e híbridas más fáciles de mover.</li><li><b>Tienes molestias en el brazo:</b> mira antes la <a href="{gom}">guía para el codo</a>.</li></ul>
<h2>Potencia con control: nivel intermedio e intermedio alto</h2><p>Al menos 8,5 en potencia y control y al menos 8 en punto dulce, para que los golpes descentrados no te cuesten demasiado.</p>{te}
<h2>Para quien cierra el punto: nivel avanzado</h2><p>Más potencia, pero menos tolerancia: son palas exigentes en defensa.</p>{ta}
<h2>Más fáciles de manejar: lágrimas e híbridas</h2>{tf}
<h2>Cómo hemos elegido</h2><p>Solo entran modelos 2026 y 2027 de nuestra base de datos que también tienen una puntuación externa publicada, no los valorados únicamente por sus datos técnicos. El orden pondera la potencia al 50%, el control al 30% y el punto dulce al 20%. Las notas van de 0 a 10 y el cálculo se explica en la página de la <a href="{met}">puntuación PadelMetrix</a>. Las diferencias de pocas décimas no se notan en la pista: si puedes, prueba la pala antes de comprarla.</p>
<p>Mira también las <a href="{forme}">diferencias entre formas</a>, todas las <a href="{pot}">palas de potencia</a> y el <a href="{sel}">test para encontrar tu pala</a>.</p>""",
        f"""<h2>Quel est votre profil</h2><ul><li><b>Vous frappez fort, mais voulez du contrôle (niveau intermédiaire ou intermédiaire supérieur) :</b> commencez par le premier tableau. Essayez aussi une goutte d'eau ou une hybride avant de passer au diamant.</li><li><b>Vous concluez souvent au smash avec une technique solide :</b> deuxième tableau, raquettes d'attaque pour joueurs avancés.</li><li><b>Vous défendez beaucoup ou jouez des deux côtés :</b> troisième tableau, gouttes d'eau et hybrides plus faciles à manier.</li><li><b>Vous avez mal au bras :</b> lisez d'abord le <a href="{gom}">guide tennis elbow</a>.</li></ul>
<h2>Puissance et contrôle : niveau intermédiaire et intermédiaire supérieur</h2><p>Au moins 8,5 en puissance et en contrôle et au moins 8 en sweet spot, pour ne pas trop payer les coups décentrés.</p>{te}
<h2>Pour conclure le point : niveau avancé</h2><p>Plus de puissance, mais moins de tolérance : ces raquettes sont exigeantes en défense.</p>{ta}
<h2>Plus faciles à manier : gouttes d'eau et hybrides</h2>{tf}
<h2>Comment nous avons choisi</h2><p>Nous ne retenons que les modèles 2026 et 2027 de notre base qui ont aussi une note externe publiée, pas ceux évalués uniquement sur leurs données techniques. Le classement pondère la puissance à 50 %, le contrôle à 30 % et le sweet spot à 20 %. Les notes vont de 0 à 10 et le calcul est expliqué sur la page du <a href="{met}">score PadelMetrix</a>. Des écarts de quelques dixièmes ne se sentent pas sur le terrain : si possible, essayez la raquette avant de l'acheter.</p>
<p>Voir aussi les <a href="{forme}">différences entre les formes</a>, toutes les <a href="{pot}">raquettes de puissance</a> et le <a href="{sel}">test pour trouver votre raquette</a>.</p>""")


def intro():
    return L(
        "<p><b>A sinistra di solito si chiudono più punti dall'alto: serve una racchetta con buona potenza, ma che non faccia sbagliare in difesa.</b> Se sei di livello intermedio, una goccia, un'ibrida o una diamante non estrema è la scelta più sicura; le diamante rigide hanno senso con una tecnica già solida.</p>",
        "<p><b>On the left side you usually finish more points from above: you need a racket with good power that doesn't cost you errors in defence.</b> At intermediate level, a teardrop, a hybrid or a moderate diamond is the safest choice; stiff diamonds make sense once your technique is solid.</p>",
        "<p><b>En el lado de revés se suelen cerrar más puntos por arriba: hace falta una pala con buena potencia, pero que no te haga fallar en defensa.</b> Si tienes nivel intermedio, una lágrima, una híbrida o una diamante no extrema es la opción más segura; las diamante rígidas tienen sentido con una técnica ya sólida.</p>",
        "<p><b>À gauche, on conclut en général plus de points de haut : il faut une raquette assez puissante, mais qui ne fasse pas multiplier les fautes en défense.</b> Au niveau intermédiaire, une goutte d'eau, une hybride ou un diamant modéré est le choix le plus sûr ; les diamants rigides ont du sens avec une technique déjà solide.</p>")
