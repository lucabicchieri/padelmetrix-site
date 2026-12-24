"""Articolo: il padel crea dipendenza? Cosa c'è di vero, EMDR compreso (dicembre 2026). Importato da genera_articoli."""
import sito as S
from sito import L, P

DP_SLUG = "padel-crea-dipendenza-emdr-cosa-ce-di-vero"
S.SLUG[DP_SLUG] = ("is-padel-addictive-emdr-what-is-true", "el-padel-crea-adiccion-emdr-que-hay-de-verdad")
S.SLUG_FR[DP_SLUG] = "le-padel-rend-il-accro-emdr-ce-qui-est-vrai"

FD = {
    "pi": ("Patient.info, EMDR e trauma", "https://it.patient.info/features/treatment-medication/understanding-emdr-how-can-eye-movements-help-process-trauma"),
    "sb": ("Scelles e Bulnes, Frontiers in Psychology 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8488430"),
    "pc": ("Piccardi et al., Frontiers in Psychiatry 2025", "https://www.frontiersin.org/articles/10.3389/fpsyt.2025.1605608/full"),
    "mf": ("Marques et al., Sports Medicine 2019", "https://www.doi.org/10.1007/s40279-018-1011-4"),
    "ch": ("Chhabra, Demetrovics, Griffiths e Szabo, Exercise addiction", "https://irep.ntu.ac.uk/id/eprint/55595/1/2620357_Griffiths.pdf"),
    "jw": ("Juwono, Tolnai e Szabo, 2021", "https://link.springer.com/article/10.1007/s11469-021-00568-1"),
}


