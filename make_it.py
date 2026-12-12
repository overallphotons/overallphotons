# Builds it.html (Italian) from index.html (English). Re-run after every change to index.html.
import re, sys
s = open('index.html', encoding='utf-8').read()
missing = []
def R(en, it, count=None):
    global s
    n = s.count(en)
    if n == 0:
        missing.append(en[:70]); return
    if count is not None and n != count:
        missing.append(f'COUNT {n}!={count}: {en[:60]}')
    s = s.replace(en, it)

# ---------- document, nav, language switch ----------
R('<html lang="en">', '<html lang="it">')
R('<a class="lang" id="langSw" href="it.html" hreflang="it" lang="it" title="Versione italiana">IT</a>',
  '<a class="lang" id="langSw" href="index.html" hreflang="en" lang="en" title="English version">EN</a>')
R('aria-label="Main"', 'aria-label="Menu principale"')
R('data-v="projects">Projects</a>', 'data-v="projects">Progetti</a>')
R('data-v="current">Current project</a>', 'data-v="current">Progetto in corso</a>')
R('data-v="news">News</a>', 'data-v="news">Notizie</a>')
R('data-v="join">Contact us</a>', 'data-v="join">Contattaci</a>')

# ---------- home: hero ----------
R('alt="Overall Photons logo"', 'alt="Logo di Overall Photons"')
R('<p class="tagline">One universe. Many skies.<br>One collective vision.</p>', '<p class="tagline">Un universo. Mille cieli.<br>Una visione collettiva.</p>')
R('An international deep-sky collective combining photons captured across the world to reveal details no single astrophotographer could capture alone.',
  'Un collettivo deep-sky internazionale che unisce i fotoni catturati in tutto il mondo per rivelare dettagli che nessun singolo astrofotografo potrebbe catturare da solo.')
R('<a class="btn main" href="#current">Current project</a><a class="btn" href="#projects">See the projects</a>',
  '<a class="btn main" href="#current">Progetto in corso</a><a class="btn" href="#projects">Guarda i progetti</a>')
R('aria-label="Telescopes around the world send their exposures, which merge into one deep image"',
  'aria-label="Telescopi in tutto il mondo inviano le loro pose, che si fondono in un\'unica immagine profonda"')
R('<span><b id="aN">0</b> frames stacked</span><span><b id="aT">8</b> telescopes, <b id="aC">8</b> countries</span><span>Noise falls as thousands of frames add up</span>',
  '<span><b id="aN">0</b> pose sommate</span><span><b id="aT">8</b> telescopi, <b id="aC">8</b> paesi</span><span>Il rumore cala man mano che si sommano migliaia di pose</span>')

# ---------- home: stats ----------
R("[[nf(Math.round(H/500)*500)+'+','hours of integration'],[nf(Math.round(F/1000)*1000)+'+','single frames stacked'],[nf(people),'imagers in '+countries+' countries'],[nf(RP.filter(p=>!p.cur).length),'images completed']]",
  "[[nf(Math.round(H/500)*500)+'+','ore di integrazione'],[nf(Math.round(F/1000)*1000)+'+','pose singole sommate'],[nf(people),'astrofotografi in '+countries+' paesi'],[nf(RP.filter(p=>!p.cur).length),'immagini completate']]")

# ---------- home: different way ----------
R('<h2>A different way to do astrophotography</h2>', '<h2>Un altro modo di fare astrofotografia</h2>')
R('Overall Photons is a community that approaches astrophotography in an innovative and democratic way. Classic astrophotography is a solitary pursuit: one person, one telescope, one sky. We turn it into a shared effort, where every member counts the same and the result belongs to everyone.',
  "Overall Photons è una community che affronta l'astrofotografia in modo innovativo e democratico. L'astrofotografia classica è un'attività solitaria: una persona, un telescopio, un cielo. Noi la trasformiamo in un lavoro condiviso, in cui ogni membro conta allo stesso modo e il risultato appartiene a tutti.")
R('aria-label="Classic astrophotography compared with Overall Photons"', 'aria-label="Astrofotografia classica a confronto con Overall Photons"')
R('<span role="columnheader">Classic astrophotography</span><span role="columnheader">The Overall Photons way</span>',
  '<span role="columnheader">Astrofotografia classica</span><span role="columnheader">Il metodo Overall Photons</span>')
R('<b role="rowheader">Who</b><span role="cell">One imager, alone behind the telescope</span><span role="cell">A worldwide community working as one</span>',
  '<b role="rowheader">Chi</b><span role="cell">Un solo astrofotografo, da solo dietro al telescopio</span><span role="cell">Una community mondiale che lavora come una sola squadra</span>')
R('<b role="rowheader">Sky</b><span role="cell">One site, at the mercy of one forecast</span><span role="cell">Many skies: when one is cloudy, another is clear</span>',
  '<b role="rowheader">Cielo</b><span role="cell">Un solo sito, in balia di una sola previsione meteo</span><span role="cell">Tanti cieli: se uno è nuvoloso, un altro è sereno</span>')
R('<b role="rowheader">Time</b><span role="cell">Years to collect hundreds of hours</span><span role="cell">Hundreds of hours in a couple of months</span>',
  '<b role="rowheader">Tempo</b><span role="cell">Anni per raccogliere centinaia di ore</span><span role="cell">Centinaia di ore in un paio di mesi</span>')
R('<b role="rowheader">Depth</b><span role="cell">Limited by how much you can spend on gear</span><span role="cell">Comes from sharing, not from budget</span>',
  "<b role=\"rowheader\">Profondità</b><span role=\"cell\">Limitata da quanto puoi spendere in attrezzatura e tempo</span><span role=\"cell\">Nasce dalla condivisione, non dal budget</span>")
R('<b role="rowheader">Decisions</b><span role="cell">Taken alone</span><span role="cell">Targets and plans voted by the members</span>',
  '<b role="rowheader">Decisioni</b><span role="cell">Prese da soli</span><span role="cell">Target e pianificazione votati dai membri</span>')
R('<b role="rowheader">Result</b><span role="cell">An image on one hard drive</span><span role="cell">A master image credited to everyone who took part</span>',
  "<b role=\"rowheader\">Risultato</b><span role=\"cell\">Un'immagine su un hard disk</span><span role=\"cell\">Un'immagine finale firmata da tutti i partecipanti</span>")

# ---------- home: anyone can participate ----------
R('<h2>Anyone can participate</h2>', '<h2>Chiunque può partecipare</h2>')
R('Astrophotography rewards patience: the more light you collect, the fainter the detail you can reveal. Alone, we are limited by clear nights, light pollution and equipment. Together, those limits add up in our favour.',
  "L'astrofotografia premia la pazienza: più luce raccogli, più dettagli deboli puoi rivelare. Da soli siamo limitati dalle notti serene, dall'inquinamento luminoso e dall'attrezzatura. Insieme, quei limiti si sommano a nostro favore.")
R('<h3>Any equipment</h3><p>From a DSLR on a tracker to professional setups and remote observatories.</p>',
  '<h3>Qualsiasi attrezzatura</h3><p>Da una reflex su un inseguitore a setup professionali e osservatori remoti.</p>')
R('<h3>Any sky</h3><p>From your backyard in the city to the darkest sites. Cloudy here, clear somewhere else.</p>',
  '<h3>Qualsiasi cielo</h3><p>Dal giardino in città ai siti più bui. Nuvoloso qui, sereno da qualche altra parte.</p>')
R('<h3>Anyone</h3><p>Beginners and experts, together. We share methods as well as data.</p>',
  '<h3>Chiunque</h3><p>Principianti ed esperti, insieme. Condividiamo i metodi oltre ai dati.</p>')
R('<h3>Every contribution matters</h3><p>Every photon makes the difference, and every contributor is credited on the final image.</p>',
  "<h3>Ogni contributo conta</h3><p>Ogni fotone fa la differenza, e ogni partecipante è citato nell'immagine finale.</p>")

# ---------- home: how we work ----------
R('<h2>How we work</h2>', '<h2>Come lavoriamo</h2>')
R('Every project follows the same path, from the vote to the master image.', "Ogni progetto segue lo stesso percorso, dal voto all'immagine finale.")
R('<h3>Proposal and vote</h3><p>Members suggest targets visible in the coming season and vote for the next one.</p>',
  '<h3>Proposta e voto</h3><p>I membri propongono soggetti visibili nella stagione successiva e votano il prossimo.</p>')
R('<h3>Imaging plan</h3><p>We set coordinates, field of view (FOV), sensor rotation, filters, minimum integration and a deadline.</p>',
  '<h3>Piano di ripresa</h3><p>Fissiamo coordinate, FOV, rotazione del sensore, filtri, integrazione minima e una scadenza.</p>')
R('<h3>Acquisition</h3><p>Everyone shoots from their own site, whenever their sky allows.</p>',
  '<h3>Riprese</h3><p>Ognuno riprende dal proprio sito, quando il suo cielo lo permette.</p>')
R('<h3>Data upload and checks</h3><p>Frames are sent through a data-sharing app; we check rotation, focus, guiding errors and gradients.</p>',
  '<h3>Upload dei dati e verifica</h3><p>I frame vengono inviati tramite app di data sharing; controlliamo rotazione, fuoco, errori di guida e gradienti.</p>')
R('<h3>Integration</h3><p>Frames are calibrated, registered, weighted and integrated by the OP Team. The cumulative masters are then sent to every participant, who is completely free to process them.</p>',
  '<h3>Integrazione</h3><p>Le pose vengono calibrate, allineate, pesate e integrate dal Team OP. I master cumulativi vengono poi inviati a ogni partecipante, che potrà elaborarli in piena libertà.</p>')
R('<h3>Publication</h3><p>The final image is released here with full data and the list of contributors.</p>',
  "<h3>Pubblicazione</h3><p>L'immagine finale viene pubblicata qui con tutti i dati e l'elenco dei partecipanti.</p>")

# ---------- home: map ----------
R('<h2>Many skies, one target</h2>', '<h2>Tanti cieli, un solo soggetto</h2>')
R("Every dot is a member's observing site, sized by the hours they have contributed. When one sky is cloudy, another is clear.",
  'Ogni punto è il sito di osservazione di un membro, grande in proporzione alle ore fornite. Quando un cielo è nuvoloso, un altro è sereno.')
R("[[nf(located.length),'observing sites'],[nf(Math.round(far/100)*100)+' km','between the farthest sites'],[avgBo,'average Bortle']]",
  "[[nf(located.length),'siti di osservazione'],[nf(Math.round(far/100)*100)+' km','tra i siti più lontani'],[avgBo,'Bortle medio']]")
R("`Lines converge on ${esc(target)}`:'Member sites'", "`Le linee convergono su ${esc(target)}`:'Siti dei membri'")
R('aria-pressed="${v===\'world\'}">World</button>', 'aria-pressed="${v===\'world\'}">Mondo</button>')
R('aria-pressed="${v===\'europe\'}">Europe</button>', 'aria-pressed="${v===\'europe\'}">Europa</button>')
R("aria-label=\"Map of contributors' observing sites\"", 'aria-label="Mappa dei siti di osservazione dei partecipanti"')
R("${shown.length} site${shown.length===1?'':'s'} shown${out?`, plus ${out} outside this view`:''}. Dot size shows hours contributed.",
  "${shown.length} sit${shown.length===1?'o':'i'} in mappa${out?`, più ${out} fuori da questa vista`:''}. La grandezza dei punti indica le ore fornite.")

