"""Articolo: giocare a padel all'estero, dove andare e come organizzarsi (dicembre 2026). Importato da genera_articoli.

Contiene il link di affiliazione Simbye (Awin 107814) per le eSIM, in tutte le lingue.
"""
import sito as S
from sito import L, P

ES_SLUG = "padel-all-estero-dove-giocare"
S.SLUG[ES_SLUG] = ("padel-abroad-where-to-play", "jugar-padel-en-el-extranjero")
S.SLUG_FR[ES_SLUG] = "jouer-au-padel-a-l-etranger"

SIMBYE = "https://www.awin1.com/cread.php?awinmid=107814&amp;awinaffid=3179026"
ESIMFORU = "https://www.awin1.com/cread.php?awinmid=131739&amp;awinaffid=3179026"

EF = {
    "gpr": ("Playtomic Global Padel Report 2026", "https://playtomic.com/global-padel-report"),
    "fip": ("FIP, campi nel mondo 2025", "https://sgbonline.com/exec-study-finds-padel-boasting-robust-growth/"),
    "pad": ("Padel Addict, Global Padel Report 2026", "https://www.padeladdict.com/en/padel-is-experiencing-unstoppable-growth-more-than-58000-courts-worldwide-and-19-4-million-players/"),
    "alg": ("My Guide Algarve", "https://www.myguidealgarve.com/travel-articles/padel-in-the-algarve"),
    "vdl": ("Idealista, Vale do Lobo", "https://www.idealista.pt/en/news/luxury-real-estate-in-portugal/2026/06/03/75795-vale-do-lobo-s-tennis-and-padel-holidays"),
    "dxb": ("Dubai Active Show 2026", "https://dubai-active-show.netlify.app/newsroom/the-uae-s-padel-industry-boom-everything-you-need-to-know"),
    "ue": ("Commissione europea, roaming", "https://digital-strategy.ec.europa.eu/en/policies/roaming-qa"),
    "uk": ("RTÉ, roaming e Regno Unito", "https://www.rte.ie/news/ireland/2022/0701/1307817-roaming-charges"),
    "pp": ("FIP, calendario Premier Padel 2026", "https://www.padelfip.com/2025/12/premier-padel-and-international-padel-federation-unveil-2026-qatar-airways-premier-padel-tour-calendar-and-innovative-new-star-point-system-launched/"),
    "hex": ("FIP, Hexagon Cup Madrid 2027", "https://www.padelfip.com/?p=342302"),
}


