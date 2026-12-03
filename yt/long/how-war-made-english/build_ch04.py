"""How War Made English, Part 4: The Hundred Years' War. Writes ch04.json (python3 build_ch04.py).
Every date, number, quote and word origin was checked before voicing (see ch04-PUBLISH.md, "Sources checked").
Spoken years are written in words for the voice; make_subs.py turns them back into numbers for the subtitles.
Factions: plantagenet (English men-at-arms), longbow (English archers), valois (French royal army); added to
painted-history for this chapter. No cannons are drawn, even at Castillon: the narration names the guns instead."""
import json, os
V = lambda n, **k: dict(faction=n, **k)
S = []
def sc(style, template, say, **props):
    if style == 'archival-doc': props['era'] = 'early'
    S.append({"style": style, "template": template, "props": props, "say": say})
PH, MR, AD = 'painted-history', 'map-reveal', 'archival-doc'
LONDON, CANTERBURY, PARIS, ROUEN = "-0.13,51.51", "1.08,51.28", "2.35,48.86", "1.10,49.44"
BORDEAUX, SLUYS, HOUGUE, CRECY, CALAIS = "-0.58,44.84", "3.39,51.31", "-1.27,49.59", "1.88,50.25", "1.86,50.95"
POITIERS, HARFLEUR, AGINCOURT, ORLEANS, REIMS, CASTILLON = "0.34,46.58", "0.20,49.51", "2.13,50.46", "1.91,47.90", "4.03,49.26", "-0.04,44.85"
EN, AR_, FR = V('plantagenet', name='English'), V('longbow', name='English archers'), V('valois', name='French')

# ---- HOOK
sc(MR, 'headline-title', "The king spoke French. For almost three hundred years after ten sixty six, French was the spoken language of England's kings, their lords and their law courts.",
   region='europe', headline='THE KING SPOKE *FRENCH*', keyword='French', sync=True, place=LONDON, kicker='AFTER 1066', sub='ENGLAND', color='yellow')
sc(PH, 'battle-scene', "Then England and France went to war. A war so long that no soldier who marched out at the start was still fighting at the end. On muddy fields in France, English archers would fight some of the most famous battles of the Middle Ages.",
   left=AR_, right=FR, attacker='left', action='volley', cannons=False, keyword='archers', title='A WAR OF 116 YEARS', place='France', date='1337 - 1453', sky='storm', terrain='hills')
sc(AD, 'letter-excerpt', "And by the end of it, something remarkable had happened. A king of England, at war in France, sat down to send his letters home. And he wrote them in English.",
   quote='And he wrote them in English.', salutation='To our government at home,', signoff='Given under our signet,', signature='The King', author='A king of England', role='At war in France', date='1417', place='France')
sc(PH, 'title-banner', "How War Made English. Part four. The Hundred Years' War. How the longest war in English history brought English back to the top.",
   title="The Hundred Years' War", chapter='Part Four', subtitle='How English came back to the top', keyword='longest', place='France', date='1337 - 1453',
   left=V('plantagenet'), right=V('valois'), sky='golden', terrain='hills')
# ---- WHERE WE LEFT OFF
sc(AD, 'evidence-board', "In part three, the Normans took England. After that, the country had three languages. French for the king and the nobles. Latin for official writing. And English for almost everyone else.",
   title='Who Spoke What', items=[{"label": "French", "note": "King and nobles"}, {"label": "Latin", "note": "Official writing"}, {"label": "English", "note": "Almost everyone else"}], tone='sepia')
sc(MR, 'map-focus', "But in twelve oh four, King John of England lost Normandy to the king of France. Over the next decades, many lords had to choose: their lands in England, or their lands in France. Those who stayed began to think of themselves as English.",
   region='europe', place=ROUEN, headline='NORMANDY IS *LOST*', keyword='Normandy', label='Normandy', sub='TAKEN BY THE KING OF FRANCE', kicker='1204', color='red', zoom=2.4)