# ---------- home: teaser, news, join ----------
R('<h2>In progress now</h2><a class="btn" href="#current">Project details</a>', '<h2>In corso ora</h2><a class="btn" href="#current">Dettagli del progetto</a>')
R('aria-label="${live.name}, data so far"', 'aria-label="${live.name}, dati raccolti finora"')
R('style="justify-self:start">How to contribute</a>', 'style="justify-self:start">Come contribuire</a>')
R('<span>Total</span>', '<span>Totale</span>')
R('<h2>Latest news</h2><a class="btn" href="#news">All news</a>', '<h2>Ultime notizie</h2><a class="btn" href="#news">Tutte le notizie</a>')
R('<h2>Join the Collective</h2>\n      <p class="lead">Whatever your equipment and wherever your sky, there is a place for your photons. Tell us what you use and where you image from: we will add you to the current or the next project and send you the imaging plan.</p>',
  '<h2>Unisciti al collettivo</h2>\n      <p class="lead">Qualunque sia la tua attrezzatura e ovunque sia il tuo cielo, c\'è posto per i tuoi fotoni. Raccontaci cosa usi e da dove riprendi: ti aggiungeremo al progetto in corso o al prossimo e ti invieremo il piano di ripresa.</p>')
R('<p style="margin:0 0 8px">Write to <strong>', '<p style="margin:0 0 8px">Scrivi a <strong>')
R('Include your telescope or lens, camera, mount and filters.', 'Indica telescopio o obiettivo, camera, montatura e filtri.')
R('Follow our projects on Instagram:', 'Segui i nostri progetti su Instagram:')
R('All contacts and how to join</a>', 'Tutti i contatti e come partecipare</a>')
R('<h2>Featured in</h2>', '<h2>Ne hanno parlato</h2>')

# ---------- projects page ----------
R('font-weight:900">Projects</h1>', 'font-weight:900">Progetti</h1>')
R('Every image the collective has produced. Open a card for its data and contributors.', 'Tutte le immagini realizzate dal collettivo. Apri una scheda per vederne dati e partecipanti.')
R('aria-label="Filter and sort"', 'aria-label="Filtra e ordina"')
R('aria-pressed="true" type="button">All</button>', 'aria-pressed="true" type="button">Tutti</button>')
R('type="button">Galaxies</button>', 'type="button">Galassie</button>')
R('type="button">Nebulae</button>', 'type="button">Nebulose</button>')
R('type="button">Clusters</button>', 'type="button">Ammassi</button>')
R('for="sort">Sort by</label>', 'for="sort">Ordina per</label>')
R('<option value="date">Most recent</option><option value="h">Most integration time</option><option value="m">Most contributors</option>',
  '<option value="date">Più recenti</option><option value="h">Più ore di integrazione</option><option value="m">Più partecipanti</option>')
R('No projects in this category yet.', 'Ancora nessun progetto in questa categoria.')
R('Except for the supernova remnant, projects, members and figures are sample content with generated images, to be replaced with real data.',
  'A parte il resto di supernova, progetti, membri e numeri sono contenuti di esempio con immagini generate, da sostituire con i dati reali.')
R("<span><b>${nf(p.h)} h</b> integration</span><span><b>${p.m}</b> imagers</span>`:'<span>Data to confirm</span>'",
  "<span><b>${nf(p.h)} h</b> di integrazione</span><span><b>${p.m}</b> astrofotografi</span>`:'<span>Dati da confermare</span>'")
R('<span class="tag feat">Featured in ${', '<span class="tag feat">Citato da ${')
R("${p.static?p.tgt:p.code+', '+TY[p.type]+' in '+p.con}", "${p.static?p.tgt:p.code+', '+TY[p.type]+' nella costellazione '+p.con}")

# ---------- project data ----------
R("TY={galaxy:'Galaxy',nebula:'Nebula',cluster:'Star cluster',", "TY={galaxy:'Galassia',nebula:'Nebulosa',cluster:'Ammasso stellare',")
R("code:'To confirm',name:'Supernova remnant',type:'nebula',con:'To confirm',when:'To confirm'", "code:'Da confermare',name:'Resto di supernova',type:'nebula',con:'da confermare',when:'Da confermare'")
R("filt:'Hα, OIII (to confirm)'", "filt:'Hα, OIII (da confermare)'")
R("st:'Completed'", "st:'Completato'")
R("st:'In progress'", "st:'In corso'")
R("txt:'Filaments of a supernova remnant: oxygen (OIII) shines in cyan, hydrogen (Hα) in red. Drag the slider to compare the image with and without stars.'",
  "txt:'Filamenti di un resto di supernova: l\\'ossigeno (OIII) brilla in ciano, l\\'idrogeno (Hα) in rosso. Trascina il cursore per confrontare l\\'immagine con e senza stelle.'")
R("era:'before writing had been invented'", "era:'prima che venisse inventata la scrittura'")
R("['Fish Head Nebula, IC 1795',", "['Nebulosa Testa di Pesce, IC 1795',")
R("name:'Heart Nebula'", "name:'Nebulosa Cuore'")
R("con:'Cassiopeia',when:'Oct 2026 – Mar 2027'", "con:'Cassiopea',when:'ott 2026 – mar 2027'")
R("txt:'Still open: imaging continues through the winter, aiming for 120 hours to work on the faintest regions.'",
  "txt:'Progetto aperto: le riprese continuano per tutto l\\'inverno, con l\\'obiettivo di 120 ore per lavorare sulle zone più deboli.'")
R("fov:'about 2.5° × 1.7°, long side east–west',sub:'300 s or longer',cal:'darks, flats and bias (or dark flats) for every session',dead:'31 March 2027',upload:'the data-sharing app used for the project (access sent to members)'",
  "fov:'circa 2,5° × 1,7°, lato lungo est–ovest',sub:'300 s o più',cal:'dark, flat e bias (o dark flat) per ogni sessione',dead:'31 marzo 2027',upload:'l\\'app di data sharing del progetto (accesso inviato ai membri)'")
R("era:'when Rome was still a republic'", "era:'quando Roma era ancora una repubblica'")
R("['Cygnus Wall',", "['Muraglia del Cigno',")
R("['Gulf of Mexico',", "['Golfo del Messico',")
R("['Pelican Nebula, IC 5070',", "['Nebulosa Pellicano, IC 5070',")
R("name:'North America Nebula'", "name:'Nebulosa Nord America'")
R("con:'Cygnus',when:'Jul – Sep 2026'", "con:'Cigno',when:'lug – set 2026'")
R("txt:'Our most popular project so far: over a hundred hours of narrowband data to bring out the hydrogen filaments and the dark \"coastline\" of the Gulf of Mexico.'",
  "txt:'Il nostro progetto più partecipato finora: oltre cento ore in banda stretta per far emergere i filamenti di idrogeno e la \"costa\" scura del Golfo del Messico.'")
R("era:'when the first members of our genus, Homo, were appearing in Africa'", "era:'quando in Africa comparivano i primi membri del nostro genere, Homo'")
R("name:'Andromeda Galaxy'", "name:'Galassia di Andromeda'")
R("when:'Aug – Oct 2026'", "when:'ago – ott 2026'")
R("txt:'Our great spiral neighbour, imaged in a wide field. The Hα channel adds the star-forming regions along the arms.'",
  "txt:'La grande spirale nostra vicina, ripresa a largo campo. Il canale Hα aggiunge le regioni di formazione stellare lungo i bracci.'")
R("era:'in the early Middle Ages'", "era:'nell\\'alto Medioevo'")
R("['Trapezium',", "['Trapezio',")
R("['Running Man Nebula, NGC 1977',", "['Nebulosa Uomo che Corre, NGC 1977',")
R("name:'Orion Nebula'", "name:'Nebulosa di Orione'")
R("con:'Orion',when:'Jan – Mar 2026'", "con:'Orione',when:'gen – mar 2026'")
R("txt:'Short and long exposures combined in HDR, keeping the Trapezium unsaturated while showing the faint outer clouds.'",
  "txt:'Pose brevi e lunghe combinate in HDR, per non saturare il Trapezio e mostrare insieme le deboli nubi esterne.'")
R("era:'in the Miocene, long before the first human ancestors'", "era:'nel Miocene, molto prima dei primi antenati dell\\'uomo'")
R("name:'Pinwheel Galaxy'", "name:'Galassia Girandola'")
R("con:'Ursa Major',when:'Mar – May 2026'", "con:'Orsa Maggiore',when:'mar – mag 2026'")
R("txt:'A face-on spiral: the combined data revealed its faint outer arms and dozens of background galaxies.'",
  "txt:'Una spirale vista di faccia: la somma dei dati ha rivelato i deboli bracci esterni e decine di galassie di sfondo.'")
R("era:'when the Gregorian calendar was being introduced in Europe'", "era:'quando in Europa veniva introdotto il calendario gregoriano'")
R("name:'Pleiades'", "name:'Pleiadi'")
R("con:'Taurus',when:'Nov 2025 – Jan 2026'", "con:'Toro',when:'nov 2025 – gen 2026'")
R("txt:'The collective’s first project: the open cluster and the blue reflection nebula that surrounds it.'",
  "txt:'Il primo progetto del collettivo: l\\'ammasso aperto e la nebulosa a riflessione azzurra che lo avvolge.'")

# ---------- members (sample) ----------
for en,it in [("'Rome','Italy'","'Roma','Italia'"),("'Turin','Italy'","'Torino','Italia'"),("'Florence','Italy'","'Firenze','Italia'"),("'Naples','Italy'","'Napoli','Italia'"),("'Milan','Italy'","'Milano','Italia'"),
              ("'Italy'","'Italia'"),("'Spain'","'Spagna'"),("'Germany'","'Germania'"),("'France'","'Francia'"),("'UK'","'Regno Unito'"),("'Greece'","'Grecia'"),("'Lisbon','Portugal'","'Lisbona','Portogallo'"),
              ("'Munich'","'Monaco di Baviera'"),("'Crete'","'Creta'"),("'Vienna','Austria'","'Vienna','Austria'"),("'USA'","'Stati Uniti'"),("'New South Wales'","'Nuovo Galles del Sud'")]:
    R(en,it)
R("'Refractor 80 mm, ZWO ASI2600MC'","'Rifrattore 80 mm, ZWO ASI2600MC'")
s = re.sub(r"'Refractor (\d+) mm", r"'Rifrattore \1 mm", s)
s = s.replace("'Newtonian 200 mm f/4","'Newton 200 mm f/4").replace("'Newtonian 150 mm, Nikon Z6 (modified)'","'Newton 150 mm, Nikon Z6 (modificata)'").replace("'Newtonian 250 mm","'Newton 250 mm")
s = s.replace("'Remote observatory, CDK 17\"'","'Osservatorio remoto, CDK 17\"'").replace("'Remote observatory, refractor 150 mm'","'Osservatorio remoto, rifrattore 150 mm'").replace("'Remote observatory, RASA 11'","'Osservatorio remoto, RASA 11'")

