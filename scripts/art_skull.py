"""Articolo: il fascino di una Skull, il marchio olandese col teschio (dicembre 2026). Importato da genera_articoli."""
import sito as S
from sito import L, P

SK_SLUG = "skull-padel-fascino-racchette-teschio"
S.SLUG[SK_SLUG] = ("skull-padel-appeal-skull-rackets", "skull-padel-encanto-palas-calavera")
S.SLUG_FR[SK_SLUG] = "skull-padel-charme-raquettes-tete-de-mort"

FS = {
    "pa": ("Padel Addict, Skull Padel: when beauty meets quality", "https://www.padeladdict.com/en/skull-padel-when-beauty-meets-quality/"),
    "sk": ("Skull Padel, sito ufficiale", "https://www.skullpadel.com/es-sa"),
    "gu": ("Skull Padel, Racket Guide", "https://www.skullpadel.com/pages/racket-guide-skull-padel"),
    "wb": ("Skull Padel, wristband 2026 editions", "https://www.skullpadel.com/en-us/products/wristband-black-gold"),
}

# (slug, nome, forma, carbonio, gomma, peso, bilanciamento cm, potenza %, prezzo)
M = [
    ("skull-v2702-3k-2026", "V2702 3K", "diamante", "3K", "dura", "350–360", "25,5", 75, 299),
    ("skull-v2701-24k-2026", "V2701 24K", "diamante", "24K", "media", "350–360", "25,5", 70, 299),
    ("skull-v2703-18k-2026", "V2703 18K", "diamante", "18K", "dura", "~360", "25,5", 70, 319),
    ("skull-vem10-24k-2026", "VEM10 24K (Exe Mouriño)", "diamante", "24K", "dura", "~380", "26,5", 70, 299),
    ("skull-v2704-24k-2026", "V2704 24K", "diamante", "24K", "media", "~360", "26", 65, 319),
    ("skull-v1100-24k-2026", "V1100 24K", "diamante", "24K", "media", "~360", "26", 65, 289),
    ("skull-v2705-12k-2026", "V2705 12K", "diamante", "12K", "morbida", "~360", "25,5", 60, 319),
    ("skull-v2706-16k-2026", "V2706 16K", "ibrida", "16K", "foam + morbida", "~360", "25", 50, 309),
    ("skull-v670-12k-titan-2026", "V670 12K Titan", "ibrida", "12K Titan", "media", "~350", "26", 45, 269),
    ("skull-v660-3k-titan-2026", "V660 3K Titan", "ibrida", "3K Titan", "media", "~350", "26", 40, 259),
]
GOMMA = {"dura": ("dura", "hard", "dura", "dure"), "media": ("media", "medium", "media", "moyenne"), "morbida": ("morbida", "soft", "blanda", "souple"),
         "foam + morbida": ("foam + morbida", "foam + soft", "foam + blanda", "foam + souple")}


