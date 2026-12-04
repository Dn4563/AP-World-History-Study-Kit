"""AP World midterm bank: harder, exam-style multiple choice for the mock midterm (Units 2 and 3).
Written for the kit in the AP style: short source passages (labeled practice passages, written from the kit's cards and
the class notes, not real quotes), with causation, comparison, continuity-and-change and context stems; every wrong
choice is a real course idea. Goes to content/<unit>/bank.json (hidden from the Practice Test).
Run: python3 scripts/midterm-src/world_bank.py"""
import json, os, random

LAB = "Practice passage written for this kit from your class notes; not a real quotation."
def ps(title, attr, text):
    return {"title": title, "attr": attr, "label": LAB, "paras": [text]}

SRC = {
 "unit-02": {
  "W1": ps("A merchant's account", "Practice passage in the voice of a Persian merchant, about 1290",
     "From Tabriz to Kashgar the roads are guarded, and at every station of the khan's riders I find fresh horses and a written pass. "
     "My silver is not carried, for I hold a paper from a banking house in Samarkand that its partners in the east will honor. "
     "Since the Great Khan's peace, a merchant may cross half the world with less fear than he once crossed a single province."),
  "W2": ps("A port official's report", "Practice passage in the voice of an official at Calicut, about 1420",
     "The ships of the Arabs arrive with the summer winds and leave when the winds turn; they cannot leave sooner. "
     "Merchants of many lands live in their own quarters of the city and marry the daughters of our traders. "
     "We take a share of every cargo that lands, and in return the ruler guarantees that no merchant will be robbed in our markets."),
  "W3": ps("A traveler in Mali", "Practice passage based on travelers' descriptions of Mali, about 1350",
     "In the cities of Mali the people are careful in their prayers and send their children to learn the Quran. "
     "The king's court uses scholars who read Arabic to keep its records and to deal with merchants from the north, who bring salt and cloth and leave with gold. "
     "Yet in the countryside many still keep the old rites of their ancestors."),
  "W4": ps("A chronicler on the plague", "Practice passage in the style of a Florentine chronicler, 1348",
     "The sickness came to us from the east by way of the ships and the roads of trade. In a few months a third of the city was dead. "
     "With so few left to work the fields, laborers now demand double their old wages, and landlords who once commanded them must bargain."),
 },
 "unit-03": {
  "W5": ps("An ambassador at the sultan's court", "Practice passage in the voice of a European ambassador in Istanbul, about 1560",
     "No man here owes his rank to his birth. The sultan's highest officials were once Christian boys taken from the villages of the Balkans, raised as Muslims and trained in the palace. "
     "Because they have no noble family behind them, they owe everything to the sultan, and he may raise or remove them as he wishes."),
  "W6": ps("A Mughal edict", "Practice passage in the style of an order from Akbar's court, about 1580",
     "Let no subject of this empire be taxed for his faith, for the jizya is lifted. Let Hindus serve as governors and generals where they are able. "
     "Let scholars of every religion debate before the emperor, for truth is not the property of one people."),
  "W7": ps("Luther's complaint", "Practice passage summarizing the arguments of the Ninety-Five Theses, 1517",
     "Why does the Church sell forgiveness for money, as if salvation were a market good? A Christian is saved by faith in God's grace alone, not by paying for indulgences. "
     "Let the Bible, read by every believer, be the guide, rather than the decrees of the pope."),
  "W8": ps("A Tokugawa order", "Practice passage based on Tokugawa policies, 1630s",
     "Every lord of a domain shall spend alternate years in Edo and leave his wife and heir there when he returns home. "
     "No Japanese ship shall sail to foreign lands, and foreign merchants shall trade only at the port the shogun permits."),
 },
}