# ---------- time machine, contributors, map texts ----------
R("+' million years':nf(ly)+' years'", "+' milioni di anni':nf(ly)+' anni'")
R("return y>0?`around ${y} AD`:`around ${-y} BC`", "return y>0?`intorno al ${y} d.C.`:`intorno al ${-y} a.C.`")
R("<p>The light in this image left ${p.src||p.code} about ${big(p.ly)} ago${p.ly<1e5?`, ${yr(p.ly)}`:''}, ${p.era}.</p><small>Distance about ${nf(p.ly)} light years. Estimates for most objects carry an uncertainty of a few percent or more.</small>",
  "<p>La luce di questa immagine è partita da ${p.src||p.code} circa ${big(p.ly)} fa${p.ly<1e5?`, ${yr(p.ly)}`:''}, ${p.era}.</p><small>Distanza circa ${nf(p.ly)} anni luce. Le stime per la maggior parte degli oggetti hanno un'incertezza di qualche punto percentuale o più.</small>")
R("<${h}>Time machine</${h}>", "<${h}>Macchina del tempo</${h}>")
R("<${h}>Contributors</${h}><p class=\"sub\" style=\"margin:0\">${p.m||p.team.length} imagers, ${nf(p.h)} hours. Each slice is one setup's share of the total: tap a slice to see it, or a name to open their page.</p>",
  "<${h}>Partecipanti</${h}><p class=\"sub\" style=\"margin:0\">${p.m||p.team.length} astrofotografi, ${nf(p.h)} ore. Ogni spicchio è la parte del totale di un setup: tocca uno spicchio per vederla, o un nome per aprire la sua pagina.</p>")
R("<${h}>Where the photons were caught</${h}>", "<${h}>Dove sono stati raccolti i fotoni</${h}>")
R("Time machine, contributors and map will appear here once target, integration data and the list of imagers are added.",
  "Macchina del tempo, partecipanti e mappa compariranno qui quando saranno inseriti soggetto, dati di integrazione ed elenco degli astrofotografi.")

# ---------- current project page ----------
R('aria-label="Current project, data so far"', 'aria-label="Progetto in corso, dati raccolti finora"')
R("<p class=\"sub\">${live.m} imagers have contributed ${nf(live.f)} frames. ${tot[1]-tot[0]} hours still needed before the deadline of ${c.dead}.</p>",
  "<p class=\"sub\">${live.m} astrofotografi hanno fornito ${nf(live.f)} pose. Servono ancora ${tot[1]-tot[0]} ore entro la scadenza del ${c.dead}.</p>")
R('<h2 style="font-size:24px;margin:24px 0 12px">Featured in</h2>', '<h2 style="font-size:24px;margin:24px 0 12px">Ne hanno parlato</h2>')
R("id=\"curLab\" style=\"margin-top:16px\">View image with labels</button><p class=\"rights\" style=\"margin-top:16px\">© Overall Photons. All rights reserved. <a href=\"#image-use\">Image use</a></p>",
  "id=\"curLab\" style=\"margin-top:16px\">Guarda l&#39;immagine con le didascalie</button><p class=\"rights\" style=\"margin-top:16px\">© Overall Photons. Tutti i diritti riservati. <a href=\"#image-use\">Uso delle immagini</a></p>")

# ---------- dialog ----------
R('<a class="btn pjback" href="#projects">← All projects</a>', '<a class="btn pjback" href="#projects">← Tutti i progetti</a>')
R('aria-label="Project image"', 'aria-label="Immagine del progetto"')
R('type="button">Hide labels</button>', 'type="button">Nascondi didascalie</button>')
R("labOn?'Hide labels':'Show labels'", "labOn?'Nascondi didascalie':'Mostra didascalie'")
R('<p class="rights">© Overall Photons. All rights reserved. Use without written consent is prohibited. <a href="#image-use" id="dUse">Image use</a></p>',
  '<p class="rights">© Overall Photons. Tutti i diritti riservati. Vietato l\'uso senza consenso scritto. <a href="#image-use" id="dUse">Uso delle immagini</a></p>')
R("[['Object',p.code],['Type',TY[p.type]],['Constellation',p.con],['Period',p.when],['Integration',p.h?nf(p.h)+' hours':null],['Imagers',p.m],['Frames',p.f?nf(p.f):null],['Filters',p.filt],['Status',p.st]]",
  "[['Oggetto',p.code],['Tipo',TY[p.type]],['Costellazione',p.con],['Periodo',p.when],['Integrazione',p.h?nf(p.h)+' ore':null],['Astrofotografi',p.m],['Pose',p.f?nf(p.f):null],['Filtri',p.filt],['Stato',p.st]]")
R("b==null||b==='NaN'?'To confirm':b", "b==null||b==='NaN'?'Da confermare':b")
R("<h4>Featured in</h4>", "<h4>Ne hanno parlato</h4>")
R('aria-label="Compare with stars and starless"', 'aria-label="Confronta con e senza stelle"')
R("const CMPD=['With stars','Starless'];", "const CMPD=['Con stelle','Senza stelle'];")

# ---------- zoom ----------
R('aria-label="Zoomed image"', 'aria-label="Immagine ingrandita"')
R('Pinch or scroll to zoom, drag to move', 'Pizzica o usa la rotella per ingrandire, trascina per spostarti')
R('aria-label="Zoom out"', 'aria-label="Riduci"')
R('aria-label="Zoom in"', 'aria-label="Ingrandisci"')
R('data-z="fit">Fit</button>', 'data-z="fit">Adatta</button>')
R('id="zver">Starless</button>', 'id="zver">Senza stelle</button>')
R('data-z="close" aria-label="Close"', 'data-z="close" aria-label="Chiudi"')

# ---------- member page ----------
R('<p class="empty">Member not found.</p>', '<p class="empty">Membro non trovato.</p>')
R('<a class="btn" href="#projects">All projects</a>', '<a class="btn" href="#projects">Tutti i progetti</a>')
R("<span>contributed</span>", "<span>fornite</span>")
R("<span>project${m.proj.length===1?'':'s'}</span>", "<span>progett${m.proj.length===1?'o':'i'}</span>")
R("<span>of all hours</span>", "<span>di tutte le ore</span>")
R("<span><b>${nf(h)} h</b> of ${nf(p.h)} h</span><span><b>${Math.round(h/p.h*100)}%</b> of the image</span>${p.cur?'<span class=\"tag live\">In progress</span>':''}",
  "<span><b>${nf(h)} h</b> su ${nf(p.h)} h</span><span><b>${Math.round(h/p.h*100)}%</b> dell'immagine</span>${p.cur?'<span class=\"tag live\">In corso</span>':''}")

# ---------- news ----------
R('font-weight:900">News</h1>', 'font-weight:900">Notizie</h1>')
R('New projects, finished images and updates from the collective.', 'Nuovi progetti, immagini completate e aggiornamenti dal collettivo.')
R("{date:'2026-11-20',tag:'Website',title:'Our new website is online',text:'Overall Photons now has a home on the web: our projects, the project in progress, how we work and how to join, all in one place.',link:'#home',cta:'Explore the site'}",
  "{date:'2026-11-20',tag:'Sito',title:'Il nostro nuovo sito è online',text:'Overall Photons ha finalmente una casa sul web: i nostri progetti, il progetto in corso, come lavoriamo e come partecipare, tutto in un unico posto.',link:'#home',cta:'Esplora il sito'}")
R("{date:'2026-11-29',tag:'Project',title:'Project #1: the Helix Nebula',text:'Our first project is now in the gallery: 343 hours on the Helix Nebula by 19 astrophotographers from 9 countries, with the full acquisition data of every setup.',link:'#projects',cta:'See the project'}",
  "{date:'2026-11-29',tag:'Progetto',title:'Progetto n. 1: la Nebulosa Elica',text:'Il nostro primo progetto è ora nella galleria: 343 ore sulla Nebulosa Elica da parte di 19 astrofotografi di 9 paesi, con i dati di acquisizione completi di ogni setup.',link:'#projects',cta:'Guarda il progetto'}")
R("esc(n.cta||'Read more')", "esc(n.cta||'Leggi tutto')")

# ---------- FAQ ----------
R('font-weight:900">FAQ</h1>', 'font-weight:900">Domande frequenti</h1>')
R("Everything you need to know before sending your first photons. Can't find your answer? <a href=\"#join\">Get in touch</a>.",
  'Tutto quello che serve sapere prima di inviare i tuoi primi fotoni. Non trovi la risposta? <a href="#join">Contattaci</a>.')
R('<h2>About Overall Photons</h2>', '<h2>Overall Photons</h2>')
R('<summary>What is Overall Photons?</summary><p>A community of astrophotographers from all around the world who image the same deep-sky targets and combine their data into master images with hundreds of hours of integration. It is a collective, democratic alternative to classic, solitary astrophotography.</p>',
  "<summary>Che cos'è Overall Photons?</summary><p>Una community di astrofotografi da tutto il mondo che riprendono gli stessi soggetti del cielo profondo e uniscono i propri dati in immagini finali con centinaia di ore di integrazione. È un'alternativa collettiva e democratica all'astrofotografia classica e solitaria.</p>")
R('<summary>Why combine data from different people?</summary><p>The faintest detail in an astronomical image depends on how much light is collected. Adding together the frames of many imagers multiplies the integration time and lowers the noise, revealing structures no single setup could reach in one season.</p>',
  "<summary>Perché unire i dati di persone diverse?</summary><p>I dettagli più deboli di un'immagine astronomica dipendono da quanta luce si raccoglie. Sommando le pose di molti astrofotografi si moltiplica il tempo di integrazione e si abbassa il rumore, rivelando strutture che nessun singolo setup raggiungerebbe in una stagione.</p>")
R('<summary>How are targets chosen?</summary><p>Members propose targets that are well placed in the coming season, and the group chooses the next project together. Each project then gets a shared plan with framing, filters, minimum exposure and a deadline.</p>',
  '<summary>Come vengono scelti i soggetti?</summary><p>I membri propongono soggetti ben visibili nella stagione successiva e il gruppo sceglie insieme il prossimo progetto. Ogni progetto ha poi un piano comune con inquadratura, filtri, posa minima e scadenza.</p>')
R('<h2>Taking part</h2>', '<h2>Partecipare</h2>')
R('<summary>What equipment do I need?</summary><p>Any equipment that can image deep-sky objects: from a DSLR or mirrorless camera with a lens on a star tracker, to telescopes with dedicated astronomy cameras and remote observatories. The shared plan tells you which filters and exposures the project needs.</p>',
  '<summary>Che attrezzatura serve?</summary><p>Qualsiasi attrezzatura in grado di riprendere oggetti del cielo profondo: da una reflex o mirrorless con obiettivo su un inseguitore, fino a telescopi con camere astronomiche dedicate e osservatori remoti. Il piano comune indica quali filtri e pose servono al progetto.</p>')