def art_dipendenza(db, fonte, faq, scrivi_articolo, tab):
    f = {k: fonte(u, n) for k, (n, u) in FD.items()}
    princ = P("guide", "racchetta-padel-principianti")
    gomito = P("guide", "racchetta-padel-epicondilite")
    corpo = L(f'''<p><b>Il padel non crea dipendenza nel senso clinico del termine, per la grande maggioranza di chi lo gioca: è una passione forte, che si spiega con la facilità dei primi scambi, la dimensione sociale e la concentrazione totale che stacca la testa. Il paragone con l'EMDR, una psicoterapia basata sui movimenti degli occhi, è suggestivo ma non ha basi scientifiche: nessuno studio ha collegato i due.</b></p>
<h2>Cos'è l'EMDR</h2>
<p>EMDR sta per <i>Eye Movement Desensitization and Reprocessing</i>, cioè desensibilizzazione e rielaborazione attraverso i movimenti oculari. Non è un tipo di dipendenza ma una psicoterapia, nata alla fine degli anni Ottanta per il disturbo da stress post-traumatico. Oggi è riconosciuta come trattamento basato sulle evidenze e raccomandata come prima scelta per il PTSD da enti come l'Organizzazione mondiale della sanità e il NICE britannico ({f["pi"]}).</p>
<p>Durante la seduta il paziente pensa a un ricordo difficile e, nello stesso momento, segue uno stimolo che va da un lato all'altro: di solito il dito del terapeuta che si muove davanti agli occhi, a volte suoni o piccoli tocchi alternati ({f["sb"]}). Come funzioni esattamente è ancora oggetto di studio ({f["pi"]}).</p>
<h2>Da dove nasce il paragone con il padel</h2>
<p>In una partita di padel gli occhi seguono la palla senza sosta, da destra a sinistra e ritorno, e la mente è tutta lì: non c'è spazio per altri pensieri. Da qui l'idea, che gira tra i giocatori, che il padel faccia una specie di "EMDR spontaneo": scarica le tensioni e per questo ci si torna sempre.</p>
<p>Come immagine funziona, ma non regge per due motivi:</p>
<ul>
<li><b>Manca il protocollo.</b> In terapia il movimento degli occhi è abbinato a un ricordo preciso, dentro un percorso guidato da un professionista. In campo non succede niente del genere.</li>
<li><b>Gli occhi potrebbero non essere il punto.</b> Uno studio del 2025 ha ottenuto risultati simili all'EMDR con un compito di attenzione senza movimenti oculari: secondo gli autori conta lo spostamento dell'attenzione più del movimento degli occhi in sé ({f["pc"]}).</li>
</ul>
<p>Di ricerche che colleghino direttamente padel ed EMDR non ce ne sono: chi lo afferma sta facendo un paragone, non citando uno studio.</p>
<h2>Perché il padel "prende" davvero</h2>
<p>Le ragioni per cui tanti non riescono più a farne a meno sono più semplici, e non servono teorie:</p>
<ul>
<li><b>Si impara in fretta.</b> Già dalle prime partite si fanno scambi lunghi: la soddisfazione arriva subito, molto prima che nel tennis. Se stai iniziando, leggi la <a href="{princ}">guida alla racchetta per principianti</a>.</li>
<li><b>È sociale.</b> Si gioca sempre in quattro, spesso con gli stessi amici, e la partita continua al bar.</li>
<li><b>Stacca la testa.</b> La concentrazione sulla palla porta fuori dai pensieri di lavoro, come succede in tanti sport veloci.</li>
<li><b>Dà ricompense continue.</b> I punti sono brevi e frequenti, e ogni colpo riuscito è una piccola gratificazione.</li>
<li><b>È facile da organizzare.</b> Bastano un campo prenotato da un'app e tre amici: si gioca anche nella pausa pranzo.</li>
</ul>
<h2>Quando la passione diventa un problema</h2>
<p>La "dipendenza da esercizio fisico" esiste ed è studiata come dipendenza comportamentale, al pari del gioco d'azzardo. I ricercatori la riconoscono da sei segnali: lo sport occupa tutti i pensieri, crea conflitti, serve a cambiare l'umore, se manca dà malessere, ne serve sempre di più e, dopo una pausa, si ricade negli stessi eccessi ({f["jw"]}).</p>
<p>È però rara. Una revisione sistematica stima che sia a rischio tra il 3% e il 9% di chi fa sport regolarmente ({f["mf"]}), e gli stessi studiosi avvertono che molte stime sono gonfiate perché basate su questionari compilati dai diretti interessati ({f["ch"]}). Il rischio è più alto tra gli atleti agonisti che tra gli amatori ({f["jw"]}).</p>
<p>Qualche campanello d'allarme concreto per chi gioca a padel:</p>
<ul>
<li>giochi anche infortunato, pur sapendo che peggiori la situazione (per il gomito, vedi la <a href="{gomito}">guida all'epicondilite</a>);</li>
<li>salti impegni di lavoro o di famiglia per una partita, e succede spesso;</li>
<li>se per qualche giorno non giochi diventi irritabile o ansioso;</li>
<li>ti servono sempre più partite per sentirti bene.</li>
</ul>
<p>Se ti riconosci in più punti, parlarne con il medico o con uno psicologo è la cosa più utile. Per tutti gli altri, il padel resta quello che è: uno sport che fa bene e diverte.</p>
<p class="note">Questo articolo ha scopo informativo e non sostituisce il parere di un medico o di uno psicologo. Fonti: {f["pi"]}; {f["sb"]}; {f["pc"]}; {f["jw"]}; {f["mf"]}; {f["ch"]}.</p>''',
              f'''<p><b>Padel is not addictive in the clinical sense for the vast majority of people who play it: it is a strong passion, explained by how easy the first rallies are, its social side and the total focus that clears the mind. The comparison with EMDR, a psychotherapy based on eye movements, is appealing but has no scientific basis: no study has linked the two.</b></p>
<h2>What EMDR is</h2>
<p>EMDR stands for <i>Eye Movement Desensitization and Reprocessing</i>. It is not a type of addiction but a psychotherapy, created in the late 1980s for post-traumatic stress disorder. Today it is recognised as an evidence-based treatment and recommended as a first-line option for PTSD by bodies such as the World Health Organization and the UK's NICE ({f["pi"]}).</p>
<p>During a session the patient thinks about a difficult memory while following a stimulus that moves from side to side: usually the therapist's finger moving in front of their eyes, sometimes alternating sounds or taps ({f["sb"]}). Exactly how it works is still being studied ({f["pi"]}).</p>
<h2>Where the padel comparison comes from</h2>
<p>In a padel match your eyes follow the ball non-stop, right to left and back, and your mind is entirely there: there is no room for other thoughts. Hence the idea, popular among players, that padel works like a kind of "spontaneous EMDR": it releases tension, and that is why we keep coming back.</p>
<p>As an image it works, but it does not hold up, for two reasons:</p>
<ul>
<li><b>There is no protocol.</b> In therapy the eye movement is paired with a specific memory, in a process guided by a professional. Nothing like that happens on court.</li>
<li><b>The eyes may not be the point.</b> A 2025 study obtained results similar to EMDR with an attention task involving no eye movements: according to the authors, shifting attention matters more than the eye movement itself ({f["pc"]}).</li>
</ul>
<p>There is no research directly linking padel and EMDR: anyone who claims it is making a comparison, not citing a study.</p>
<h2>Why padel really hooks you</h2>
<p>The reasons so many people cannot do without it are simpler, and need no theories:</p>
<ul>
<li><b>It is quick to learn.</b> From the first games you play long rallies: the satisfaction comes straight away, much sooner than in tennis. If you are starting out, read the <a href="{princ}">beginner's racket guide</a>.</li>
<li><b>It is social.</b> You always play in fours, often with the same friends, and the match carries on at the bar.</li>
<li><b>It clears your head.</b> Focusing on the ball takes you away from work thoughts, as in many fast sports.</li>
<li><b>It rewards you constantly.</b> Points are short and frequent, and every good shot is a small reward.</li>
<li><b>It is easy to organise.</b> A court booked on an app and three friends are enough: you can even play in your lunch break.</li>
</ul>
<h2>When passion becomes a problem</h2>
<p>"Exercise addiction" exists and is studied as a behavioural addiction, like gambling. Researchers recognise it by six signs: the sport takes over your thoughts, creates conflicts, is used to change your mood, causes discomfort when you stop, you need more and more of it, and after a break you fall back into the same excess ({f["jw"]}).</p>
<p>It is rare, though. A systematic review estimates that between 3% and 9% of regular exercisers are at risk ({f["mf"]}), and the researchers themselves warn that many estimates are inflated because they rely on self-reported questionnaires ({f["ch"]}). The risk is higher among competitive athletes than among amateurs ({f["jw"]}).</p>
<p>A few concrete warning signs for padel players:</p>
<ul>
<li>you play while injured, even though you know it makes things worse (for the elbow, see the <a href="{gomito}">tennis elbow guide</a>);</li>
<li>you often skip work or family commitments for a match;</li>
<li>you become irritable or anxious if you do not play for a few days;</li>
<li>you need more and more matches to feel good.</li>
</ul>
<p>If several of these sound familiar, talking to a doctor or psychologist is the most useful step. For everyone else, padel remains what it is: a sport that is good for you and fun.</p>
<p class="note">This article is for information only and does not replace the advice of a doctor or psychologist. Sources: {f["pi"]}; {f["sb"]}; {f["pc"]}; {f["jw"]}; {f["mf"]}; {f["ch"]}.</p>''',
              f'''<p><b>El pádel no crea adicción en sentido clínico para la gran mayoría de quienes lo juegan: es una pasión fuerte, que se explica por lo fáciles que son los primeros peloteos, su lado social y la concentración total que despeja la cabeza. La comparación con el EMDR, una psicoterapia basada en los movimientos oculares, es sugerente pero no tiene base científica: ningún estudio ha relacionado ambos.</b></p>
<h2>Qué es el EMDR</h2>
<p>EMDR significa <i>Eye Movement Desensitization and Reprocessing</i>, es decir, desensibilización y reprocesamiento por movimientos oculares. No es un tipo de adicción sino una psicoterapia, nacida a finales de los años ochenta para el trastorno de estrés postraumático. Hoy está reconocida como tratamiento basado en la evidencia y recomendada como primera opción para el TEPT por organismos como la Organización Mundial de la Salud y el NICE británico ({f["pi"]}).</p>
<p>Durante la sesión el paciente piensa en un recuerdo difícil mientras sigue un estímulo que va de un lado a otro: normalmente el dedo del terapeuta que se mueve delante de sus ojos, a veces sonidos o toques alternos ({f["sb"]}). Cómo funciona exactamente sigue siendo objeto de estudio ({f["pi"]}).</p>
<h2>De dónde viene la comparación con el pádel</h2>
<p>En un partido de pádel los ojos siguen la bola sin parar, de derecha a izquierda y vuelta, y la mente está toda ahí: no hay espacio para otros pensamientos. De ahí la idea, que circula entre jugadores, de que el pádel funciona como una especie de "EMDR espontáneo": libera tensiones y por eso siempre volvemos.</p>
<p>Como imagen funciona, pero no se sostiene por dos motivos:</p>
<ul>
<li><b>Falta el protocolo.</b> En terapia el movimiento de los ojos va unido a un recuerdo concreto, dentro de un proceso guiado por un profesional. En la pista no ocurre nada parecido.</li>
<li><b>Puede que los ojos no sean lo importante.</b> Un estudio de 2025 obtuvo resultados similares al EMDR con una tarea de atención sin movimientos oculares: según los autores, cuenta más el desplazamiento de la atención que el movimiento de los ojos ({f["pc"]}).</li>
</ul>
<p>No hay investigaciones que relacionen directamente pádel y EMDR: quien lo afirma hace una comparación, no cita un estudio.</p>
<h2>Por qué el pádel engancha de verdad</h2>
<p>Las razones por las que tanta gente ya no puede prescindir de él son más simples y no necesitan teorías:</p>
<ul>
<li><b>Se aprende rápido.</b> Desde los primeros partidos hay peloteos largos: la satisfacción llega enseguida, mucho antes que en el tenis. Si estás empezando, lee la <a href="{princ}">guía de la pala para principiantes</a>.</li>
<li><b>Es social.</b> Siempre se juega en cuatro, a menudo con los mismos amigos, y el partido sigue en el bar.</li>
<li><b>Despeja la cabeza.</b> Concentrarse en la bola te saca de los pensamientos del trabajo, como en muchos deportes rápidos.</li>
<li><b>Da recompensas continuas.</b> Los puntos son cortos y frecuentes, y cada golpe bueno es una pequeña gratificación.</li>
<li><b>Es fácil de organizar.</b> Basta una pista reservada en una app y tres amigos: se juega incluso en la pausa de la comida.</li>
</ul>
<h2>Cuándo la pasión se convierte en un problema</h2>
<p>La "adicción al ejercicio" existe y se estudia como adicción conductual, igual que el juego. Los investigadores la reconocen por seis señales: el deporte ocupa todos los pensamientos, crea conflictos, sirve para cambiar el estado de ánimo, su falta produce malestar, cada vez se necesita más y, tras una pausa, se recae en los mismos excesos ({f["jw"]}).</p>
<p>Pero es rara. Una revisión sistemática estima que está en riesgo entre el 3% y el 9% de quienes hacen deporte con regularidad ({f["mf"]}), y los propios investigadores advierten que muchas estimaciones están infladas porque se basan en cuestionarios que rellenan los interesados ({f["ch"]}). El riesgo es mayor en los deportistas de competición que en los aficionados ({f["jw"]}).</p>
<p>Algunas señales de alarma concretas para quien juega al pádel:</p>
<ul>
<li>juegas lesionado, aun sabiendo que empeoras la situación (para el codo, mira la <a href="{gomito}">guía de la epicondilitis</a>);</li>
<li>a menudo te saltas compromisos de trabajo o familia por un partido;</li>
<li>si pasas unos días sin jugar te vuelves irritable o ansioso;</li>
<li>necesitas cada vez más partidos para sentirte bien.</li>
</ul>
<p>Si te reconoces en varios puntos, hablarlo con el médico o con un psicólogo es lo más útil. Para todos los demás, el pádel sigue siendo lo que es: un deporte que sienta bien y divierte.</p>
<p class="note">Este artículo es solo informativo y no sustituye la opinión de un médico o de un psicólogo. Fuentes: {f["pi"]}; {f["sb"]}; {f["pc"]}; {f["jw"]}; {f["mf"]}; {f["ch"]}.</p>''',
              f'''<p><b>Le padel ne rend pas accro au sens clinique pour la grande majorité de ceux qui le pratiquent : c'est une passion forte, qui s'explique par la facilité des premiers échanges, sa dimension sociale et la concentration totale qui vide la tête. La comparaison avec l'EMDR, une psychothérapie fondée sur les mouvements des yeux, est séduisante mais n'a pas de base scientifique : aucune étude n'a relié les deux.</b></p>
<h2>Ce qu'est l'EMDR</h2>
<p>EMDR signifie <i>Eye Movement Desensitization and Reprocessing</i>, soit désensibilisation et retraitement par les mouvements oculaires. Ce n'est pas une forme d'addiction mais une psychothérapie, née à la fin des années 1980 pour le trouble de stress post-traumatique. Elle est aujourd'hui reconnue comme traitement fondé sur des preuves et recommandée en première intention pour le TSPT par des organismes comme l'Organisation mondiale de la santé et le NICE britannique ({f["pi"]}).</p>
<p>Pendant la séance, le patient pense à un souvenir difficile tout en suivant un stimulus qui va d'un côté à l'autre : en général le doigt du thérapeute qui bouge devant ses yeux, parfois des sons ou des tapotements alternés ({f["sb"]}). Son fonctionnement exact fait encore l'objet de recherches ({f["pi"]}).</p>
<h2>D'où vient la comparaison avec le padel</h2>
<p>Pendant un match de padel, les yeux suivent la balle sans arrêt, de droite à gauche et retour, et l'esprit est tout entier là : pas de place pour d'autres pensées. D'où l'idée, répandue chez les joueurs, que le padel agirait comme une sorte d'« EMDR spontané » : il libère les tensions, et c'est pour cela qu'on y revient toujours.</p>
<p>L'image fonctionne, mais elle ne tient pas, pour deux raisons :</p>
<ul>
<li><b>Il n'y a pas de protocole.</b> En thérapie, le mouvement des yeux est associé à un souvenir précis, dans un parcours guidé par un professionnel. Rien de tel sur le terrain.</li>
<li><b>Les yeux ne sont peut-être pas l'essentiel.</b> Une étude de 2025 a obtenu des résultats proches de l'EMDR avec une tâche d'attention sans mouvement des yeux : selon les auteurs, c'est le déplacement de l'attention qui compte, plus que le mouvement oculaire ({f["pc"]}).</li>
</ul>
<p>Aucune recherche ne relie directement padel et EMDR : ceux qui l'affirment font une comparaison, ils ne citent pas une étude.</p>
<h2>Pourquoi le padel rend vraiment accro</h2>
<p>Les raisons pour lesquelles tant de joueurs ne peuvent plus s'en passer sont plus simples et n'ont pas besoin de théories :</p>
<ul>
<li><b>On apprend vite.</b> Dès les premiers matchs, on fait de longs échanges : la satisfaction arrive tout de suite, bien plus tôt qu'au tennis. Si vous débutez, lisez le <a href="{princ}">guide de la raquette pour débutants</a>.</li>
<li><b>C'est social.</b> On joue toujours à quatre, souvent avec les mêmes amis, et le match continue au bar.</li>
<li><b>Ça vide la tête.</b> La concentration sur la balle éloigne des pensées du travail, comme dans beaucoup de sports rapides.</li>
<li><b>Les récompenses sont continues.</b> Les points sont courts et fréquents, et chaque coup réussi est une petite satisfaction.</li>
<li><b>C'est facile à organiser.</b> Un terrain réservé sur une appli et trois amis suffisent : on joue même pendant la pause déjeuner.</li>
</ul>
<h2>Quand la passion devient un problème</h2>
<p>L'« addiction à l'exercice physique » existe et elle est étudiée comme une addiction comportementale, au même titre que le jeu d'argent. Les chercheurs la reconnaissent à six signes : le sport occupe toutes les pensées, crée des conflits, sert à changer d'humeur, son absence provoque un malaise, il en faut toujours plus et, après une pause, on retombe dans les mêmes excès ({f["jw"]}).</p>
<p>Elle reste rare. Une revue systématique estime qu'entre 3 % et 9 % des sportifs réguliers sont à risque ({f["mf"]}), et les chercheurs eux-mêmes préviennent que beaucoup d'estimations sont gonflées car fondées sur des questionnaires remplis par les intéressés ({f["ch"]}). Le risque est plus élevé chez les sportifs de compétition que chez les amateurs ({f["jw"]}).</p>
<p>Quelques signaux d'alerte concrets pour les joueurs de padel :</p>
<ul>
<li>vous jouez blessé, tout en sachant que cela aggrave la situation (pour le coude, voyez le <a href="{gomito}">guide du tennis-elbow</a>) ;</li>
<li>vous sautez souvent des engagements professionnels ou familiaux pour un match ;</li>
<li>quelques jours sans jouer vous rendent irritable ou anxieux ;</li>
<li>il vous faut toujours plus de matchs pour vous sentir bien.</li>
</ul>
<p>Si vous vous reconnaissez dans plusieurs points, en parler à un médecin ou à un psychologue est le plus utile. Pour tous les autres, le padel reste ce qu'il est : un sport bon pour la santé et amusant.</p>
<p class="note">Cet article est purement informatif et ne remplace pas l'avis d'un médecin ou d'un psychologue. Sources : {f["pi"]} ; {f["sb"]} ; {f["pc"]} ; {f["jw"]} ; {f["mf"]} ; {f["ch"]}.</p>''')
    qa = [(L("Il padel crea dipendenza?", "Is padel addictive?", "¿El pádel crea adicción?", "Le padel rend-il accro ?"),
           L("Per la grande maggioranza dei giocatori no: è una passione forte. La dipendenza da esercizio fisico esiste, ma riguarda una piccola parte di chi fa sport, stimata tra il 3% e il 9%.",
             "For the vast majority of players, no: it is a strong passion. Exercise addiction exists, but it affects a small share of people who exercise, estimated at 3% to 9%.",
             "Para la gran mayoría de jugadores, no: es una pasión fuerte. La adicción al ejercicio existe, pero afecta a una pequeña parte de quienes hacen deporte, estimada entre el 3% y el 9%.",
             "Pour la grande majorité des joueurs, non : c'est une passion forte. L'addiction à l'exercice existe, mais elle touche une petite part des sportifs, estimée entre 3 % et 9 %.")),
          (L("Cosa c'entra l'EMDR con il padel?", "What does EMDR have to do with padel?", "¿Qué tiene que ver el EMDR con el pádel?", "Quel rapport entre l'EMDR et le padel ?"),
           L("Solo un paragone: nel padel gli occhi seguono la palla da un lato all'altro, come nella terapia EMDR. Non esistono studi che colleghino i due, e l'EMDR funziona dentro un protocollo guidato da un terapeuta.",
             "Only a comparison: in padel your eyes follow the ball from side to side, as in EMDR therapy. No studies link the two, and EMDR works within a protocol guided by a therapist.",
             "Solo una comparación: en el pádel los ojos siguen la bola de un lado a otro, como en la terapia EMDR. No hay estudios que los relacionen, y el EMDR funciona dentro de un protocolo guiado por un terapeuta.",
             "Seulement une comparaison : au padel, les yeux suivent la balle d'un côté à l'autre, comme dans la thérapie EMDR. Aucune étude ne relie les deux, et l'EMDR fonctionne dans un protocole guidé par un thérapeute.")),
          (L("Cos'è l'EMDR?", "What is EMDR?", "¿Qué es el EMDR?", "Qu'est-ce que l'EMDR ?"),
           L("È una psicoterapia per il disturbo da stress post-traumatico che usa movimenti oculari o altri stimoli alternati mentre il paziente rielabora un ricordo difficile. È raccomandata dall'OMS.",
             "It is a psychotherapy for post-traumatic stress disorder that uses eye movements or other alternating stimuli while the patient reprocesses a difficult memory. It is recommended by the WHO.",
             "Es una psicoterapia para el trastorno de estrés postraumático que usa movimientos oculares u otros estímulos alternos mientras el paciente reprocesa un recuerdo difícil. La recomienda la OMS.",
             "C'est une psychothérapie du trouble de stress post-traumatique qui utilise des mouvements oculaires ou d'autres stimuli alternés pendant que le patient retraite un souvenir difficile. Elle est recommandée par l'OMS.")),
          (L("Perché il padel piace così tanto?", "Why do people love padel so much?", "¿Por qué gusta tanto el pádel?", "Pourquoi le padel plaît-il autant ?"),
           L("Perché si impara in fretta, si gioca sempre in compagnia, stacca la testa e dà soddisfazioni continue con punti brevi e frequenti.",
             "Because it is quick to learn, always played with others, clears your head and gives constant satisfaction with short, frequent points.",
             "Porque se aprende rápido, siempre se juega en compañía, despeja la cabeza y da satisfacciones continuas con puntos cortos y frecuentes.",
             "Parce qu'on apprend vite, qu'on joue toujours à plusieurs, que ça vide la tête et que les points courts et fréquents donnent des satisfactions continues."))]
    faq_htm, faq_ld = faq(qa)
    titolo = L("Il padel crea dipendenza? Cosa c'è di vero (e cosa c'entra l'EMDR)", "Is padel addictive? What is true (and what EMDR has to do with it)",
               "¿El pádel crea adicción? Qué hay de verdad (y qué pinta el EMDR)", "Le padel rend-il accro ? Ce qui est vrai (et le rapport avec l'EMDR)")
    desc = L("Il padel crea dipendenza? Perché piace così tanto, cosa c'è di vero nel paragone con l'EMDR e quando la passione diventa un problema, con le fonti scientifiche.",
             "Is padel addictive? Why people love it, what is true in the comparison with EMDR and when passion becomes a problem, with scientific sources.",
             "¿El pádel crea adicción? Por qué gusta tanto, qué hay de verdad en la comparación con el EMDR y cuándo la pasión se convierte en un problema, con fuentes científicas.",
             "Le padel rend-il accro ? Pourquoi il plaît autant, ce qui est vrai dans la comparaison avec l'EMDR et quand la passion devient un problème, avec les sources scientifiques.")
    scrivi_articolo(DP_SLUG, titolo + " | PadelMetrix", desc, titolo, L("Il padel crea dipendenza?", "Is padel addictive?", "¿El pádel crea adicción?", "Le padel rend-il accro ?"), corpo + faq_htm, ld_extra=[faq_ld])
    return DP_SLUG, titolo, L("Perché il padel prende così tanto e cosa c'è di vero nel paragone con l'EMDR.", "Why padel hooks you and what is true in the EMDR comparison.",
                              "Por qué el pádel engancha tanto y qué hay de verdad en la comparación con el EMDR.", "Pourquoi le padel accroche autant et ce qui est vrai dans la comparaison avec l'EMDR.")