# (unit, source, topic, stem, right, [(wrong, why)] * 3, explanation)
Q = [
 # ----- Unit 2 -----
 ("unit-02", "W1", "Unit 2: Silk Roads", "The conditions the merchant describes were MOST directly made possible by:",
  "Mongol control of Eurasian routes", [("The Crusades, which opened new trade routes between Europe and East Asia across Central Asia", "The 'khan's riders' and 'Great Khan's peace' point to the Mongols."),
   ("The spread of Buddhism along the routes", "Religion isn't the cause described."), ("Ming naval expeditions", "These are overland routes, before the Ming voyages.")],
  "The Pax Mongolica and the yam relay stations made overland trade safer."),
 ("unit-02", "W1", "Unit 2: Silk Roads", "The 'paper from a banking house' is an example of which development?",
  "Commercial practices that eased long-distance trade", [("Proto-industrialization, the growth of large-scale workshops making goods for distant markets", "That's production, not finance."),
   ("Syncretism between belief systems", "Not religious."), ("The decline of a money economy", "It shows the money economy growing.")],
  "Bills of exchange and banking houses let merchants move value without carrying silver."),
 ("unit-02", "W1", "Unit 2: Silk Roads", "Which was a CONTINUITY in Silk Roads trade from earlier eras to the period the merchant describes?",
  "Mostly luxury goods were traded", [("Trade shifted mostly to bulk goods such as grain and timber carried by camel caravans", "High transport costs kept the trade focused on luxuries."),
   ("Merchants stopped using caravanserais", "They kept using them."), ("China stopped exporting silk", "It continued.")],
  "Overland costs meant high-value, low-bulk luxuries continued to dominate."),
 ("unit-02", "", "Unit 2: Silk Roads", "Which BEST explains why Silk Roads trade intensified in the 1200s rather than being newly created?",
  "Existing routes improved with new tools and states", [("Europeans first discovered the overland route to China during the thirteenth century", "Routes were old; the term is intensification."),
   ("Camels were introduced to Central Asia", "Camels were used much earlier."), ("Paper money was invented by the Mongols", "It existed earlier in China.")],
  "\"Improved, not invented\": stable states, caravanserais and credit intensified existing networks."),
 ("unit-02", "W2", "Unit 2: Indian Ocean", "The timing of the Arab ships' voyages in the passage is BEST explained by:",
  "The monsoon wind patterns", [("Ming government rules that controlled when foreign merchant ships could enter the port", "The passage ties timing to the winds."),
   ("The use of the lateen sail alone", "The sail helps, but the timing comes from seasonal winds."), ("Mongol control of the sea", "The Mongols didn't control the Indian Ocean.")],
  "Predictable seasonal monsoons set the sailing calendar."),
 ("unit-02", "W2", "Unit 2: Indian Ocean", "Merchants living in their own quarters and marrying local families are an example of:",
  "Diasporic communities", [("Tributary relationships between Calicut's ruler and the emperors of Ming China", "About merchants settling, not tribute."),
   ("Forced migration of laborers", "These merchants chose to settle."), ("Syncretic religions", "About trade communities.")],
  "Merchant diasporas settled in port cities and often intermarried with local families."),
 ("unit-02", "W2", "Unit 2: Indian Ocean", "The ruler's 'share of every cargo' in exchange for protection shows how Indian Ocean port states:",
  "Grew rich from customs duties on trade", [("Built large navies to conquer the merchants' homelands across the sea", "They profited from trade, not conquest."),
   ("Banned foreign merchants", "They welcomed them."), ("Relied on silver from the Americas", "Before the Columbian Exchange.")],
  "Ports like Calicut and Malacca taxed trade and kept markets safe to attract merchants."),
 ("unit-02", "", "Unit 2: Indian Ocean", "The Ming voyages of Zheng He ended in the 1430s MAINLY because:",
  "Confucian officials objected to cost and contact", [("Portuguese warships defeated the Chinese fleet in a major battle in the Indian Ocean", "The Portuguese arrived later."),
   ("The Mongols seized China's ports", "The Ming had already replaced the Yuan."), ("The voyages had made China poor through trade deficits", "Confucian officials objected to the cost, not to a trade deficit.")],
  "Confucian scholars feared foreign contact and the cost; Yongle's successor ended the voyages."),
 ("unit-02", "W3", "Unit 2: Trans-Saharan", "The passage BEST supports which conclusion about Islam in Mali?",
  "It spread mainly among elites and in cities", [("It spread mainly through conquest by armies from North Africa that converted the villages", "The passage points to scholars, merchants and courts."),
   ("It completely replaced local beliefs everywhere", "Old rites continued in the countryside."), ("It was rejected by the king", "The court used Muslim scholars.")],
  "Islam spread through trade and court elites, while many rural people kept traditional practices."),
 ("unit-02", "W3", "Unit 2: Trans-Saharan", "The exchange of salt and cloth for gold described in the passage was made possible MOSTLY by:",
  "Camels and caravan routes across the Sahara", [("Lateen sails and astrolabes that carried goods up the Niger River and into the desert", "The Sahara was crossed by caravans."),
   ("Mongol relay stations", "Those were in Mongol Eurasia."), ("Monsoon winds", "Those drove Indian Ocean shipping.")],
  "Camels and the camel saddle made regular caravans across the desert possible."),
 ("unit-02", "", "Unit 2: Trans-Saharan", "Mansa Musa's lavish pilgrimage to Mecca MOST directly showed:",
  "Mali's wealth from the gold trade", [("Mali's dependence on silver imported from the Americas through Spanish merchants", "Before American silver."),
   ("The spread of Christianity in West Africa", "He was Muslim, making the hajj."), ("Mali's control of Indian Ocean ports", "Mali's wealth came across the Sahara.")],
  "Mali's gold made Mansa Musa famous across the Mediterranean world."),
 ("unit-02", "W4", "Unit 2: Environment", "The chronicler's account BEST illustrates which effect of the trade networks?",
  "They spread disease along with goods", [("They spread new crops such as Champa rice that increased Europe's population", "The passage is about plague."),
   ("They caused overgrazing", "Not in the passage."), ("They spread Neo-Confucian ideas", "Not related.")],
  "The Black Death traveled the trade routes from Asia to Europe."),
 ("unit-02", "W4", "Unit 2: Environment", "The rising wages the chronicler describes are BEST explained by:",
  "A labor shortage after mass deaths", [("A surplus of workers who moved to the city after the plague ended in the countryside", "There were too few workers, not too many."),
   ("New laws that doubled every worker's pay", "Wages rose from bargaining power."), ("The end of serfdom across Europe at once", "Change came through bargaining over time.")],
  "With a third of people dead, surviving laborers could demand more."),
 ("unit-02", "", "Unit 2: Environment", "Champa rice spread to China MOSTLY because:",
  "It matured fast enough for two crops a year", [("It needed no water at all, so it could grow in the deserts of western China", "It's a fast-ripening, drought-resistant rice, not a desert crop."),
   ("It was a luxury good for the court", "It fed a growing population."), ("It was a luxury good", "It fed a growing population.")],
  "Fast-ripening Champa rice allowed more harvests and supported population growth."),
 ("unit-02", "", "Unit 2: Culture", "Neo-Confucianism in Song China BEST illustrates:",
  "Syncretism of belief systems", [("The rejection of all foreign ideas in favor of a purely Chinese tradition", "It blended Buddhist and Daoist ideas into Confucianism."),
   ("The spread of Islam to East Asia", "Not Islam."), ("A Mongol religious policy", "It came from the Song.")],
  "Neo-Confucianism blended Confucian ethics with Buddhist and Daoist ideas."),
 ("unit-02", "", "Unit 2: Mongols", "Compared with the Yuan in China, the Il-khanate in Persia is BEST described as:",
  "Mongols who adopted the local religion", [("Mongols who refused to adopt any local customs and kept their own religion", "The Il-khans converted to Islam."),
   ("Rulers who used the civil service exam", "That's China."), ("A khanate that stayed apart from local people", "That fits the Yuan in China more.")],
  "The Il-khans converted to Islam and adopted Persian ways of governing."),
 ("unit-02", "", "Unit 2: Mongols", "Which factor MOST contributed to the end of Mongol rule in China in 1368?",
  "Resentment of foreign rule and revolts", [("The Mongols' decision to adopt the civil service exam and hire only Chinese scholars", "The Yuan favored foreign officials, which caused resentment."),
   ("A Mongol conversion to Islam in China", "That happened in the Il-khanate, not the Yuan."), ("The Black Death ending all trade in China", "Trade continued; revolts ended the Yuan.")],
  "Grievances against foreign officials, plus revolts like the White Lotus, led to Zhu Yuanzhang founding the Ming."),
 ("unit-02", "", "Unit 2: Comparing networks", "Which was a key DIFFERENCE between Indian Ocean and Silk Roads trade?",
  "The Indian Ocean carried more bulk goods", [("The Silk Roads carried far more bulk goods because camels could carry heavier loads than ships", "Ships carried more cheaply."),
   ("Only the Silk Roads had diasporas", "Both did."), ("Only the Indian Ocean traded luxuries", "Both traded luxuries.")],
  "Shipping was cheaper per ton, so the Indian Ocean also moved bulk goods like rice and timber."),
 ("unit-02", "", "Unit 2: Comparing networks", "A historian argues that all three networks grew because of stable states. Which evidence BEST supports this?",
  "The Mongols, Mali and ports guarded trade", [("Each network relied on the same kind of ship to carry goods long distances", "The networks used very different transport."),
   ("All three traded the same goods", "Their goods differed."), ("All three used paper money", "Mostly China.")],
  "Strong states protected routes and markets: the Mongols, Mali, port states."),
 ("unit-02", "", "Unit 2: Travelers", "Ibn Battuta's travels across Africa and Asia BEST show:",
  "The reach of the Islamic world's networks", [("The spread of Christianity along the Silk Roads into China and India during his lifetime", "He traveled within the Muslim world."),
   ("The spread of Buddhism to Africa", "He traveled within the Muslim world."), ("The Mongol yam system in Africa", "The yam ran across Mongol Eurasia.")],
  "As a Muslim scholar, he found work and welcome across a vast Islamic world."),
 ("unit-02", "", "Unit 2: Cities", "Hangzhou grew into one of the world's largest cities MAINLY because of:",
  "Trade and agricultural surplus", [("Its role as the capital of the Mongol Il-khanate in Persia", "Hangzhou is in China."),
   ("A decline in Chinese population", "Population grew."), ("Its role as a Silk Roads caravanserai town", "It was a major port and commercial city.")],
  "Cities grew where trade, production and food surpluses met."),
 # ----- Unit 3 -----
 ("unit-03", "W5", "Unit 3: Ruling the empires", "The practice the ambassador describes is:",
  "The devshirme", [("The millet system, which let Christian communities in the Balkans run their own affairs", "This is taking boys for state service."),
   ("Tax farming", "About collecting taxes."), ("The Table of Ranks", "That's Russia.")],
  "The devshirme took Christian boys, converted them and trained them as soldiers or officials."),
 ("unit-03", "W5", "Unit 3: Ruling the empires", "The ambassador's account BEST supports which claim about how the sultan kept power?",
  "He relied on officials loyal only to him", [("He shared power with a parliament of nobles who elected each new sultan", "The passage stresses having no nobles behind them."),
   ("He let local lords collect taxes", "Not in the passage."), ("He followed the divine right of kings", "That's a European idea.")],
  "Officials with no noble family 'owe everything to the sultan,' so they stay loyal."),
 ("unit-03", "W5", "Unit 3: Ruling the empires", "Which policy in another empire served a SIMILAR purpose to the one in the passage?",
  "Peter the Great's Table of Ranks", [("The Safavid shahs' decision to make Shi'a Islam the official religion of Persia", "Religion, not loyal officials."),
   ("The Ming voyages of Zheng He", "Not about officials."), ("Akbar lifting the jizya", "About religious tolerance.")],
  "Both promoted officials by service to the ruler rather than by noble birth."),
 ("unit-03", "W6", "Unit 3: Comparing empires", "The edict in the passage was MOST likely intended to:",
  "Win the loyalty of a Hindu majority", [("Convert the Hindu majority to Islam as quickly as possible across the empire", "It lifts the tax and invites debate."),
   ("Weaken the Mughal army", "Hindus served as generals."), ("Make Shi'a Islam the state religion", "That's the Safavids.")],
  "Akbar used tolerance to gain support from a mostly Hindu population."),
 ("unit-03", "W6", "Unit 3: Comparing empires", "How did Aurangzeb's later policies CHANGE what the edict established?",
  "He brought back the jizya and strict Sunni rule", [("He extended the edict to give Hindus full control of the Mughal government and army", "He reversed tolerance."),
   ("He kept Akbar's policy but added a tax on Hindus' land", "He reimposed the jizya, a tax on non-Muslims."), ("He made peace with the Marathas by treaty", "He fought them for years.")],
  "Aurangzeb reversed Akbar's tolerance, fueling revolts such as the Marathas'."),
 ("unit-03", "W6", "Unit 3: Comparing empires", "Akbar's approach is MOST similar to which Ottoman policy?",
  "The millet system", [("The devshirme, because it gave Christian families more power in the Ottoman government", "The devshirme took boys from their families."),
   ("The Janissaries' monopoly on firearms", "Military, not religious policy."), ("The fall of Constantinople", "An event, not a policy.")],
  "Both let religious communities practice their faith to keep a diverse empire stable."),
 ("unit-03", "W7", "Unit 3: Belief systems", "The arguments in the passage MOST directly led to:",
  "The Protestant Reformation", [("The Counter-Reformation, in which Luther and his followers reformed the Catholic Church from within", "That was the Catholic response."),
   ("The Edict of Nantes", "Decades later, in France."), ("The founding of Sikhism", "Different region and tradition.")],
  "Luther's challenge to indulgences and papal authority began the Protestant Reformation."),
 ("unit-03", "W7", "Unit 3: Belief systems", "Which Catholic response to arguments like these occurred at the Council of Trent?",
  "Reaffirming doctrine and ending abuses", [("Accepting salvation by faith alone and letting every believer interpret the Bible freely", "Trent reaffirmed Catholic doctrine."),
   ("Granting the Huguenots toleration", "That was the Edict of Nantes in France."), ("Ending all missions abroad", "The Jesuits expanded missions.")],
  "The Counter-Reformation reaffirmed teachings, banned selling offices and indulgences, and launched the Jesuits."),
 ("unit-03", "W7", "Unit 3: Belief systems", "Religious splits that began with arguments like these later grew into which conflict inside the Holy Roman Empire?",
  "The Thirty Years' War", [("The Peace of Augsburg, a long war that ended when every German state became Lutheran", "Augsburg (1555) was a settlement, not a war."),
   ("The Council of Trent", "A Catholic church council, not a war."), ("The Edict of Nantes", "A French toleration order (1598).")],
  "The Thirty Years' War (1618–1648) began over religion in the Holy Roman Empire and grew into a general European war."),
 ("unit-03", "W8", "Unit 3: Ruling the empires", "The first order in the passage (lords in Edo) was MAINLY meant to:",
  "Keep the daimyo under control", [("Encourage the daimyo to build stronger private armies to defend their own domains", "It weakened them by keeping them close and costly."),
   ("Force the daimyo to pay tribute in silver", "The aim was control, not a silver tax."), ("Increase foreign trade", "Trade was restricted.")],
  "Alternate attendance kept daimyo close, spending money and holding hostages."),
 ("unit-03", "W8", "Unit 3: Ruling the empires", "The second order BEST illustrates which Tokugawa policy?",
  "Limiting foreign contact", [("Expanding overseas trade by sending Japanese merchant fleets to the Indian Ocean", "No Japanese ships could leave."),
   ("Adopting the civil service exam", "That's China."), ("Inviting Jesuit missionaries", "Tokugawa Japan expelled missionaries.")],
  "Tokugawa isolation limited foreign trade to approved ports."),
 ("unit-03", "", "Unit 3: Expansion", "Which BEST explains the Ottomans' victory at Constantinople in 1453?",
  "Large cannons broke the city walls", [("A naval alliance with Venice that blockaded the city for the Ottomans from the sea", "Gunpowder weapons were key."),
   ("Janissaries alone, without artillery", "The walls fell to cannon fire."), ("A Byzantine surrender without a fight", "There was a siege.")],
  "Mehmed II's huge cannons breached the walls: a gunpowder empire in action."),
 ("unit-03", "", "Unit 3: Rivalries", "The Ottoman–Safavid rivalry was intensified MOSTLY by:",
  "Sunni versus Shi'a religious differences", [("A shared alliance against the Mughals that collapsed after the Battle of Panipat", "They were rivals, not allies."),
   ("Competition over American silver", "Not the main cause."), ("Both empires' alliance with the Mughals", "Not the cause your notes give.")],
  "Land, trade routes and the Sunni-Shi'a divide fueled conflicts like Chaldiran (1514)."),
 ("unit-03", "", "Unit 3: Rivalries", "The Ottomans defeated the Safavids at Chaldiran (1514) MAINLY because:",
  "Ottoman firearms outmatched Safavid horsemen", [("The Safavids refused to use any cavalry and relied only on infantry with spears", "Safavid horsemen lost to Ottoman guns."),
   ("A trade embargo starved the Safavid army", "Embargoes hit silk merchants, not this battle."), ("The Safavids had no Shi'a allies", "Religion fed the rivalry; guns won the battle.")],
  "Cannons and Janissaries with muskets beat the Safavid cavalry."),
 ("unit-03", "", "Unit 3: Expansion", "Which was a CONTINUITY in how the Qing ruled China after 1644?",
  "They kept the civil service exam", [("They abolished Confucian learning and replaced it with Manchu customs everywhere", "They kept Confucian institutions."),
   ("They ended the Mandate of Heaven", "They used it for legitimacy."), ("They banned the queue", "They required it.")],
  "The Manchu Qing kept the exam and Confucian bureaucracy, sharing posts with Han officials."),
 ("unit-03", "", "Unit 3: Comparing empires", "Requiring Han Chinese men to wear the queue was MAINLY a way to:",
  "Show submission to Manchu rule", [("Show respect for Han traditions and win the loyalty of Confucian scholars", "It was a sign of submission."),
   ("Collect a new head tax", "Not a tax."), ("Bring Han officials into the exam system", "The exam was already open to Han men.")],
  "The hairstyle was a visible sign of loyalty to the Qing."),
 ("unit-03", "", "Unit 3: Ruling the empires", "Louis XIV built Versailles and required nobles to live there MOSTLY to:",
  "Weaken nobles and show his power", [("Give nobles more control over the army and the collection of taxes in their regions", "He weakened them."),
   ("Create a parliament", "He was an absolute monarch."), ("Follow the English Bill of Rights", "That limited a different king.")],
  "Monumental architecture and court life kept nobles close, controlled and dependent: absolutism."),
 ("unit-03", "", "Unit 3: Ruling the empires", "In contrast to Louis XIV, England after 1689 is BEST described as:",
  "A monarchy limited by Parliament", [("An absolute monarchy based on the divine right of kings like France's", "The Bill of Rights limited the crown."),
   ("A republic with no monarch", "England kept its king and queen."), ("A state ruled by the Holy Roman Emperor", "England was an independent kingdom.")],
  "The English Bill of Rights (1689) limited royal power."),
 ("unit-03", "", "Unit 3: Ruling the empires", "The Ming's Single Whip reform, requiring taxes to be paid in silver, MOST directly:",
  "Increased global demand for silver", [("Ended China's trade with Europeans and Spanish America for most of the century", "It drew silver into China."),
   ("Ended China's use of paper money abroad", "Not what the reform did."), ("Began the Columbian Exchange", "It shaped it, but didn't begin it.")],
  "Silver taxes made China a huge buyer of silver, much of it from the Americas."),
 ("unit-03", "", "Unit 3: Ruling the empires", "Tax farming in the Ottoman and Mughal (zamindar) systems BEST shows how empires:",
  "Used local collectors to raise revenue", [("Abolished taxes in conquered lands to win the loyalty of the local population", "They collected taxes."),
   ("Made every official a slave soldier", "That's the devshirme idea, not tax collection."), ("Paid officials only in land", "That describes timar-like grants, not tax farming.")],
  "Rulers sold or granted the right to collect taxes to local elites."),
 ("unit-03", "", "Unit 3: Expansion", "Russia's expansion east to the Pacific was carried out largely by:",
  "Cossacks and fur traders", [("Janissary regiments lent to Russia by the Ottoman sultans in return for peace on the Black Sea", "The Ottomans were Russia's rivals."),
   ("Peter the Great's Table of Ranks", "A ranking of officials, not frontier soldiers."), ("Spanish conquistadors", "Different empire.")],
  "Cossacks pushed across Siberia, building forts and collecting furs."),
 ("unit-03", "", "Unit 3: Expansion", "Morocco's victory over Songhai at Tondibi (1591) is BEST explained by:",
  "Moroccan firearms", [("Songhai's decision to convert to Christianity, which cost it the support of its scholars", "Songhai stayed Muslim."),
   ("Songhai's larger army", "Songhai had more soldiers and still lost."), ("The collapse of the salt trade", "Not the cause given.")],
  "Moroccan guns defeated a larger Songhai army: another gunpowder victory."),
 ("unit-03", "", "Unit 3: Comparing empires", "Which BEST describes a DIFFERENCE between Aztec and Inca rule?",
  "The Inca ran a more organized provincial system", [("The Aztecs built a centralized bureaucracy of governors, while the Inca ruled only through fear", "It's the reverse."),
   ("Only the Aztecs had conquered other peoples", "Both conquered neighbors."), ("Only the Inca collected payments from subjects", "Tribute was central to Aztec rule.")],
  "The Aztecs ruled through force and tribute; the Inca divided their realm into provinces under loyal nobles, organized in tens."),
 ("unit-03", "", "Unit 3: Decline", "Which factor contributed MOST to the decline of the gunpowder empires by the 1700s?",
  "Costly wars and weaker central control", [("The sudden spread of Mongol rule across all three empires during the eighteenth century", "The Mongols were long gone."),
   ("The founding of Sikhism in Punjab", "A new faith, not the cause of decline."), ("Losing all trade with Europe", "Trade went on.")],
  "Expensive wars, harem politics and losing control of provinces weakened the Ottomans, Safavids and Mughals."),
 ("unit-03", "", "Unit 3: Belief systems", "The Peace of Augsburg (1555) is BEST described as:",
  "Letting each prince choose his state's religion", [("Ending the Protestant Reformation by restoring Catholic unity across all of Europe", "It accepted Lutheranism where princes chose it."),
   ("Granting toleration to Huguenots in France", "That's the Edict of Nantes."), ("Founding the Jesuit order", "Separate.")],
  "Rulers in the Holy Roman Empire chose Lutheranism or Catholicism for their lands."),
]