R("<summary>I am a beginner. Can I join?</summary><p>Yes. Beginners and experts work together, and the community helps with acquisition and calibration. Every frame that meets the project's quality checks adds to the final image.</p>",
  "<summary>Sono alle prime armi. Posso partecipare?</summary><p>Sì. Principianti ed esperti lavorano insieme e la community aiuta con riprese e calibrazione. Ogni posa che supera i controlli di qualità del progetto si aggiunge all'immagine finale.</p>")
R("<summary>How much time do I need to commit?</summary><p>You contribute whenever your sky allows, within the project's deadline. One clear night is already a contribution.</p>",
  '<summary>Quanto tempo devo dedicare?</summary><p>Contribuisci quando il tuo cielo lo permette, entro la scadenza del progetto. Anche una sola notte serena è già un contributo.</p>')
R('<summary>Can I contribute from a light-polluted sky?</summary><p>Yes. Narrowband filters work well from cities, and frames are weighted by quality during integration, so data from bright skies still helps.</p>',
  "<summary>Posso contribuire da un cielo inquinato?</summary><p>Sì. I filtri a banda stretta funzionano bene anche in città, e durante l'integrazione le pose vengono pesate in base alla qualità: anche i dati da cieli luminosi aiutano.</p>")
R('<summary>Can I use data from a rented remote telescope?</summary><p>Yes, as long as you own the rights to that data. Some remote observatory services limit how their data can be shared, so check their terms first.</p>',
  '<summary>Posso usare dati da un telescopio remoto a noleggio?</summary><p>Sì, purché tu abbia i diritti su quei dati. Alcuni servizi di osservatori remoti limitano la condivisione dei dati: controlla prima le loro condizioni.</p>')
R('<h2>Data and processing</h2>', '<h2>Dati ed elaborazione</h2>')
R('<summary>How do I send my frames?</summary><p>Send your light frames, with darks, flats and bias (or dark flats), through the data-sharing app used for the project. Members receive the access details together with the imaging plan. Keep each night\'s frames separate.</p>',
  '<summary>Come invio le mie pose?</summary><p>Invia i light insieme a dark, flat e bias (o dark flat) tramite l\'app di data sharing usata per il progetto. I membri ricevono l\'accesso insieme al piano di ripresa. Tieni separati i frame di ogni notte.</p>')
R('<summary>Who processes the final image?</summary><p>The frames are checked, calibrated, registered, weighted and integrated by the OP Team. The cumulative masters are then sent to every participant, who is completely free to process them. The full acquisition data and the list of contributors are published with the image.</p>',
  "<summary>Chi elabora l'immagine finale?</summary><p>Le pose vengono controllate, calibrate, allineate, pesate e integrate dal Team OP. I master cumulativi vengono poi inviati a ogni partecipante, che potrà elaborarli in piena libertà. I dati di ripresa completi e l'elenco dei partecipanti vengono pubblicati insieme all'immagine.</p>")
R('<summary>Will my name appear on the image?</summary><p>Yes. Every final image credits all the members who contributed frames, and each member has a page listing their contributions.</p>',
  "<summary>Il mio nome comparirà sull'immagine?</summary><p>Sì. Ogni immagine finale cita tutti i membri che hanno fornito pose, e ogni membro ha una pagina con i suoi contributi.</p>")
R('<h2>Images and rights</h2>', '<h2>Immagini e diritti</h2>')
R('<summary>Who owns the images?</summary><p>Single frames remain the property of the members who captured them. The final images are © Overall Photons, all rights reserved. Members may show the projects they took part in on their own portfolio, with credit to Overall Photons.</p>',
  '<summary>Di chi sono le immagini?</summary><p>Le singole pose restano di proprietà dei membri che le hanno riprese. Le immagini finali sono © Overall Photons, tutti i diritti riservati. I membri possono mostrare nel proprio portfolio i progetti a cui hanno partecipato, citando Overall Photons.</p>')
R('<summary>Can I use or share an image from this website?</summary><p>Not without written consent. You may share a link to a page of this website. For any other use, see <a href="#image-use">Image use</a> and write to overallphotons@gmail.com.</p>',
  "<summary>Posso usare o condividere un'immagine del sito?</summary><p>Non senza consenso scritto. Puoi condividere il link a una pagina del sito. Per qualsiasi altro uso consulta <a href=\"#image-use\">Uso delle immagini</a> e scrivi a overallphotons@gmail.com.</p>")

# ---------- join page ----------
R('font-weight:900">Contact us</h1>', 'font-weight:900">Contattaci</h1>')
R('Whatever your equipment and wherever your sky, there is a place for your photons. Get in touch through any of these channels: the WhatsApp group is where members coordinate projects night by night.',
  "Qualunque sia la tua attrezzatura e ovunque sia il tuo cielo, c'è posto per i tuoi fotoni. Contattaci su uno di questi canali: il gruppo WhatsApp è dove i membri coordinano i progetti notte per notte.")
R('<h2>How to join</h2>', '<h2>Come partecipare</h2>')
R('<h3>Say hello</h3><p>Write to us by email or on social media, or ask to join the WhatsApp group.</p>',
  '<h3>Presentati</h3><p>Scrivici via email o sui social, oppure chiedi di entrare nel gruppo WhatsApp.</p>')
R('<h3>Tell us about your setup</h3><p>So we can see which targets suit your gear and your sky.</p><div class="need"><span>Telescope or lens</span><span>Camera</span><span>Mount</span><span>Filters</span><span>Where you image from</span></div>',
  '<h3>Raccontaci il tuo setup</h3><p>Così vediamo quali soggetti sono adatti alla tua attrezzatura e al tuo cielo.</p><div class="need"><span>Telescopio o obiettivo</span><span>Camera</span><span>Montatura</span><span>Filtri</span><span>Da dove riprendi</span></div>')
R('<h3>Request the imaging plan</h3><p>Coordinates, field of view and filters for the current project, and how to send your frames through our data-sharing app, or follow the instructions on the <a href="#current">current project</a> page.</p>',
  '<h3>Richiedi il piano di ripresa</h3><p>Coordinate, FOV, filtri del progetto in corso, e come inviare i tuoi frame tramite la nostra app di data sharing, oppure segui le istruzioni nella pagina <a href="#current">progetto in corso</a>.</p>')
R('<h3>Start capturing photons</h3><p>Every clear night counts. Your name will be on the final image.</p>',
  "<h3>Inizia a raccogliere fotoni</h3><p>Ogni notte serena conta. Il tuo nome sarà sull'immagine finale.</p>")
R("{n:'Facebook',v:'Overall Photons on Facebook'", "{n:'Facebook',v:'Overall Photons su Facebook'")
R("{n:'WhatsApp group',v:'Join the group chat'", "{n:'Gruppo WhatsApp',v:'Entra nel gruppo'")
R('id="copyMail">Copy address</button>', 'id="copyMail">Copia indirizzo</button>')
R("b.textContent='Copied'", "b.textContent='Copiato'")
R("'Select and copy the address above'", "'Seleziona e copia l\\'indirizzo qui sopra'")
R('<span>Link coming soon</span>', '<span>Link in arrivo</span>')

# ---------- image use page ----------
R('font-weight:900">Image use</h1>', 'font-weight:900">Uso delle immagini</h1>')
R('<p><strong>© Overall Photons. All rights reserved.</strong> Any use, reproduction or distribution of the images on this website without the prior written consent of Overall Photons is prohibited.</p>',
  "<p><strong>© Overall Photons. Tutti i diritti riservati.</strong> È vietato qualsiasi uso, riproduzione o diffusione delle immagini di questo sito senza il preventivo consenso scritto di Overall Photons.</p>")
R('<h2>Copyright</h2>\n    <p>All images published on this website, including final images, crops, versions with labels, previews and raw or processed data, are protected by copyright under Italian Law no. 633 of 22 April 1941 and applicable international law. They are the result of the joint work of the members of Overall Photons, who hold the rights according to the collective\'s participation agreement.</p>',
  "<h2>Diritto d'autore</h2>\n    <p>Tutte le immagini pubblicate su questo sito, comprese immagini finali, ritagli, versioni con didascalie, anteprime e dati grezzi o elaborati, sono protette dal diritto d'autore ai sensi della Legge 22 aprile 1941, n. 633 e delle norme internazionali applicabili. Sono il risultato del lavoro comune dei membri di Overall Photons, che ne detengono i diritti secondo l'accordo di partecipazione del collettivo.</p>")
R('<h2>What is not allowed without consent</h2>', '<h2>Cosa non è consentito senza consenso</h2>')
R('<li>Downloading, copying or reproducing the images, in whole or in part, by any means.</li>', '<li>Scaricare, copiare o riprodurre le immagini, in tutto o in parte, con qualsiasi mezzo.</li>')
R('<li>Publishing or reposting them on websites, blogs, social networks, forums or messaging channels.</li>', '<li>Pubblicarle o ripubblicarle su siti web, blog, social network, forum o canali di messaggistica.</li>')
R('<li>Printing them, selling them or using them on products, posters, books, magazines or calendars.</li>', '<li>Stamparle, venderle o usarle su prodotti, poster, libri, riviste o calendari.</li>')
R('<li>Modifying, cropping, reprocessing or combining them with other works, or removing the copyright notice.</li>', "<li>Modificarle, ritagliarle, rielaborarle o combinarle con altre opere, o rimuovere l'indicazione del copyright.</li>")
R('<li>Using them for advertising, promotion or any commercial purpose.</li>', '<li>Usarle per pubblicità, promozione o qualsiasi scopo commerciale.</li>')
R('<li>Using them to train, test or feed artificial intelligence systems or datasets.</li>', '<li>Usarle per addestrare, testare o alimentare sistemi o dataset di intelligenza artificiale.</li>')
R('<h2>What is allowed</h2>', '<h2>Cosa è consentito</h2>')
R('<li>Viewing the images on this website.</li>', '<li>Guardare le immagini su questo sito.</li>')
R('<li>Sharing a link to a page of this website, without copying the images themselves.</li>', '<li>Condividere il link a una pagina di questo sito, senza copiare le immagini.</li>')
R('<h2>Requesting permission</h2>', '<h2>Richiedere un permesso</h2>')
R('<p>To use an image, write to <strong>overallphotons@gmail.com</strong> before any use, stating:</p>', "<p>Per usare un'immagine scrivi a <strong>overallphotons@gmail.com</strong> prima di qualsiasi utilizzo, indicando:</p>")
R('<li>which image or project;</li>', '<li>quale immagine o progetto;</li>')
R('<li>how and where it will be used (medium, print run or audience, country);</li>', '<li>come e dove verrà usata (mezzo, tiratura o pubblico, paese);</li>')
R('<li>for how long, and whether the use is commercial.</li>', "<li>per quanto tempo, e se l'uso è commerciale.</li>")
R('<p>Permission is valid only if given in writing and only for the use described. When permission is granted, the image must always carry this credit: <strong>© Overall Photons, [project name]</strong>, with any further credits indicated in the permission.</p>',
  "<p>Il permesso è valido solo se dato per iscritto e solo per l'uso descritto. Quando il permesso viene concesso, l'immagine deve sempre riportare questo credito: <strong>© Overall Photons, [nome del progetto]</strong>, con gli eventuali ulteriori crediti indicati nel permesso.</p>")