def art_estero(db, fonte, faq, scrivi_articolo, tab):
    f = {k: fonte(u, n) for k, (n, u) in EF.items()}
    trova, rac = P("selettore"), P("racchette")

    UE = L("roaming UE incluso", "EU roaming included", "roaming UE incluido", "roaming UE inclus")
    ESIM = L("fuori UE: conviene una eSIM", "outside the EU: an eSIM is worth it", "fuera de la UE: conviene una eSIM", "hors UE : une eSIM vaut le coup")
    t = tab([L("Destinazione", "Destination", "Destino", "Destination"), L("Perché andarci", "Why go", "Por qué ir", "Pourquoi y aller"),
             L("Quando", "When", "Cuándo", "Quand"), L("Internet con SIM UE", "Data with an EU SIM", "Internet con SIM de la UE", "Internet avec une SIM UE")], [
        (L("Spagna", "Spain", "España", "Espagne"), L("Il paese con più campi al mondo", "The country with the most courts in the world", "El país con más pistas del mundo", "Le pays qui compte le plus de terrains au monde"),
         L("Tutto l'anno, al sud anche d'inverno", "All year; in the south even in winter", "Todo el año; en el sur también en invierno", "Toute l'année ; dans le sud même l'hiver"), UE),
        (L("Portogallo (Algarve)", "Portugal (Algarve)", "Portugal (Algarve)", "Portugal (Algarve)"), L("Resort con campi e corsi, clima mite", "Resorts with courts and coaching, mild climate", "Resorts con pistas y clases, clima suave", "Resorts avec terrains et cours, climat doux"),
         L("Tutto l'anno", "All year", "Todo el año", "Toute l'année"), UE),
        (L("Francia", "France", "Francia", "France"), L("Il paese che ha aperto più campi nel 2025", "The country that built the most courts in 2025", "El país que abrió más pistas en 2025", "Le pays qui a ouvert le plus de terrains en 2025"),
         L("Tutto l'anno, molti campi coperti", "All year, many indoor courts", "Todo el año, muchas pistas cubiertas", "Toute l'année, beaucoup de terrains couverts"), UE),
        (L("Dubai (Emirati)", "Dubai (UAE)", "Dubái (Emiratos)", "Dubaï (Émirats)"), L("Oltre 900 campi solo a Dubai", "Over 900 courts in Dubai alone", "Más de 900 pistas solo en Dubái", "Plus de 900 terrains rien qu'à Dubaï"),
         L("Da ottobre ad aprile", "October to April", "De octubre a abril", "D'octobre à avril"), ESIM),
        (L("Regno Unito", "United Kingdom", "Reino Unido", "Royaume-Uni"), L("Mercato in crescita, tappa Premier Padel a Londra", "Growing market, Premier Padel stop in London", "Mercado en crecimiento, torneo Premier Padel en Londres", "Marché en croissance, étape Premier Padel à Londres"),
         L("Primavera ed estate", "Spring and summer", "Primavera y verano", "Printemps et été"), L("dipende dall'operatore: verifica", "depends on your operator: check", "depende del operador: compruébalo", "dépend de l'opérateur : vérifiez")),
        (L("Argentina e Messico", "Argentina and Mexico", "Argentina y México", "Argentine et Mexique"), L("Patria storica del padel, tornei Premier Padel", "Historic padel heartlands, Premier Padel events", "Cuna histórica del pádel, torneos Premier Padel", "Berceaux historiques du padel, tournois Premier Padel"),
         L("Dipende dalla stagione locale", "Depends on the local season", "Según la temporada local", "Selon la saison locale"), ESIM),
    ])

    box = L(
        f'<div class="box" style="border:2px solid #C6F432;border-radius:12px;padding:20px 24px;margin:28px 0;background:#F4FBE3"><b>Una eSIM da viaggio</b><br>Simbye vende eSIM da viaggio per oltre 190 paesi, Europa compresa: utili soprattutto per Dubai, Regno Unito e Americhe, o se il tuo piano ha pochi giga in roaming. La eSIM arriva via e-mail, si attiva dal telefono e tieni la tua SIM per chiamate e SMS. Controlla prima che il tuo telefono supporti le eSIM.<br>Con il codice <b>PADELMETRIX</b> hai il 15% di sconto su tutte le eSIM (non vale su numeri di telefono e ricariche del borsellino). In alternativa, eSIM For U copre oltre 200 destinazioni e si acquista anche dalla sua app.<br><a class="btn" style="margin-top:12px;display:inline-block" href="{SIMBYE}" rel="sponsored nofollow noopener" target="_blank">Vedi le eSIM di Simbye</a> <a class="btn out" style="margin-top:12px;display:inline-block" href="{ESIMFORU}" rel="sponsored nofollow noopener" target="_blank">Vedi le eSIM di eSIM For U</a> <span class="note" style="font-size:.8em;margin-left:6px">Link affiliati</span></div>',
        f'<div class="box" style="border:2px solid #C6F432;border-radius:12px;padding:20px 24px;margin:28px 0;background:#F4FBE3"><b>A travel eSIM</b><br>Simbye sells travel eSIMs for over 190 countries, Europe included: especially handy for Dubai, the UK and the Americas, or if your plan has little roaming data. The eSIM arrives by email, activates from your phone and you keep your own SIM for calls and texts. Check first that your phone supports eSIMs.<br>Use the code <b>PADELMETRIX</b> for 15% off all eSIMs (not valid on phone numbers or wallet top-ups). Alternatively, eSIM For U covers over 200 destinations and can also be bought in its app.<br><a class="btn" style="margin-top:12px;display:inline-block" href="{SIMBYE}" rel="sponsored nofollow noopener" target="_blank">See Simbye eSIMs</a> <a class="btn out" style="margin-top:12px;display:inline-block" href="{ESIMFORU}" rel="sponsored nofollow noopener" target="_blank">See eSIM For U eSIMs</a> <span class="note" style="font-size:.8em;margin-left:6px">Affiliate links</span></div>',
        f'<div class="box" style="border:2px solid #C6F432;border-radius:12px;padding:20px 24px;margin:28px 0;background:#F4FBE3"><b>Una eSIM de viaje</b><br>Simbye vende eSIM de viaje para más de 190 países, Europa incluida: útiles sobre todo para Dubái, Reino Unido y América, o si tu tarifa tiene pocos gigas en roaming. La eSIM llega por e-mail, se activa desde el móvil y conservas tu SIM para llamadas y SMS. Comprueba antes que tu teléfono admita eSIM.<br>Con el código <b>PADELMETRIX</b> tienes un 15% de descuento en todas las eSIM (no válido en números de teléfono ni recargas del monedero). Como alternativa, eSIM For U cubre más de 200 destinos y también se compra desde su app.<br><a class="btn" style="margin-top:12px;display:inline-block" href="{SIMBYE}" rel="sponsored nofollow noopener" target="_blank">Ver las eSIM de Simbye</a> <a class="btn out" style="margin-top:12px;display:inline-block" href="{ESIMFORU}" rel="sponsored nofollow noopener" target="_blank">Ver las eSIM de eSIM For U</a> <span class="note" style="font-size:.8em;margin-left:6px">Enlaces de afiliado</span></div>',
        f'<div class="box" style="border:2px solid #C6F432;border-radius:12px;padding:20px 24px;margin:28px 0;background:#F4FBE3"><b>Une eSIM de voyage</b><br>Simbye vend des eSIM de voyage pour plus de 190 pays, Europe comprise : pratiques surtout pour Dubaï, le Royaume-Uni et les Amériques, ou si votre forfait a peu de données en roaming. L\'eSIM arrive par e-mail, s\'active depuis le téléphone et vous gardez votre SIM pour les appels et SMS. Vérifiez d\'abord que votre téléphone accepte les eSIM.<br>Avec le code <b>PADELMETRIX</b>, vous avez 15 % de réduction sur toutes les eSIM (non valable sur les numéros de téléphone ni les recharges du portefeuille). Autre option : eSIM For U couvre plus de 200 destinations et s\'achète aussi depuis son application.<br><a class="btn" style="margin-top:12px;display:inline-block" href="{SIMBYE}" rel="sponsored nofollow noopener" target="_blank">Voir les eSIM Simbye</a> <a class="btn out" style="margin-top:12px;display:inline-block" href="{ESIMFORU}" rel="sponsored nofollow noopener" target="_blank">Voir les eSIM eSIM For U</a> <span class="note" style="font-size:.8em;margin-left:6px">Liens affiliés</span></div>')

    foto = (f'<figure style="margin:0 0 24px"><img src="/img/articoli/padel-all-estero.webp" width="1200" height="675" style="width:100%;height:auto;border-radius:12px;display:block" alt="'
            + L("Due giocatori su un campo da padel all'aperto, tra i pini", "Two players on an outdoor padel court among pine trees", "Dos jugadores en una pista de pádel al aire libre entre pinos", "Deux joueurs sur un terrain de padel en plein air, entre les pins")
            + '" fetchpriority="high"><figcaption class="note" style="margin-top:6px">' + L("Foto", "Photo", "Foto", "Photo")
            + ': <a href="https://unsplash.com/it/foto/due-uomini-che-giocano-a-padel-su-un-campo-blu-Stb4Tx7YqXI" rel="nofollow noopener" target="_blank">Ashford Marx</a> ' + L("su", "on", "en", "sur") + ' Unsplash</figcaption></figure>')
    corpo = foto + L(f'''<p><b>Il padel si gioca ormai in tutto il mondo: a fine 2025 c'erano 58.334 campi, sei volte più che nel 2016. Le mete più comode per una vacanza con racchetta sono Spagna, Portogallo e Francia, dove con una SIM italiana navighi senza costi extra; per Dubai, Regno Unito o le Americhe conviene organizzarsi anche per internet. Ecco dove andare, come prenotare un campo e cosa portare.</b></p>
<h2>Dove giocare: le mete in sintesi</h2>{t}
<p class="note">Fonti nei paragrafi qui sotto.</p>
<h2>Spagna: la capitale del padel</h2>
<p>Con circa 17.300 campi la Spagna è il paese con più strutture al mondo, davanti all'Italia che ha superato quota 10.000 ({f["fip"]}). Madrid, Barcellona, Valencia e la costa andalusa hanno club ovunque, spesso aperti fino a tarda sera. Secondo il rapporto Playtomic la Spagna resta prima per numero di campi, ma la fase di crescita per nuove aperture è finita: oggi è un mercato maturo, con offerta ampia e prezzi stabili ({f["pad"]}).</p>
<h2>Portogallo: l'Algarve tra resort e club</h2>
<p>Nell'Algarve ci sono campi in molti club e hotel; di solito non serve essere soci, ma bisogna prenotare e quasi ovunque si possono noleggiare racchette e palline ({f["alg"]}). I resort della zona propongono vacanze con corsi e tornei, e grazie al clima i campi si usano tutto l'anno ({f["vdl"]}).</p>
<h2>Dubai: oltre 900 campi in una sola città</h2>
<p>Secondo l'associazione padel degli Emirati, a Dubai ci sono più di 250 strutture e oltre 900 campi ({f["dxb"]}). D'estate fa molto caldo: il periodo migliore va da ottobre ad aprile. Gli Emirati sono fuori dall'Unione europea, quindi il roaming della tua SIM può costare caro.</p>
<h2>Come prenotare un campo all'estero</h2>
<p>In Europa e in molti paesi extra UE i club usano Playtomic, la stessa app diffusa in Italia: cerchi la città, vedi gli orari liberi e paghi dall'app. L'app permette anche di trovare compagni del tuo livello per completare una partita. Prenota con qualche giorno di anticipo nei weekend e in alta stagione.</p>
<h2>Internet in viaggio: quando serve una eSIM</h2>
<p>Nei paesi dell'Unione europea, in Islanda, Liechtenstein e Norvegia vale il "roaming come a casa": telefoni e navighi come in Italia, senza costi extra, e la regola è stata prorogata fino al 2032 ({f["ue"]}). Il Regno Unito invece non rientra più in questa regola dopo la Brexit: alcuni operatori lo includono lo stesso, altri no, quindi verifica prima di partire ({f["uk"]}). Per Emirati, Stati Uniti, Messico o Argentina conviene una eSIM locale o da viaggio, così puoi usare app, mappe e Playtomic senza sorprese in bolletta.</p>{box}
<h2>La racchetta in aereo</h2>
<p>Una racchetta da padel è lunga al massimo 45,5 cm, quindi di solito entra in un trolley da cabina o in una borsa porta racchette: controlla però le misure e le regole sul bagaglio a mano della tua compagnia. Se non vuoi portarla, molti club la noleggiano. Se pensi di comprarne una nuova per il viaggio, guarda le <a href="{rac}">schede delle racchette</a> o fai il <a href="{trova}">quiz</a> per trovare quella adatta a te.</p>
<h2>Vedere i professionisti dal vivo</h2>
<p>Il calendario Premier Padel 2026 prevedeva 26 tornei in 18 paesi, tra Europa, Medio Oriente, Africa e Americhe ({f["pp"]}). La stagione 2027 si apre a Madrid con la Hexagon Cup, dal 21 al 24 gennaio alla Caja Mágica ({f["hex"]}). Unire una vacanza a un torneo è un buon modo per vedere i migliori e giocare negli stessi giorni.</p>
<p class="note">Fonti: {f["gpr"]}; {f["pad"]}; {f["fip"]}; {f["alg"]}; {f["vdl"]}; {f["dxb"]}; {f["ue"]}; {f["uk"]}; {f["pp"]}; {f["hex"]}.</p>''',
              f'''<p><b>Padel is now played all over the world: at the end of 2025 there were 58,334 courts, six times more than in 2016. The easiest destinations for a holiday with your racket are Spain, Portugal and France; for Dubai, the UK or the Americas it pays to sort out your mobile data too. Here's where to go, how to book a court and what to bring.</b></p>
<h2>Where to play: destinations at a glance</h2>{t}
<p class="note">Sources in the sections below. The last column applies if your SIM is from an EU country.</p>
<h2>Spain: the capital of padel</h2>
<p>With around 17,300 courts, Spain has more facilities than any other country, ahead of Italy, which has passed 10,000 ({f["fip"]}). Madrid, Barcelona, Valencia and the Andalusian coast have clubs everywhere, often open late into the evening. According to the Playtomic report Spain still leads in number of courts, but its growth through new openings is over: it's now a mature market with plenty of supply ({f["pad"]}).</p>
<h2>Portugal: the Algarve's resorts and clubs</h2>
<p>In the Algarve there are courts at many clubs and hotels; you usually don't need to be a member, but you do need to book, and rackets and balls can be hired almost everywhere ({f["alg"]}). The area's resorts offer holidays with coaching and tournaments, and thanks to the climate the courts are used all year round ({f["vdl"]}).</p>
<h2>Dubai: over 900 courts in one city</h2>
<p>According to the UAE padel association, Dubai has more than 250 facilities and over 900 courts ({f["dxb"]}). Summers are very hot: the best period runs from October to April. If your plan charges for roaming outside your home zone, data there can get expensive.</p>
<h2>How to book a court abroad</h2>
<p>In Europe and many other countries clubs use Playtomic: you search for the city, see the free slots and pay in the app. The app also helps you find players of your level to complete a match. Book a few days ahead at weekends and in high season.</p>
<h2>Mobile data abroad: when you need an eSIM</h2>
<p>If your SIM is from an EU country, "roam like at home" applies across the EU, Iceland, Liechtenstein and Norway: you use your phone as you do at home at no extra cost, and the rule has been extended until 2032 ({f["ue"]}). Since Brexit the UK is no longer covered: some operators still include it, others don't, so check before you go ({f["uk"]}). For the UAE, the US, Mexico or Argentina a local or travel eSIM is usually the cheapest way to use apps, maps and Playtomic without bill shocks.</p>{box}
<h2>Your racket on the plane</h2>
<p>A padel racket is at most 45.5 cm long, so it usually fits in a cabin trolley or a racket bag, but check your airline's hand luggage size and rules. If you'd rather not carry it, many clubs rent them out. If you're thinking of buying a new one for the trip, browse the <a href="{rac}">racket sheets</a> or take the <a href="{trova}">quiz</a> to find the right one for you.</p>
<h2>Watching the pros live</h2>
<p>The 2026 Premier Padel calendar featured 26 tournaments in 18 countries across Europe, the Middle East, Africa and the Americas ({f["pp"]}). The 2027 season opens in Madrid with the Hexagon Cup, 21–24 January at the Caja Mágica ({f["hex"]}). Combining a holiday with a tournament is a great way to watch the best and play in the same days.</p>
<p class="note">Sources: {f["gpr"]}; {f["pad"]}; {f["fip"]}; {f["alg"]}; {f["vdl"]}; {f["dxb"]}; {f["ue"]}; {f["uk"]}; {f["pp"]}; {f["hex"]}.</p>''',
              f'''<p><b>El pádel ya se juega en todo el mundo: a finales de 2025 había 58.334 pistas, seis veces más que en 2016. Los destinos más cómodos para unas vacaciones con pala son España, Portugal y Francia, donde con una SIM de la UE navegas sin costes extra; para Dubái, Reino Unido o América conviene organizar también internet. Aquí tienes adónde ir, cómo reservar pista y qué llevar.</b></p>
<h2>Dónde jugar: los destinos de un vistazo</h2>{t}
<p class="note">Fuentes en los apartados de abajo.</p>
<h2>España: la capital del pádel</h2>
<p>Con unas 17.300 pistas, España es el país con más instalaciones del mundo, por delante de Italia, que ha superado las 10.000 ({f["fip"]}). Madrid, Barcelona, Valencia y la costa andaluza tienen clubes por todas partes, a menudo abiertos hasta tarde. Según el informe de Playtomic España sigue siendo la primera en número de pistas, pero su fase de crecimiento por nuevas aperturas ha terminado: hoy es un mercado maduro y con mucha oferta ({f["pad"]}).</p>
<h2>Portugal: el Algarve entre resorts y clubes</h2>
<p>En el Algarve hay pistas en muchos clubes y hoteles; normalmente no hace falta ser socio, pero sí reservar, y casi en todas partes se pueden alquilar palas y pelotas ({f["alg"]}). Los resorts de la zona ofrecen vacaciones con clases y torneos, y gracias al clima las pistas se usan todo el año ({f["vdl"]}).</p>
<h2>Dubái: más de 900 pistas en una sola ciudad</h2>
<p>Según la asociación de pádel de los Emiratos, en Dubái hay más de 250 instalaciones y más de 900 pistas ({f["dxb"]}). En verano hace mucho calor: la mejor época va de octubre a abril. Los Emiratos están fuera de la Unión Europea, así que el roaming de tu SIM puede salir caro.</p>
<h2>Cómo reservar pista en el extranjero</h2>
<p>En Europa y en muchos otros países los clubes usan Playtomic: buscas la ciudad, ves las horas libres y pagas desde la app. También permite encontrar jugadores de tu nivel para completar partido. Reserva con unos días de antelación los fines de semana y en temporada alta.</p>
<h2>Internet de viaje: cuándo hace falta una eSIM</h2>
<p>En los países de la Unión Europea, Islandia, Liechtenstein y Noruega rige el "roaming como en casa": llamas y navegas como en tu país, sin costes extra, y la norma se ha prorrogado hasta 2032 ({f["ue"]}). Reino Unido ya no entra en esta regla tras el Brexit: algunos operadores lo incluyen y otros no, así que compruébalo antes de salir ({f["uk"]}). Para Emiratos, Estados Unidos, México o Argentina conviene una eSIM local o de viaje, para usar apps, mapas y Playtomic sin sustos en la factura.</p>{box}
<h2>La pala en el avión</h2>
<p>Una pala de pádel mide como máximo 45,5 cm, así que normalmente cabe en una maleta de cabina o en un paletero, pero comprueba las medidas y normas de equipaje de mano de tu aerolínea. Si no quieres llevarla, muchos clubes la alquilan. Si piensas comprar una nueva para el viaje, mira las <a href="{rac}">fichas de palas</a> o haz el <a href="{trova}">test</a> para encontrar la tuya.</p>
<h2>Ver a los profesionales en directo</h2>
<p>El calendario Premier Padel 2026 incluía 26 torneos en 18 países de Europa, Oriente Medio, África y América ({f["pp"]}). La temporada 2027 arranca en Madrid con la Hexagon Cup, del 21 al 24 de enero en la Caja Mágica ({f["hex"]}). Combinar un viaje con un torneo es una buena forma de ver a los mejores y jugar esos mismos días.</p>
<p class="note">Fuentes: {f["gpr"]}; {f["pad"]}; {f["fip"]}; {f["alg"]}; {f["vdl"]}; {f["dxb"]}; {f["ue"]}; {f["uk"]}; {f["pp"]}; {f["hex"]}.</p>''',
              f'''<p><b>Le padel se joue désormais partout dans le monde : fin 2025, on comptait 58 334 terrains, six fois plus qu'en 2016. Les destinations les plus simples pour des vacances avec raquette sont l'Espagne et le Portugal, où une SIM européenne fonctionne sans frais ; pour Dubaï, le Royaume-Uni ou les Amériques, mieux vaut aussi prévoir internet. Voici où aller, comment réserver un terrain et quoi emporter.</b></p>
<h2>Où jouer : les destinations en un coup d'œil</h2>{t}
<p class="note">Sources dans les paragraphes ci-dessous.</p>
<h2>Espagne : la capitale du padel</h2>
<p>Avec environ 17 300 terrains, l'Espagne est le pays le mieux équipé au monde, devant l'Italie qui a dépassé les 10 000 ({f["fip"]}). Madrid, Barcelone, Valence et la côte andalouse ont des clubs partout, souvent ouverts tard le soir. Selon le rapport Playtomic, l'Espagne reste première en nombre de terrains, mais sa phase de croissance par nouvelles ouvertures est terminée : c'est aujourd'hui un marché mûr, avec une offre abondante ({f["pad"]}).</p>
<h2>Portugal : l'Algarve entre resorts et clubs</h2>
<p>En Algarve, de nombreux clubs et hôtels ont des terrains ; il n'est généralement pas nécessaire d'être membre, mais il faut réserver, et on peut louer raquettes et balles presque partout ({f["alg"]}). Les resorts de la région proposent des séjours avec cours et tournois, et grâce au climat les terrains servent toute l'année ({f["vdl"]}).</p>
<h2>Dubaï : plus de 900 terrains dans une seule ville</h2>
<p>Selon l'association de padel des Émirats, Dubaï compte plus de 250 installations et plus de 900 terrains ({f["dxb"]}). L'été est très chaud : la meilleure période va d'octobre à avril. Les Émirats sont hors de l'Union européenne, donc l'itinérance de votre SIM peut coûter cher.</p>
<h2>Comment réserver un terrain à l'étranger</h2>
<p>En Europe et dans de nombreux autres pays, les clubs utilisent Playtomic : vous cherchez la ville, voyez les créneaux libres et payez dans l'application. Elle permet aussi de trouver des joueurs de votre niveau pour compléter une partie. Réservez quelques jours à l'avance le week-end et en haute saison.</p>
<h2>Internet en voyage : quand prendre une eSIM</h2>
<p>Dans les pays de l'Union européenne, en Islande, au Liechtenstein et en Norvège s'applique le « roaming comme à la maison » : vous appelez et naviguez comme chez vous, sans frais supplémentaires, et la règle a été prolongée jusqu'en 2032 ({f["ue"]}). Le Royaume-Uni n'est plus couvert depuis le Brexit : certains opérateurs l'incluent, d'autres non, vérifiez avant de partir ({f["uk"]}). Pour les Émirats, les États-Unis, le Mexique ou l'Argentine, une eSIM locale ou de voyage est la solution la plus simple pour utiliser applis, cartes et Playtomic sans mauvaise surprise sur la facture.</p>{box}
<h2>La raquette dans l'avion</h2>
<p>Une raquette de padel mesure au maximum 45,5 cm : elle entre en général dans une valise cabine ou un sac à raquettes, mais vérifiez les dimensions et règles du bagage à main de votre compagnie. Si vous préférez ne pas l'emporter, beaucoup de clubs en louent. Si vous pensez en acheter une nouvelle pour le voyage, consultez les <a href="{rac}">fiches raquettes</a> ou faites le <a href="{trova}">quiz</a> pour trouver la vôtre.</p>
<h2>Voir les pros en direct</h2>
<p>Le calendrier Premier Padel 2026 comptait 26 tournois dans 18 pays d'Europe, du Moyen-Orient, d'Afrique et des Amériques ({f["pp"]}). La saison 2027 s'ouvre à Madrid avec la Hexagon Cup, du 21 au 24 janvier à la Caja Mágica ({f["hex"]}). Associer des vacances à un tournoi est un bon moyen de voir les meilleurs et de jouer les mêmes jours.</p>
<p class="note">Sources : {f["gpr"]} ; {f["pad"]} ; {f["fip"]} ; {f["alg"]} ; {f["vdl"]} ; {f["dxb"]} ; {f["ue"]} ; {f["uk"]} ; {f["pp"]} ; {f["hex"]}.</p>''')

    qa = [(L("Dove si gioca di più a padel in Europa?", "Where is padel most popular in Europe?", "¿Dónde se juega más al pádel en Europa?", "Où joue-t-on le plus au padel en Europe ?"),
           L("In Spagna, con circa 17.300 campi, seguita dall'Italia con oltre 10.000. Nel 2025 la Francia è stata il paese che ha aperto più campi.",
             "In Spain, with around 17,300 courts, followed by Italy with over 10,000. In 2025 France was the country that built the most new courts.",
             "En España, con unas 17.300 pistas, seguida de Italia con más de 10.000. En 2025 Francia fue el país que abrió más pistas.",
             "En Espagne, avec environ 17 300 terrains, suivie de l'Italie avec plus de 10 000. En 2025, la France est le pays qui a ouvert le plus de terrains.")),
          (L("Come si prenota un campo da padel all'estero?", "How do you book a padel court abroad?", "¿Cómo se reserva una pista de pádel en el extranjero?", "Comment réserver un terrain de padel à l'étranger ?"),
           L("Quasi ovunque con l'app Playtomic, oppure contattando il club. Spesso non serve essere soci e si possono noleggiare racchette e palline.",
             "Almost everywhere through the Playtomic app, or by contacting the club. You often don't need to be a member, and rackets and balls can be hired.",
             "Casi en todas partes con la app Playtomic o contactando con el club. A menudo no hace falta ser socio y se pueden alquilar palas y pelotas.",
             "Presque partout via l'application Playtomic, ou en contactant le club. Souvent, pas besoin d'être membre, et on peut louer raquettes et balles.")),
          (L("Serve una eSIM per giocare a padel in Spagna?", "Do I need an eSIM to play padel in Spain?", "¿Hace falta una eSIM para jugar al pádel en Portugal?", "Faut-il une eSIM pour jouer au padel en Espagne ?"),
           L("No: con una SIM di un paese UE in Spagna vale il roaming come a casa, senza costi extra. La eSIM conviene fuori dall'UE, per esempio a Dubai o negli Stati Uniti.",
             "Not with an EU SIM: roam like at home applies in Spain at no extra cost. An eSIM is worth it outside the EU, for example in Dubai or the United States, or if your plan charges for roaming.",
             "No: con una SIM de un país de la UE en Portugal rige el roaming como en casa, sin costes extra. La eSIM conviene fuera de la UE, por ejemplo en Dubái o Estados Unidos.",
             "Non : avec une SIM d'un pays de l'UE, le roaming comme à la maison s'applique en Espagne sans frais. L'eSIM est utile hors UE, par exemple à Dubaï ou aux États-Unis."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Giocare a padel all'estero: dove andare e come organizzarsi", "Playing padel abroad: where to go and how to plan your trip",
               "Jugar al pádel en el extranjero: adónde ir y cómo organizarse", "Jouer au padel à l'étranger : où aller et comment s'organiser")
    desc = L("Spagna, Portogallo, Dubai e le altre mete per giocare a padel in vacanza: come prenotare, la racchetta in aereo e internet senza roaming.",
             "Spain, Portugal, Dubai and other padel holiday destinations: how to book a court, your racket on the plane and mobile data abroad.",
             "España, Portugal, Dubái y otros destinos para jugar al pádel de vacaciones: cómo reservar, la pala en el avión e internet sin roaming.",
             "Espagne, Portugal, Dubaï et autres destinations padel : réserver un terrain, la raquette en avion et internet sans frais d'itinérance.")
    scrivi_articolo(ES_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Padel all'estero", "Padel abroad", "Pádel en el extranjero", "Padel à l'étranger"), corpo + faq_htm, ld_extra=[faq_ld])
    return ES_SLUG, titolo, L("Le mete migliori, come prenotare e come restare connessi.", "The best destinations, how to book and how to stay connected.",
                              "Los mejores destinos, cómo reservar y cómo estar conectado.", "Les meilleures destinations, réserver et rester connecté.")