sc(AD, 'document-reveal', "In twelve ninety five, King Edward the First called his bishops to parliament with a warning. The king of France, he wrote, planned to destroy the English language altogether from the earth. English had become something worth defending.",
   header='A Summons to Parliament', title='The English Language', date='1295', subject='Edward I', body='The king of France, wrote Edward I, planned to destroy the English language altogether from the earth.',
   classification='Royal writ', stamp='Propaganda', stampColor='red', keyword='destroy')
# ---- A CROWN AND A QUARREL
sc(PH, 'portrait-of-commander', "Then, in thirteen twenty eight, the king of France died without a son. In England, the young King Edward the Third had a claim to the French crown, through his mother, Isabella, the dead king's sister.",
   name='Edward III', role='King of England', dates='1312 - 1377', faction='plantagenet', keyword='claim', sky='golden', terrain='hills')
sc(PH, 'general-council', "But the French lords would not accept an English king. They chose the dead king's cousin, Philip of Valois, and crowned him as Philip the Sixth.",
   commanders=[{"faction": "valois", "name": "Philip of Valois", "hat": "none"}, {"faction": "valois", "name": "A French lord", "hat": "none"}, {"faction": "valois", "name": "A French bishop", "hat": "none"}], speaker=0,
   decision='PHILIP VI IS KING', keyword='cousin', setting='hall', focus='commanders', place='France', date='1328')
sc(MR, 'route-journey', "The real trouble was land. The king of England still held Gascony, in south west France, the rich wine country around Bordeaux. In thirteen thirty seven, Philip declared it confiscated. The war had begun.",
   region='europe', title='1337', stops=[{"place": LONDON, "label": "London"}, {"place": "channel"}, {"place": BORDEAUX, "label": "Gascony", "keyword": "Gascony"}],
   vehicle='ship', color='red', keyword='Gascony', headline='THE WAR *BEGINS*')
sc(AD, 'timeline-ribbon', "It would last, on and off, from thirteen thirty seven to fourteen fifty three. A hundred and sixteen years. Not one long war, but a chain of wars, with long truces in between. The name, the Hundred Years' War, was only given to it much later.",
   tone='sepia', title="The Hundred Years' War", events=[{"date": "1337", "label": "The war begins"}, {"date": "1453", "label": "The war ends"}])
# ---- SLUYS AND CRECY
sc(MR, 'map-focus', "In thirteen forty, Edward called himself king of France, and put the French lilies on his royal arms. That summer, his fleet destroyed most of the French navy at Sluys, off the coast of Flanders.",
   region='europe', place=SLUYS, headline='VICTORY AT *SEA*', keyword='Sluys', label='Sluys', sub='THE FRENCH FLEET DESTROYED', kicker='1340', color='yellow', zoom=2.4)
sc(PH, 'march', "In thirteen forty six, Edward landed in Normandy with his army and marched across northern France, burning and plundering as he went. The French king followed with a much bigger army.",
   army=V('plantagenet', name='English'), direction='right', keyword='marched', cavalry=True, place='Normandy', date='1346', sky='golden', terrain='plain')
sc(MR, 'route-journey', "Near the village of Crécy, Edward turned to fight. On the twenty sixth of August, thirteen forty six, he placed his army on a slope, and waited.",
   region='europe', title='26 AUGUST 1346', stops=[{"place": HOUGUE, "label": "Normandy"}, {"place": ROUEN, "label": "The Seine"}, {"place": CRECY, "label": "Crécy", "keyword": "Crécy"}],
   vehicle='dot', color='yellow', keyword='Crécy', headline='THE ROAD TO *CRÉCY*')
sc(AD, 'evidence-board', "The English had a deadly weapon: the longbow. Thousands of archers who could shoot again and again in a single minute. The French had crossbowmen from Genoa, and knights on horseback.",
   title='Two Armies', items=[{"label": "Longbowmen", "note": "English"}, {"label": "Men-at-arms", "note": "English, on foot"}, {"label": "Crossbowmen", "note": "Genoese, for France"}, {"label": "Knights", "note": "French, on horseback"}],
   links=[{"from": 0, "to": 1}, {"from": 2, "to": 3}], tone='sepia')
sc(PH, 'battle-scene', "The Genoese crossbowmen went first, and a storm of English arrows fell on them. Then the French knights charged up the slope, again and again, late into the evening. And the arrows kept falling.",
   left=AR_, right=FR, attacker='left', action='volley', cannons=False, keyword='storm', title='CRÉCY', place='Crécy', date='1346', sky='dusk', terrain='hills')
