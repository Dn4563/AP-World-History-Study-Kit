"""The 36 practice multiple-choice questions from the teacher's "AP World Midterm Study Guide Units 1-4" (Drive: AP World
History/Midterm 2026), 9 per unit, with the guide's answer key as the explanation. The passages, stems and choices are the
guide's own (David's class handout); only the short "why" for each wrong choice is ours. Choice order is the guide's
(A to D), so a student can check against the printed key. Writes a "Midterm guide practice" section into each unit's
practice.json (other sections are kept). Run: python3 scripts/midterm-src/guide_mcq.py"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")
NAME = "Midterm guide practice"
LAB = "Primary source from your teacher's midterm study guide."
TIPS = ["These are the 36 practice questions from your teacher's midterm study guide (9 per unit), in the same order and with the same answer letters, so you can check against the printed key.",
        "Try them without notes first, like the real test. For each one you miss, read why the right answer is right.",
        "The real midterm has 30 multiple-choice questions in sets of 1 to 4 about a source, in about 30 minutes."]

def src(title, attr, text):
    return {"title": title, "attr": attr, "label": LAB, "paras": [text]}

# unit -> (sources, questions); question = (src, skill, stem, [A, B, C, D], answer letter, key, {wrong letter: why})
G = {
 "unit-01": ({
  "G1": src("Ibn Khaldun on the Mamluks", "Ibn Khaldun, Arab scholar and historian, writing about the Mamluk dynasty of Egypt, late 1300s",
   "It was by the grace of God, glory be to Him, that He came to the rescue of Islam, by reviving its last breath and restoring in Egypt the unity of the Muslims [in the mid-thirteenth century]. He did this by sending the Mamluks to the Muslims as guardian rulers and devoted defenders, who were imported as slaves from the lands of the heathen Qipchaq Turks. . . . Then the rulers lodge them in the royal chambers, and give them a careful upbringing, including the study of the Qur'an. Then they train them in the use of the bow and the sword . . . until they become tough and seasoned soldiers. . . . Then they appoint them to high offices of state, and even sultans are chosen from them."),
  "G2": src("Yun Hoe, \"On the Harmfulness of Buddhism\"", "Yun Hoe, Korean Confucian scholar and adviser to the Joseon king, \"On the Harmfulness of Buddhism,\" 1424",
   "We consider Buddhists to be a direct threat. For over 1500 years, Buddhism has been spreading in our kingdom, yet neither happiness nor profit has been gained. . . . The Buddhists live alone with their barbaric customs, apart from the common productive population; yet they cause the people to be poor and to steal. . . . Buddhists, however, sit around and eat, and there has not yet been a visible profit."),
  "G3": src("Thomas Aquinas, Summa Theologica", "Thomas Aquinas, Christian theologian, Summa Theologica, 1273",
   "It is written (Matthew vii. 12): All things . . . whatsoever you would that men should do to you, do you also to them. But no man wishes to buy a thing for more than its worth. Therefore no man should sell a thing to another man for more than its worth. . . . Hence Tully [Cicero, the Roman writer] says: Contracts should be entirely free from double-dealing. . . . Consequently, to sell a thing for more than its worth, or to buy it for less than its worth, is in itself unjust and unlawful."),
 }, [
  ("G1", "Comparison", "The system Ibn Khaldun describes is best understood as an example of",
   ["a hereditary nobility passing land and titles from father to son", "military slavery used to create a loyal ruling class", "merchant guilds gaining control of a government", "a state forcing its entire population to convert to Islam"], "B",
   "Enslaved outsiders were trained and promoted into a loyal elite.",
   {"A": "The Mamluks were imported slaves, not heirs to land and titles.", "C": "The passage is about soldiers, not merchants.", "D": "It describes training an elite, not converting a whole population."}),
  ("G1", "Sourcing", "Ibn Khaldun's claim that God sent the Mamluks to \"rescue\" Islam most likely reflects his purpose to",
   ["show that rulers of slave origin could still be legitimate Muslim leaders", "warn readers that foreign soldiers would eventually betray Egypt", "record Mamluk training methods for other states to copy", "criticize Arab rulers for depending on Turkish soldiers"], "A",
   "Calling the Mamluks God's defenders makes their rule look legitimate.",
   {"B": "He praises them as devoted defenders, not traitors.", "C": "The training details support his praise; copying isn't his point.", "D": "He treats their arrival as God's grace, not a mistake."}),
  ("G1", "Context", "Which of the following best explains why Egypt needed \"devoted defenders\" in the mid-1200s?",
   ["Portuguese fleets were attacking Muslim ports in the Red Sea.", "The Ottoman Empire was preparing to invade Egypt.", "Mongol armies were advancing into Southwest Asia and had destroyed Baghdad.", "Crusaders had permanently taken control of North Africa."], "C",
   "The Mongols sacked Baghdad in 1258. The Mamluks stopped them at Ain Jalut in 1260.",
   {"A": "The Portuguese reached the Indian Ocean only around 1500.", "B": "The Ottomans took Egypt in 1517, much later.", "D": "Crusaders never held North Africa permanently."}),
  ("G2", "Claim in a source", "Yun Hoe's main argument against Buddhism is that",
   ["it is a foreign religion that came to Korea from India", "Buddhist monks do not contribute to the economy and make the kingdom poorer", "Buddhist teachings contradict the Confucian classics", "Buddhist monasteries are plotting to overthrow the king"], "B",
   "He says monks \"sit around and eat\" and make people poor.",
   {"A": "He never mentions where Buddhism came from.", "C": "He argues about profit and poverty, not doctrine.", "D": "He calls them a threat to wealth, not a plot."}),
  ("G2", "Context", "The document is best understood in the context of which development?",
   ["Mongol rulers forcing Korea to adopt Tibetan Buddhism", "Japanese armies occupying the Korean peninsula", "Muslim merchants spreading Islam into East Asia", "Joseon rulers making Neo-Confucianism the official ideology of the state"], "D",
   "The early Joseon kings built their state on Neo-Confucianism.",
   {"A": "By 1424 Mongol rule was over, and he's attacking Buddhism.", "B": "No occupation is described.", "C": "Islam isn't mentioned."}),
  ("G2", "Comparison", "The role Yun Hoe plays as a Confucian adviser to the king is most similar to",
   ["Chinese scholar-officials who earned government posts through the civil service exam", "European knights who served lords in exchange for land", "Aztec nobles who collected tribute from conquered city-states", "Mali's rulers who controlled the trans-Saharan gold trade"], "A",
   "Both are Confucian scholars serving the ruler.",
   {"B": "Knights served with arms, not learning.", "C": "Tribute collectors aren't scholar-advisers.", "D": "Rulers aren't advisers."}),
  ("G3", "Claim in a source", "Which of the following best states Aquinas's argument?",
   ["Merchants may charge whatever buyers are willing to pay.", "Kings should set the price of every good sold in their markets.", "Charging more than a good is worth is morally wrong.", "Christians should not take part in trade at all."], "C",
   "Selling above a thing's worth is \"unjust and unlawful.\"",
   {"A": "That's the opposite of his argument.", "B": "He talks about fairness, not kings setting prices.", "D": "He accepts trade; he wants it fair."}),
  ("G3", "Context", "The concerns in the passage are best understood in the context of",
   ["the Protestant Reformation splitting the Catholic Church", "European colonies shipping silver back from the Americas", "the collapse of trade in Europe after the fall of Rome", "the growth of towns, trade, and a merchant class in Europe"], "D",
   "Growing trade in the High Middle Ages raised questions about fair prices.",
   {"A": "The Reformation began in 1517, centuries later.", "B": "That came after 1492.", "C": "In 1273 trade was growing, not collapsing."}),
  ("G3", "Comparison", "Aquinas's use of both the Bible and a Roman writer is most typical of",
   ["humanist writers rejecting religion in favor of classical learning", "Scholastic thinkers combining Christian faith with classical reasoning", "monks withdrawing from the world to focus on prayer", "popes claiming authority over kings and emperors"], "B",
   "Scholasticism mixed faith with classical reasoning.",
   {"A": "He uses the Bible; he doesn't reject religion.", "C": "He writes about buying and selling in the world.", "D": "Nothing about popes and kings."}),
 ]),
 "unit-02": ({
  "G4": src("Ibn Battuta in Mogadishu", "Ibn Battuta, Muslim traveler, describing Mogadishu on the Swahili Coast, 1331",
   "When a vessel reaches the port, it is met by sumbuqs, which are small boats, in each of which are a number of young men, each carrying a covered dish containing food. He presents this to one of the merchants on the ship saying \"This is my guest.\" . . . The host then sells his goods for him and buys for him, and if anyone buys anything from him at too low a price, or sells to him in the absence of his host, the sale is regarded by them as invalid. . . . [On Friday] the qadi [Islamic judge] and one of the wazirs [high-ranking ministers] brought me a set of garments. We then went to the mosque and prayed behind the [sultan's] screen."),
  "G5": src("Ganapatideva's edict to sea traders", "Ganapatideva, ruler of the Kakatiya state in southern India, edict, c. 1245",
   "By the glorious king Ganapatideva the following edict assuring safety has been granted to sea traders . . . Formerly kings used to take away by force the whole cargo (elephants, horses, gems, etc.) carried by ships . . . which were attacked by storms and wrecked ashore. But We, out of mercy, for the sake of glory and merit, hereby pledge to leave everything except the fixed duty to those who have incurred the great risk of a sea-voyage. . . . The rate of this duty is one thirtieth on all exports and imports."),
  "G6": src("Carpini on Kiev", "Giovanni da Pian del Carpine, the pope's envoy to the Mongol khan, traveling through Kiev, 1246",
   "They [the Mongols] attacked Russia, where they made great havoc, destroying cities and fortresses and slaughtering men; and they laid siege to Kiev, the capital of Russia; after they had besieged the city for a long time, they took it and put the inhabitants to death. When we were journeying through that land we came across countless skulls and bones of dead men lying about on the ground. Kiev had been a very large and thickly populated town, but now it has been reduced almost to nothing."),
 }, [
  ("G4", "Claim in a source", "The main purpose of the host system described in the passage was to",
   ["let the sultan collect taxes on every sale", "protect visiting merchants from being cheated in an unfamiliar market", "keep foreign merchants from staying in the city overnight", "give local merchants a monopoly over all imported goods"], "B",
   "The host protects the visitor from bad deals.",
   {"A": "Taxes aren't mentioned; the host guards the guest's sales.", "C": "The guest is welcomed and housed.", "D": "Unfair sales are cancelled; that protects the visitor."}),
  ("G4", "Causation", "Arrangements like the host system were needed in Indian Ocean ports mainly because",
   ["merchants traveled overland and arrived exhausted", "European navies controlled most of the shipping lanes", "monsoon winds meant merchants often had to wait months in port before sailing home", "Indian Ocean rulers banned merchants from owning ships"], "C",
   "Monsoon timing kept merchants in port for months.",
   {"A": "They arrived by sea.", "B": "In 1331 there were no European navies there.", "D": "No such ban; merchants came on their own ships."}),
  ("G4", "Context", "The presence of a qadi and a mosque in Mogadishu is best explained by",
   ["Mongol rulers spreading Islam across their empire", "Ottoman conquest of the East African coast", "Portuguese missionaries converting coastal rulers", "the spread of Islam along the Swahili Coast through trade"], "D",
   "Islam spread down the Swahili Coast with Muslim traders.",
   {"A": "The Mongols never ruled East Africa.", "B": "No Ottoman conquest there in 1331.", "C": "The Portuguese arrived after 1498, and they were Christian."}),
  ("G5", "Purpose", "Ganapatideva most likely issued this edict in order to",
   ["attract foreign merchants to his ports and earn steady tax revenue", "punish ship captains who lost their cargo in storms", "stop foreign merchants from trading in southern India", "convert visiting merchants to Hinduism"], "A",
   "A fair, fixed duty draws merchants, and their trade brings revenue.",
   {"B": "He stops seizing their cargo; that protects them.", "C": "He invites them with a low, fixed duty.", "D": "Religion isn't mentioned."}),
  ("G5", "Context", "The edict is best understood as evidence of which feature of Indian Ocean trade?",
   ["One empire controlled every major port in the Indian Ocean.", "European trading companies set the rules for Asian ports.", "Most trade goods were carried overland rather than by sea.", "Coastal rulers competed to make their ports safe and attractive for merchants."], "D",
   "Indian Ocean ports competed with each other for trade.",
   {"A": "Many separate rulers held ports.", "B": "No European companies in 1245.", "C": "The edict is about sea traders."}),
  ("G5", "Comparison", "Ganapatideva's policy is most similar to which other development from 1200 to 1450?",
   ["Aztec rulers demanding tribute from conquered city-states", "Mongol rulers protecting merchants and trade routes across Eurasia", "European lords tying peasants to the land as serfs", "The Ming emperor ending Zheng He's voyages"], "B",
   "Both rulers protected merchants to encourage trade.",
   {"A": "Tribute is taken by force; he promises not to take by force.", "C": "Serfdom is about peasants, not traders.", "D": "That pulled back from sea trade."}),
  ("G6", "Purpose", "Carpini's purpose in describing Kiev this way was most likely to",
   ["convince the pope to send missionaries to Russia", "praise the Mongols' skill at siege warfare", "warn the pope that the Mongols were a serious threat to Christian Europe", "encourage European merchants to trade with the Mongols"], "C",
   "He was reporting back to the pope about a possible threat.",
   {"A": "He describes destruction, not a mission field.", "B": "The skulls and bones aren't praise.", "D": "Nothing in it invites trade."}),
  ("G6", "Context", "The destruction of Kiev is best understood as an example of",
   ["the Mongol use of terror against cities that resisted conquest", "a plague outbreak spreading along the Silk Roads", "a civil war among Russian princes", "a peasant revolt against heavy taxes"], "A",
   "The Mongols destroyed cities that resisted them to scare others into giving up.",
   {"B": "He says the Mongols killed the people, not disease.", "C": "The attackers were Mongols.", "D": "No revolt; it was a siege."}),
  ("G6", "Comparison", "Which of the following would a historian most likely use to show a different side of Mongol rule than the one Carpini describes?",
   ["The Mongol sack of Baghdad in 1258", "The failed Mongol invasions of Japan", "Mongol protection of Silk Road trade and the movement of goods, ideas, and experts across Eurasia", "The splitting of the Mongol Empire into separate khanates"], "C",
   "The Pax Mongolica shows the side of Mongol rule that encouraged exchange.",
   {"A": "That's more destruction, the same side.", "B": "Still about war.", "D": "About decline, not a different side of their rule."}),
 ]),
 "unit-03": ({
  "G7": src("Georgiewitz on the devshirme", "Bartholomew Georgiewitz, Hungarian Christian who was held captive in the Ottoman Empire, account published in the mid-1500s",
   "Apart from the other tax burdens which the Christians had to bear under Turkish rule, from time to time their handsomest offspring were seized from them. Separating the children from their parents, the Turks would instruct them in the martial arts. These children, abducted by force, never returned to their parents. Alienated from the Christian religion, little by little they forgot faith, parents, brothers and sisters, and all their blood relatives, so that when they later encountered their parents they no longer even recognized them."),
  "G8": src("The Kangxi Emperor's Sacred Edict", "Selections from the Sacred Edict, Kangxi Emperor of the Qing dynasty, 1670",
   "1. Highly esteem filial piety and brotherly submission to give due weight to social relations; 2. Behave generously toward your family to promote harmony and peace; 4. Respect farming and the cultivation of mulberry trees to ensure sufficient clothing and food; 6. Give weight to schools and academies in order to honor the scholar; 7. Wipe out strange beliefs to elevate the correct doctrine."),
  "G9": src("English merchants on the road to Isfahan", "Richard Steel and John Crowther, English merchants, describing their journey from India to the Safavid capital of Isfahan, 1615-1616",
   "At this town [Farah, on the road into Persia], all merchants going into Persia must remain for seven, eight, or ten days; and here the king's treasurer sees all their packs weighed . . . and exacts a duty of three per cent. . . . On their way into Persia, merchants are used with much favor, lest they should make complaints to the king, who will have merchants kindly treated; but on their return into India, they are treated with extreme rigor, being searched to the very skin for money, as it is death to transport any gold or silver coin from Persia. . . . They likewise look narrowly for horses and slaves, neither of which are allowed to be taken out of the country."),
 }, [
  ("G7", "Purpose", "The Ottoman practice described in the passage was mainly intended to",
   ["create soldiers and officials whose only loyalty was to the sultan", "reduce the Christian population of the Balkans", "raise money by selling captured children abroad", "train Christian priests to serve in Ottoman lands"], "A",
   "Boys cut off from their families were loyal only to the sultan.",
   {"B": "The goal was loyal servants, not fewer Christians.", "C": "The boys were trained, not sold.", "D": "They were trained in martial arts and left Christianity."}),
  ("G7", "Sourcing", "Georgiewitz's focus on grieving parents and children losing their faith most likely reflects",
   ["his role as an Ottoman official defending the system", "his belief that the system made the Ottoman army weaker", "his goal of describing Ottoman military training in detail", "his point of view as a Christian writing for Christian readers in Europe"], "D",
   "His sympathy is with the Christian families.",
   {"A": "He was a captive, not an official, and he isn't defending it.", "B": "He says nothing about the army being weaker.", "C": "He gives one line on training; the focus is the families."}),
  ("G7", "Comparison", "The system described is most similar to which earlier development?",
   ["The Chinese civil service exam system", "Serfdom on European manors", "The Mamluk practice of training enslaved Turkish boys as soldiers and rulers", "The Aztec practice of taking captives for sacrifice"], "C",
   "Both the Mamluk and Ottoman systems turned enslaved outsiders into a military elite.",
   {"A": "Exams were open competitions, not seized boys.", "B": "Serfs farmed land; they weren't trained as an elite.", "D": "Captives were sacrificed, not trained to serve."}),
  ("G8", "Causation", "The Kangxi Emperor's promotion of these values is best explained by",
   ["the need of Manchu rulers to gain legitimacy with the Han Chinese majority", "pressure from European missionaries to reform Chinese education", "the Qing goal of replacing Confucianism with Manchu religious traditions", "a rebellion by Chinese merchants against high taxes"], "A",
   "The Manchus were a minority ruling a Han Chinese majority.",
   {"B": "These are Confucian values, not missionary ones.", "C": "The edict promotes Confucian values.", "D": "No rebellion is mentioned."}),
  ("G8", "Comparison", "The edict's command to \"wipe out strange beliefs\" is most similar to which development in another land-based empire?",
   ["The Mughal emperor Akbar welcoming scholars of many faiths to his court", "The Safavid shahs making Shia Islam the official religion and pressuring others to convert", "The Ottoman millet system allowing religious communities to run their own affairs", "The Mongol khans honoring the holidays of several religions"], "B",
   "The Safavids also enforced one official belief system.",
   {"A": "That's tolerance, the opposite.", "C": "Millets allowed other faiths.", "D": "That's tolerance too."}),
  ("G8", "Purpose", "Which of the following best describes the purpose of the edict as a whole?",
   ["To encourage merchants to expand overseas trade", "To prepare the population for war with Russia", "To build a stable, orderly society based on family duty, farming, and Confucian learning", "To weaken the power of the scholar-official class"], "C",
   "Every rule ties family, farming, or learning to social order.",
   {"A": "Trade isn't mentioned.", "B": "War isn't mentioned.", "D": "It says to honor the scholar."}),
  ("G9", "Claim in a source", "The rules described in the passage show that the Safavid state",
   ["allowed merchants to trade without any government involvement", "banned all foreign merchants from entering Persia", "relied on European trading companies to collect its taxes", "used control of trade to raise revenue and keep valuable resources inside the empire"], "D",
   "The state collected duties and blocked exports of coin, horses, and slaves.",
   {"A": "The king's treasurer weighs packs and takes a duty.", "B": "Merchants are let in, even treated with favor.", "C": "The king's treasurer collects it."}),
  ("G9", "Comparison", "The ban on taking gold and silver coin out of Persia is most similar to",
   ["European mercantilist policies aimed at keeping bullion in the home country", "the Ming dynasty requiring taxes to be paid in silver", "Mansa Musa giving away gold on his pilgrimage to Mecca", "the Spanish shipping American silver to Manila"], "A",
   "Mercantilists also tried to keep gold and silver at home.",
   {"B": "Collecting taxes in silver isn't banning its export.", "C": "Giving gold away is the opposite of keeping it.", "D": "That sends silver out."}),
  ("G9", "Sourcing", "The authors most likely included these details because their intended audience was",
   ["Safavid officials who needed instructions for collecting taxes", "other English merchants who would need to know the rules before traveling", "Mughal rulers planning to invade Persia", "Christian missionaries hoping to convert the shah"], "B",
   "These are practical warnings meant for other traders.",
   {"A": "Officials already knew their own rules.", "C": "Nothing military in it.", "D": "Nothing about religion."}),
 ]),
 "unit-04": ({
  "G10": src("Muslim merchants of Calicut", "Muslim merchants of Calicut advising the Hindu ruler of Calicut, 1500, as recorded by Portuguese historian Fernão Lopes de Castanheda, 1551",
   "Your Majesty: we are astonished that you should lower yourself by receiving these Portuguese enemies into your kingdom, who seem to be pirates rather than merchants. We, your Muslim subjects, have always been loyal to you and have brought valuable foreign merchandise to this country and have exported its native products to increase your revenue greatly. . . . The true intent of the Portuguese in coming into these seas is to take possession of your city, and not to trade for spices as they pretend. The place you have given them for a trading post, they will convert into a fort, from where they will make war on you when you least expect it."),
  "G11": src("Wang Xijue's report on silver", "Wang Xijue, Ming dynasty court official, report to the emperor, 1593",
   "The venerable elders of my home district explain that the reason grain is cheap despite poor harvests in recent years is due entirely to the scarcity of silver coin. The national government requires silver for taxes but disburses little silver in its expenditures. As the price of grain falls, tillers of the soil receive lower returns on their labors, and thus less land is put into cultivation."),
  "G12": src("Las Casas on Hispaniola", "Bartolomé de Las Casas, Spanish priest, account of the treatment of Native peoples on Hispaniola, 1542",
   "[The Spaniards] grew more conceited every day and after a while refused to walk any distance. . . . [They] rode the backs of Indians . . . or were carried on hammocks by Indians running in relays. . . . They [the Indians] suffered and died in the mines and other labors in desperate silence, knowing not a soul in the world to whom they could turn for help. . . . From 1494 to 1508, over three million people had perished from war, slavery, and the mines. Who in future generations will believe this? I myself writing it as a knowledgeable eyewitness can hardly believe it."),
 }, [
  ("G10", "Claim in a source", "The merchants' central argument is that",
   ["the ruler should convert to Islam", "the ruler should ban all foreign merchants from Calicut", "Portuguese goods are of poor quality", "the Portuguese are using trade as a cover for conquest"], "D",
   "\"Take possession of your city, and not to trade.\"",
   {"A": "They don't ask him to convert.", "B": "They are foreign trade's carriers themselves; they object only to the Portuguese.", "C": "They never discuss goods' quality."}),
  ("G10", "Context", "The Portuguese arrival in Calicut is best understood in the context of",
   ["European efforts to find a sea route to Asia and avoid Venetian and Muslim middlemen in the spice trade", "the Ottoman Empire sending fleets to protect Indian Ocean ports", "European settlers looking for land to farm in South Asia", "the Mughal Empire inviting Europeans to help build its navy"], "A",
   "Portugal wanted direct access to the spice trade.",
   {"B": "The Portuguese aren't Ottoman.", "C": "Portugal wanted trade, not farmland, in Asia.", "D": "The Mughal Empire didn't exist yet in 1500."}),
  ("G10", "Effect", "The merchants' warning about forts turned out to be accurate because the Portuguese later",
   ["converted most rulers on the Indian coast to Christianity", "built fortified trading posts and forced Asian ships to buy passes to trade", "conquered the interior of India and ruled it directly", "withdrew from the Indian Ocean after a few years"], "B",
   "The Portuguese built a trading-post empire and made Asian ships buy passes called cartazes.",
   {"A": "Most coastal rulers didn't convert.", "C": "They held coastal posts, not the interior.", "D": "They stayed for centuries."}),
  ("G11", "Claim in a source", "According to Wang Xijue, farmers are struggling because",
   ["the government seized their land for military use", "foreign merchants are flooding China with cheap grain", "the government collects taxes in silver but puts little silver back into the economy", "poor harvests have driven grain prices too high for anyone to buy"], "C",
   "Silver is collected in taxes but rarely spent, so grain prices fall.",
   {"A": "No land is seized.", "B": "He blames scarce silver, not imports.", "D": "He says grain is cheap, not too dear."}),
  ("G11", "Context", "The situation in the passage is best understood in the context of",
   ["China's demand for silver, which pulled in silver from Japan and the Americas", "the Ming dynasty banning the use of silver as money", "European banks lending money to Chinese farmers", "the decline of Silk Road trade after the Mongol Empire fell"], "A",
   "Ming China became a \"silver sink\" for the world.",
   {"B": "The government required silver for taxes.", "C": "No European banks in the passage.", "D": "The problem is silver, not the Silk Roads."}),
  ("G11", "Effect", "Which of the following was a direct result of China's demand for silver in the late 1500s?",
   ["The Ming dynasty conquered the Philippines.", "Chinese merchants moved their trade to the Atlantic Ocean.", "The Portuguese stopped trading with China.", "Spanish galleons carried American silver across the Pacific to Manila to trade for Chinese goods."], "D",
   "The Manila galleons linked American silver to China.",
   {"A": "The Philippines were Spanish.", "B": "Chinese merchants traded in Asia.", "C": "They kept trading."}),
  ("G12", "Purpose", "Las Casas most likely wrote this account in order to",
   ["convince Spanish authorities to reform how Native peoples were treated", "encourage more Spaniards to settle in the Caribbean", "praise the success of Spanish mining in the Americas", "justify the use of forced labor in the colonies"], "A",
   "He is an eyewitness pleading for reform.",
   {"B": "He condemns the settlers.", "C": "He describes deaths in the mines.", "D": "He condemns forced labor."}),
  ("G12", "Causation", "Las Casas blames war, slavery, and the mines. Historians would add which factor as the biggest cause of the Native population collapse?",
   ["Famine caused by a change in climate", "Epidemic diseases such as smallpox brought from Europe", "Wars between rival Native groups", "Mass migration of Native peoples to North America"], "B",
   "Disease killed far more people than war or forced labor.",
   {"A": "Not the main cause in your notes.", "C": "Not the main cause; disease was.", "D": "No mass migration happened."}),
  ("G12", "Effect", "The decline of Native workers in the Caribbean most directly led to",
   ["the end of plantation agriculture in the Americas", "Spain abandoning its American colonies", "the growth of the Atlantic slave trade to supply enslaved African labor", "Spain switching to paid wage labor in its colonies"], "C",
   "Enslaved Africans replaced Native laborers.",
   {"A": "Plantations grew.", "B": "Spain kept its colonies.", "D": "Forced labor continued and grew."}),
 ]),
}


def main():
    n = 0
    for unit, (sources, items) in G.items():
        qs = []
        for i, (s, skill, stem, opts, ans, key, whys) in enumerate(items):
            a = "ABCD".index(ans)
            assert set(whys) == set("ABCD") - {ans}, (unit, i)
            qs.append({"id": "G%d" % (n + i + 1), "type": "mcq", "skill": skill, "topic": "Midterm guide", "stem": stem, "options": opts,
                       "ans": a, "exp": "Key: " + key, "why": [whys.get(L, "") for L in "ABCD"], "src": s})
        n += len(items)
        p = os.path.join(ROOT, unit, "practice.json")
        raw = open(p).read(); d = json.loads(raw)
        sec = {"name": NAME, "mode": "practice", "tips": TIPS, "sources": sources, "questions": qs}
        names = [x["name"] for x in d["sections"]]
        if NAME in names: d["sections"][names.index(NAME)] = sec
        else: d["sections"].insert(0, sec)
        ind = 1 if raw.startswith('{\n "') else 2
        open(p, "w").write(json.dumps(d, indent=ind, ensure_ascii=False) + "\n")
    print("guide questions:", n)


main()