R('<h2>Single frames and members</h2>', '<h2>Pose singole e membri</h2>')
R('<p>Single exposures remain the property of the members who captured them. Members may show the final images of the projects they took part in on their own portfolio, with credit to Overall Photons, as set out in the participation agreement.</p>',
  "<p>Le singole pose restano di proprietà dei membri che le hanno riprese. I membri possono mostrare nel proprio portfolio le immagini finali dei progetti a cui hanno partecipato, citando Overall Photons, come previsto dall'accordo di partecipazione.</p>")
R('<h2>Infringements</h2>', '<h2>Violazioni</h2>')
R('<p>Unauthorised use of the images will be pursued under applicable law. Overall Photons reserves the right to request removal of the content and compensation for damages.</p>',
  "<p>L'uso non autorizzato delle immagini sarà perseguito a norma di legge. Overall Photons si riserva il diritto di chiedere la rimozione dei contenuti e il risarcimento dei danni.</p>")
R('This text should be reviewed by a lawyer before publication.', 'Questo testo va fatto verificare da un legale prima della pubblicazione.')

# ---------- closing band, footer ----------
R('<p>United by light</p><span>Overall Photons, deepsky collective projects</span>', '<p>Uniti dalla luce</p><span>Overall Photons, progetti collettivi di fotografia deep sky</span>')
R('<span>© 2026 Overall Photons. All rights reserved. <a href="#image-use">Image use</a> · <a href="#faq">FAQ</a></span>',
  '<span>© 2026 Overall Photons. Tutti i diritti riservati. <a href="#image-use">Uso delle immagini</a> · <a href="#faq">Domande frequenti</a></span>')


# ---------- squid project ----------
R("name:'Squid and Flying Bat nebulae',type:'nebula',con:'Cepheus',when:'To confirm'", "name:'Nebulose Calamaro e Pipistrello Volante',type:'nebula',con:'Cefeo',when:'Da confermare'")
R("ann:[['Squid Nebula, Ou4',.43,.3],['HR 8119',.396,.478,1],['Flying Bat Nebula, Sh2-129',.9,.12,1]]", "ann:[['Nebulosa Calamaro, Ou4',.43,.3],['HR 8119',.396,.478,1],['Nebulosa Pipistrello Volante, Sh2-129',.9,.12,1]]")
R("txt:'The faint Squid Nebula (Ou4) glows in the blue-green light of oxygen (OIII) against the red hydrogen (Hα) of the much larger Flying Bat Nebula (Sh2-129) in Cepheus. Drag the slider to compare the image with and without stars.'",
  "txt:'La debole Nebulosa Calamaro (Ou4) brilla nella luce verde-azzurra dell\\'ossigeno (OIII) sullo sfondo dell\\'idrogeno rosso (Hα) della ben più grande Nebulosa Pipistrello Volante (Sh2-129), nel Cefeo. Trascina il cursore per confrontare l\\'immagine con e senza stelle.'")

# ---------- OP1 Helix (real) ----------
R("name:'Helix Nebula',type:'nebula',con:'Aquarius',when:'Aug – Oct 2024'", "name:'Nebulosa Elica',type:'nebula',con:'Acquario',when:'ago – ott 2024'")
R("filt:'SII, Hα, OIII, Hα/OIII dual-band, R, G, B'", "filt:'SII, Hα, OIII, Hα/OIII dual band, R, G, B'")
R("era:'in the late Middle Ages, a couple of decades after the Black Death'", "era:'nel tardo Medioevo, un paio di decenni dopo la peste nera'")
R("['Hα/OIII dual-band',2208,157.3]", "['Hα/OIII dual band',2208,157.3]")
R("txt:'Project #1 of Overall Photons: the Helix Nebula, a planetary nebula in Aquarius, imaged by 19 astrophotographers from 9 countries for a total of 343 hours. Oxygen lights up the blue core, hydrogen the red outer shells.'",
  "txt:'Progetto n. 1 di Overall Photons: la Nebulosa Elica, una nebulosa planetaria nell\\'Acquario, ripresa da 19 astrofotografi di 9 paesi per un totale di 343 ore. L\\'ossigeno illumina il nucleo azzurro, l\\'idrogeno i gusci esterni rossi.'")
for en,it in [('South Australia','Australia Meridionale'),('São Paulo state','Stato di San Paolo'),('South Carolina','Carolina del Sud'),('Central Bohemia','Boemia Centrale'),('Fribourg','Friburgo'),('Sardinia','Sardegna'),('Extremadura','Estremadura')]:
    s = s.replace('"rg": "%s"'%en, '"rg": "%s"'%it)
for en,it in [('Spain','Spagna'),('USA','Stati Uniti'),('Brazil','Brasile'),('Mexico','Messico'),('Czech Republic','Repubblica Ceca'),('Switzerland','Svizzera'),('Italy','Italia')]:
    s = s.replace('"co": "%s"'%en, '"co": "%s"'%it)
s = s.replace('x reducer"', 'x riduttore"').replace('dual-band"', 'dual band"')
R("<${h}>Integration by filter</${h}>", "<${h}>Integrazione per filtro</${h}>")
R("<span>${nf(hh)} h, ${nf(n)} frames</span>", "<span>${nf(hh)} h, ${nf(n)} pose</span>")
R("Hours per filter are computed from the frame counts and exposure times of each setup.", "Le ore per filtro sono calcolate dal numero di pose e dai tempi di esposizione di ogni setup.")
R("<${h}>Acquisition data</${h}>", "<${h}>Dati di acquisizione</${h}>")
R("<th>Astrophotographer</th><th>Telescope</th><th>Camera</th><th>Filters</th><th class=\"num\">Frames</th><th class=\"num\">Hours</th><th class=\"num\">Bortle</th>",
  "<th>Astrofotografo</th><th>Telescopio</th><th>Camera</th><th>Filtri</th><th class=\"num\">Pose</th><th class=\"num\">Ore</th><th class=\"num\">Bortle</th>")
R("'<span class=\"tag\">Sample</span>'", "'<span class=\"tag\">Esempio</span>'")
R("' (Sample project with generated image and data.)'", "' (Progetto di esempio con immagine e dati generati.)'")
R("${m.bo?` Bortle ${nf(m.bo)} sky.`:''}", "${m.bo?` Cielo Bortle ${nf(m.bo)}.`:''}")
R("'<p class=\"note\" style=\"margin:8px 0 0\">Sample member</p>'", "'<p class=\"note\" style=\"margin:8px 0 0\">Membro di esempio</p>'")

# ---------- no project in progress ----------
R('font-weight:900">No project in progress right now</h1>', 'font-weight:900">Nessun progetto in corso al momento</h1>')
R('The next Overall Photons project will be announced here, in our WhatsApp group and on all our social channels (Instagram and Facebook). Want to take part? Tell us about your setup and we will add you to the next project.',
  'Il prossimo progetto di Overall Photons sarà annunciato qui, nel nostro gruppo WhatsApp e su tutti i nostri canali social (Instagram e Facebook). Vuoi partecipare? Raccontaci il tuo setup e ti aggiungeremo al prossimo progetto.')
R('<a class="btn main" href="#join">Join us</a><a class="btn" href="#projects">See completed projects</a>', '<a class="btn main" href="#join">Partecipa</a><a class="btn" href="#projects">Guarda i progetti completati</a>')

# ---------- OP2 Perseus (real) ----------
R("name:'Perseus Galaxy Cluster',type:'gcluster',fk:'galaxy',con:'Perseus',when:'Nov 2024 – Jan 2025'", "name:'Ammasso di galassie di Perseo',type:'gcluster',fk:'galaxy',con:'Perseo',when:'nov 2024 – gen 2025'")
R("filt:'L, Hα, dual-narrowband, RGB (mono and OSC)'", "filt:'L, Hα, dual narrowband, RGB (mono e OSC)'")
R("era:'in the Triassic, when the first dinosaurs were appearing'", "era:'nel Triassico, quando comparivano i primi dinosauri'")
R("['Hα and dual-narrowband',2250,199.7],['RGB (OSC and mono)',2607,167.4]", "['Hα e dual narrowband',2250,199.7],['RGB (OSC e mono)',2607,167.4]")
R("txt:'Project #2 of Overall Photons: the Perseus Galaxy Cluster (Abell 426), about 240 million light years away, imaged by 19 astrophotographers from 6 countries for a total of 392 hours. Hundreds of galaxies fill the frame, seen through faint clouds of dust and hydrogen in our own Galaxy.'",
  "txt:'Progetto n. 2 di Overall Photons: l\\'Ammasso di galassie di Perseo (Abell 426), a circa 240 milioni di anni luce, ripreso da 19 astrofotografi di 6 paesi per un totale di 392 ore. Centinaia di galassie riempiono il campo, viste attraverso deboli nubi di polvere e idrogeno della nostra Galassia.'")
R("gcluster:'Galaxy cluster'", "gcluster:'Ammasso di galassie'")
R("{date:'2026-11-29',tag:'Project',title:'Project #2: the Perseus Galaxy Cluster',text:'Our second project is now in the gallery: 392 hours on the Perseus Galaxy Cluster by 19 astrophotographers from 6 countries. Hundreds of galaxies, about 240 million light years away.',link:'#projects',cta:'See the project'}",
  "{date:'2026-11-29',tag:'Progetto',title:'Progetto n. 2: l\\'Ammasso di galassie di Perseo',text:'Il nostro secondo progetto è ora nella galleria: 392 ore sull\\'Ammasso di galassie di Perseo da parte di 19 astrofotografi di 6 paesi. Centinaia di galassie, a circa 240 milioni di anni luce.',link:'#projects',cta:'Guarda il progetto'}")
for en,it in [('Tuscany','Toscana'),('Region of Murcia','Regione di Murcia'),('Piedmont','Piemonte'),('Quebec','Québec')]:
    s = s.replace('"rg": "%s"'%en, '"rg": "%s"'%it)
for en,it in [('France','Francia')]:
    s = s.replace('"co": "%s"'%en, '"co": "%s"'%it)
for en,it in [('Broadband and dual-narrowband OSC','OSC a banda larga e dual narrowband'),('Broadband OSC','OSC a banda larga'),('dual-narrowband OSC','OSC dual narrowband'),('No filter','Nessun filtro'),('Luminance and Hα','Luminanza e Hα'),('LRGB and Hα','LRGB e Hα')]:
    s = s.replace('"filt": "%s"'%en, '"filt": "%s"'%it)
s = s.replace('"scope": "2 telescopes"', '"scope": "2 telescopi"').replace('"cam": "2 cameras"', '"cam": "2 camere"')

