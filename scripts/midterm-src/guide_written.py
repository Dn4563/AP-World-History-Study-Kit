"""The written questions from the teacher's "AP World Midterm Study Guide Units 1-4" (Drive: AP World History/Midterm 2026):
3 short-answer practice questions (no source) and the 4 essay prompts, two of which will be on the midterm (students write
one). The prompts are the guide's own words; the model answers are ours, written only from the kit's cards for each unit.
Essays use the same six rubric boxes as scripts/saq-src/laqs.py. Checklists live in scripts/saq-src/checks.py.
Short answers and essays get "kind": "guide" (the mock's no-source SAQ is one of the 3 guide SAQs: "saqKinds": ["src", "guide"]). Essays, so the mock midterm draws two of these four ("laqKinds": ["guide", "guide"] in course.json).
Run: python3 scripts/midterm-src/guide_written.py && python3 scripts/saq-src/apply.py"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")
SAQ_NAME = "Midterm guide short answers"
LEQ_NAME = "Midterm essay prompts"

# Same six boxes as laqs.py (copied, so this script doesn't rewrite the unit LAQs when it runs).
POINTS = [
 ("A", "Thesis", "Thesis (1 point)", "One or two sentences: your claim, and the reasons you'll argue.",
  "You make a claim that answers the prompt and can be defended, and it sets up your reasons (not just restating the prompt)."),
 ("B", "Context", "Contextualization (1 point)", "Two or three sentences on the bigger picture before or around this period.",
  "You describe a broader development before or during the period and connect it to the prompt."),
 ("C", "Evidence 1", "Evidence (1 point)", "A specific example (a person, place, policy or date) and how it supports your thesis.",
  "You give a specific, accurate example relevant to the prompt (together with D, two examples earn the first evidence point)."),
 ("D", "Evidence 2", "Evidence supporting an argument (1 point)", "A second specific example, and how it supports your thesis.",
  "You give a second specific example and explain how your examples support your argument."),
 ("E", "Reasoning", "Historical reasoning (1 point)", "Tie it together with causation, comparison, or continuity and change.",
  "You use causation, comparison, or continuity and change to frame your argument, not just list facts."),
 ("F", "Complexity", "Complexity (1 point)", "Show the other side or a limit, and how your argument handles it.",
  "You show complex understanding: both sides, a similarity and a difference, more than one cause, or a link to another period."),
]

SAQ_TIPS = ["These are the three short-answer practice questions from your teacher's midterm study guide. On the midterm you get two SAQs: one with a primary source and one with no source, like these.",
            "Short answers are graded 2 points per part. Answer in complete sentences and use a specific historical example in every part.",
            "Use TEA for every part: Topic sentence (answer directly), Evidence (a specific person, place, term or date), Analysis (\"because,\" \"which led to,\" \"this allowed\").",
            "About 15 minutes per SAQ."]
LEQ_TIPS = ["Two of these four prompts will be on the midterm, and you will write on one (your teacher's study guide). The mock midterm gives you two of them.",
            "For each prompt, plan a thesis, a sentence or two of context, and at least two specific pieces of evidence. About 40 minutes, including planning.",
            "Here each rubric point has its own box so you can check them one at a time; on the test it's one essay.",
            "\"Evaluate the extent\" means take a side on how much (greatly, largely, only partly) and say why, then show the limit (\"However…\")."]

# (unit, id, lead, [(k, prompt, skill, model, earns, weak)])
SAQS = [
 ("unit-01", "GSAQ1", "Answer parts A, B, and C. (Midterm study guide, short answer practice 1.)", [
  ("A", "Identify ONE way rulers in Afro-Eurasia used religion to strengthen their power in the period circa 1200-1450.", "Identifying",
   "Mansa Musa of Mali used Islam to strengthen his power. His famous pilgrimage to Mecca showed his wealth and tied Mali to the wider Muslim world, which raised his standing with Muslim merchants and scholars.",
   "You name a specific ruler or state and the religion it used.", "\"Rulers used religion.\" Name the ruler and the religion."),
  ("B", "Explain ONE way the Song dynasty used Confucianism or the civil service examination system to govern China in the period circa 1200-1450.", "Explaining",
   "The Song chose government officials through the civil service exam, a test on Confucian learning. Because officials won their posts by merit instead of birth, they owed their careers to the emperor, which made the bureaucracy loyal and let the Song govern a huge territory.",
   "You name the exam or Confucian learning and explain how it helped the Song govern.", "\"They had exams.\" Explain how the exam helped them rule."),
  ("C", "Explain ONE similarity OR ONE difference in how two states in Africa or the Americas gained or kept power in the period circa 1200-1450.", "Comparison",
   "One difference is how the Aztecs and Inca collected from their subjects. The Aztecs made conquered provinces pay tribute in crops, goods and sacrificial victims, while the Inca made subjects give labor under the mita system, such as building roads, so the Inca held their empire together with work and roads instead of tribute.",
   "You name two states and a specific similarity or difference, and explain it.", "Describing one state only. Compare two."),
 ]),
 ("unit-03", "GSAQ2", "Answer parts A, B, and C. (Midterm study guide, short answer practice 2.)", [
  ("A", "Identify ONE way gunpowder weapons helped a land-based empire expand in the period circa 1450-1750.", "Identifying",
   "Ottoman cannons helped the empire expand. In 1453 Sultan Mehmed II used giant cannons to break the walls of Constantinople, ending the Byzantine Empire and giving the Ottomans control of the Bosporus Strait.",
   "You name a specific empire and how gunpowder weapons helped it take land.", "\"Guns helped.\" Name the empire and the battle or conquest."),
  ("B", "Explain ONE way a land-based empire collected revenue to pay for its expansion in the period circa 1450-1750.", "Explaining",
   "The Mughal Empire collected land revenue through zamindars, local tax collectors who kept part of what they gathered. This system brought steady revenue to the emperor, which paid for the armies and officials that let the empire expand and hold northern India.",
   "You name a specific revenue system (zamindars, tax farming, tribute) and explain how it paid for expansion.", "\"They taxed people.\" Name the system and how it worked."),
  ("C", "Explain ONE way the rulers of a land-based empire dealt with religious or ethnic diversity among their subjects in the period circa 1450-1750.", "Explaining",
   "The Ottomans used the millet system, which let Jewish and Christian communities run their own religious affairs in exchange for a tax. This allowed the sultans to rule many faiths peacefully and kept tax money flowing, so diversity strengthened the empire instead of dividing it.",
   "You name a specific policy (millets, Akbar's tolerance, the jizya, the queue) and explain its purpose or effect.", "\"They were tolerant.\" Name the policy and explain why."),
 ]),
 ("unit-04", "GSAQ3", "Answer parts A, B, and C. (Midterm study guide, short answer practice 3.)", [
  ("A", "Identify ONE technology that made European maritime exploration possible in the period circa 1450-1750.", "Identifying",
   "The magnetic compass made European maritime exploration possible. It came to Europe from China and let sailors hold a steady course on the open ocean.",
   "You name a specific technology (compass, astrolabe, lateen sail, caravel, sternpost rudder).", "\"Better ships.\" Name the technology."),
  ("B", "Explain ONE way the Columbian Exchange affected the population of the Americas in the period circa 1450-1750.", "Explaining",
   "The Columbian Exchange brought Eastern Hemisphere diseases such as smallpox and measles to the Americas. Because Indigenous people had no immunity, these diseases killed huge numbers of them, which caused a population collapse and weakened resistance to colonization.",
   "You name disease (smallpox, measles, malaria) or another transfer and explain its effect on the population.", "\"Many people died.\" Name the cause and explain."),
  ("C", "Explain ONE way European demand for labor in the Americas affected societies in Africa in the period circa 1450-1750.", "Explaining",
   "As plantations in the Americas grew, European demand for enslaved workers led to the forced export of millions of Africans. This caused population losses and changed gender balance and family structure in Africa, while states such as the Asante gained power by taking part in the trade.",
   "You name a specific effect on Africa (population loss, gender and family change, the Asante or Kongo gaining power) and explain it.", "Describing the Americas only. Explain the effect on Africa."),
 ]),
]

# (unit, id, prompt, [A..F models])
LEQS = [
 ("unit-02", "LEQ-G1", "In the period circa 1200 to 1450, the expansion of empires such as the Mongol Empire facilitated trade and communication across Eurasia. Develop an argument that evaluates the extent to which Mongol expansion affected the peoples of Eurasia during this period.", [
  "Mongol expansion affected the peoples of Eurasia to a great extent, because the Pax Mongolica connected trade routes and spread ideas across the continent. However, the Mongols also destroyed cities such as Baghdad and Kiev and helped spread the Black Death.",
  "Before 1200, the Silk Roads already carried luxury goods such as silk and porcelain, and merchants used tools such as caravanserai and paper money. The Mongols conquered the lands along these routes and brought much of Eurasia under one authority for the first time.",
  "During the Pax Mongolica, the Mongols protected merchants and punished banditry on the roads. Safer routes led more merchants to cross Eurasia, and the yam relay system carried messages across the empire.",
  "Ideas and knowledge moved along these routes. Greek and Islamic medical knowledge and Hindu-Arabic numerals reached Europe through Mongol-era contact, and visitors such as Marco Polo wrote about the court of Kublai Khan for European readers.",
  "These were effects of Mongol rule: because the khans connected the routes and tolerated many religions, goods and ideas moved farther and faster than before, which led to a more connected Eurasia.",
  "However, Mongol expansion also brought destruction. The Golden Horde destroyed Kiev in 1240, Hulegu destroyed Baghdad in 1258, and the same trade routes carried the Black Death, so the Mongols affected Eurasia's peoples through both connection and devastation.",
 ]),
 ("unit-02", "LEQ-G2", "During the period 1200-1450, the Silk Road trade networks and the trans-Saharan trade networks facilitated a flourishing trade in luxury goods across Afro-Eurasia. Develop an argument that evaluates the extent to which new transportation technologies or commercial practices affected the Silk Road trade networks compared to the trans-Saharan trade networks in this period.", [
  "New transportation technologies and commercial practices affected both networks to a large extent, because the camel saddle and caravans carried more goods farther. However, commercial practices such as paper money and banking changed the Silk Roads more, while the trans-Saharan trade relied mainly on camels and caravans.",
  "Both networks were old by 1200: the Silk Roads linked China and the Mediterranean, and trans-Saharan routes linked West Africa to North Africa. What changed after 1200 was the volume of trade, as states such as the Mongols and Mali protected the routes.",
  "On the Silk Roads, caravanserai gave merchants roadside shelter, and China's flying cash and Europe's bills of exchange let merchants pay without carrying heavy coins. These practices lowered the cost and risk of long journeys, so more luxury goods such as silk and porcelain moved west.",
  "In the trans-Saharan trade, the camel saddle let camels carry far heavier loads across the desert, and merchants traveled in large caravans for safety. This allowed gold from West Africa and salt from the Sahara to move in greater amounts, which made Mali rich.",
  "In comparison, both networks depended on improved existing technologies rather than new inventions, but geography shaped them differently: the Silk Roads crossed many states and needed credit and inns, while the desert route depended most on the camel.",
  "However, technology was not the only cause. Political stability mattered just as much: the Pax Mongolica made the Silk Roads safer, and Mali's rulers protected the trans-Saharan routes, so states as well as technologies made the trade flourish.",
 ]),
 ("unit-03", "LEQ-G3", "In the period circa 1450 to 1750, rulers of land-based empires, such as the Mughal, the Ottoman, and the Safavid empires, used a variety of religious, political, and economic methods to legitimize and consolidate their power. Develop an argument that evaluates the extent to which a land-based empire successfully consolidated or expanded its power during this period.", [
  "The Ottoman Empire successfully expanded and consolidated its power to a great extent, because it used gunpowder weapons, a loyal slave-soldier elite and religious authority. However, by the 1600s its expansion slowed, and its power began to weaken.",
  "After the Mongol Empire broke apart, new Turkic empires filled the gap across Southwest Asia, using gunpowder weapons that had spread from China. The Ottomans, Safavids and Mughals each conquered large territories with many different peoples.",
  "The Ottomans expanded with gunpowder: in 1453 Mehmed II used giant cannons to break the walls of Constantinople, and Suleiman the Magnificent later took most of Hungary at Mohács in 1526. These conquests gave the empire control of key trade routes.",
  "To consolidate power, the Ottomans used the devshirme, taking Christian boys and training them as Janissaries and officials loyal only to the sultan, and the millet system, which let religious communities run their own affairs in exchange for a tax. These methods kept a diverse empire loyal and paying.",
  "In comparison with the Safavids, who forced Shi'a Islam on their subjects and fought constant wars with their Sunni neighbors, the Ottomans held together more peoples because their methods tolerated diversity, which led to a longer and larger empire.",
  "However, Ottoman success had limits. The siege of Vienna failed, and after about 1600 the Islamic gunpowder empires began to weaken while European states grew stronger at sea, so the Ottomans consolidated their power but could not keep expanding.",
 ]),
 ("unit-04", "LEQ-G4", "Beginning in the late 1400s, European states sent ships into the Indian Ocean. Develop an argument that evaluates the extent to which European involvement changed Indian Ocean trade in the period 1450-1750.", [
  "European involvement changed Indian Ocean trade only to a limited extent, because Asian merchants and intra-Asian trade remained dominant. However, Europeans did change the trade by building fortified trading posts, forcing ships to buy passes, and creating chartered companies such as the Dutch East India Company.",
  "Before the Europeans arrived, the Indian Ocean was already a busy network in which Swahili, Arab, Gujarati and Javanese merchants used the monsoon winds to trade spices, textiles and porcelain. European states wanted direct access to this trade to avoid paying overland middlemen and Ottoman taxes.",
  "Portugal changed the trade by force: after da Gama reached India in 1498, the Portuguese built fortified trading posts and made Asian ships buy passes called cartazes, so they could tax and control some of the trade at key points.",
  "Later, the Dutch East India Company, founded in 1602, used its charter and its cheap fluyt ships to take over much of the spice trade of Southeast Asia, which shows that European companies did gain control over certain goods.",
  "This is a story of continuity and change: Europeans added new forts, passes and companies, but the older network of Asian merchants and regional markets continued, because Europeans had to work within existing systems rather than replace them.",
  "However, the extent of change depended on the place and the time. European power was strongest at a few ports and in the spice trade, while Asian merchants such as the Gujaratis and Omanis kept carrying most goods, and Ming China and Tokugawa Japan limited European access altogether.",
 ]),
]


def tea(model):
    sents = [x.strip() + "." for x in model.rstrip(".").split(". ")]
    return sents if len(sents) == 3 else [sents[0], " ".join(sents[1:-1]) or sents[0], sents[-1]]


def put(unit, name, sec):
    p = os.path.join(ROOT, unit, "practice.json")
    raw = open(p).read(); d = json.loads(raw)
    names = [x["name"] for x in d["sections"]]
    if name in names: d["sections"][names.index(name)] = sec
    else: d["sections"].append(sec)
    ind = 1 if raw.startswith('{\n "') else 2
    open(p, "w").write(json.dumps(d, indent=ind, ensure_ascii=False) + "\n")


def main():
    for unit, qid, lead, parts in SAQS:
        q = {"id": qid, "type": "saq", "kind": "guide", "lead": lead, "parts": [
            {"k": k, "prompt": pr, "skill": sk, "model": m, "tea": tea(m), "earns": e, "weak": w} for k, pr, sk, m, e, w in parts]}
        put(unit, SAQ_NAME, {"name": SAQ_NAME, "mode": "practice", "tips": SAQ_TIPS, "questions": [q]})
    by = {}
    for unit, qid, prompt, models in LEQS:
        assert len(models) == 6
        by.setdefault(unit, []).append({"id": qid, "type": "saq", "laq": True, "kind": "guide", "label": "Long essay (LEQ)",
            "title": "Midterm essay prompt " + qid[-1], "lead": prompt, "parts": [
            {"k": k, "prompt": label, "skill": skill, "ph": ph, "model": m, "earns": earns} for (k, label, skill, ph, earns), m in zip(POINTS, models)]})
    for unit, qs in by.items():
        put(unit, LEQ_NAME, {"name": LEQ_NAME, "mode": "practice", "tips": LEQ_TIPS, "questions": qs})
    print("guide SAQs", len(SAQS), "essays", len(LEQS))


main()
