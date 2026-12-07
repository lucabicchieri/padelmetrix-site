"""Articolo: integratori per chi gioca a padel, cosa dicono gli studi (dicembre 2026). Importato da genera_articoli.

Il link DoctorQuality (Awin) compare solo nella versione italiana: il negozio vende in Italia.
"""
import sito as S
from sito import L, P

IN_SLUG = "integratori-padel-cosa-serve-davvero"
S.SLUG[IN_SLUG] = ("padel-supplements-what-actually-works", "suplementos-padel-que-funciona-de-verdad")
S.SLUG_FR[IN_SLUG] = "complements-alimentaires-padel-ce-qui-marche-vraiment"

DQ = "https://www.awin1.com/cread.php?awinmid=121176&amp;awinaffid=3179026&amp;ued=https%3A%2F%2Fwww.doctorquality.it%2Fcategoria-prodotto%2Fintegratori-e-vitamine%2F"

IF = {
    "caf26": ("Conejero et al., Padel Scientific Journal 2026", "https://revista-padel.unex.es/index.php/padel/article/download/2433/2171/8088"),
    "caf19": ("Müller et al., Rev. Bras. Ciênc. Esporte 2019", "https://www.redalyc.org/journal/4013/401359222004/401359222004.pdf"),
    "toro": ("Toro-Román et al., Nutrients 2023", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10459596"),
    "efsa": ("EFSA, caffeina", "https://www.efsa.europa.eu/en/topics/topic/caffeine"),
    "issn": ("ISSN, creatina (Antonio et al. 2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7871530"),
    "ais": ("AIS Sports Supplement Framework", "https://ausport.gov.au/ais/nutrition/supplements/group_a"),
    "idr": ("Nutrients 2024, idratazione nel padel", "https://www.mdpi.com/2072-6643/16/20/3513"),
    "coch": ("Cochrane 2020, magnesio e crampi", "https://www.cochrane.org/evidence/CD009402_magnesium-skeletal-muscle-cramps"),
    "shaw": ("Shaw et al., Am J Clin Nutr 2017", "https://pubmed.ncbi.nlm.nih.gov/27852613/"),
    "ioc": ("CIO, consensus sugli integratori 2018", "https://pubmed.ncbi.nlm.nih.gov/29540367/"),
}


def art_integratori(db, fonte, faq, scrivi_articolo, tab):
    f = {k: fonte(u, n) for k, (n, u) in IF.items()}
    epi, over, durata = P("guide", "racchetta-padel-epicondilite"), P("articoli", "padel-over-50-racchetta-consigli"), P("selettore")

    SOL, PRE, SCA = (L("solide", "strong", "sólidas", "solides"), L("preliminari nel padel", "preliminary in padel", "preliminares en pádel", "préliminaires au padel"),
                     L("scarse", "weak", "escasas", "faibles"))
    t = tab([L("Integratore", "Supplement", "Suplemento", "Complément"), L("A cosa può servire", "What it may help with", "Para qué puede servir", "À quoi il peut servir"),
             L("Prove", "Evidence", "Evidencia", "Preuves"), L("Per chi ha senso", "Who it makes sense for", "Para quién tiene sentido", "Pour qui")], [
        (L("Acqua e sali minerali", "Water and electrolytes", "Agua y sales minerales", "Eau et sels minéraux"), L("Reintegrare il sudore", "Replacing sweat losses", "Reponer el sudor", "Compenser la sueur"), SOL,
         L("Estate, partite lunghe, tornei", "Summer, long matches, tournaments", "Verano, partidos largos, torneos", "Été, longs matchs, tournois")),
        (L("Caffeina", "Caffeine", "Cafeína", "Caféine"), L("Reattività, potenza dei colpi", "Reaction time, shot power", "Reactividad, potencia de golpeo", "Réactivité, puissance de frappe"), SOL + " · " + PRE,
         L("Partite importanti, non la sera tardi", "Important matches, not late in the evening", "Partidos importantes, no de noche", "Matchs importants, pas tard le soir")),
        (L("Creatina", "Creatine", "Creatina", "Créatine"), L("Sforzi brevi e ripetuti, allenamento in palestra", "Short repeated efforts, gym training", "Esfuerzos cortos y repetidos, gimnasio", "Efforts courts et répétés, musculation"), SOL,
         L("Chi gioca spesso e si allena anche in palestra", "Frequent players who also train in the gym", "Quien juega a menudo y también entrena en el gimnasio", "Joueurs réguliers qui font aussi de la musculation")),
        (L("Proteine in polvere", "Protein powder", "Proteína en polvo", "Protéines en poudre"), L("Comodità, se la dieta non basta", "Convenience, if your diet falls short", "Comodidad, si la dieta no llega", "Praticité, si l'alimentation ne suffit pas"), SOL,
         L("Solo se con il cibo non arrivi al fabbisogno", "Only if food alone doesn't cover your needs", "Solo si con la comida no cubres tus necesidades", "Seulement si l'alimentation ne couvre pas vos besoins")),
        (L("Vitamina D", "Vitamin D", "Vitamina D", "Vitamine D"), L("Correggere una carenza", "Correcting a deficiency", "Corregir una carencia", "Corriger une carence"), SOL,
         L("Solo con carenza accertata dalle analisi", "Only with a deficiency confirmed by a blood test", "Solo con carencia confirmada por análisis", "Seulement avec une carence confirmée par une prise de sang")),
        (L("Collagene + vitamina C", "Collagen + vitamin C", "Colágeno + vitamina C", "Collagène + vitamine C"), L("Tendini e legamenti", "Tendons and ligaments", "Tendones y ligamentos", "Tendons et ligaments"), L("iniziali", "early", "iniciales", "initiales"),
         L("Da valutare con il medico, non è una cura", "Discuss with your doctor; it's not a treatment", "A valorar con el médico, no es un tratamiento", "À voir avec le médecin, ce n'est pas un traitement")),
        (L("Magnesio", "Magnesium", "Magnesio", "Magnésium"), L("Crampi", "Cramps", "Calambres", "Crampes"), SCA,
         L("Utile solo in caso di carenza", "Only useful if you're deficient", "Útil solo en caso de carencia", "Utile seulement en cas de carence")),
    ])

    dq_box = ""
    if S.lang() == "it":
        dq_box = (f'<div class="box" style="border:2px solid #C6F432;border-radius:12px;padding:20px 24px;margin:28px 0;background:#F4FBE3"><b>Dove comprarli</b><br>'
                  f'Sali minerali, creatina, caffeina in compresse, proteine e vitamina D si trovano in farmacia o nelle farmacie online. '
                  f'Prima di comprare, controlla in etichetta la dose per porzione e se il prodotto è adatto agli sportivi che fanno gare.'
                  f'<br><a class="btn" style="margin-top:12px;display:inline-block" href="{DQ}" rel="sponsored nofollow noopener" target="_blank">Vedi gli integratori su DoctorQuality</a>'
                  f' <span class="note" style="font-size:.8em;margin-left:6px">Link affiliato</span></div>')

    corpo = L(f'''<p><b>Per giocare a padel non serve nessun integratore: la base è mangiare in modo vario, bere e dormire bene. Pochi prodotti hanno prove scientifiche solide: la caffeina, la creatina e i sali minerali quando sudi molto. Per altri, come il magnesio contro i crampi, le prove sono scarse. Ecco cosa dicono gli studi, compresi i pochi fatti proprio sul padel.</b></p>
<h2>Cosa usano i giocatori di padel</h2>
<p>Uno studio spagnolo su 123 giocatori (94 uomini e 29 donne) ha rilevato che tra gli uomini l'integratore più usato è la creatina (circa il 15%), tra le donne i complessi vitaminici (circa il 10%). L'uso di creatina, proteine e bevande sportive cresce con il livello di gioco, e i giocatori amatoriali spesso non adattano la dieta all'impegno fisico del padel ({f["toro"]}).</p>
<h2>Gli integratori in sintesi</h2>{t}
<p class="note">"Solide" vuol dire che l'Australian Institute of Sport li mette nel gruppo A, quello con prove forti per usi specifici nello sport ({f["ais"]}). Quasi nessuno studio però riguarda il padel.</p>
<h2>Caffeina: l'unico integratore studiato nel padel</h2>
<p>In uno studio del 2026 su 6 giocatori professionisti, 3 mg di caffeina per kg di peso presi un'ora prima hanno aumentato la velocità dello smash (144 contro 137 km/h), l'altezza del salto e la reattività (380 contro 397 millisecondi) rispetto al placebo. Forza della presa e scatti non sono cambiati. Gli autori stessi parlano di risultati preliminari, visto il campione piccolo ({f["caf26"]}). Uno studio brasiliano del 2019 su 12 giocatori amatoriali aveva già trovato effetti su un test di precisione, senza differenze su frequenza cardiaca e fatica percepita ({f["caf19"]}).</p>
<p>Per un adulto sano, secondo l'EFSA, una singola dose fino a 200 mg (circa 3 mg/kg per una persona di 70 kg) e fino a 400 mg al giorno da tutte le fonti non destano preoccupazioni. Già 100 mg vicino all'ora di dormire però possono peggiorare il sonno: se giochi alle 21, pensaci ({f["efsa"]}). Un espresso contiene circa 80 mg di caffeina: spesso basta un caffè, senza compresse.</p>
<h2>Creatina: utile se ti alleni anche fuori dal campo</h2>
<p>È l'integratore sportivo più studiato in assoluto. La società internazionale di nutrizione sportiva (ISSN) la considera ben tollerata alle dosi consigliate, 3–5 g al giorno ({f["issn"]}). Aiuta negli sforzi brevi e ripetuti e nell'allenamento di forza; nel padel non ci sono ancora studi specifici, quindi ha più senso per chi gioca spesso e fa anche palestra.</p>
<h2>Sali minerali e acqua: dipende da quanto sudi</h2>
<p>Una perdita di liquidi pari al 2% del peso corporeo basta a peggiorare la prestazione. In uno studio su giocatori di padel over 70, dopo 90 minuti di allenamento la perdita media di peso è stata di 390 g, e bevendo a sete l'idratazione è rimasta adeguata ({f["idr"]}). Per una partita amatoriale di un'ora e mezza di solito basta l'acqua; i sali minerali servono d'estate, nei campi coperti molto caldi, nei tornei con più partite al giorno o se sudi tanto ({f["ais"]}).</p>
<h2>Magnesio e crampi: le prove non ci sono</h2>
<p>Una revisione Cochrane del 2020 conclude che il magnesio difficilmente previene i crampi negli adulti più avanti con gli anni; per i crampi da sforzo mancano studi ({f["coch"]}). I crampi in partita dipendono spesso da fatica e caldo: riposo, idratazione e allenamento contano più delle bustine.</p>
<h2>Collagene e tendini: un'idea interessante, non una cura</h2>
<p>In uno studio su 8 uomini, 15 g di gelatina arricchita con vitamina C presi un'ora prima di un esercizio leggero hanno raddoppiato un indicatore della produzione di collagene nel sangue ({f["shaw"]}). È un risultato iniziale: non dimostra che il collagene guarisca l'epicondilite o eviti gli infortuni. Se hai male al gomito, parti dalla <a href="{epi}">guida sul gomito del tennista</a> e da un medico o fisioterapista.</p>
<h2>Proteine e vitamina D</h2>
<p>Le proteine in polvere sono una comodità, non una necessità: servono solo se con i pasti non arrivi al fabbisogno. La vitamina D ha senso solo se le analisi mostrano una carenza ({f["ais"]}).</p>
<h2>Attenzione a cosa compri</h2>
<p>Il Comitato Olimpico Internazionale ricorda che alcuni integratori possono contenere, senza dichiararlo, sostanze vietate dall'antidoping ({f["ioc"]}). Se giochi tornei FITP, preferisci prodotti certificati per gli sportivi. E chiedi al medico prima di iniziare se prendi farmaci, hai problemi di cuore, pressione o reni, o sei in gravidanza.</p>{dq_box}
<p>Per giocare a lungo senza farsi male contano anche la racchetta e le scarpe: leggi i <a href="{over}">consigli per chi gioca dopo i 50 anni</a> o trova il modello adatto a te con il <a href="{durata}">quiz</a>.</p>
<p class="note">Fonti: {f["toro"]}; {f["caf26"]}; {f["caf19"]}; {f["efsa"]}; {f["issn"]}; {f["ais"]}; {f["idr"]}; {f["coch"]}; {f["shaw"]}; {f["ioc"]}. Questo articolo è informativo e non sostituisce il parere di un medico o di un nutrizionista.</p>''',
              f'''<p><b>You don't need any supplement to play padel: the foundation is a varied diet, drinking enough and sleeping well. Only a few products have strong scientific evidence: caffeine, creatine and electrolytes when you sweat a lot. For others, such as magnesium for cramps, the evidence is weak. Here's what the studies say, including the few carried out on padel itself.</b></p>
<h2>What padel players take</h2>
<p>A Spanish study of 123 players (94 men and 29 women) found that creatine is the most used supplement among men (about 15%) and vitamin complexes among women (about 10%). Use of creatine, protein and sports drinks rises with playing level, and amateur players often don't adapt their diet to the physical demands of padel ({f["toro"]}).</p>
<h2>Supplements at a glance</h2>{t}
<p class="note">"Strong" means the Australian Institute of Sport places them in Group A, the one with strong evidence for specific uses in sport ({f["ais"]}). Almost none of the studies, however, involve padel.</p>
<h2>Caffeine: the only supplement studied in padel</h2>
<p>In a 2026 study of 6 professional players, 3 mg of caffeine per kg of body weight taken an hour beforehand increased smash speed (144 vs 137 km/h), jump height and reaction time (380 vs 397 milliseconds) compared with a placebo. Grip strength and sprints didn't change. The authors themselves call the results preliminary, given the small sample ({f["caf26"]}). A 2019 Brazilian study of 12 amateur players had already found effects on a precision test, with no differences in heart rate or perceived effort ({f["caf19"]}).</p>
<p>For a healthy adult, according to EFSA, a single dose of up to 200 mg (about 3 mg/kg for a 70 kg person) and up to 400 mg a day from all sources raise no safety concerns. But as little as 100 mg close to bedtime can disturb sleep: worth remembering if you play at 9 pm ({f["efsa"]}). An espresso contains about 80 mg of caffeine: a coffee is often enough, no tablets needed.</p>
<h2>Creatine: useful if you also train off court</h2>
<p>It's the most studied sports supplement of all. The International Society of Sports Nutrition (ISSN) considers it well tolerated at the recommended doses of 3–5 g a day ({f["issn"]}). It helps with short, repeated efforts and strength training; there are no padel-specific studies yet, so it makes most sense for people who play often and also go to the gym.</p>
<h2>Electrolytes and water: it depends how much you sweat</h2>
<p>Losing fluid equal to 2% of body weight is enough to impair performance. In a study of padel players over 70, average weight loss after 90 minutes of training was 390 g, and drinking to thirst kept them adequately hydrated ({f["idr"]}). For a 90-minute amateur match water is usually enough; electrolytes are useful in summer, on very hot indoor courts, in tournaments with several matches a day or if you sweat heavily ({f["ais"]}).</p>
<h2>Magnesium and cramps: the evidence isn't there</h2>
<p>A 2020 Cochrane review concludes that magnesium is unlikely to prevent cramps in older adults; for exercise-related cramps, studies are lacking ({f["coch"]}). Cramps during a match are often down to fatigue and heat: rest, hydration and training matter more than sachets.</p>
<h2>Collagen and tendons: an interesting idea, not a treatment</h2>
<p>In a study of 8 men, 15 g of vitamin C-enriched gelatin taken an hour before light exercise doubled a blood marker of collagen production ({f["shaw"]}). It's an early result: it doesn't show that collagen heals tennis elbow or prevents injuries. If your elbow hurts, start with the <a href="{epi}">tennis elbow guide</a> and a doctor or physiotherapist.</p>
<h2>Protein and vitamin D</h2>
<p>Protein powder is a convenience, not a necessity: it's only useful if your meals don't cover your needs. Vitamin D only makes sense if a blood test shows a deficiency ({f["ais"]}).</p>
<h2>Be careful what you buy</h2>
<p>The International Olympic Committee points out that some supplements may contain undeclared substances banned under anti-doping rules ({f["ioc"]}). If you play official tournaments, choose products certified for athletes. And ask your doctor before starting if you take medication, have heart, blood pressure or kidney problems, or are pregnant.</p>
<p>The racket and shoes also matter if you want to keep playing without injuries: read our <a href="{over}">tips for players over 50</a> or find the right model with the <a href="{durata}">quiz</a>.</p>
<p class="note">Sources: {f["toro"]}; {f["caf26"]}; {f["caf19"]}; {f["efsa"]}; {f["issn"]}; {f["ais"]}; {f["idr"]}; {f["coch"]}; {f["shaw"]}; {f["ioc"]}. This article is for information only and is not a substitute for advice from a doctor or nutritionist.</p>''',
              f'''<p><b>Para jugar al pádel no hace falta ningún suplemento: la base es comer variado, beber y dormir bien. Pocos productos tienen evidencia científica sólida: la cafeína, la creatina y las sales minerales cuando sudas mucho. Para otros, como el magnesio contra los calambres, la evidencia es escasa. Esto es lo que dicen los estudios, incluidos los pocos hechos en el propio pádel.</b></p>
<h2>Qué toman los jugadores de pádel</h2>
<p>Un estudio español con 123 jugadores (94 hombres y 29 mujeres) encontró que entre los hombres el suplemento más usado es la creatina (alrededor del 15%) y entre las mujeres los complejos vitamínicos (alrededor del 10%). El uso de creatina, proteínas y bebidas deportivas aumenta con el nivel de juego, y los jugadores amateur a menudo no adaptan la dieta a la exigencia física del pádel ({f["toro"]}).</p>
<h2>Los suplementos de un vistazo</h2>{t}
<p class="note">"Sólidas" significa que el Australian Institute of Sport los sitúa en el grupo A, el de evidencia fuerte para usos concretos en el deporte ({f["ais"]}). Sin embargo, casi ningún estudio se refiere al pádel.</p>
<h2>Cafeína: el único suplemento estudiado en pádel</h2>
<p>En un estudio de 2026 con 6 jugadores profesionales, 3 mg de cafeína por kg de peso tomados una hora antes aumentaron la velocidad del remate (144 frente a 137 km/h), la altura del salto y la reactividad (380 frente a 397 milisegundos) respecto al placebo. La fuerza de agarre y los sprints no cambiaron. Los propios autores hablan de resultados preliminares por lo pequeño de la muestra ({f["caf26"]}). Un estudio brasileño de 2019 con 12 jugadores amateur ya había encontrado efectos en una prueba de precisión, sin diferencias en frecuencia cardiaca ni esfuerzo percibido ({f["caf19"]}).</p>
<p>Para un adulto sano, según la EFSA, una dosis única de hasta 200 mg (unos 3 mg/kg para una persona de 70 kg) y hasta 400 mg al día de todas las fuentes no plantean problemas de seguridad. Pero ya 100 mg cerca de la hora de dormir pueden empeorar el sueño: tenlo en cuenta si juegas a las 21 h ({f["efsa"]}). Un espresso contiene unos 80 mg de cafeína: a menudo basta un café, sin pastillas.</p>
<h2>Creatina: útil si también entrenas fuera de la pista</h2>
<p>Es el suplemento deportivo más estudiado. La Sociedad Internacional de Nutrición Deportiva (ISSN) la considera bien tolerada a las dosis recomendadas, 3–5 g al día ({f["issn"]}). Ayuda en esfuerzos cortos y repetidos y en el entrenamiento de fuerza; en pádel aún no hay estudios específicos, así que tiene más sentido para quien juega a menudo y además va al gimnasio.</p>
<h2>Sales minerales y agua: depende de cuánto sudes</h2>
<p>Perder líquidos equivalentes al 2% del peso corporal basta para empeorar el rendimiento. En un estudio con jugadores de pádel mayores de 70 años, tras 90 minutos de entrenamiento la pérdida media de peso fue de 390 g, y bebiendo según la sed la hidratación se mantuvo adecuada ({f["idr"]}). Para un partido amateur de hora y media suele bastar el agua; las sales minerales sirven en verano, en pistas cubiertas muy calurosas, en torneos con varios partidos al día o si sudas mucho ({f["ais"]}).</p>
<h2>Magnesio y calambres: no hay pruebas</h2>
<p>Una revisión Cochrane de 2020 concluye que es poco probable que el magnesio prevenga los calambres en adultos mayores; para los calambres por esfuerzo faltan estudios ({f["coch"]}). Los calambres en partido suelen deberse al cansancio y al calor: descanso, hidratación y entrenamiento cuentan más que los sobres.</p>
<h2>Colágeno y tendones: una idea interesante, no un tratamiento</h2>
<p>En un estudio con 8 hombres, 15 g de gelatina enriquecida con vitamina C tomados una hora antes de un ejercicio ligero duplicaron un indicador de producción de colágeno en sangre ({f["shaw"]}). Es un resultado inicial: no demuestra que el colágeno cure la epicondilitis ni evite lesiones. Si te duele el codo, empieza por la <a href="{epi}">guía del codo de tenista</a> y por un médico o fisioterapeuta.</p>
<h2>Proteínas y vitamina D</h2>
<p>La proteína en polvo es una comodidad, no una necesidad: solo sirve si con las comidas no cubres tus necesidades. La vitamina D solo tiene sentido si un análisis muestra una carencia ({f["ais"]}).</p>
<h2>Cuidado con lo que compras</h2>
<p>El Comité Olímpico Internacional recuerda que algunos suplementos pueden contener, sin declararlo, sustancias prohibidas por el antidopaje ({f["ioc"]}). Si juegas torneos oficiales, elige productos certificados para deportistas. Y consulta al médico antes de empezar si tomas medicamentos, tienes problemas de corazón, tensión o riñón, o estás embarazada.</p>
<p>Para jugar muchos años sin lesionarte también cuentan la pala y las zapatillas: lee los <a href="{over}">consejos para jugar a partir de los 50</a> o encuentra el modelo adecuado con el <a href="{durata}">test</a>.</p>
<p class="note">Fuentes: {f["toro"]}; {f["caf26"]}; {f["caf19"]}; {f["efsa"]}; {f["issn"]}; {f["ais"]}; {f["idr"]}; {f["coch"]}; {f["shaw"]}; {f["ioc"]}. Este artículo es informativo y no sustituye la opinión de un médico o nutricionista.</p>''',
              f'''<p><b>Pour jouer au padel, aucun complément n'est nécessaire : la base, c'est une alimentation variée, bien boire et bien dormir. Peu de produits ont des preuves scientifiques solides : la caféine, la créatine et les sels minéraux quand on transpire beaucoup. Pour d'autres, comme le magnésium contre les crampes, les preuves sont faibles. Voici ce que disent les études, y compris les rares menées sur le padel.</b></p>
<h2>Ce que prennent les joueurs de padel</h2>
<p>Une étude espagnole sur 123 joueurs (94 hommes et 29 femmes) a montré que chez les hommes le complément le plus utilisé est la créatine (environ 15 %), chez les femmes les complexes vitaminiques (environ 10 %). L'usage de créatine, de protéines et de boissons sportives augmente avec le niveau de jeu, et les joueurs amateurs adaptent souvent mal leur alimentation aux exigences physiques du padel ({f["toro"]}).</p>
<h2>Les compléments en un coup d'œil</h2>{t}
<p class="note">« Solides » signifie que l'Australian Institute of Sport les classe dans le groupe A, celui des preuves fortes pour des usages précis dans le sport ({f["ais"]}). Presque aucune étude ne porte toutefois sur le padel.</p>
<h2>Caféine : le seul complément étudié au padel</h2>
<p>Dans une étude de 2026 sur 6 joueurs professionnels, 3 mg de caféine par kg de poids pris une heure avant ont augmenté la vitesse du smash (144 contre 137 km/h), la hauteur de saut et la réactivité (380 contre 397 millisecondes) par rapport au placebo. La force de préhension et les sprints n'ont pas changé. Les auteurs parlent eux-mêmes de résultats préliminaires, vu le petit échantillon ({f["caf26"]}). Une étude brésilienne de 2019 sur 12 joueurs amateurs avait déjà trouvé des effets sur un test de précision, sans différence de fréquence cardiaque ni d'effort perçu ({f["caf19"]}).</p>
<p>Pour un adulte en bonne santé, selon l'EFSA, une dose unique jusqu'à 200 mg (environ 3 mg/kg pour une personne de 70 kg) et jusqu'à 400 mg par jour toutes sources confondues ne posent pas de problème de sécurité. Mais 100 mg près de l'heure du coucher peuvent déjà perturber le sommeil : à garder en tête si vous jouez à 21 h ({f["efsa"]}). Un expresso contient environ 80 mg de caféine : un café suffit souvent, sans comprimés.</p>
<h2>Créatine : utile si vous vous entraînez aussi hors du terrain</h2>
<p>C'est le complément sportif le plus étudié. La Société internationale de nutrition sportive (ISSN) la juge bien tolérée aux doses recommandées, 3 à 5 g par jour ({f["issn"]}). Elle aide pour les efforts courts et répétés et le travail de force ; il n'existe pas encore d'étude spécifique au padel, elle a donc surtout du sens pour ceux qui jouent souvent et font aussi de la musculation.</p>
<h2>Sels minéraux et eau : tout dépend de votre transpiration</h2>
<p>Perdre l'équivalent de 2 % de son poids en liquide suffit à dégrader la performance. Dans une étude sur des joueurs de padel de plus de 70 ans, la perte de poids moyenne après 90 minutes d'entraînement était de 390 g, et en buvant selon la soif l'hydratation est restée correcte ({f["idr"]}). Pour un match amateur d'une heure et demie, l'eau suffit en général ; les sels minéraux sont utiles l'été, sur des terrains couverts très chauds, en tournoi avec plusieurs matchs par jour ou si vous transpirez beaucoup ({f["ais"]}).</p>
<h2>Magnésium et crampes : pas de preuves</h2>
<p>Une revue Cochrane de 2020 conclut que le magnésium a peu de chances de prévenir les crampes chez les adultes âgés ; pour les crampes liées à l'effort, les études manquent ({f["coch"]}). Les crampes en match viennent souvent de la fatigue et de la chaleur : repos, hydratation et entraînement comptent plus que les sachets.</p>
<h2>Collagène et tendons : une piste intéressante, pas un traitement</h2>
<p>Dans une étude sur 8 hommes, 15 g de gélatine enrichie en vitamine C pris une heure avant un exercice léger ont doublé un marqueur sanguin de production de collagène ({f["shaw"]}). C'est un résultat initial : il ne montre pas que le collagène guérit l'épicondylite ni qu'il évite les blessures. Si vous avez mal au coude, commencez par le <a href="{epi}">guide sur le tennis-elbow</a> et par un médecin ou un kinésithérapeute.</p>
<h2>Protéines et vitamine D</h2>
<p>Les protéines en poudre sont une commodité, pas une nécessité : elles ne servent que si vos repas ne couvrent pas vos besoins. La vitamine D n'a de sens qu'en cas de carence confirmée par une prise de sang ({f["ais"]}).</p>
<h2>Attention à ce que vous achetez</h2>
<p>Le Comité international olympique rappelle que certains compléments peuvent contenir, sans le déclarer, des substances interdites par l'antidopage ({f["ioc"]}). Si vous jouez des tournois officiels, choisissez des produits certifiés pour les sportifs. Et demandez l'avis de votre médecin avant de commencer si vous prenez des médicaments, avez des problèmes cardiaques, de tension ou de reins, ou êtes enceinte.</p>
<p>La raquette et les chaussures comptent aussi pour jouer longtemps sans blessure : lisez nos <a href="{over}">conseils pour jouer après 50 ans</a> ou trouvez le bon modèle avec le <a href="{durata}">quiz</a>.</p>
<p class="note">Sources : {f["toro"]} ; {f["caf26"]} ; {f["caf19"]} ; {f["efsa"]} ; {f["issn"]} ; {f["ais"]} ; {f["idr"]} ; {f["coch"]} ; {f["shaw"]} ; {f["ioc"]}. Cet article est informatif et ne remplace pas l'avis d'un médecin ou d'un nutritionniste.</p>''')

    qa = [(L("Quali integratori servono per giocare a padel?", "Which supplements do you need for padel?", "¿Qué suplementos hacen falta para jugar al pádel?", "Quels compléments faut-il pour jouer au padel ?"),
           L("Nessuno è indispensabile. Quelli con prove più solide sono caffeina, creatina e sali minerali quando si suda molto; vitamina D e proteine solo in caso di carenza o dieta insufficiente.",
             "None is essential. Those with the strongest evidence are caffeine, creatine and electrolytes when you sweat a lot; vitamin D and protein only if you're deficient or your diet falls short.",
             "Ninguno es imprescindible. Los que tienen más evidencia son la cafeína, la creatina y las sales minerales cuando se suda mucho; vitamina D y proteínas solo en caso de carencia o dieta insuficiente.",
             "Aucun n'est indispensable. Ceux qui ont les preuves les plus solides sont la caféine, la créatine et les sels minéraux quand on transpire beaucoup ; vitamine D et protéines seulement en cas de carence ou d'alimentation insuffisante.")),
          (L("La caffeina migliora le prestazioni nel padel?", "Does caffeine improve padel performance?", "¿La cafeína mejora el rendimiento en pádel?", "La caféine améliore-t-elle les performances au padel ?"),
           L("In uno studio del 2026 su 6 professionisti, 3 mg/kg un'ora prima hanno aumentato velocità dello smash, salto e reattività. Sono risultati preliminari; per un adulto sano l'EFSA considera sicura una dose singola fino a 200 mg.",
             "In a 2026 study of 6 professionals, 3 mg/kg an hour beforehand increased smash speed, jump height and reaction time. The results are preliminary; for a healthy adult EFSA considers a single dose of up to 200 mg safe.",
             "En un estudio de 2026 con 6 profesionales, 3 mg/kg una hora antes aumentaron la velocidad del remate, el salto y la reactividad. Son resultados preliminares; para un adulto sano la EFSA considera segura una dosis única de hasta 200 mg.",
             "Dans une étude de 2026 sur 6 professionnels, 3 mg/kg une heure avant ont augmenté la vitesse du smash, le saut et la réactivité. Les résultats sont préliminaires ; pour un adulte en bonne santé, l'EFSA juge sûre une dose unique jusqu'à 200 mg.")),
          (L("Il magnesio serve contro i crampi?", "Does magnesium help with cramps?", "¿El magnesio sirve contra los calambres?", "Le magnésium aide-t-il contre les crampes ?"),
           L("Secondo una revisione Cochrane del 2020 è improbabile che prevenga i crampi negli adulti più anziani, e per i crampi da sforzo mancano studi. Contano di più riposo, idratazione e allenamento.",
             "According to a 2020 Cochrane review it's unlikely to prevent cramps in older adults, and there are no studies on exercise cramps. Rest, hydration and training matter more.",
             "Según una revisión Cochrane de 2020 es poco probable que prevenga los calambres en adultos mayores, y faltan estudios sobre los calambres por esfuerzo. Cuentan más el descanso, la hidratación y el entrenamiento.",
             "Selon une revue Cochrane de 2020, il a peu de chances de prévenir les crampes chez les adultes âgés, et les études sur les crampes d'effort manquent. Le repos, l'hydratation et l'entraînement comptent davantage.")),
          (L("Servono i sali minerali dopo una partita di padel?", "Do you need electrolytes after a padel match?", "¿Hacen falta sales minerales después de un partido de pádel?", "Faut-il des sels minéraux après un match de padel ?"),
           L("Per una partita amatoriale di 90 minuti di solito basta l'acqua. I sali minerali sono utili d'estate, nei tornei con più partite o se sudi molto.",
             "For a 90-minute amateur match water is usually enough. Electrolytes help in summer, in tournaments with several matches or if you sweat a lot.",
             "Para un partido amateur de 90 minutos suele bastar el agua. Las sales minerales ayudan en verano, en torneos con varios partidos o si sudas mucho.",
             "Pour un match amateur de 90 minutes, l'eau suffit en général. Les sels minéraux sont utiles l'été, en tournoi avec plusieurs matchs ou si vous transpirez beaucoup."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Integratori per il padel: cosa serve davvero secondo gli studi", "Padel supplements: what actually works according to the research",
               "Suplementos para el pádel: qué funciona de verdad según los estudios", "Compléments alimentaires et padel : ce qui marche vraiment selon les études")
    desc = L("Caffeina, creatina, sali minerali, magnesio e collagene: cosa dicono gli studi, anche quelli sul padel, dosi sicure e quando non servono.",
             "Caffeine, creatine, electrolytes, magnesium and collagen: what studies say, including padel ones, safe doses and when you don't need them.",
             "Cafeína, creatina, sales minerales, magnesio y colágeno: qué dicen los estudios, también los de pádel, dosis seguras y cuándo no hacen falta.",
             "Caféine, créatine, sels minéraux, magnésium et collagène : ce que disent les études, y compris sur le padel, doses sûres et quand ils sont inutiles.")
    scrivi_articolo(IN_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Integratori per il padel", "Padel supplements", "Suplementos para el pádel", "Compléments et padel"), corpo + faq_htm, ld_extra=[faq_ld])
    return IN_SLUG, titolo, L("Caffeina, creatina, sali e magnesio: cosa funziona e cosa no.", "Caffeine, creatine, electrolytes and magnesium: what works and what doesn't.",
                              "Cafeína, creatina, sales y magnesio: qué funciona y qué no.", "Caféine, créatine, sels et magnésium : ce qui marche et ce qui ne marche pas.")