# ---------- OP3 Markarian (real) ----------
R("name:'Markarian\\'s Chain',type:'gchain',fk:'galaxy',con:'Virgo',when:'Feb – Apr 2025'", "name:'Catena di Markarian',type:'gchain',fk:'galaxy',con:'Vergine',when:'feb – apr 2025'")
R("filt:'Hα, dual-narrowband, L, RGB (mono and OSC)'", "filt:'Hα, dual narrowband, L, RGB (mono e OSC)'")
R("era:'about 10 million years after the extinction of the dinosaurs'", "era:'circa 10 milioni di anni dopo l\\'estinzione dei dinosauri'")
R("fl:[['Hα and dual-narrowband',4498,479.1],['L',1637,109.2],['RGB (OSC and mono)',4339,281.1]]", "fl:[['Hα e dual narrowband',4498,479.1],['L',1637,109.2],['RGB (OSC e mono)',4339,281.1]]")
R("txt:'Project #3 of Overall Photons: Markarian\\'s Chain in the heart of the Virgo Cluster, about 55 million light years away, imaged by 27 astrophotographers from 8 countries for a total of 868 hours. Red filaments of ionised hydrogen stretch between the giant elliptical galaxy M86 and the colliding pair NGC 4438 and NGC 4435, known as the Eyes.'",
  "txt:'Progetto n. 3 di Overall Photons: la Catena di Markarian, nel cuore dell\\'Ammasso della Vergine, a circa 55 milioni di anni luce, ripresa da 27 astrofotografi di 8 paesi per un totale di 868 ore. Filamenti rossi di idrogeno ionizzato si estendono tra la galassia ellittica gigante M86 e la coppia in collisione NGC 4438 e NGC 4435, detta \"Gli Occhi\".'")
R("gchain:'Chain of galaxies'", "gchain:'Catena di galassie'")
R("concat(p.opteam?[['OP team',p.opteam]]:[])", "concat(p.opteam?[['Team OP',p.opteam]]:[])")
R("{date:'2026-11-29',tag:'Project',title:'Project #3: Markarian\\'s Chain',text:'Our third project is now in the gallery: 868 hours on Markarian\\'s Chain in the Virgo Cluster by 27 astrophotographers from 8 countries, with the hydrogen filaments around M86.',link:'#projects',cta:'See the project'}",
  "{date:'2026-11-29',tag:'Progetto',title:'Progetto n. 3: la Catena di Markarian',text:'Il nostro terzo progetto è ora nella galleria: 868 ore sulla Catena di Markarian, nell\\'Ammasso della Vergine, da parte di 27 astrofotografi di 8 paesi, con i filamenti di idrogeno attorno a M86.',link:'#projects',cta:'Guarda il progetto'}")
for en,it in [('Canary Islands','Isole Canarie'),('Sicily','Sicilia'),('Zurich','Zurigo')]:
    s = s.replace('"rg": "%s"'%en, '"rg": "%s"'%it)
for en,it in [('Hungary','Ungheria'),('Japan','Giappone')]:
    s = s.replace('"co": "%s"'%en, '"co": "%s"'%it)
import re as _re
s = _re.sub(r'"filt": "([^"]*)"', lambda mm: '"filt": "%s"'%mm.group(1).replace('dual-narrowband OSC','OSC dual narrowband'), s)
s = s.replace('"scope": "double setup"', '"scope": "doppio setup"')

# ---------- OP4 MWP1 (real) ----------
R("name:'Methuselah Nebula',type:'nebula',con:'Cygnus',when:'Jun – Aug 2025'", "name:'Nebulosa Matusalemme',type:'nebula',con:'Cigno',when:'giu – ago 2025'")
R("filt:'SII, Hα, OIII, dual-band OSC'", "filt:'SII, Hα, OIII, OSC dual band'")
R("era:'in late antiquity, when the Western Roman Empire was in decline'", "era:'nella tarda antichità, durante il declino dell\\'Impero romano d\\'Occidente'")
R("cmpL:['HOO','OIII only']", "cmpL:['HOO','solo OIII']")
R("cmpL:['HαLRGB','Hα only']", "cmpL:['HαLRGB','Solo Hα']")
R("['Dual-band OSC (Hα/OIII)',2533,202.1]", "['OSC dual band (Hα/OIII)',2533,202.1]")
R("txt:'Project #4 of Overall Photons: the Methuselah Nebula (MWP 1) in Cygnus, one of the oldest planetary nebulae known. Its expansion suggests an age of about 150,000 years, while most planetary nebulae fade within 20,000. Imaged by 24 astrophotographers from 8 countries for a total of 522 hours. Drag the slider to compare the HOO image with the OIII-only version, which brings out the faint oxygen shell.'",
  "txt:'Progetto n. 4 di Overall Photons: la Nebulosa Matusalemme (MWP 1) nel Cigno, una delle nebulose planetarie più antiche conosciute. La sua espansione indica un\\'età di circa 150.000 anni, mentre la maggior parte delle nebulose planetarie svanisce entro 20.000. Ripresa da 24 astrofotografi di 8 paesi per un totale di 522 ore. Trascina il cursore per confrontare l\\'immagine HOO con la versione solo OIII, che fa emergere il debole guscio di ossigeno.'")
R("{date:'2026-11-29',tag:'Project',title:'Project #4: the Methuselah Nebula',text:'Our fourth project is now in the gallery: 522 hours on MWP 1, one of the oldest planetary nebulae known, by 24 astrophotographers from 8 countries. Compare the HOO image with the OIII-only version.',link:'#projects',cta:'See the project'}",
  "{date:'2026-11-29',tag:'Progetto',title:'Progetto n. 4: la Nebulosa Matusalemme',text:'Il nostro quarto progetto è ora nella galleria: 522 ore su MWP 1, una delle nebulose planetarie più antiche conosciute, da parte di 24 astrofotografi di 8 paesi. Confronta l\\'immagine HOO con la versione solo OIII.',link:'#projects',cta:'Guarda il progetto'}")
for en,it in [('Burgundy','Borgogna'),('Flemish Brabant','Brabante Fiammingo'),('Texas (remote observatory)','Texas (osservatorio remoto)'),('Apulia','Puglia')]:
    s = s.replace('"rg": "%s"'%en, '"rg": "%s"'%it)
for en,it in [('Belgium','Belgio'),('Slovenia','Slovenia')]:
    s = s.replace('"co": "%s"'%en, '"co": "%s"'%it)
s = _re.sub(r'"filt": "dual-band OSC \(([^)]*)\)"', r'"filt": "OSC dual band (\1)"', s)
R("const DEC='.';", "const DEC=',';")
R('aria-label="Share of hours by astrophotographer"', 'aria-label="Quota di ore per astrofotografo"')
R('<span data-d="${n} setups">${n} setups</span>', '<span data-d="${n} setup">${n} setup</span>')

# ---------- press ----------
R("{outlet:'NASA',what:'Featured image'}", "{outlet:'NASA',what:'Immagine in evidenza'}")
R("{outlet:'INAF',what:'Featured image'}", "{outlet:'INAF',what:'Immagine in evidenza'}")
R("what:'Picture of the Day, \"Eye of the universe\"'", "what:'Immagine del giorno, \"Eye of the universe\"'")
R("what:'Astronomy Picture of the Day, \"L\\'Occhio dell\\'Universo\"'", "what:'Foto astronomica del giorno, \"L\\'Occhio dell\\'Universo\"'")
R("{outlet:'Apod GrAG',what:'Astronomy Picture of the Day',date", "{outlet:'Apod GrAG',what:'Foto astronomica del giorno',date")
R("what:'Picture of the Day, \"A galactic veil\"'", "what:'Immagine del giorno, \"A galactic veil\"'")
R("{outlet:'BBC Sky at Night Magazine',what:'Featured image'}", "{outlet:'BBC Sky at Night Magazine',what:'Immagine in evidenza'}")
R("what:'Picture of the Day, \"The hidden bridge of Markarian\\'s Chain\"'", "what:'Immagine del giorno, \"The hidden bridge of Markarian\\'s Chain\"'")
R("{outlet:'Apod GrAG',what:'Astronomy Picture of the Day'}", "{outlet:'Apod GrAG',what:'Foto astronomica del giorno'}")
R("{outlet:'APOD Brasil',what:'Astronomy Picture of the Day'}", "{outlet:'APOD Brasil',what:'Foto astronomica del giorno'}")
R("['Central star (white dwarf)',", "['Stella centrale (nana bianca)',")
R("['Cometary knots',", "['Nodi cometari',")
R("['Inner ring',", "['Anello interno',")
R("['Outer ring',", "['Anello esterno',")
R("['Outer arcs',", "['Archi esterni',")
R("['Hα filaments',", "['Filamenti Hα',")
R("['OIII filaments',", "['Filamenti OIII',")
R("more labels in Zoom</span>", "altre didascalie nello Zoom</span>")
R(">Labels</button>", ">Didascalie</button>")
R("b.textContent=zlOn?'Labels':'No labels'", "b.textContent=zlOn?'Didascalie':'Senza didascalie'")
R("<h4>Details</h4><p>Crops from the full-resolution image. Tap one to explore it in Zoom.</p>", "<h4>Dettagli</h4><p>Ritagli dall'immagine a piena risoluzione. Toccane uno per esplorarlo nello Zoom.</p>")
R("['Cometary knots',.516,.44", "['Nodi cometari',.516,.44")
R("['The central star',", "['La stella centrale',")
R("['Outer arcs',.10", "['Archi esterni',.10")
R("['Outer ring',.80", "['Anello esterno',.80")
R("['NGC 1275 and its filaments',", "['NGC 1275 e i suoi filamenti',")
R("['NGC 1260 group',", "['Il gruppo di NGC 1260',")
R("['NGC 1268 and NGC 1267',", "['NGC 1268 e NGC 1267',")
R("['Edge-on NGC 1250',", "['NGC 1250 vista di taglio',")
R("['The Eyes: NGC 4438 and NGC 4435',", "['Gli Occhi: NGC 4438 e NGC 4435',")
R("['The hydrogen bridge',", "['Il ponte di idrogeno',")
R("['Filaments around M86',", "['I filamenti attorno a M86',")
R("['MWP 1, oxygen shell',", "['MWP 1, il guscio di ossigeno',")
R("['OIII filaments',.67,.33,.2,1]", "['Filamenti OIII',.67,.33,.2,1]")
R('<h2 class="sthd">Our numbers so far</h2>', '<h2 class="sthd">I nostri numeri in totale</h2>')
R("<strong>Real image.</strong> Built from ${nf(p.h)} hours of exposures collected by the participants' telescopes. No AI-generated content. <a href=\"#faq\" class=\"ailink\">Read more in the FAQ</a>", "<strong>Immagine reale.</strong> Ottenuta da ${nf(p.h)} ore di pose raccolte dai telescopi dei partecipanti. Nessun contenuto generato dall'AI. <a href=\"#faq\" class=\"ailink\">Approfondisci nelle FAQ</a>")
R("<details id=\"faq-ai\"><summary>Are the images generated by AI?</summary><p>No. Every image comes from real photons: thousands of exposures captured by the participants' telescopes and combined through calibration, registration and integration. Processing uses standard astrophotography techniques. Some tools, such as those by RC Astro, use neural networks for noise reduction, sharpening or star removal, but they work only on the acquired data and do not add invented detail. The full acquisition data and the list of contributors are published with every image.</p></details>",
  "<details id=\"faq-ai\"><summary>Le immagini sono generate dall'AI?</summary><p>No. Ogni immagine nasce da fotoni reali: migliaia di pose riprese dai telescopi dei partecipanti e combinate tramite calibrazione, allineamento e integrazione. L'elaborazione usa le tecniche standard dell'astrofotografia. Alcuni strumenti, come quelli di RC Astro, usano reti neurali per la riduzione del rumore, la nitidezza o la rimozione delle stelle, ma lavorano solo sui dati acquisiti e non aggiungono dettagli inventati. I dati di ripresa completi e l'elenco dei partecipanti vengono pubblicati insieme a ogni immagine.</p></details>")