sc(PH, 'aftermath', "By nightfall, the French army was broken. Among the dead was the blind King John of Bohemia, who had asked his knights to lead him into the battle.",
   army=AR_, right=FR, keyword='broken', title='A FRENCH DISASTER', stat='VICTORY', statLabel='English', stat2='DEFEAT', stat2Label='French', place='Crécy', date='1346', sky='dusk', terrain='hills')
sc(MR, 'stat-on-map', "Edward then besieged the port of Calais for eleven months. When it surrendered, in thirteen forty seven, it became an English town, and it stayed English for over two hundred years.",
   region='europe', place=CALAIS, value=11, suffix=' MONTHS', caption='under siege', keyword='eleven', label='Calais', headline='CALAIS FALLS', kicker='1346 - 1347', color='yellow', zoom=2.6)
# ---- THE BLACK DEATH
sc(AD, 'chapter-title', "Then came an enemy no army could fight. In thirteen forty eight, the Black Death reached England.",
   chapter='An Enemy No Army Could Fight', title='The Black Death', subtitle='The great plague', date='1348', place='England', subject='landscape', tone='sepia', keyword='Black')
sc(AD, 'stat-ledger', "In little more than a year, it killed somewhere between a third and a half of the people of England. So many workers died that those who survived could ask for higher wages. The English speaking common people suddenly mattered more.",
   title='The Great Mortality', year='1348 - 1349', stats=[{"value": 1, "suffix": "/3 to 1/2", "label": "of the people of England died"}],
   source='Estimates by modern historians', keyword='third')
sc(AD, 'document-reveal', "The plague even changed the schools. A writer called John Trevisa noticed it. Before the plague, he wrote, children in grammar schools learned their lessons through French. Afterwards, a teacher called John Cornwall began teaching in English.",
   header='Schools After the Plague', title='French Out, English In', date='1385', subject='John Trevisa', body='Before the first plague, children were taught through French. Then John Cornwall, a master of grammar, changed the teaching into English.',
   classification='Chronicle', stamp='Changed', stampColor='red', keyword='English')
sc(AD, 'letter-excerpt', "And by thirteen eighty five, Trevisa wrote, children in grammar schools knew no more French than their left heel.",
   quote='Children in grammar schools know no more French than their left heel.', author='John Trevisa', role='Writing in 1385', date='1385', place='England', signature='John Trevisa')
# ---- POITIERS AND A RANSOM
sc(PH, 'portrait-of-commander', "Meanwhile, the war went on. Edward's eldest son, also called Edward, led the English armies in France. He is remembered today as the Black Prince.",
   name='Edward of Woodstock', role='The Black Prince', dates='1330 - 1376', faction='plantagenet', keyword='Prince', sky='dusk', terrain='hills')
sc(PH, 'battle-scene', "In thirteen fifty six, near Poitiers, his army defeated the French again, and captured the king of France himself, John the Second.",
   left=EN, right=FR, attacker='left', action='clash', cannons=False, keyword='captured', title='POITIERS', place='Poitiers', date='1356', sky='golden', terrain='forest')
sc(MR, 'route-journey', "The French king was taken to England as a prisoner. His ransom was set at three million gold crowns, a gigantic sum.",
   region='europe', title='A KING IN CAPTIVITY', stops=[{"place": POITIERS, "label": "Poitiers"}, {"place": BORDEAUX, "label": "Bordeaux"}, {"place": LONDON, "label": "London", "keyword": "prisoner"}],
   vehicle='ship', color='red', keyword='prisoner', headline='A KING FOR *RANSOM*')
sc(AD, 'document-reveal', "Ransom. Our next word from the war. It came into English from Old French, in the twelve hundreds, and the Hundred Years' War gave it plenty of use. Capturing a rich knight alive could make a soldier's fortune.",
   header='Word Origins', title='Ransom', date='1200s', subject='Old French ransoun', body='From Old French ransoun, from Latin redemptio, buying back. In English from the 1200s.',
   classification='Etymology', stamp='Old French', stampColor='red', keyword='Ransom')