def build(unit, items, seed):
    n = len(items); order = ([0, 1, 2, 3] * n)[:n]; random.Random(seed).shuffle(order); qs = []
    for i, (u, s, topic, stem, right, wrongs, exp) in enumerate(items):
        assert len(right) < max(len(w[0]) for w in wrongs), f"{unit} {i+1}: right is longest: {right}"
        t = order[i]; opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(t, right); why.insert(t, "")
        q = {"id": f"MB-{unit[-2:]}-{i+1}", "type": "mcq", "topic": topic, "stem": stem, "options": opts, "ans": t, "exp": exp, "why": why}
        if s: q["src"] = s
        qs.append(q)
    return qs


root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content")
for i, unit in enumerate(("unit-02", "unit-03")):
    items = [q for q in Q if q[0] == unit]
    qs = build(unit, items, 120 + i)
    used = {q["src"] for q in qs if "src" in q}
    json.dump({"sections": [{"name": "Midterm bank", "mode": "bank", "tips": [], "sources": {k: v for k, v in SRC[unit].items() if k in used}, "questions": qs}]},
              open(os.path.join(root, unit, "bank.json"), "w"), indent=1, ensure_ascii=False)
    L = "".join("ABCD"[q["ans"]] for q in qs); print(unit, len(qs), {c: L.count(c) for c in "ABCD"})