R("<strong>Goal of the project:</strong>", "<strong>Obiettivo del progetto:</strong>")
R("goal:'to bring out the delicate outermost hydrogen structures of the nebula.'", "goal:'far emergere le delicate strutture di idrogeno più esterne della nebulosa.'")
R("goal:'to bring out the molecular hydrogen clouds that cross the cluster in projection, and to lift the faintest galaxies out of the background.'", "goal:'far emergere le nubi molecolari di idrogeno che attraversano prospetticamente l\\'ammasso e staccare dal background le galassie più deboli.'")
R("goal:'to bring out the hydrogen bridges between the galaxies.'", "goal:'far emergere i ponti di idrogeno tra le galassie.'")
R("goal:'to bring out the faint oxygen filaments surrounding MWP 1.'", "goal:'far emergere i deboli filamenti di ossigeno intorno a MWP 1.'")

# ---------- OP5 SNR (real) ----------
R("con:'Camelopardalis',when:'Oct – Dec 2025'", "con:'Giraffa',when:'ott – dic 2025'")
R("['L',543,9.1],['R',1590,44.2],['G',546,9.1],['B',546,9.1]", "['Luminanza',543,9.1],['Rosso',1590,44.2],['Verde',546,9.1],['Blu',546,9.1]")
R('Project #5 of Overall Photons: A Cosmic Shell, the supernova remnant G150.3+04.5 in Camelopardalis. Discovered in 2014, it is a faint shell about 3 degrees across, set in a chaotic complex of dark nebulae. Imaged by 10 astrophotographers from 6 countries for a total of 385 hours.', 'Progetto n. 5 di Overall Photons: A Cosmic Shell, il resto di supernova G150.3+04.5 nella Giraffa. Scoperto nel 2014, è un guscio debole di circa 3 gradi, immerso in un complesso caotico di nebulose oscure. Ripreso da 10 astrofotografi di 6 paesi per un totale di 385 ore.')
R("snr:'Supernova remnant'};", "snr:'Resto di supernova'};")
s = s.replace('"rg": "Umbria"', '"rg": "Umbria"').replace('"rg": "Tuscany"', '"rg": "Toscana"').replace('"rg": "Zurich"', '"rg": "Zurigo"').replace('"rg": "Lazio"', '"rg": "Lazio"').replace('"rg": "Pennsylvania"', '"rg": "Pennsylvania"').replace('"rg": "Carmarthenshire"', '"rg": "Carmarthenshire"').replace('"rg": "Castile and León"', '"rg": "Castiglia e León"')
s = s.replace('"co": "United Kingdom"', '"co": "Regno Unito"').replace('"scope": "To confirm"', '"scope": "Da confermare"')

# ---------- OP6 Vulcan (real) ----------
R("con:'Ursa Major',when:'Feb – Apr 2026'", "con:'Orsa Maggiore',when:'feb – apr 2026'")
R("['L',231,42.3],['RGB',2030,71.15]", "['Luminanza',231,42.3],['RGB',2030,71.15]")
R("['Vulcan Nebula',.794", "['Nebulosa Vulcano',.794")
R("['Small galaxy',.917", "['Galassia piccola',.917")
R("['Vulcan Nebula',.794,.55]", "['Nebulosa Vulcano',.794,.55]")
R("goal:'to bring out the faint hydrogen emission of the Vulcan Nebula and the galactic dust around M81 and M82.'", "goal:'far emergere la debole emissione di idrogeno della Nebulosa Vulcano e la polvere galattica che avvolge M81 e M82.'")
R('Project #6 of Overall Photons: The Vulcan Nebula and Galactic Companions, the Vulcan Nebula (WPS 46), a faint dusty nebula in Ursa Major, next to the galaxies M81 and M82. Imaged by 11 astrophotographers from 5 countries for a total of 468 hours. Drag the slider to compare the HαLRGB image with the starless version.', "Progetto n. 6 di Overall Photons: The Vulcan Nebula and Galactic Companions, la Nebulosa Vulcano (WPS 46), una debole nebulosa polverosa nell\\'Orsa Maggiore, accanto alle galassie M81 e M82. Ripreso da 11 astrofotografi di 5 paesi per un totale di 468 ore. Trascina il cursore per confrontare l\\'immagine HαLRGB con la versione senza stelle.")
s = s.replace('"co": "Switzerland"', '"co": "Svizzera"').replace('"co": "Mexico"', '"co": "Messico"').replace('"co": "Spain"', '"co": "Spagna"').replace('"co": "Italy"', '"co": "Italia"').replace('"rg": "Piedmont"', '"rg": "Piemonte"')

R('title="not specified">n.s.<', 'title="non specificato">n.d.<')

# ---------- OP5 press (Astronomy Magazine) ----------
R('what:\'Picture of the Day, "An ancient blast"\'', 'what:\'Immagine del giorno, "Un\\\'antica esplosione"\'')

# ---------- OP7 NGC 2516 / IC 2220 (real) ----------
R("con:'Carina',when:'Feb – Mar 2026'", "con:'Carena',when:'feb – mar 2026'")
R("['L',115,11.3]", "['Luminanza',115,11.3]")
R("['R',112,10.13]", "['Rosso',112,10.13]")
R("['G',94,7.13]", "['Verde',94,7.13]")
R("['B',78,4.87]", "['Blu',78,4.87]")
R("Project #6.1 of Overall Photons: A Tale of Stars and Nebulae, the bright open cluster NGC 2516 (the Southern Beehive) and the reflection nebula IC 2220 (the Toby Jug Nebula) in Carina. Imaged by 6 astrophotographers from 3 countries for a total of 102 hours.", "Progetto n. 6.1 di Overall Photons: A Tale of Stars and Nebulae, l\\'ammasso aperto NGC 2516 (il Southern Beehive) e la nebulosa a riflessione IC 2220 (la Toby Jug Nebula) nella Carena. Ripreso da 6 astrofotografi di 3 paesi per un totale di 102 ore.")
s = s.replace('"rg": "Western Australia"', '"rg": "Australia Occidentale"').replace('"rg": "Western Cape"', '"rg": "Capo Occidentale"').replace('"co": "South Africa"', '"co": "Sudafrica"').replace('"co": "Australia"', '"co": "Australia"')

# ---------- OP8 CTA 1 (real) ----------
R("Project #7 of Overall Photons: The CTA 1 \"Composite\" Supernova Remnant in Cepheus, a shell about 1.8 degrees across with a pulsar wind nebula at its centre, seen about 10,000 years after the explosion. Imaged by 9 astrophotographers from 7 countries for a total of 395 hours. Drag the slider to compare the image with stars and the starless version.", "Progetto n. 7 di Overall Photons: il resto di supernova composito CTA 1 in Cefeo, un guscio di circa 1,8 gradi con una nebulosa di pulsar al centro, osservato a circa 10.000 anni dall\\'esplosione. Ripreso da 9 astrofotografi di 7 paesi per un totale di 395 ore. Trascina il cursore per confrontare l\\'immagine con le stelle e la versione senza stelle.")
R("con:'Cepheus',when:'May – Jul 2026'", "con:'Cefeo',when:'mag – lug 2026'")
R("cmpL:['With stars','Starless']", "cmpL:['Con stelle','Senza stelle']")
s = s.replace('"rg": "Catalonia"', '"rg": "Catalogna"').replace('"rg": "Bavaria"', '"rg": "Baviera"').replace('"co": "Germany"', '"co": "Germania"')

# ---------- OP8 Bat and Squid (real) ----------
R("Project #8 of Overall Photons: The Bat and the Squid: A Cosmic Encounter, the Squid Nebula (Ou4) and the Flying Bat Nebula (Sh2-129) in Cepheus. Imaged by 14 astrophotographers from 8 countries for a total of 531 hours. Drag the slider to compare the version with stars and the starless one.", "Progetto n. 8 di Overall Photons: The Bat and the Squid: A Cosmic Encounter, la Nebulosa Squid (Ou4) e la Nebulosa Pipistrello volante (Sh2-129) in Cefeo. Ripreso da 14 astrofotografi di 8 paesi per un totale di 531 ore. Trascina il cursore per confrontare la versione con stelle e quella senza stelle.")
R("con:'Cepheus',when:'Sep – Nov 2026'", "con:'Cefeo',when:'set – nov 2026'")
R("cmpL:['With stars','Starless']", "cmpL:['Con stelle','Senza stelle']")
R("['Hα/OIII dual-band',3281,273.4]", "['Duale Hα/OIII',3281,273.4]")
s = s.replace('"rg": "Istria"', '"rg": "Istria"').replace('"co": "Croatia"', '"co": "Croazia"').replace('"co": "Netherlands"', '"co": "Paesi Bassi"').replace('"rg": "North Holland"', '"rg": "Olanda Settentrionale"').replace('"rg": "Lincolnshire"', '"rg": "Lincolnshire"').replace('"co": "United Kingdom"', '"co": "Regno Unito"').replace('"rg": "Andalusia"', '"rg": "Andalusia"')

# ---------- locale ----------
s = s.replace("'en-GB'", "'it-IT'")
s = s.replace("© Overall Photons',w-", "© Overall Photons',w-")