# ---- CHAUCER
sc(AD, 'stat-ledger', "One young man captured in France around this time was a Londoner called Geoffrey Chaucer. The king helped to pay his ransom. The royal accounts record the sum: sixteen pounds.",
   title="A Young Soldier's Ransom", year='1360', stats=[{"value": 16, "prefix": "£", "label": "paid towards Geoffrey Chaucer's ransom"}],
   source='Royal accounts, 1360', keyword='sixteen')
sc(MR, 'headline-title', "English in court. In thirteen sixty two, Parliament passed a law that cases in the king's courts must be pleaded in English, because, it said, French was too little known in the realm.",
   region='uk', headline='ENGLISH IN *COURT*', keyword='court', sync=True, place=LONDON, kicker='1362', sub='THE STATUTE OF PLEADING', color='yellow')
sc(AD, 'document-reveal', "There was a catch. The court records were still to be written in Latin. And the law itself was written in French. English was rising, but slowly.",
   header='The Statute of Pleading', title='Pleas in English', date='1362', subject='The law courts', body='Pleas shall be pleaded, defended, answered, debated and judged in the English tongue, and entered and enrolled in Latin.',
   classification='Act of Parliament', stamp='Written in French', stampColor='blue', keyword='French')
sc(AD, 'chapter-title', "Back to Chaucer. He became a royal servant, a diplomat, and a poet. And he made a choice that mattered. He wrote his greatest work, The Canterbury Tales, not in French, not in Latin, but in English.",
   chapter='The Poet', title='Geoffrey Chaucer', subtitle='The Canterbury Tales', date='1387 - 1400', place='London', subject='landscape', tone='sepia', keyword='Chaucer')
sc(MR, 'route-journey', "It tells of a group of pilgrims riding from London to Canterbury, who pass the time by telling stories. A knight, a miller, a cook, a nun. Ordinary English life, in ordinary English.",
   region='uk', title='THE CANTERBURY TALES', stops=[{"place": LONDON, "label": "London", "keyword": "pilgrims"}, {"place": CANTERBURY, "label": "Canterbury", "keyword": "Canterbury"}],
   vehicle='dot', color='yellow', keyword='pilgrims', headline='LONDON TO *CANTERBURY*')
sc(AD, 'evidence-board', "Here is how it begins. When that April with his showers sweet. In modern English: when April, with its sweet showers. Six hundred years old, and you can almost read it.",
   title='Then and Now', items=[{"label": "Whan that Aprill", "note": "When April"}, {"label": "with his shoures soote", "note": "with its sweet showers"}], links=[{"from": 0, "to": 1}], tone='sepia')
# ---- A KING WHO SPOKE ENGLISH
sc(PH, 'general-council', "In thirteen ninety nine, Henry of Lancaster took the crown from his cousin, King Richard the Second. Standing before Parliament to claim the throne, Henry did something new. He spoke in English.",
   commanders=[{"faction": "plantagenet", "name": "Henry of Lancaster", "hat": "none"}, {"faction": "plantagenet", "name": "A great lord", "hat": "none"}, {"faction": "plantagenet", "name": "A bishop", "hat": "none"}], speaker=0,
   decision='HE SPOKE IN ENGLISH', keyword='English', setting='hall', focus='commanders', place='Westminster', date='1399')
sc(PH, 'quote-from-history', "I, Henry of Lancaster, challenge this realm of England, and the crown. He was crowned Henry the Fourth, and is often called the first king since the Conquest whose mother tongue was English.",
   quote='I, Henry of Lancaster, challenge this realm of England, and the crown.', author='Henry of Lancaster', date='1399', keyword='Henry', faction='plantagenet', sky='golden', terrain='plain')
# ---- AGINCOURT
sc(PH, 'portrait-of-commander', "His son, Henry the Fifth, became king in fourteen thirteen. Two years later, he took an army across the sea to claim France.",
   name='Henry V', role='King of England', dates='Reigned 1413 - 1422', faction='plantagenet', keyword='France', sky='dawn', terrain='coast')
