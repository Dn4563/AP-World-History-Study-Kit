"""AP World cheat sheets: one printable page per unit, same shape as every kit.

Sources (Drive: AP World History/Midterm 2026):
- David's "AP World Unit 1-4 Review Questions (cheat sheet)": his answers to the unit review questions and his top 3 takeaways.
- The teacher's "Units 1-4 Key Terms": every term she expects, by unit and topic (listed in full under "Key-term list").
- The unit cards, watch notes and the midterm study guide for comparisons, chains and traps.
Writes guide.json["cheat"] for each unit. u1_rest.py and u4_rest.py import CHEAT too, so re-running them keeps it.
Run: python3 scripts/cheat-src/cheat.py && npm test
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")


def L(title, *items):
    return {"title": title, "kind": "list", "items": list(items)}


def T(title, head, *rows):
    return {"title": title, "kind": "table", "rows": [list(head)] + [list(r) for r in rows]}


U1 = [
    L("Big ideas (your top 3 takeaways)",
      "States kept power by using traditions people already followed: religion, Confucian values and bureaucracies.",
      "The Islamic world split politically after the Abbasids declined, but Islam kept spreading through new Turkic-led states.",
      "Controlling trade made states rich and powerful (Mali with gold, Song China with its commercial economy)."),
    T("Your review questions", ["Question", "Your answer"],
      ["How did Song China control a huge empire?", "A large bureaucracy of officials who passed the civil service exam; Neo-Confucianism taught loyalty to the emperor and respect for hierarchy."],
      ["What happened to the Abbasids, and who rose after?", "Regional rulers broke away and the Seljuk Turks held real power; the Mongols sacked Baghdad in 1258. Mamluks (Egypt) and the Delhi Sultanate (India) rose, mostly under Turkic military rulers."],
      ["Two African states; how one got rich", "Mali and Great Zimbabwe. Mali taxed the trans-Saharan gold-salt trade; Mansa Musa's 1324 hajj caused inflation in Cairo, and he made Timbuktu a center of learning."],
      ["How did the Aztecs and Inca control conquered people?", "Aztecs: local rulers stayed but paid tribute (food, cloth, captives), kept in line by fear of the army. Inca: mit'a labor, roads, Quechua as a common language, relocating whole populations."],
      ["How did religion keep rulers in power? (Song China)", "The Mandate of Heaven said the emperor ruled with heaven's approval; Neo-Confucianism made disobeying him a moral failure, not just a crime."]),
    L("Must-know terms",
      "Neo-Confucianism: Confucian ethics plus Buddhist and Daoist ideas; backed hierarchy and loyalty.",
      "Civil service exam: test on Confucian texts that chose Song officials by merit.",
      "Champa rice: fast-ripening rice from Vietnam; more harvests, more people.",
      "Tributary system: neighbors sent gifts to China and got trade and recognition.",
      "Seljuk Turks: Turkic rulers who held real power while Abbasid caliphs reigned.",
      "Dhimmi: protected Jews and Christians who kept their faith by paying the jizya.",
      "Bhakti movement: Hindu devotion to one god; open to all castes and women.",
      "Mit'a: Inca labor tax; every community sent workers for state projects.",
      "Tribute (Aztec): goods and captives that conquered city-states paid.",
      "Feudalism: lords gave land to vassals in return for military service.",
      "Manorialism: serfs worked a lord's estate in return for protection."),
    T("Comparisons", ["This", "vs. this"],
      ["Aztec tribute: conquered peoples paid goods and captives", "Inca mit'a: conquered peoples paid in labor"],
      ["Srivijaya and Majapahit: sea-based, control of straits", "Khmer: land-based, irrigation and Angkor Wat"],
      ["Delhi Sultanate: Muslim rulers over a Hindu majority, north India", "Vijayanagara: Hindu empire that held the south"],
      ["Feudal Europe: lords, knights, serfs, weak kings", "Feudal Japan: shogun, daimyo, samurai, figurehead emperor"],
      ["Catholic West: pope, Latin, Holy Roman Empire", "Orthodox East: patriarchs, Byzantine Empire, Russia"]),
    L("Cause and effect",
      "Champa rice + new tools → more food → Song population and cities grow → commercial economy.",
      "Abbasid weakness → Seljuks rule in its name → 1258 Mongol sack of Baghdad → Mamluk and Delhi Sultanates.",
      "Mali taxes gold and salt → wealth → Mansa Musa's 1324 hajj → Cairo inflation, Timbuktu scholars.",
      "Aztec tribute demands → resentful subject peoples (who later join the Spanish, Unit 4).",
      "Translation of Greek texts in the House of Wisdom → Ibn Sina, Aquinas and scholasticism in Europe."),
    L("Key-term list by topic (your teacher's)",
      "East Asia: Song dynasty, Neo-Confucianism, filial piety, civil service exam, scholar-officials, bureaucracy, Champa rice, Grand Canal, paper money, porcelain, foot binding, tributary system, Chan (Zen) Buddhism, Goryeo Korea, Kamakura shogunate, samurai.",
      "Dar al-Islam: Abbasid Caliphate, Seljuk Turks, Mamluk Sultanate, Delhi Sultanate, Sunni and Shia, sharia, Sufism, madrasa, House of Wisdom, Ibn Sina, al-Andalus, translation of Greek texts, jizya, dhimmi.",
      "South and Southeast Asia: Hinduism, bhakti movement, Rajput kingdoms, Vijayanagara Empire, Srivijaya, Majapahit, Khmer Empire, Angkor Wat, Theravada Buddhism.",
      "Americas: Aztec (Mexica) Empire, Tenochtitlan, tribute system, human sacrifice, Inca Empire, mit'a, quipu, Inca road system, Maya city-states, Cahokia, Mississippian culture, Chaco Canyon, Mesa Verde.",
      "Africa: Mali Empire, Mansa Musa, Timbuktu, Great Zimbabwe, Swahili city-states, Kilwa, Ethiopia (Solomonic dynasty), Lalibela churches, Hausa kingdoms, griots.",
      "Europe: feudalism, manorialism, serfs, Roman Catholic Church, Crusades, Byzantine Empire, Eastern Orthodox Christianity, Holy Roman Empire, Magna Carta, Reconquista, Hundred Years' War, guilds, scholasticism, Thomas Aquinas."),
    L("Common traps",
      "Tribute is goods (Aztec); mit'a is labor (Inca). Don't swap them.",
      "The caliph still existed under the Seljuks, but only as a figurehead.",
      "Arabic numerals began in India; Muslim traders carried them west.",
      "European kings grew stronger in this period, but true absolutism is Unit 3.",
      "Srivijaya and Majapahit: call both Hindu-Buddhist sea kingdoms (your sheets disagree on which was which)."),    L("From your Unit 1 test (83%)",
      "Score: multiple choice 9 of 13, both short answers 3 of 3. The 4 missed MC aren't marked on the scan, so review the source skills below.",
      "Teacher's note on SAQ 1B: name a specific example (Champa rice), not just \"more food.\"",
      "Use the history word: \"population growth,\" not \"more kids.\" Your teacher wants more academic language.",
      "Points you earned: Srivijaya taxing ships in the straits (a clear economic effect), the caste system, religion making rulers holy.",
      "MC on that test asked: what a source claims in one paragraph, which detail supports the author, and what an example is best used as evidence of.",
      "Timing on the unit test: about 13 minutes per SAQ (1 to plan, 12 to write); label A, B, C; no thesis needed."),
]

U2 = [
    L("Big ideas (your top 3 takeaways)",
      "Trade expanded because of new technology, safer routes and new forms of credit.",
      "The Mongols connected Eurasia more than any empire before them: for better (ideas, technology) and worse (the plague).",
      "Trade spread religions, crops, languages and diseases, not just goods."),
    T("Your review questions", ["Question", "Your answer"],
      ["Three networks and a good on each", "Silk Roads: silk and porcelain. Indian Ocean: spices and cotton textiles. Trans-Saharan: gold and salt."],
      ["What made long-distance trade easier?", "Sea: compass, astrolabe, lateen sail, junks and dhows. Land: caravanserai, better camel saddles. Business: flying cash, bills of exchange, banking houses."],
      ["How did the Mongols change trade? One plus, one minus", "Pax Mongolica made the Silk Roads safe; the yam carried messages fast. Plus: gunpowder, paper and printing moved west. Minus: the Black Death killed about a third of Europe."],
      ["How did religion spread on trade routes?", "Merchants settled in ports, married locally and brought their faith; Muslim traders spread Islam to the Swahili coast and Malacca. Rulers converted to make trade easier."],
      ["Unexpected effects of trade", "Plague from Central Asia to Europe; Champa rice grew China's population; sugar and citrus spread in the Islamic world; Swahili blends Bantu and Arabic."]),
    L("Must-know terms",
      "Pax Mongolica: Mongol peace that made Eurasian trade safe (c. 1250-1350).",
      "Yam: Mongol relay stations for messengers and officials.",
      "Caravanserai: roadside inns where caravans rested safely.",
      "Flying cash: Chinese paper credit, so merchants didn't carry coins.",
      "Bill of exchange: a paper promise to pay, cashed in another city.",
      "Monsoon winds: seasonal winds that set the Indian Ocean sailing calendar.",
      "Diaspora: merchant communities settled far from home, spreading culture.",
      "Zheng He: Ming admiral whose treasure fleets (1405-1433) showed Chinese power.",
      "Syncretism: blending of beliefs, such as Chan (Zen) Buddhism.",
      "Black Death: bubonic plague carried by fleas along trade routes."),
    T("Comparisons", ["This", "vs. this"],
      ["Silk Roads: overland, luxury goods, caravans and caravanserai", "Indian Ocean: by sea, bulk goods too, monsoon winds"],
      ["Trans-Saharan: gold north, salt south, camels", "Indian Ocean: spices, cotton, porcelain, ships"],
      ["Yuan (China): Kublai ruled in Chinese style, ended 1368", "Il-khanate (Persia): Hulegu took Baghdad 1258, later Muslim"],
      ["Golden Horde (Russia): ruled through Russian princes", "Chagatai (Central Asia): most traditionally Mongol"],
      ["Marco Polo: Venetian merchant, trade and cities", "Ibn Battuta: Moroccan Muslim scholar, mostly Muslim lands"]),
    L("Cause and effect",
      "Mongol unity → safe roads and the yam → more Silk Road trade → technology moves west.",
      "Same routes → plague spreads (1347-1351) → labor shortage → higher wages → feudalism weakens.",
      "Better camel saddles → Sahara crossings → Mali's gold wealth → Islam and Timbuktu's learning.",
      "Muslim merchants settle and intermarry → rulers convert → Islam on the Swahili coast and in Malacca.",
      "Champa rice, bananas, citrus → more food → population growth."),
    L("Key-term list by topic (your teacher's)",
      "Silk Roads: caravanserai, camel saddle, flying cash, bills of exchange, banking houses, luxury goods, Samarkand, Kashgar.",
      "Mongols: Genghis Khan, Kublai Khan, Yuan dynasty, khanates (Golden Horde, Ilkhanate, Chagatai), Pax Mongolica, yam, sack of Baghdad (1258), Ain Jalut (1260), invasions of Japan, technology transfer (gunpowder, printing, Persian astronomy).",
      "Indian Ocean: monsoon winds, dhow, junk, lateen sail, astrolabe, magnetic compass, Swahili coast, Kilwa, Mogadishu, Malacca, Calicut, Gujarat, diasporic communities, Zheng He, Ming treasure fleet.",
      "Trans-Saharan: camel caravans, gold-salt trade, Ghana, Mali, Mansa Musa, hajj of 1324, Timbuktu, Sankore.",
      "Culture: spread of Islam and Buddhism, syncretism, Ibn Battuta, Marco Polo, Margery Kempe, travel accounts.",
      "Environment: Black Death, Champa rice to China, bananas in Africa, sugar and citrus."),
    L("Common traps",
      "The routes were old: Unit 2 is about intensification (more trade), not new roads.",
      "Ain Jalut (1260): the Mamluks stopped the Mongols. Mongols lost at sea to Japan too.",
      "Islam spread to West Africa, the Swahili coast and Malacca by merchants, not conquest.",
      "Zheng He's voyages showed power and gathered tribute; they did not build colonies.",
      "The plague weakened feudalism by making labor scarce, not by killing nobles."),
]

U3 = [
    L("Big ideas (your top 3 takeaways)",
      "Gunpowder weapons allowed land-based empires to expand and stay centralized.",
      "Rulers used religion and monumental architecture to make their power look legitimate.",
      "How an empire treated religious minorities often decided how stable it was."),
    T("Your review questions", ["Question", "Your answer"],
      ["Three Islamic gunpowder empires and a ruler each", "Ottoman: Suleiman the Magnificent. Safavid: Shah Abbas I. Mughal: Akbar."],
      ["How did rulers legitimize power?", "Religion: Ottoman sultans claimed caliph, Safavids made Shia Islam the state faith, Louis XIV claimed divine right. Buildings: Taj Mahal, Hagia Sophia made a mosque, Versailles (nobles kept close)."],
      ["How did they tax and govern?", "Ottomans: tax farmers paid up front, then collected; devshirme trained Christian boys as officials and Janissaries. Mughals: zamindars collected from peasants."],
      ["Compare treatment of religious minorities", "Ottomans: millet system, Christians and Jews ran their own communities if they paid the jizya. Safavids: forced Sunnis to convert. Akbar dropped the jizya; Aurangzeb brought it back."],
      ["Other big changes: Europe, China, Russia", "Luther's 95 Theses (1517) and the Counter-Reformation; the Manchus founded the Qing in 1644; Russia expanded into Siberia and Peter the Great westernized it."]),
    L("Must-know terms",
      "Gunpowder empires: states that grew by using cannons and muskets.",
      "Devshirme: Ottoman levy of Christian boys trained as soldiers and officials.",
      "Janissaries: the Ottoman sultan's elite slave-soldier infantry.",
      "Millet system: religious communities ran their own affairs under the Ottomans.",
      "Tax farming: private collectors paid the state, then kept what they collected.",
      "Zamindars: Mughal landowners who collected taxes for the emperor.",
      "Divine right: claim that a king's power came straight from God.",
      "Absolutism: a monarch rules with no limit from nobles or parliament.",
      "Counter-Reformation: Catholic reforms and response to Protestants (Trent, Jesuits).",
      "Din-i Ilahi: Akbar's blend of faiths, meant to unite his court.",
      "Queue: hairstyle the Qing forced on Han men as a sign of loyalty."),
    T("Comparisons", ["This", "vs. this"],
      ["Ottomans: Sunni, millet system, tolerant if the jizya was paid", "Safavids: Shia state religion, forced conversion of Sunnis"],
      ["Akbar: ended the jizya, Hindus in government, Din-i Ilahi", "Aurangzeb: brought back the jizya, persecuted Hindus, revolts"],
      ["Ottoman devshirme: officials owe everything to the sultan", "Mughal zamindars: local landowners collect taxes"],
      ["Louis XIV: divine right, Versailles", "Qing emperors: Mandate of Heaven, Forbidden City"],
      ["Protestants: faith alone, Bible, no pope", "Catholic Reformation: Council of Trent, Jesuits"]),
    L("Cause and effect",
      "Mongol collapse → power vacuum → gunpowder empires fill it.",
      "Cannons → 1453 fall of Constantinople → Ottomans control east-west trade.",
      "1514 Chaldiran: Ottoman guns beat Safavid cavalry → lasting Sunni-Shia rivalry.",
      "Indulgences and simony → Luther's 95 Theses (1517) → Protestant Reformation → wars, then Peace of Westphalia (1648).",
      "Aurangzeb's harsh religious policy → Hindu and Sikh revolts → weaker Mughal Empire."),
    L("Key-term list by topic (your teacher's)",
      "Expansion: gunpowder empires, Ottoman Empire, Mehmed II, fall of Constantinople (1453), Suleiman, Janissaries, Safavid Empire, Shah Ismail I, Shah Abbas I, Chaldiran (1514), Mughal Empire, Babur, Akbar, Shah Jahan, Aurangzeb, Qing (Manchus), Kangxi, Russia, Ivan IV, Peter the Great, Songhai, Tokugawa shogunate.",
      "Administration: bureaucracy, devshirme, zamindars, tax farming, millet system, divine right, absolutism, Louis XIV, Versailles, monumental architecture, Taj Mahal, Sinan, Suleymaniye Mosque, Hagia Sophia, Forbidden City, queue.",
      "Belief systems: Protestant Reformation, Martin Luther, 95 Theses (1517), Counter-Reformation, Council of Trent, Jesuits, Sunni-Shia conflict (Ottomans vs. Safavids), Sikhism, Din-i Ilahi, jizya."),
    L("Common traps",
      "Mughal rulers were Sunni Muslims ruling a Hindu majority, not a Muslim majority.",
      "Safavids were Shia; Ottomans Sunni. That split is why they fought.",
      "Tax farming and zamindars both used middlemen; the devshirme did not.",
      "Akbar was tolerant, Aurangzeb was not: same empire, opposite policies.",
      "Answer SAQs with TEA: answer, specific evidence, explain how it proves the point."),
]

U4 = [
    L("Big ideas (your top 3 takeaways)",
      "New ship and navigation technology made Europe's global exploration possible.",
      "The Columbian Exchange changed populations on both sides of the Atlantic, through new food sources and deadly disease.",
      "Colonization depended on forced labor and created racial hierarchies that lasted for centuries."),
    T("Your review questions", ["Question", "Your answer"],
      ["What technologies made exploration possible?", "Caravel, lateen sail, magnetic compass, astrolabe and better maps. Most came from the Islamic world and China."],
      ["Columbian Exchange: a plant, animal and disease", "Potato: high calories, European population grew. Horse: changed life on the Great Plains. Smallpox: killed up to 90% in some areas, so Europeans turned to enslaved Africans."],
      ["Labor systems in the Americas", "Encomienda (Native labor for Spain); mit'a at the Potosí silver mines; chattel slavery on sugar plantations in Brazil and the Caribbean; indentured servitude (Europeans for a set term)."],
      ["Trading companies: what changed, what stayed?", "Changed: the VOC and British East India Company were joint-stock companies and used force (the Dutch took the Spice Islands). Stayed: Asian merchants still ran most Indian Ocean trade."],
      ["New hierarchies and resistance", "Casta: peninsulares, creoles, mestizos, mulattoes, then Indigenous and enslaved Africans. Resistance: Pueblo Revolt (1680), maroon communities, Queen Nzinga."]),
    L("Must-know terms",
      "Caravel: small, fast ship with lateen sails for exploring.",
      "Treaty of Tordesillas (1494): split new lands between Spain and Portugal.",
      "Trading-post empire: Portugal's ports and forts, not big land holdings.",
      "Joint-stock company: investors buy shares and split risk and profit.",
      "Mercantilism: wealth is limited, so export more, import less, keep colonies.",
      "Encomienda: Spanish grant of Native labor to a colonist.",
      "Hacienda: large Spanish estate producing for local markets.",
      "Chattel slavery: enslaved for life, and so were one's children.",
      "Indentured servitude: work for a set number of years to pay for passage.",
      "Casta system: Spanish American ranking by birthplace and ancestry.",
      "Maroons: enslaved people who escaped and built their own communities."),
    T("Comparisons", ["This", "vs. this"],
      ["Portugal: trading posts and sea lanes (Goa, Macau)", "Spain: conquered land empires in the Americas"],
      ["Chattel slavery: for life, inherited", "Indentured servitude: ends after a set term"],
      ["Peninsulares: born in Spain, top of the casta", "Creoles: Europeans born in the Americas, below them"],
      ["Americas: disease and conquest emptied whole regions", "Asia: strong states set the terms (Ming, Qing, Tokugawa)"],
      ["Changed: European joint-stock companies, armed trade", "Stayed: Asian merchants and old Indian Ocean networks"]),
    L("Cause and effect",
      "Ottoman and Venetian middlemen raise prices → Europe seeks sea routes → Dias (1488), da Gama (1498), Columbus (1492).",
      "Smallpox kills most Native people → labor shortage → Atlantic slave trade and the Middle Passage.",
      "Potosí silver → Manila galleons and Spanish ships → silver buys Chinese goods → first global trade network.",
      "Potatoes and maize → more food in Afro-Eurasia → population growth.",
      "Spanish missions and forced labor → Pueblo Revolt (1680)."),
    L("Key-term list by topic (your teacher's)",
      "Technology: caravel, carrack, fluyt, lateen sail, astrolabe, magnetic compass, portolan charts, Prince Henry the Navigator.",
      "Exploration: Dias, da Gama (1498), Columbus (1492), Magellan, Treaty of Tordesillas (1494), Northwest Passage, Cabot, Cartier, Hudson.",
      "Columbian Exchange: smallpox, measles, malaria, maize, potatoes, cassava, sugar, tobacco, horses, cattle, pigs, cash crops, population collapse.",
      "Empires established: Portuguese trading posts, Goa, Macau, cartaz, conquistadors, Cortés, Pizarro, joint-stock companies, VOC, British East India Company, mercantilism, Manila galleons, Potosí, silver trade, Atlantic slave trade, Middle Passage, triangular trade.",
      "Empires maintained: plantations, encomienda, hacienda, mit'a, chattel slavery, indentured servitude, Kongo, Asante, Dahomey, missionaries, Spanish missions, syncretism (Vodun, Santería, Virgin of Guadalupe).",
      "Challenges: Pueblo Revolt (1680), maroons, Queen Nzinga, Metacom's War, Cossack revolts, the Fronde.",
      "Hierarchies: casta, peninsulares, creoles, mestizos, mulattoes, zambos, Manchu rule over Han Chinese, Hindu majority under Mughal rule, expulsion of Jews from Spain (1492).",
      "Continuity: Tokugawa sakoku, Ming and Qing trade limits, Asian merchants still active in the Indian Ocean."),
    L("Common traps",
      "Europe adopted and improved the compass and astrolabe; it didn't invent them.",
      "Disease, not war, caused most Native deaths.",
      "Encomienda is the grant of labor; mit'a is the Inca system Spain reused; hacienda is the estate.",
      "Europeans mostly joined Asian trade; they didn't take it over before 1750.",
      "Latitude by astrolabe; longitude needed the chronometer (1761)."),
]

CHEAT = {"unit-01": U1, "unit-02": U2, "unit-03": U3, "unit-04": U4}


def main():
    for d, blocks in CHEAT.items():
        gp = os.path.join(ROOT, d, "guide.json")
        g = json.load(open(gp))
        g["cheat"] = blocks
        with open(gp, "w") as f:
            json.dump(g, f, indent=1, ensure_ascii=False)
        print(d, len(blocks), "blocks")


if __name__ == "__main__":
    main()
