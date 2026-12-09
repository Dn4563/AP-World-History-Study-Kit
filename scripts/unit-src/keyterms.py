"""AP World: one extra deck per unit, "Key terms from the midterm list".

The teacher's "Units 1-4 Key Terms" (Drive: AP World History/Midterm 2026, posted Dec 8) lists every term she expects.
Most already had a card (sometimes under another name; see the cheat sheet's "On the key-term list" block).
These are the ones that had none. The terms come from her list; the one-line facts are standard textbook (AMSCO-level)
facts that are NOT in David's class sheets, so watch.md marks them VERIFY.

Run AFTER u1_cards.py / u4_cards.py (they rewrite cards.md and asks.json from scratch):
  python3 scripts/unit-src/keyterms.py
It strips any earlier copy of the deck, then appends it again, so it is safe to re-run."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")
TITLE = "Key terms from the midterm list"
INTRO = ("Your teacher's Units 1-4 key-term list names these, and the kit had no card for them. "
         "For each one, know what it is and why it matters: a term only earns points when you use it as evidence.")
NOTE = ("- (deck {n}) These cards fill gaps against your teacher's Units 1-4 key-term list. The terms are hers; "
        "the facts on them are standard textbook facts that are not in your class sheets. VERIFY against your notes.")

# (section, section intro, [(term, definition, hook, (question, right, [(wrong, why)] * 3, explanation))])
U1 = [
 ("East Asia and Dar al-Islam", "Japan's warrior government, Korea's kingdom, and the schools and scholars of the Islamic world.", [
  ("Kamakura shogunate", "Japan's first military government (1185 to 1333): the shogun and his warriors held real power while the emperor stayed in Kyoto as a figurehead.", "The general rules, the emperor reigns.",
   ("In 1250 a Japanese emperor performs court rituals while a general based in Kamakura commands the warriors and settles land disputes. What does this show?", "Real power sat with the military",
    [("Japan had copied China's exam bureaucracy", "Japan's officials were warriors, not exam scholars."), ("Buddhist monks ran the government", "The shogun was a military leader, not a monk."), ("The Mongols had conquered Japan", "The Mongol invasions of Japan failed.")],
    "The shogun ruled; the emperor kept the title and the rituals.")),
  ("Samurai", "Japan's warrior class, who served a lord in return for land or income and were bound by a code of loyalty (bushido).", "Loyal swords for land.",
   ("Japanese samurai and European knights are most alike in that both:", "Fought for a lord in return for land",
    [("Were chosen by a written exam on Confucian texts", "That was China's way to choose officials."), ("Served an elected parliament", "Both served lords, not parliaments."), ("Were mostly merchants", "Both were warriors, not traders.")],
    "Both were warrior elites inside a feudal system of service for land.")),
  ("Goryeo Korea", "The Korean kingdom of 918 to 1392, which borrowed Chinese Buddhism and government models and paid tribute first to China and then to the Mongols.", "Korea before Joseon.",
   ("Which fact best shows that Goryeo Korea was part of China's sphere of influence?", "It paid tribute to China",
    [("It invented the samurai class", "Samurai were Japanese."), ("It converted to Islam", "Goryeo was mostly Buddhist."), ("It refused all Chinese ideas", "It borrowed Buddhism and Chinese government models.")],
    "Tribute and borrowing are the two signs of China's influence on its neighbors.")),
  ("Madrasa", "An Islamic school, often attached to a mosque, that taught the Quran, law and other subjects and spread learning across Dar al-Islam.", "Mosque school.",
   ("A traveler finds schools attached to mosques teaching law and the Quran from Cairo to Delhi. What does this show about Dar al-Islam?", "Shared learning tied a huge region together",
    [("The Abbasids banned all schools", "Madrasas spread under Muslim rulers."), ("Only Christian and Jewish students could study there", "Madrasas taught Muslim students."), ("Learning came only from China", "Madrasas taught Islamic law and sciences.")],
    "Madrasas carried the same law and learning across many Muslim states.")),
  ("Ibn Sina", "A Persian Muslim scholar (Avicenna, died 1037) whose Canon of Medicine joined Greek and Islamic medicine and was used in European universities for centuries.", "Avicenna's medical book.",
   ("European medical schools used Ibn Sina's Canon of Medicine for centuries. This is best used as evidence that:", "Islamic scholarship shaped European learning",
    [("Europe had no contact with Dar al-Islam", "The book itself traveled from Dar al-Islam to Europe."), ("Islam banned the study of medicine", "Ibn Sina was a Muslim physician."), ("Greek ideas had died out everywhere once Rome fell", "The Canon kept and built on Greek medicine.")],
    "Ideas moved from Dar al-Islam into Europe, often through al-Andalus.")),
 ]),
 ("South and Southeast Asia", "Hindu and Buddhist traditions shaped states from India to mainland Southeast Asia.", [
  ("Hinduism", "South Asia's main religion: many gods seen as forms of one divine reality, karma and rebirth, and duties tied to the caste system.", "Karma, rebirth, caste.",
   ("Why did Hinduism stay the majority faith in India under the Muslim Delhi Sultanate?", "Most people never converted",
    [("The sultans made Hinduism the state religion", "The sultans were Muslim rulers."), ("Islam never reached South Asia", "Islam came with the Delhi Sultanate and merchants."), ("Buddhism replaced both religions", "Buddhism had faded in India by then.")],
    "Muslim rulers governed a mostly Hindu population; bhakti and Sikhism later grew from that mix.")),
  ("Vijayanagara Empire", "A Hindu empire in southern India, founded in 1336, that held off the Muslim sultanates to its north.", "Hindu south holds out.",
   ("The Vijayanagara Empire best shows which pattern in South Asia, 1200 to 1450?", "Hindu kingdoms resisted Muslim states",
    [("India united under one Mongol khan from Delhi", "The Mongols never ruled India."), ("Buddhism grew in southern India", "Vijayanagara was Hindu."), ("Europeans controlled the coast", "That begins after 1498.")],
    "South Asia stayed politically divided: Muslim sultanates in the north, Hindu kingdoms in the south.")),
  ("Theravada Buddhism", "The older branch of Buddhism, centered on monks and personal discipline, that became the main faith of Sri Lanka and mainland Southeast Asia.", "The monks' path.",
   ("A historian compares Buddhism in Burma and Thailand with Buddhism in Japan and Korea. Which difference would she find?", "The south followed Theravada",
    [("Burma and Thailand were Muslim", "They were mainly Buddhist."), ("Japan and Korea followed Theravada", "East Asia followed Mahayana schools such as Chan (Zen)."), ("Neither region had monks", "Monks are central to Theravada.")],
    "Theravada spread south and east from Sri Lanka; Mahayana went north into East Asia.")),
 ]),
 ("The Americas and Africa", "Smaller American societies and African states that are on the key-term list.", [
  ("Cahokia", "The largest city of the Mississippian culture, near present-day St. Louis, with huge earthen mounds; at its height (about 1050 to 1200) it was home to many thousands of people.", "City of mounds.",
   ("Cahokia's large earthen mounds and planned plaza are best used as evidence that Mississippian society:", "Had leaders who could organize labor",
    [("Traded directly with Europe", "There was no contact with Europe before 1492."), ("Was ruled by the Aztecs", "The Aztecs were in central Mexico."), ("Was purely nomadic, moving with herds each season", "Mounds and a city mean settled farming.")],
    "Big building projects need a hierarchy that can call up many workers.")),
  ("Chaco Canyon", "A center of the Ancestral Puebloan people in the American Southwest (about 850 to 1150), with multi-story great houses and long straight roads.", "Great houses in the desert.",
   ("Chaco Canyon and Cahokia are most alike in that both:", "Built large centers without writing",
    [("Were conquered by the Inca", "The Inca were in the Andes."), ("Grew rich from gold and salt", "That was West Africa."), ("Were founded by Spanish settlers looking for gold", "Both were built centuries before 1492.")],
    "North American societies built large centers without writing or large empires.")),
  ("Mesa Verde", "Ancestral Puebloan cliff dwellings in present-day Colorado, built in the 1200s and left by about 1300, probably after a long drought.", "Houses in the cliffs.",
   ("The people of Mesa Verde left their cliff homes around 1300. What best explains this?", "A long drought hurt farming",
    [("Spanish conquistadors drove them out", "The Spanish arrived about 200 years later."), ("The Black Death reached the Americas", "The plague did not cross the Atlantic then."), ("The Aztecs demanded tribute", "The Aztecs never ruled the Southwest.")],
    "Environmental change, not invasion, is the usual explanation.")),
  ("Lalibela churches", "Churches carved out of solid rock in Ethiopia around 1200, under King Lalibela.", "Churches cut from rock.",
   ("The rock-cut churches at Lalibela are best used as evidence that Ethiopia:", "Kept a strong Christian identity",
    [("Was converted by Portuguese missionaries", "They were carved centuries before the Portuguese came."), ("Was part of the Mali Empire", "Mali was in West Africa."), ("Followed Theravada Buddhism", "Ethiopia was Christian.")],
    "Ethiopia was a Christian kingdom surrounded by Muslim states.")),
  ("Hausa kingdoms", "Walled city-states in present-day northern Nigeria that grew rich from trans-Saharan trade and whose rulers adopted Islam.", "Trading city-states.",
   ("The Hausa kingdoms and the Swahili city-states are most alike in that both:", "Grew rich from trade and took up Islam",
    [("Were united under one emperor", "Both were separate city-states."), ("Traded mainly with China across the Indian Ocean", "The Hausa traded across the Sahara."), ("Rejected Islam", "Rulers in both adopted Islam.")],
    "Trade brought both wealth and Islam to African cities.")),
 ]),
 ("Europe", "The churches, empires and wars of Europe that the key-term list names.", [
  ("Roman Catholic Church", "The western church led by the pope, the most powerful institution in medieval western Europe: it held land, shaped learning and could pressure kings.", "The pope's church.",
   ("A medieval king needs the pope's approval to stay in power. What does this show about Europe, 1200 to 1450?", "The Church shared power with kings",
    [("Kings were elected by guilds", "Guilds organized trades, not elections."), ("Europe had one strong central state", "Power was split among kings, nobles and the Church."), ("Orthodox patriarchs led the west", "The west followed the pope.")],
    "In the west, the pope's spiritual power was also political power.")),
  ("Eastern Orthodox Christianity", "The Christian church of the Byzantine Empire, and later Russia, led by patriarchs instead of the pope; it split from Rome in 1054.", "Patriarchs, not the pope.",
   ("Russia's Christianity followed Constantinople, not Rome. This is best explained by:", "Ties to the Byzantine Empire",
    [("Mongol rulers chose it for Russia", "Russia was Orthodox before the Mongols came."), ("The Crusades converted Russia", "The Crusades went to the Holy Land."), ("Martin Luther's ideas", "That is the 1500s and Protestant.")],
    "Missionaries and trade from Byzantium brought Orthodoxy to Kievan Rus.")),
  ("Byzantine Empire", "The eastern Roman Empire, centered on Constantinople, which lasted until the Ottomans took the city in 1453.", "Rome's eastern half.",
   ("The fall of the Byzantine Empire in 1453 is best explained by:", "Ottoman cannons broke its walls",
    [("A Mongol army took Constantinople", "The Mongols never took the city."), ("The Crusaders made it Protestant", "Protestantism came after 1517."), ("It fell to the Delhi Sultanate", "That state was in India.")],
    "Mehmed II's gunpowder army took Constantinople, ending the empire.")),
  ("Holy Roman Empire", "A loose union of German and northern Italian states under an elected emperor, in which local princes held most of the real power.", "Emperor in name, princes in fact.",
   ("Compared with England and France, the Holy Roman Empire was:", "More divided among local princes",
    [("More centralized under its emperor", "Its emperor had less power than the English or French kings."), ("Ruled by the Abbasids", "It was a Christian state in central Europe."), ("A Byzantine province", "It was in the west, apart from Byzantium.")],
    "Europe was decentralized, and the Holy Roman Empire most of all.")),
  ("Reconquista", "The centuries-long campaign by Christian kingdoms to retake the Iberian Peninsula from Muslim rulers, completed with the fall of Granada in 1492.", "Iberia retaken by 1492.",
   ("The Reconquista and the Crusades are most alike in that both:", "Were Christian wars against Muslim rule",
    [("Took place in East Asia against Mongol rulers", "Both were around the Mediterranean."), ("Spread Buddhism", "Both were Christian campaigns."), ("Ended Spain's monarchy", "The Reconquista strengthened it.")],
    "Both were Christian holy wars against Muslim states.")),
  ("Hundred Years' War", "A long war between England and France (1337 to 1453) that strengthened both monarchies and showed the power of new weapons such as the longbow and cannon.", "England vs. France.",
   ("What was one long-term effect of the Hundred Years' War?", "Stronger national monarchies",
    [("The Holy Roman Empire united Europe", "It stayed divided."), ("Feudal knights grew more important", "New weapons made knights less important."), ("England conquered all of France", "England lost almost all its lands in France.")],
    "Kings raised armies and taxes directly, so central power grew.")),
  ("Guilds", "Associations of town artisans or merchants that set prices, quality and training rules for their trade.", "Craft rules, town by town.",
   ("A town's weavers agree on prices and decide who may become a master weaver. What does this describe?", "A guild",
    [("A manor", "A manor is a rural estate."), ("A joint-stock company", "Those came after 1600 and sold shares."), ("A caravanserai", "That is a roadside inn for traders.")],
    "Guilds controlled their trade in a town.")),
 ]),
]

U2 = [
 ("Mongols and Africa", "Key-list terms on the Mongols' reach and West African learning.", [
  ("Mongol invasions of Japan", "Kublai Khan sent fleets against Japan in 1274 and 1281; storms (the 'divine wind,' kamikaze) and samurai defenses turned both back.", "Two fleets, two storms.",
   ("The failed Mongol invasions of Japan are best used as evidence that:", "Mongol power had limits at sea",
    [("The Mongols never used ships", "They sent two large fleets."), ("Japan was part of the Yuan Empire", "Both invasions failed."), ("Japan paid tribute to the Il-khanate", "The Il-khanate was in Persia.")],
    "The Mongols were strongest on land; their sea invasions failed.")),
  ("Persian astronomy", "Under Mongol rule, Persian and Islamic astronomers and instruments came to Yuan China, where they helped improve the calendar.", "Stars moved east.",
   ("Persian astronomers working in Yuan China is best explained by:", "Mongol rule linking Persia and China",
    [("Zheng He's voyages to Persia and Arabia", "Those came under the Ming, after the Yuan."), ("The Crusades", "They linked Europe and the Middle East."), ("The Columbian Exchange", "That came after 1492.")],
    "With one family ruling from Persia to China, experts and ideas moved across Eurasia.")),
  ("Sankore", "A mosque and center of learning in Timbuktu that drew Muslim scholars and gathered large collections of manuscripts.", "Timbuktu's university.",
   ("Sankore's scholars and libraries are best used as evidence that trans-Saharan trade:", "Carried Islamic learning into West Africa",
    [("Moved only gold and salt", "Books and scholars traveled too."), ("Spread Christianity among Mali's rulers and traders", "Mali's rulers were Muslim."), ("Ended when Mali was founded", "Mali grew rich from it.")],
    "Trade brought scholars and books, so Timbuktu became a center of learning.")),
 ]),
]

U3 = [
 ("Rulers, buildings and Japan", "Key-list terms on monuments and Japan's new government.", [
  ("Shah Jahan", "The Mughal emperor (ruled 1628 to 1658) who built the Taj Mahal as a tomb for his wife.", "He built the Taj.",
   ("Shah Jahan spent huge sums on the Taj Mahal. Historians use this mainly to show that Mughal rulers:", "Used buildings to show their power",
    [("Were running out of money", "They could pay for huge projects."), ("Followed Christian traditions of church building", "The Taj is an Islamic tomb."), ("Ruled from Istanbul", "The Mughals ruled India.")],
    "Monumental buildings displayed wealth and legitimacy.")),
  ("Sinan", "The chief Ottoman architect under Suleiman the Magnificent, who designed the Suleymaniye Mosque.", "Suleiman's architect.",
   ("Sinan's mosques for Suleiman are best used as evidence that Ottoman rulers:", "Built monuments to show power",
    [("Banned public buildings", "They paid for many."), ("Were Shi'a Muslims", "The Ottomans were Sunni."), ("Copied the palace of Versailles in France", "Versailles came later and in France.")],
    "Like the Taj Mahal and Versailles, his mosques displayed the ruler's power.")),
  ("Forbidden City", "The walled imperial palace in Beijing, built by the Ming in the early 1400s and used by Ming and Qing emperors; ordinary people could not enter.", "Beijing's palace.",
   ("The Qing kept ruling from the Ming's Forbidden City. This best shows that the Qing:", "Took on Chinese symbols of rule",
    [("Rejected Chinese traditions and Confucian officials", "They kept Chinese ways to look legitimate."), ("Were a Mongol khanate", "The Qing were Manchus."), ("Moved the capital to Edo", "Edo was Japan's capital.")],
    "Ruling from the same palace helped Manchu emperors look like rightful Chinese rulers.")),
  ("Monumental architecture", "Huge buildings, such as the Taj Mahal, Versailles and the Suleymaniye Mosque, that rulers paid for to display their power and their right to rule.", "Power in stone.",
   ("Louis XIV's Versailles and Shah Jahan's Taj Mahal are most alike in that both:", "Displayed the ruler's power",
    [("Were built as forts against cannons", "Neither was built for defense."), ("Were paid for by joint-stock companies", "Rulers paid for them."), ("Were churches", "One was a palace, one a tomb.")],
    "Rulers used grand buildings to show legitimacy.")),
  ("Tokugawa shogunate", "The military government that unified Japan and ruled it from Edo from 1603 to 1868.", "Edo rules Japan.",
   ("The Tokugawa shogunate's rise in 1603 changed Japan by:", "Ending the warring states",
    [("Making the emperor the real ruler", "The shogun still held the power."), ("Opening Japan to all foreigners", "It later closed Japan."), ("Making Japan a Mongol khanate", "The Mongols never ruled Japan.")],
    "Tokugawa rule brought a strong central government after a century of war.")),
 ]),
]

U4 = [
 ("Explorers and conquerors", "Key-list terms on maps, explorers and the Spanish conquests.", [
  ("Portolan charts", "Sailors' maps showing coastlines, harbors and compass directions, first used in the Mediterranean.", "Coast-and-compass maps.",
   ("Portolan charts helped Portuguese sailors mainly because they:", "Showed coasts and compass directions",
    [("Measured longitude exactly", "That needed the chronometer, much later."), ("Mapped the Pacific", "They began in the Mediterranean."), ("Replaced the magnetic compass on long voyages", "They were used with it.")],
    "Better maps, the compass and the astrolabe together made long voyages possible.")),
  ("Henry Hudson", "An English explorer looking for the Northwest Passage; his 1609 voyage for the Dutch up the Hudson River led to Dutch claims in North America.", "River and bay named for him.",
   ("Henry Hudson's 1609 voyage for the Dutch led most directly to:", "Dutch claims in North America",
    [("Portugal's route around Africa", "That was Dias and da Gama."), ("The conquest of the Inca", "That was Pizarro."), ("Spain's Manila trade", "That was in the Pacific.")],
    "His voyage gave the Dutch a claim to the region that became New Amsterdam.")),
  ("Conquistadors", "Spanish soldiers and adventurers who conquered American empires in search of gold, glory and converts.", "Gold, God, glory.",
   ("Small groups of conquistadors defeated large empires mainly because of:", "Disease and Indigenous allies",
    [("Larger armies than the Aztecs and Inca put together", "They were badly outnumbered."), ("Help from the Ming fleet", "China had no part in it."), ("Better maps of the Americas", "Maps were not the deciding factor.")],
    "Smallpox, steel and guns, and Native allies against the Aztecs and Inca decided the wars.")),
  ("Hernán Cortés", "The Spanish conquistador who conquered the Aztec Empire (1519 to 1521) with the help of Indigenous allies such as the Tlaxcalans.", "He took Tenochtitlan.",
   ("Why did peoples such as the Tlaxcalans help Cortés against the Aztecs?", "They resented Aztec tribute",
    [("They were Christian", "They were not yet Christian."), ("Spain paid them in silver from Potosí", "Hatred of Aztec rule drove them."), ("The Inca told them to", "The Inca were far away in the Andes.")],
    "The Aztec tribute system made enemies, who joined the Spanish.")),
  ("Francisco Pizarro", "The Spanish conquistador who conquered the Inca Empire (1532 to 1533) during an Inca civil war, capturing the emperor Atahualpa.", "He took the Inca.",
   ("Pizarro's small force beat the Inca partly because:", "An Inca civil war split the empire",
    [("The Inca had no roads", "The Inca had a huge road system."), ("The Aztecs helped Spain", "The Aztecs were already conquered and far away."), ("The Inca had already become Christian", "They were not Christian.")],
    "Disease and a civil war had weakened the Inca before Pizarro came.")),
  ("Cassava", "An American root crop that became a staple food in Africa after the Columbian Exchange.", "American root, African staple.",
   ("Cassava becoming a staple in Africa is an example of:", "The Columbian Exchange",
    [("The Pax Mongolica", "That was Eurasia, 1200 to 1450."), ("The Bantu migrations", "Those were much earlier."), ("Champa rice spreading through Africa", "That moved from Vietnam to China.")],
    "American crops such as cassava and maize fed African populations.")),
 ]),
 ("Ports, ships and missions", "Key-list terms on the Portuguese and Spanish empires in Asia, Africa and the Americas.", [
  ("Goa", "A port in western India that Portugal took in 1510 and made the capital of its Asian trading-post empire.", "Portugal's Indian base.",
   ("Portugal's capture of Goa in 1510 shows that its empire in Asia was based on:", "Fortified ports, not big lands",
    [("Conquering all of India", "The Mughals ruled the interior."), ("Plantations worked by serfs across the Deccan", "That isn't how Portugal ruled in Asia."), ("Converting the Ming", "Goa is in India.")],
    "Portugal held ports and sea lanes, not large territories.")),
  ("Macau", "A Portuguese trading post on the south China coast from 1557, where the Ming let Portugal trade under strict limits.", "Portugal's China door.",
   ("The Ming letting Portugal trade only at Macau best shows that:", "China controlled trade on its terms",
    [("Portugal had conquered China", "China was far stronger."), ("China banned all foreign trade along its coast", "It allowed trade, but only in one place."), ("The Dutch ruled Macau", "It was Portuguese.")],
    "Asian states still set the rules for Europeans.")),
  ("Cartaz system", "The Portuguese practice of forcing Indian Ocean merchants to buy a pass; ships without one could be seized.", "Pay for a pass or lose the ship.",
   ("The cartaz system shows that Portugal tried to profit in the Indian Ocean mainly by:", "Taxing trade with naval force",
    [("Selling better goods", "Europe had little that Asia wanted."), ("Ending Asian trade", "Asian merchants kept trading, with passes."), ("Building sugar plantations in India and Ceylon", "Portugal held ports, not plantations, there.")],
    "Portugal used warships to tax a trade it could not control.")),
  ("Manila galleons", "Spanish ships (1565 to 1815) that carried American silver across the Pacific from Acapulco to Manila to buy Chinese silk and porcelain.", "Silver west, silk east.",
   ("The Manila galleons are best used as evidence that by 1600:", "Trade had become global",
    [("China had stopped buying silver", "China's demand for silver drove this trade."), ("Spain traded only in the Atlantic", "The galleons crossed the Pacific."), ("The Silk Roads had ended", "Overland trade continued.")],
    "American silver bought Chinese goods, linking the Americas, Asia and Europe.")),
  ("Dahomey", "A West African kingdom that grew powerful in the 1700s by capturing people and selling them to European slave traders for guns.", "Guns for captives.",
   ("Dahomey's rise is best explained by:", "Trading captives to Europeans for guns",
    [("Gold and salt sold north to a rising Mali Empire", "Mali had declined by then."), ("Spanish conquest", "Dahomey stayed independent."), ("Mughal trade", "That was in India.")],
    "Some African states grew stronger by joining the Atlantic slave trade.")),
  ("Christian missionaries", "Catholic priests, such as Jesuits and Franciscans, who spread Christianity in the Americas, Africa and Asia; they converted many in the Americas but far fewer in Asia.", "Faith follows the ships.",
   ("Why did missionaries convert far fewer people in Japan and China than in the Americas?", "Asian states stayed strong and limited them",
    [("Asia had no religions", "Asia had Buddhism, Confucianism, Shinto and more."), ("Missionaries never went to Asia, only to the Americas", "Jesuits worked in both."), ("Spain ruled Japan", "Spain never ruled Japan.")],
    "Where states stayed strong (Japan, China), they could limit or ban missionaries.")),
  ("Spanish missions", "Settlements run by Catholic priests in the Americas to convert Native people, who were often made to work there.", "Church and labor.",
   ("Spanish missions in the Americas combined religious conversion with:", "Forced Native labor",
    [("Free elections", "Natives had no say in how they were run."), ("Trade with the Ming", "Missions were local."), ("Protestant teaching and Bible reading in Native languages", "They were Catholic.")],
    "Missions spread Catholicism and also put Native people to work, which fed revolts like the Pueblo Revolt.")),
 ]),
]

UNITS = {"unit-01": U1, "unit-02": U2, "unit-03": U3, "unit-04": U4}


def cell(s):
    return s.replace("|", "/")


def main():
    for d, sections in UNITS.items():
        p = os.path.join(ROOT, d)
        md = open(os.path.join(p, "cards.md")).read()
        md = re.split(r"\n# Deck \d+: " + re.escape(TITLE), md)[0].rstrip() + "\n"
        n = len(re.findall(r"^# Deck \d+:", md, re.M)) + 1
        asks = json.load(open(os.path.join(p, "asks.json")))
        out = [f"\n# Deck {n}: {TITLE}\n", f"> {INTRO}\n"]
        for sec, sintro, cards in sections:
            out += [f"## {sec}\n", f"> {sintro}\n", "| Term | Definition | Hook |", "|---|---|---|"]
            for term, defn, hook, (q, right, wrong, exp) in cards:
                out.append(f"| {cell(term)} | {cell(defn)} | {cell(hook)} |")
                longest = max(len(w) for w, _ in wrong)
                assert len(right) < longest, ("right answer is the longest", term)
                asks[term] = [{"q": q, "right": right, "wrong": [list(w) for w in wrong], "exp": exp}]
            out.append("")
        open(os.path.join(p, "cards.md"), "w").write(md + "\n".join(out))
        json.dump(asks, open(os.path.join(p, "asks.json"), "w"), indent=1, ensure_ascii=False)
        w = os.path.join(p, "watch.md")
        lines = [l for l in open(w).read().rstrip().split("\n") if "These cards fill gaps against your teacher" not in l]
        open(w, "w").write("\n".join(lines) + "\n" + NOTE.format(n=n) + "\n")
        print(d, "deck", n, sum(len(c) for _, _, c in sections), "cards")


if __name__ == "__main__":
    main()