sc(MR, 'route-journey', "He captured the port of Harfleur after a long siege, but disease killed many of his men. So he set out to march his tired army to Calais. A French army blocked the road.",
   region='europe', title='1415', stops=[{"place": HARFLEUR, "label": "Harfleur", "keyword": "Harfleur"}, {"place": AGINCOURT, "label": "Agincourt", "keyword": "blocked"}, {"place": CALAIS, "label": "Calais"}],
   vehicle='dot', color='red', keyword='march', headline='THE MARCH TO *CALAIS*')
sc(PH, 'battle-map', "On the twenty fifth of October, fourteen fifteen, the two armies met near a village called Azincourt. In English, Agincourt. The English were outnumbered, perhaps heavily. The field was narrow, between two woods, and it was soaked with rain.",
   attacker=V('valois', name='French'), defender=V('plantagenet', name='English'), manoeuvre='frontal', keyword='outnumbered', title='Agincourt, 1415', towns=['Azincourt', 'Tramecourt'], river=False, place='Agincourt', date='1415')
sc(PH, 'battle-scene', "The French men-at-arms advanced through deep, sticky mud, under a rain of arrows. Packed together, and exhausted, they reached the English line. Then the English attacked.",
   left=FR, right=AR_, attacker='left', action='advance', cannons=False, keyword='mud', title='AGINCOURT', place='Agincourt', date='1415', sky='storm', terrain='forest')
sc(PH, 'aftermath', "It was a stunning English victory. Many of the greatest nobles of France were killed or taken prisoner.",
   army=AR_, right=FR, keyword='stunning', title='AGINCOURT', stat='VICTORY', statLabel='English', stat2='DEFEAT', stat2Label='French', place='Agincourt', date='1415', sky='dusk', terrain='forest')
sc(PH, 'quote-from-history', "About a hundred and eighty years later, William Shakespeare put this battle on the stage, in his play Henry the Fifth. We few, we happy few, we band of brothers.",
   quote='We few, we happy few, we band of brothers.', author='William Shakespeare, Henry V', date='1599', keyword='We', faction='plantagenet', sky='dusk', terrain='forest')
# ---- THE KING WRITES IN ENGLISH
sc(AD, 'letter-excerpt', "And now, the moment from the start of this film. In August fourteen seventeen, Henry the Fifth was back at war in France. And from now on, the official letters he sent home under his own seal were written in English.",
   quote='The official letters he sent home under his own seal were written in English.', author='Henry V', role='King of England', date='1417', place='France', signature='Henry R', signoff='Given under our signet,')
sc(AD, 'document-reveal', "In London, people noticed. In fourteen twenty two, the brewers of London decided to keep their records in English. Their reason: the king had begun to write in English, and many of them could read and write English, but not French or Latin. And their clerk wrote that decision down, in Latin.",
   header='The Brewers of London', title='Why We Write in English', date='1422', subject='The Brewers of London', body='Our lord the king has begun to write in English. Many of us can read and write English, but not Latin or French. So our records shall be kept in English.',
   classification='Guild record', stamp='Written in Latin', stampColor='blue', keyword='brewers')
sc(MR, 'map-focus', "The king's clerks at Westminster were writing more and more in English too, and spelling it in a more regular way. Many historians see this as an early step towards standard written English.",
   region='uk', place=LONDON, headline='A STANDARD *ENGLISH*', keyword='standard', label='Westminster', sub="THE KING'S CLERKS", kicker='1400s', color='cyan', zoom=2.6)
# ---- JOAN AND THE END
sc(PH, 'timeline-of-campaign', "By fourteen twenty, Henry had won so much that the French king agreed to make him heir to France. But two years later, Henry died suddenly. His son, Henry the Sixth, was not even a year old.",
   events=[{"date": "1415", "label": "Agincourt"}, {"date": "1420", "label": "Henry, heir to France"}, {"date": "1422", "label": "Henry V dies"}],
   army=V('plantagenet', name='English'), title='A Dream of Two Crowns', subtitle='England and France', sky='winter', terrain='plain')