def art_skull(db, fonte, faq, scrivi_articolo, tab):
    f = {k: fonte(u, n) for k, (n, u) in FS.items()}
    marca, sel, conf = P("marche", "skull"), P("selettore"), P("confronta")
    carb = P("articoli", "carbonio-3k-12k-18k-racchetta-padel")
    lk = {s: f'<a href="{P("racchette", s)}">Skull {n.split(" (")[0]}</a>' for s, n, *_ in M}

    def num(x):
        return x.replace(",", ".") if S.lang() == "en" else x

    righe = [(f'<a href="{P("racchette", s)}">{n}</a>', S.FORMA(fo), ca, L(*GOMMA[g]), f"{pe} g", f"{num(bi)} cm",
              f"{po}/{100 - po}", f"{pr} €") for s, n, fo, ca, g, pe, bi, po, pr in M]
    t = tab([L("Racchetta", "Racket", "Pala", "Raquette"), L("Forma", "Shape", "Forma", "Forme"), L("Carbonio", "Carbon", "Carbono", "Carbone"),
             L("Gomma", "Core", "Goma", "Gomme"), L("Peso", "Weight", "Peso", "Poids"), L("Bilanciamento", "Balance", "Balance", "Équilibre"),
             L("Potenza/controllo dichiarati", "Declared power/control", "Potencia/control declarados", "Puissance/contrôle annoncés"), L("Listino", "List price", "Precio", "Prix")], righe)

    corpo = L(f'''<p><b>Una Skull si riconosce da lontano: nera, spesso con dettagli oro o bianchi, e un teschio dove gli altri marchi mettono il logo. È un marchio olandese nato nel 2023, piccolo rispetto ai giganti spagnoli, che ha fatto del design il suo biglietto da visita. Ma dietro l'estetica ci sono racchette in carbonio con schede tecniche chiare. Ecco cosa c'è da sapere prima di farsi conquistare.</b></p>
<h2>Da dove arriva Skull Padel</h2>
<p>Skull Padel è comparsa nell'estate del 2023. L'ha fondata in Olanda Tjerk Oosthoek, un appassionato di padel che voleva racchette belle da vedere e di qualità ({f["pa"]}). Fin dall'inizio l'idea è chiara: linee pulite, colori decisi e il teschio come firma. Oggi vende soprattutto dal proprio sito, insieme a borse, abbigliamento e palline ({f["sk"]}).</p>
<h2>Perché piace: il fascino del teschio</h2>
<p>Il padel è pieno di racchette che si somigliano: colori fluo, grafiche aggressive, loghi enormi. Skull ha scelto la strada opposta, con un'estetica scura e quasi da moda streetwear: nero opaco, oro, bianco e blu, edizioni come la camo verde o la viola, e il logo SP in rilievo sulla faccia che serve anche a dare effetto alla palla. Chi la porta in campo non passa inosservato, ed è proprio questo il punto: una racchetta che dice qualcosa di chi la usa, prima ancora del primo colpo.</p>
<p>C'è poi il fascino del marchio piccolo. Non è la racchetta che hanno tutti al circolo, e una parte del piacere sta lì: come scegliere un orologio di un marchio indipendente invece del modello più venduto.</p>
<h2>Il catalogo attuale, modello per modello</h2>
<p>Skull non mette l'anno nel nome delle racchette, ma vende i ricambi del laccetto come "2026 editions": abbiamo quindi inserito nel catalogo di PadelMetrix i 10 modelli in carbonio presenti oggi sul suo sito ({f["wb"]}). Ogni scheda dichiara la percentuale di potenza e controllo, un dato insolito e comodo per orientarsi.</p>{t}
<p class="note">Percentuali, pesi, bilanciamenti e prezzi sono quelli dichiarati da Skull sul sito ufficiale ({f["sk"]}), consultato a dicembre 2026. I pesi indicati con ~ sono dichiarati "circa".</p>
<h2>Quale Skull scegliere</h2>
<ul>
<li><b>Se attacchi e vuoi la racchetta più rigida:</b> la {lk["skull-v2702-3k-2026"]}, che Skull indica come la più rigida e diretta della collezione, o la {lk["skull-v2703-18k-2026"]}, con gomma dura e carbonio 18K.</li>
<li><b>Se vuoi potenza ma un tatto meno secco:</b> la {lk["skull-v2701-24k-2026"]} o la {lk["skull-v2704-24k-2026"]}, entrambe con gomma media; la V2704 ha il bilanciamento un po' più alto.</li>
<li><b>Se cerchi equilibrio e comfort:</b> la {lk["skull-v2705-12k-2026"]}, con gomma morbida, o la {lk["skull-v2706-16k-2026"]}, ibrida 50/50 con nucleo misto foam ed EVA.</li>
<li><b>Se preferisci il controllo o vuoi spendere meno:</b> le ibride {lk["skull-v670-12k-titan-2026"]} e {lk["skull-v660-3k-titan-2026"]}, più leggere (circa 350 g) e le più economiche del catalogo.</li>
<li><b>Per i collezionisti:</b> la {lk["skull-vem10-24k-2026"]}, edizione limitata firmata con l'argentino Exe Mouriño; attenzione però ai circa 380 g e al bilanciamento alto, non è una racchetta per tutti.</li>
</ul>
<p>Il numero K del carbonio non dice da solo se una racchetta è migliore: lo ricorda anche la guida di Skull ({f["gu"]}). Se vuoi capire meglio la differenza, leggi la nostra <a href="{carb}">guida al carbonio 3K, 12K e 18K</a>.</p>
<h2>Cosa considerare prima di comprarla</h2>
<p>Il design è il motivo per cui ci si innamora di una Skull, ma non dovrebbe essere l'unico. Tre cose da tenere a mente:</p>
<ul>
<li><b>Non ci sono ancora test indipendenti.</b> Al momento non abbiamo trovato prove di laboratorio o recensioni con punteggi delle racchette Skull: le schede su PadelMetrix riportano i dati del produttore e lo dicono chiaramente.</li>
<li><b>Il prezzo è da fascia alta.</b> Si va da 259 a 319 €, gli stessi prezzi di listino delle racchette di punta dei marchi più noti. Si paga anche il design e l'esclusività.</li>
<li><b>Si compra soprattutto online dal sito ufficiale.</b> È difficile provarla prima al circolo; se puoi, chiedi a chi ce l'ha di fartela usare per qualche scambio.</li>
</ul>
<p>Se ti piace l'idea ma vuoi un confronto con altri modelli, apri la <a href="{marca}">pagina di tutte le Skull</a>, mettile a confronto con le tue preferite nel <a href="{conf}">confronto racchette</a> o fai il <a href="{sel}">quiz</a> per vedere quali racchette sono adatte al tuo gioco.</p>
<p class="note">Fonti: {f["pa"]}; {f["sk"]}; {f["gu"]}; {f["wb"]}. Nessun link di questo articolo è sponsorizzato.</p>''',
              f'''<p><b>You can spot a Skull from across the court: black, often with gold or white details, and a skull where other brands put their logo. It's a Dutch brand born in 2023, small next to the Spanish giants, that has made design its calling card. But behind the looks there are carbon rackets with clear spec sheets. Here's what to know before you fall for one.</b></p>
<h2>Where Skull Padel comes from</h2>
<p>Skull Padel appeared in the summer of 2023. It was founded in the Netherlands by Tjerk Oosthoek, a padel enthusiast who wanted rackets that looked good and were well made ({f["pa"]}). The idea was clear from the start: clean lines, bold colours and the skull as a signature. Today it sells mainly through its own website, along with bags, clothing and balls ({f["sk"]}).</p>
<h2>Why people love it: the appeal of the skull</h2>
<p>Padel is full of rackets that look alike: neon colours, aggressive graphics, huge logos. Skull took the opposite route, with a dark, almost streetwear-like look: matte black, gold, white and blue, editions such as green camo or purple, and a raised SP logo on the face that also helps put spin on the ball. Whoever carries one onto the court gets noticed, and that's exactly the point: a racket that says something about its owner before the first shot.</p>
<p>Then there's the appeal of a small brand. It isn't the racket everyone at the club has, and that's part of the pleasure: like choosing a watch from an independent maker instead of the best-seller.</p>
<h2>The current range, model by model</h2>
<p>Skull doesn't put the year in its racket names, but it sells its wrist straps as "2026 editions", so we've added the 10 carbon models currently on its website to the PadelMetrix catalogue ({f["wb"]}). Each listing declares a power/control percentage, an unusual and handy figure for finding your way around.</p>{t}
<p class="note">Percentages, weights, balance points and prices are those declared by Skull on its official website ({f["sk"]}), checked in December 2026. Weights marked ~ are declared as "approximately".</p>
<h2>Which Skull to choose</h2>
<ul>
<li><b>If you attack and want the stiffest racket:</b> the {lk["skull-v2702-3k-2026"]}, which Skull calls the stiffest and most direct in the range, or the {lk["skull-v2703-18k-2026"]}, with hard rubber and 18K carbon.</li>
<li><b>If you want power with a less harsh feel:</b> the {lk["skull-v2701-24k-2026"]} or the {lk["skull-v2704-24k-2026"]}, both with medium rubber; the V2704 has a slightly higher balance.</li>
<li><b>If you want balance and comfort:</b> the {lk["skull-v2705-12k-2026"]}, with soft rubber, or the {lk["skull-v2706-16k-2026"]}, a 50/50 hybrid with a mixed foam and EVA core.</li>
<li><b>If you prefer control or want to spend less:</b> the {lk["skull-v670-12k-titan-2026"]} and {lk["skull-v660-3k-titan-2026"]} hybrids, lighter (about 350 g) and the cheapest in the range.</li>
<li><b>For collectors:</b> the {lk["skull-vem10-24k-2026"]}, a limited edition signed with Argentina's Exe Mouriño; but watch out for the roughly 380 g and high balance, it isn't a racket for everyone.</li>
</ul>
<p>The carbon K number alone doesn't tell you whether a racket is better, as Skull's own guide points out ({f["gu"]}). To understand the difference, read our <a href="{carb}">guide to 3K, 12K and 18K carbon</a>.</p>
<h2>What to consider before buying</h2>
<p>Design is why people fall for a Skull, but it shouldn't be the only reason. Three things to keep in mind:</p>
<ul>
<li><b>There are no independent tests yet.</b> We haven't found lab tests or scored reviews of Skull rackets so far: the PadelMetrix pages show the manufacturer's data and say so clearly.</li>
<li><b>The price is high-end.</b> From €259 to €319, the same list prices as the flagship rackets of the best-known brands. You're also paying for the design and the exclusivity.</li>
<li><b>It's mostly bought online from the official site.</b> It's hard to try one at the club first; if you can, ask someone who owns one to let you hit a few balls.</li>
</ul>
<p>If you like the idea but want to compare, open the <a href="{marca}">page with all Skull rackets</a>, put them side by side with your favourites in the <a href="{conf}">racket comparison</a> or take the <a href="{sel}">quiz</a> to see which rackets suit your game.</p>
<p class="note">Sources: {f["pa"]}; {f["sk"]}; {f["gu"]}; {f["wb"]}. No link in this article is sponsored.</p>''',
              f'''<p><b>Una Skull se reconoce desde lejos: negra, a menudo con detalles dorados o blancos, y una calavera donde otras marcas ponen el logo. Es una marca neerlandesa nacida en 2023, pequeña frente a los gigantes españoles, que ha hecho del diseño su carta de presentación. Pero detrás de la estética hay palas de carbono con fichas técnicas claras. Esto es lo que conviene saber antes de enamorarse de una.</b></p>
<h2>De dónde viene Skull Padel</h2>
<p>Skull Padel apareció en el verano de 2023. La fundó en los Países Bajos Tjerk Oosthoek, un apasionado del pádel que quería palas bonitas y de calidad ({f["pa"]}). La idea estuvo clara desde el principio: líneas limpias, colores decididos y la calavera como firma. Hoy vende sobre todo en su propia web, junto con bolsas, ropa y pelotas ({f["sk"]}).</p>
<h2>Por qué gusta: el encanto de la calavera</h2>
<p>El pádel está lleno de palas que se parecen: colores flúor, gráficos agresivos, logos enormes. Skull eligió el camino contrario, con una estética oscura, casi de moda streetwear: negro mate, dorado, blanco y azul, ediciones como la camo verde o la morada, y el logo SP en relieve en la cara, que además ayuda a dar efecto a la bola. Quien la lleva a la pista no pasa desapercibido, y de eso se trata: una pala que dice algo de quien la usa antes del primer golpe.</p>
<p>Está además el encanto de la marca pequeña. No es la pala que tiene todo el mundo en el club, y parte del placer está ahí: como elegir un reloj de una marca independiente en lugar del modelo más vendido.</p>
<h2>El catálogo actual, modelo a modelo</h2>
<p>Skull no pone el año en el nombre de sus palas, pero vende las muñequeras de recambio como "2026 editions": por eso hemos añadido al catálogo de PadelMetrix los 10 modelos de carbono que hoy están en su web ({f["wb"]}). Cada ficha declara un porcentaje de potencia y control, un dato poco habitual y práctico para orientarse.</p>{t}
<p class="note">Porcentajes, pesos, balances y precios son los declarados por Skull en su web oficial ({f["sk"]}), consultada en diciembre de 2026. Los pesos con ~ se declaran como "aproximados".</p>
<h2>Qué Skull elegir</h2>
<ul>
<li><b>Si atacas y quieres la pala más rígida:</b> la {lk["skull-v2702-3k-2026"]}, que Skull presenta como la más rígida y directa de la colección, o la {lk["skull-v2703-18k-2026"]}, con goma dura y carbono 18K.</li>
<li><b>Si quieres potencia con un tacto menos seco:</b> la {lk["skull-v2701-24k-2026"]} o la {lk["skull-v2704-24k-2026"]}, ambas con goma media; la V2704 tiene el balance algo más alto.</li>
<li><b>Si buscas equilibrio y comodidad:</b> la {lk["skull-v2705-12k-2026"]}, con goma blanda, o la {lk["skull-v2706-16k-2026"]}, híbrida 50/50 con núcleo mixto de foam y EVA.</li>
<li><b>Si prefieres el control o quieres gastar menos:</b> las híbridas {lk["skull-v670-12k-titan-2026"]} y {lk["skull-v660-3k-titan-2026"]}, más ligeras (unos 350 g) y las más económicas del catálogo.</li>
<li><b>Para coleccionistas:</b> la {lk["skull-vem10-24k-2026"]}, edición limitada firmada con el argentino Exe Mouriño; ojo con sus unos 380 g y su balance alto, no es una pala para todos.</li>
</ul>
<p>El número K del carbono no dice por sí solo si una pala es mejor, como recuerda la propia guía de Skull ({f["gu"]}). Para entender la diferencia, lee nuestra <a href="{carb}">guía del carbono 3K, 12K y 18K</a>.</p>
<h2>Qué tener en cuenta antes de comprarla</h2>
<p>El diseño es el motivo por el que uno se enamora de una Skull, pero no debería ser el único. Tres cosas a tener en cuenta:</p>
<ul>
<li><b>Todavía no hay pruebas independientes.</b> Por ahora no hemos encontrado pruebas de laboratorio ni reseñas con puntuaciones de las palas Skull: las fichas de PadelMetrix recogen los datos del fabricante y lo indican claramente.</li>
<li><b>El precio es de gama alta.</b> De 259 a 319 €, los mismos precios de catálogo que las palas tope de gama de las marcas más conocidas. También se paga el diseño y la exclusividad.</li>
<li><b>Se compra sobre todo online en la web oficial.</b> Es difícil probarla antes en el club; si puedes, pide a quien tenga una que te deje pelotear un rato.</li>
</ul>
<p>Si te gusta la idea pero quieres comparar, abre la <a href="{marca}">página con todas las Skull</a>, compáralas con tus favoritas en el <a href="{conf}">comparador de palas</a> o haz el <a href="{sel}">test</a> para ver qué palas encajan con tu juego.</p>
<p class="note">Fuentes: {f["pa"]}; {f["sk"]}; {f["gu"]}; {f["wb"]}. Ningún enlace de este artículo está patrocinado.</p>''',
              f'''<p><b>Une Skull se reconnaît de loin : noire, souvent avec des détails dorés ou blancs, et une tête de mort là où les autres marques mettent leur logo. C'est une marque néerlandaise née en 2023, petite face aux géants espagnols, qui a fait du design sa carte de visite. Mais derrière l'esthétique, il y a des raquettes en carbone aux fiches techniques claires. Voici ce qu'il faut savoir avant de se laisser séduire.</b></p>
<h2>D'où vient Skull Padel</h2>
<p>Skull Padel est apparue à l'été 2023. Elle a été fondée aux Pays-Bas par Tjerk Oosthoek, un passionné de padel qui voulait des raquettes belles et de qualité ({f["pa"]}). L'idée était claire dès le départ : lignes épurées, couleurs franches et la tête de mort comme signature. Aujourd'hui, elle vend surtout sur son propre site, avec des sacs, des vêtements et des balles ({f["sk"]}).</p>
<h2>Pourquoi elle plaît : le charme de la tête de mort</h2>
<p>Le padel regorge de raquettes qui se ressemblent : couleurs fluo, graphismes agressifs, logos énormes. Skull a choisi la voie inverse, avec une esthétique sombre, presque streetwear : noir mat, or, blanc et bleu, des éditions comme la camo verte ou la violette, et le logo SP en relief sur la face, qui aide aussi à donner de l'effet à la balle. Celui qui l'apporte sur le terrain ne passe pas inaperçu, et c'est tout l'intérêt : une raquette qui dit quelque chose de son propriétaire avant même le premier coup.</p>
<p>Il y a aussi le charme de la petite marque. Ce n'est pas la raquette que tout le monde a au club, et une partie du plaisir est là : comme choisir une montre d'une marque indépendante plutôt que le modèle le plus vendu.</p>
<h2>Le catalogue actuel, modèle par modèle</h2>
<p>Skull ne met pas l'année dans le nom de ses raquettes, mais vend ses dragonnes de rechange comme « 2026 editions » : nous avons donc ajouté au catalogue PadelMetrix les 10 modèles en carbone présents aujourd'hui sur son site ({f["wb"]}). Chaque fiche annonce un pourcentage de puissance et de contrôle, une donnée inhabituelle et pratique pour s'orienter.</p>{t}
<p class="note">Pourcentages, poids, équilibres et prix sont ceux annoncés par Skull sur son site officiel ({f["sk"]}), consulté en décembre 2026. Les poids marqués ~ sont annoncés comme « environ ».</p>
<h2>Quelle Skull choisir</h2>
<ul>
<li><b>Si vous attaquez et voulez la raquette la plus rigide :</b> la {lk["skull-v2702-3k-2026"]}, que Skull présente comme la plus rigide et la plus directe de la collection, ou la {lk["skull-v2703-18k-2026"]}, avec gomme dure et carbone 18K.</li>
<li><b>Si vous voulez de la puissance avec un toucher moins sec :</b> la {lk["skull-v2701-24k-2026"]} ou la {lk["skull-v2704-24k-2026"]}, toutes deux avec gomme moyenne ; la V2704 a un équilibre un peu plus haut.</li>
<li><b>Si vous cherchez l'équilibre et le confort :</b> la {lk["skull-v2705-12k-2026"]}, avec gomme souple, ou la {lk["skull-v2706-16k-2026"]}, hybride 50/50 au noyau mixte foam et EVA.</li>
<li><b>Si vous préférez le contrôle ou voulez dépenser moins :</b> les hybrides {lk["skull-v670-12k-titan-2026"]} et {lk["skull-v660-3k-titan-2026"]}, plus légères (environ 350 g) et les moins chères du catalogue.</li>
<li><b>Pour les collectionneurs :</b> la {lk["skull-vem10-24k-2026"]}, édition limitée signée avec l'Argentin Exe Mouriño ; attention toutefois à ses quelque 380 g et à son équilibre haut, ce n'est pas une raquette pour tout le monde.</li>
</ul>
<p>Le nombre K du carbone ne dit pas à lui seul si une raquette est meilleure, comme le rappelle le guide de Skull ({f["gu"]}). Pour comprendre la différence, lisez notre <a href="{carb}">guide du carbone 3K, 12K et 18K</a>.</p>
<h2>À savoir avant de l'acheter</h2>
<p>Le design est la raison pour laquelle on craque pour une Skull, mais ce ne devrait pas être la seule. Trois points à garder en tête :</p>
<ul>
<li><b>Il n'existe pas encore de tests indépendants.</b> Nous n'avons trouvé pour l'instant ni tests en laboratoire ni avis notés des raquettes Skull : les fiches PadelMetrix reprennent les données du fabricant et l'indiquent clairement.</li>
<li><b>Le prix est haut de gamme.</b> De 259 à 319 €, les mêmes prix catalogue que les raquettes phares des marques les plus connues. On paie aussi le design et l'exclusivité.</li>
<li><b>Elle s'achète surtout en ligne sur le site officiel.</b> Difficile de l'essayer avant au club ; si possible, demandez à quelqu'un qui en a une de vous la prêter pour quelques échanges.</li>
</ul>
<p>Si l'idée vous plaît mais que vous voulez comparer, ouvrez la <a href="{marca}">page de toutes les Skull</a>, mettez-les face à vos favorites dans le <a href="{conf}">comparateur de raquettes</a> ou faites le <a href="{sel}">quiz</a> pour voir quelles raquettes conviennent à votre jeu.</p>
<p class="note">Sources : {f["pa"]} ; {f["sk"]} ; {f["gu"]} ; {f["wb"]}. Aucun lien de cet article n'est sponsorisé.</p>''')

    qa = [(L("Di che nazionalità è Skull Padel?", "Where is Skull Padel from?", "¿De dónde es Skull Padel?", "De quel pays vient Skull Padel ?"),
           L("È un marchio olandese, nato nell'estate del 2023 e fondato da Tjerk Oosthoek.", "It's a Dutch brand, launched in the summer of 2023 and founded by Tjerk Oosthoek.",
             "Es una marca neerlandesa, nacida en el verano de 2023 y fundada por Tjerk Oosthoek.", "C'est une marque néerlandaise, née à l'été 2023 et fondée par Tjerk Oosthoek.")),
          (L("Quanto costa una racchetta Skull?", "How much does a Skull racket cost?", "¿Cuánto cuesta una pala Skull?", "Combien coûte une raquette Skull ?"),
           L("Sul sito ufficiale i modelli in carbonio vanno da 259 € (V660) a 319 € (V2703, V2704, V2705), prezzi consultati a dicembre 2026.",
             "On the official site the carbon models range from €259 (V660) to €319 (V2703, V2704, V2705), prices checked in December 2026.",
             "En la web oficial los modelos de carbono van de 259 € (V660) a 319 € (V2703, V2704, V2705), precios consultados en diciembre de 2026.",
             "Sur le site officiel, les modèles en carbone vont de 259 € (V660) à 319 € (V2703, V2704, V2705), prix consultés en décembre 2026.")),
          (L("Qual è la Skull più potente?", "Which Skull is the most powerful?", "¿Cuál es la Skull más potente?", "Quelle est la Skull la plus puissante ?"),
           L("Secondo le percentuali dichiarate da Skull è la V2702 3K (75% potenza), che il marchio indica anche come la più rigida della collezione.",
             "Based on Skull's declared percentages it's the V2702 3K (75% power), which the brand also calls the stiffest in the range.",
             "Según los porcentajes declarados por Skull es la V2702 3K (75% potencia), que la marca presenta también como la más rígida de la colección.",
             "D'après les pourcentages annoncés par Skull, c'est la V2702 3K (75 % puissance), que la marque présente aussi comme la plus rigide de la collection.")),
          (L("Le racchette Skull sono buone?", "Are Skull rackets any good?", "¿Son buenas las palas Skull?", "Les raquettes Skull sont-elles bonnes ?"),
           L("Sono racchette in carbonio con schede tecniche complete, ma per ora non esistono test indipendenti con punteggi: valutale sui dati dichiarati e, se puoi, provale prima.",
             "They're carbon rackets with full spec sheets, but there are no independent scored tests yet: judge them on the declared data and, if you can, try one first.",
             "Son palas de carbono con fichas técnicas completas, pero por ahora no hay pruebas independientes con puntuaciones: valóralas por los datos declarados y, si puedes, pruébalas antes.",
             "Ce sont des raquettes en carbone aux fiches techniques complètes, mais il n'existe pas encore de tests indépendants notés : jugez-les sur les données annoncées et, si possible, essayez-en une avant."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Il fascino di una Skull: le racchette da padel col teschio", "The appeal of a Skull: the padel rackets with a skull",
               "El encanto de una Skull: las palas de pádel con calavera", "Le charme d'une Skull : les raquettes de padel à tête de mort")
    desc = L("Skull Padel, il marchio olandese dal design nero e oro: storia, perché piace, i 10 modelli attuali con prezzi e quale scegliere.",
             "Skull Padel, the Dutch brand with black-and-gold design: its story, why people love it, the 10 current models with prices and which to choose.",
             "Skull Padel, la marca neerlandesa de diseño negro y dorado: historia, por qué gusta, los 10 modelos actuales con precios y cuál elegir.",
             "Skull Padel, la marque néerlandaise au design noir et or : histoire, pourquoi elle plaît, les 10 modèles actuels avec prix et lequel choisir.")
    scrivi_articolo(SK_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Il fascino di una Skull", "The appeal of a Skull", "El encanto de una Skull", "Le charme d'une Skull"), corpo + faq_htm, ld_extra=[faq_ld])
    return SK_SLUG, titolo, L("Il marchio olandese col teschio: storia, modelli e quale scegliere.", "The Dutch brand with the skull: story, models and which to choose.",
                              "La marca neerlandesa de la calavera: historia, modelos y cuál elegir.", "La marque néerlandaise à tête de mort : histoire, modèles et lequel choisir.")