# ---------- project 9, press and news additions ----------
R('${live.tgt}, ${live.when}. ${live.m} imagers so far.', '${live.tgt}, ${live.when}. ${live.m} astrofotografi finora.')
R("tgt:'Two targets in Taurus: M1 Crab Nebula and M45 Pleiades'", "tgt:'Due soggetti nel Toro: M1 Nebulosa Granchio e M45 Pleiadi'")
R("con:'Taurus',when:'Dec 2026 – Feb 2027'", "con:'Toro',when:'dic 2026 – feb 2027'")
R("dead:'February 28, 2027'", "dead:'28 febbraio 2027'")
R("sub:'the exposure you prefer, e.g. 300 s'", "sub:'la posa che preferisci, ad es. 300 s'")
R("fov:'M1: 0.6° × 0.4° to 0.9° × 0.6° · M45: 3.2° × 2.3° to 4.3° × 3.0° · sensor rotation 0° (±3°)'", "fov:'M1: da 0.6° × 0.4° a 0.9° × 0.6° · M45: da 3.2° × 2.3° a 4.3° × 3.0° · rotazione del sensore 0° (±3°)'")
R('Project #9 of Overall Photons: The Crab & the Seven Sisters, two jewels of Taurus. Target A is the Crab Nebula (M1), a supernova remnant with a 600 hour goal in SHO and LRGB. Target B is the Pleiades (M45), an open cluster with reflection nebulae, with a 500 hour goal in H and LRGB. You can contribute to one target or to both, with monochrome or one-shot colour cameras.', 'Progetto n. 9 di Overall Photons: The Crab & the Seven Sisters, due gioielli del Toro. Soggetto A: la Nebulosa Granchio (M1), resto di supernova con obiettivo di 600 ore in SHO e LRGB. Soggetto B: le Pleiadi (M45), ammasso aperto con nebulose a riflessione, con obiettivo di 500 ore in H e LRGB. Puoi contribuire a uno dei due soggetti o a entrambi, con camere monocromatiche o a colori one-shot.')
R("{outlet:'AAPOD2',what:'Featured image'", "{outlet:'AAPOD2',what:'Immagine in evidenza'")
R('<h2>Imaging plan</h2><dl class="specs"><dt>Target</dt><dd>${live.tgt}</dd><dt>Centre</dt><dd>RA ${c.ra}, Dec ${c.dec}</dd><dt>Framing</dt><dd>${c.fov}</dd><dt>Filters</dt><dd>${live.filt}</dd><dt>Sub-exposure</dt><dd>${c.sub}</dd><dt>Deadline</dt>', '<h2>Piano di ripresa</h2><dl class="specs"><dt>Soggetto</dt><dd>${live.tgt}</dd><dt>Centro</dt><dd>AR ${c.ra}, Dec ${c.dec}</dd><dt>Inquadratura</dt><dd>${c.fov}</dd><dt>Filtri</dt><dd>${live.filt}</dd><dt>Posa singola</dt><dd>${c.sub}</dd><dt>Scadenza</dt>')
R('<h2>How to contribute</h2><ol class="todo">${c.steps', '<h2>Come contribuire</h2><ol class="todo">${c.steps')
R('Frame the target on the <b>centre coordinates</b> above, with the sensor rotation at <b>0° (±3°)</b>. It is crucial for stacking accuracy.', 'Inquadra il soggetto sulle <b>coordinate del centro</b> indicate sopra, con la rotazione del sensore a <b>0° (±3°)</b>. È fondamentale per la precisione con cui le pose vengono sommate.')
R('<b>M1, Crab Nebula:</b> shoot S, H, O and LRGB, or HO and RGB with a one-shot colour camera. The target is small, so choose nights with good seeing and accurate focus.', '<b>M1, Nebulosa Granchio:</b> riprendi con S, H, O e LRGB, oppure con HO e RGB con una camera a colori one-shot. Il soggetto è piccolo, quindi scegli notti con buon seeing e messa a fuoco accurata.')
R('<b>M45, Pleiades:</b> shoot H and LRGB, or RGB with a one-shot colour camera. Capture LRGB only from dark skies (Bortle 1 to 4), because the faint dust is strongly affected by light pollution.', '<b>M45, Pleiadi:</b> riprendi con H e LRGB, oppure con RGB con una camera a colori one-shot. Riprendi LRGB solo da cieli bui (Bortle da 1 a 4), perché la polvere sottile è molto sensibile alla luce artificiale del cielo.')
R('Hours are optional but highly recommended. M1: at least 10 h in SHO and/or LRGB from Bortle 1 to 5 skies, or 15 h in S, H, O from Bortle 6 to 9. M45: at least 10 h in H and/or LRGB from Bortle 1 to 4, or 15 h in H from Bortle 5 to 9.', 'Le ore sono facoltative ma molto consigliate. M1: almeno 10 h in SHO e/o LRGB da cieli Bortle da 1 a 5, oppure 15 h in S, H, O da cieli Bortle da 6 a 9. M45: almeno 10 h in H e/o LRGB da cieli Bortle da 1 a 4, oppure 15 h in H da cieli Bortle da 5 a 9.')
R('Send the masters of each acquisition session (not the single frames, they would be too heavy to send!!!), separately for each target, to <b>overallphotons@gmail.com</b> via SwissTransfer, Google Drive, Dropbox or as you prefer.', 'Invia i master di ogni sessione di ripresa (no i singoli frame, sarebbero troppo pesanti da inviare!!!), separati per ciascun soggetto, a <b>overallphotons@gmail.com</b> tramite SwissTransfer, Google Drive, Dropbox o come preferisci.')
R('Include your name and surname, email, telescope, camera, filters, approximate location, Bortle scale and, optionally, your Facebook, Instagram and AstroBin profiles.', 'Indica nome e cognome, email, telescopio, camera, filtri, località approssimativa, scala Bortle e, facoltativamente, i profili Facebook, Instagram e AstroBin.')
R('Deadline for data submission: <b>February 28, 2027</b>. It may change based on the data obtained and on the weather.', 'Scadenza per la consegna dei dati: <b>28 febbraio 2027</b>. Può cambiare in base ai dati ottenuti e al meteo.')
R('Once all masters are integrated, you receive a download link for the cumulative datasets. Process them as you like, include the Overall Photons logo and credit and tag all participants when you share.', 'Quando tutti i master saranno integrati riceverai un link per scaricare i dataset cumulativi. Elaborali come preferisci, inserisci il logo di Overall Photons e cita e tagga tutti i partecipanti quando condividi.')
R('Official image: each participant sends a 16-bit TIFF without the logo. The community votes, and the most-voted image becomes the official image. Its author has priority for APOD and AstroBin IOTD submissions; other participants may submit theirs 3 weeks later.', 'Immagine ufficiale: ogni partecipante invia un TIFF a 16 bit senza logo. La community vota e la foto più votata diventa quella ufficiale. Il suo autore ha la priorità per APOD e AstroBin IOTD; gli altri possono inviare la propria versione 3 settimane dopo.')
R("{date:'2026-12-12',tag:'Project',title:'Project #9: The Crab & the Seven Sisters',text:'Our ninth project is open, with two targets in Taurus: the Crab Nebula (M1) and the Pleiades (M45). Send your data for one target or both by 28 February 2027.',link:'#current',cta:'See the project'}", "{date:'2026-12-12',tag:'Progetto',title:'Progetto n. 9: The Crab & the Seven Sisters',text:'Il nostro nono progetto è aperto, con due soggetti nel Toro: la Nebulosa Granchio (M1) e le Pleiadi (M45). Invia i tuoi dati per uno dei due soggetti o per entrambi entro il 28 febbraio 2027.',link:'#current',cta:'Vedi il progetto'}")
R("{date:'2026-12-12',tag:'Press',title:'Project #8 on AAPOD2 and AstroBin',text:'The Bat and the Squid is featured on AAPOD2, and it is an AstroBin Top Pick.',link:'#projects',cta:'See the project'}", "{date:'2026-12-12',tag:'Stampa',title:'Progetto n. 8 su AAPOD2 e AstroBin',text:'The Bat and the Squid è presentato su AAPOD2 ed è un AstroBin Top Pick.',link:'#projects',cta:'Vedi il progetto'}")
R('{date:\'2026-12-12\',tag:\'Press\',title:\'Project #7 is an AstroBin Top Pick\',text:\'The CTA 1 "Composite" supernova remnant is now an AstroBin Top Pick.\',link:\'#projects\',cta:\'See the project\'}', '{date:\'2026-12-12\',tag:\'Stampa\',title:\'Progetto n. 7 è un AstroBin Top Pick\',text:\'Il resto di supernova CTA 1 "Composite" è ora un AstroBin Top Pick.\',link:\'#projects\',cta:\'Vedi il progetto\'}')


# ---------- project 9 static page ----------
R('<dt>Centre</dt><dd>RA ${t.ra}, Dec ${t.dec} (J2000)</dd><dt>Framing</dt><dd>${t.fov}</dd><dt>Sensor rotation</dt><dd>0° (±3°)</dd><dt>Recommended hours</dt>', '<dt>Centro</dt><dd>AR ${t.ra}, Dec ${t.dec} (J2000)</dd><dt>Inquadratura</dt><dd>${t.fov}</dd><dt>Rotazione sensore</dt><dd>0° (±3°)</dd><dt>Ore consigliate</dt>')
R('<th>Filter</th><th class="num">Goal</th>', '<th>Filtro</th><th class="num">Obiettivo</th>')
R('<td><b>Total</b></td>', '<td><b>Totale</b></td>')
R('<h2>How to take part</h2>', '<h2>Come partecipare</h2>')
R('Join us</a>', 'Partecipa</a>'),
R('Recruitment open', 'Iscrizioni aperte')
R('style="justify-self:start">How to take part</a>', 'style="justify-self:start">Come partecipare</a>')
R("fov:'0.6° × 0.4° to 0.9° × 0.6°'", "fov:'da 0.6° × 0.4° a 0.9° × 0.6°'")
R("fov:'3.2° × 2.3° to 4.3° × 3.0°'", "fov:'da 3.2° × 2.3° a 4.3° × 3.0°'")
R("name:'Crab Nebula'", "name:'Nebulosa Granchio'")
R("name:'Pleiades'", "name:'Pleiadi'")
R("bortle:'Bortle 1 to 5: at least 10 h in SHO and/or LRGB (HO or RGB for one-shot colour). Bortle 6 to 9: at least 15 h in S, H, O (HO for one-shot colour).'", "bortle:'Bortle da 1 a 5: almeno 10 h in SHO e/o LRGB (HO o RGB per camere one-shot). Bortle da 6 a 9: almeno 15 h in S, H, O (HO per camere one-shot).'")
R("bortle:'Bortle 1 to 4: at least 10 h in H and/or LRGB (RGB for one-shot colour). Bortle 5 to 9: at least 15 h in H.'", "bortle:'Bortle da 1 a 4: almeno 10 h in H e/o LRGB (RGB per camere one-shot). Bortle da 5 a 9: almeno 15 h in H.'")
R("name:'The Crab & the Seven Sisters'", "name:'Il Granchio e le Sette Sorelle'")
R('"Prepare single files, without grouping them into folders or compressed (.zip) files."', '"Prepara i file singoli, senza raggrupparli in cartelle o file compressi (.zip)."')
R('"Open www.swisstransfer.com or click the SEND YOUR DATA button below. No account is needed."', '"Apri www.swisstransfer.com o clicca il pulsante sotto INVIA I TUOI DATI. Non serve un account."')
R('"Add your files by dragging them into the area, or with the select button."', '"Aggiungi i file trascinandoli nell\'area indicata o con il pulsante di selezione."')
R('"Choose sending by EMAIL."', '"Scegli l\'invio via EMAIL."')
R('"In the recipient field, enter: overallphotons@gmail.com"', '"Nel campo del destinatario inserisci: overallphotons@gmail.com"')
R('"Write your technical details (telescope, camera, filters, number of subs, location and contacts: email, Facebook, Instagram, AstroBin) in the message box, or also upload a .txt file with the same information."', '"Scrivi i dati tecnici (telescopio, camera, filtri, numero pose, luogo e contatti email, Facebook, Instagram, astrobin) nel box per il messaggio, oppure carica anche un file .txt con le stesse informazioni."')
R('"If asked, enter the confirmation code received by email."', '"Se richiesto, inserisci il codice di conferma ricevuto via email."')
R('"Send."', '"Invia."')
R('Send your data</a>', 'Invia i tuoi dati</a>')
R('Ask us a question</a>', 'Fai una domanda</a>')
R('alt="Framing example for ${t.code}"', 'alt="Esempio di inquadratura per ${t.code}"')
R('Deadline: ${live.cur.dead}', 'Scadenza: ${live.cur.dead}')
open('it.html', 'w', encoding='utf-8').write(s)
if missing:
    print('NOT FOUND (ok if the text was removed from the site):'); print('\n'.join(missing))
print('it.html written')