sc(MR, 'map-focus', "Then a teenage girl from a village in eastern France changed everything. Her name was Joan. In fourteen twenty nine, she helped the French break the English siege of Orléans.",
   region='europe', place=ORLEANS, headline='THE SIEGE IS *BROKEN*', keyword='Orléans', label='Orléans', sub='JOAN OF ARC', kicker='1429', color='yellow', zoom=2.6)
sc(PH, 'general-council', "That same summer, the French heir, Charles, was crowned king at Reims, with Joan beside him. The tide of the war had turned.",
   commanders=[{"faction": "valois", "name": "Charles VII", "hat": "none"}, {"faction": "valois", "name": "A French captain", "hat": "none"}], speaker=0,
   decision='CROWNED AT REIMS', keyword='Reims', setting='hall', focus='map', place='Reims', date='1429')
sc(AD, 'timeline-ribbon', "Joan was captured, and in fourteen thirty one, after a trial run by her enemies, she was burned at Rouen. But the French kept winning. They took back Paris, then Normandy, and finally Gascony.",
   tone='sepia', events=[{"date": "1431", "label": "Joan dies at Rouen"}, {"date": "1436", "label": "Paris"}, {"date": "1450", "label": "Normandy"}, {"date": "1453", "label": "Gascony"}])
sc(PH, 'battle-scene', "In July fourteen fifty three, at Castillon, the last English army in Gascony attacked a French camp full of guns. The French guns tore it apart. The Hundred Years' War was over.",
   left=EN, right=FR, attacker='left', action='charge', cannons=False, keyword='guns', title='CASTILLON', place='Castillon', date='1453', sky='noon', terrain='river')
sc(MR, 'stat-on-map', "Of all the English lands in France, only Calais was left. It would stay English for another hundred and five years.",
   region='europe', place=CALAIS, value=1, suffix=' TOWN', caption='still English', keyword='Calais', label='Calais', headline='ALL THAT WAS LEFT', kicker='1453', color='red', zoom=2.2)
# ---- WHAT THE WAR DID TO ENGLISH
sc(AD, 'evidence-board', "England had lost its French lands. But it had gained something. Its kings and lords now lived in England, fought for England, and spoke English. French had become the language of the enemy.",
   title='What the War Changed', items=[{"label": "The king", "note": "Writes in English"}, {"label": "The courts", "note": "Plead in English"}, {"label": "The schools", "note": "Teach in English"}, {"label": "The poets", "note": "Write in English"}], tone='sepia')
sc(AD, 'stat-ledger', "And here is the strange part. English did not get rid of French words. As the upper classes switched to English, they carried their French words with them. About two in every five French words in English first appeared between twelve fifty and fourteen hundred.",
   title='The Second French Wave', year='1250 - 1400', stats=[{"value": 40, "suffix": "%", "label": "of French loanwords arrived in these years"}], source='Baugh and Cable, A History of the English Language', keyword='five')
sc(AD, 'document-reveal', "The war itself left words behind. Soldier. Captain. Siege. Retreat. All of these came into English from French in the thirteen hundreds, while England and France were at war.",
   header='Word Origins', title='Words of War', date='1300 - 1400', subject='From French', body='soldier, captain, siege, retreat: borrowed from Old French in the years of the war with France.',
   classification='Etymology', stamp='Old French', stampColor='red', keyword='Soldier')
sc(PH, 'aftermath', "English had survived the Norman Conquest. Now, after more than a hundred years of war, it was the language of the king, the law courts, the schools, and a great poet.",
   army=V('plantagenet', name='The English'), keyword='survived', title='ENGLISH IS BACK', place='England', date='1453', sky='dawn', terrain='hills')
sc(MR, 'headline-title', "Roses and printing. Two years after the war ended, two great families began to fight for the English crown. And at Westminster, a new machine would begin to change how English was written. That is the story of part five.",
   region='uk', headline='ROSES AND *PRINTING*', keyword='printing', sync=True, place=LONDON, kicker='NEXT: PART FIVE', sub='ENGLAND', color='red')

json.dump(S, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ch04.json'), 'w'), indent=1, ensure_ascii=False)
print(len(S), 'scenes,', sum(len(s['say']) for s in S), 'chars')
for i in range(1, len(S)):
    assert S[i]['template'] != S[i-1]['template'], ('same template twice', i)
