"""AP World Unit 1: guide, practice (MCQ set, SAQs, mock), watch notes and trees.
Built from the same Drive sources as u1_cards.py (Unit 1 Study Guide and Cheat Sheet). Passages are practice passages
written for the kit and labeled so; SAQ checklists live in scripts/saq-src/checks.py (run apply.py after this).
Run: python3 scripts/unit-src/u1_rest.py"""
import json, os, sys, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content/unit-01")
LAB = "Practice passage written from your class materials (study guide and cheat sheet); not a real quotation."
def ps(title, attr, *paras): return {"title": title, "attr": attr, "label": LAB, "paras": list(paras)}

GUIDE = {
 "flows": [
  {"id": "FC1", "title": "Why Song China grew", "deck": 1, "steps": ["Irrigation, manure, heavy plows", "More food", "More people", "Grand Canal and trade grow", "Richer, more commercial economy"]},
  {"id": "FC2", "title": "How a Song official rose", "deck": 1, "steps": ["Years of Confucian study", "Civil service exam", "Office in the bureaucracy", "Status for the family (scholar-gentry)"]},
  {"id": "FC3", "title": "From Abbasids to three empires", "deck": 3, "steps": ["Abbasid Caliphate declines", "Seljuk Turks and Mamluks hold power", "Mongols take over", "Ottoman, Safavid and Mughal empires (Unit 3)"]},
  {"id": "FC4", "title": "Why the Aztecs fell", "deck": 5, "steps": ["Tribute and sacrifice demanded from provinces", "Resentment and rebellion", "Spanish disease and violence", "Empire collapses"]},
  {"id": "FC5", "title": "Feudal ties", "deck": 7, "steps": ["King grants land to lords", "Lords give land to knights for service", "Serfs farm the manor", "Lord protects the manor"]},
 ],
 "tables": [
  {"title": "How the Americas were ruled", "deck": 5, "rows": [["", "Maya", "Aztec", "Inca"], ["Government", "City-states, no center", "Emperor, central government", "Four provinces with governors"], ["Control", "Kings claim divine descent", "Tribute from provinces", "Mita labor, roads"], ["Records", "Glyphs, zero", "Ideographs", "Quipu"], ["Farming", "Rely on city-state trade", "Chinampas", "Terraces"], ["Decline", "Trade, famine, deforestation, war", "Rebellion, Spanish", "Civil war, Spanish"]]},
  {"title": "China's neighbors", "deck": 2, "rows": [["", "Borrowed from China", "Kept or changed"], ["Japan", "Buddhism, Confucianism, printing, court style", "Shinto, Tale of Genji, shogun and feudal lords"], ["Korea", "Central government, Confucian and Buddhist beliefs, writing", "Own alphabet (1400s), strong nobles"], ["Vietnam", "Writing, architecture", "Least sinified; rebelled; women more independent"]]},
  {"title": "Africa's regions", "deck": 6, "rows": [["Region", "Land", "Trade"], ["North", "Desert", "Camels, caravanserai, trans-Saharan routes"], ["West", "Grasslands", "Gold, ivory, salt (Ghana, Mali)"], ["East", "Coast", "Indian Ocean; gold and enslaved people; Swahili"], ["Central", "Rainforest", ""]]},
 ],
 "cheat": [
  {"title": "Unit 1 in one sentence", "kind": "list", "items": ["Between about 1200 and 1450, states in every region used religion, trade and new ways of governing to hold power: Song China's bureaucracy, Muslim learning and tolerance, Hindu and Buddhist kingdoms, American theocracies, African trading kingdoms and European feudalism."]},
  {"title": "Ways states kept power", "kind": "list", "items": ["Song: exams and a trained bureaucracy.", "Aztec: tribute. Inca: mita labor and roads.", "Maya kings and European monarchs: claims to divine backing.", "Europe and Japan: feudal lords and land."]},
  {"title": "Religion and region", "kind": "table", "rows": [["Region", "Main beliefs"], ["China", "Neo-Confucianism, Buddhism, Daoism"], ["Japan", "Shinto, Buddhism"], ["South Asia", "Hinduism, Buddhism, Islam"], ["Southeast Asia", "Hinduism, Buddhism, later Islam"], ["Africa", "Animism, Islam, Christianity"], ["Europe", "Catholic West, Orthodox East"]]},
  {"title": "Easy to mix up", "kind": "list", "items": ["Tribute (Aztec: goods) vs. mita (Inca: labor).", "Srivijaya and Majapahit (sea) vs. Khmer (land).", "Delhi Sultanate (Muslim, north India) vs. Chola and Vijayanagara (south, more stable)."]},
 ],
}

SRC = {
 "S1": ps("A Song family's hopes", "Practice passage in the voice of a Song Dynasty father writing to his son.",
   "You must study the classics every day, as your grandfather did. Our family farms its own small fields, and we have no lord to speak for us. But the examinations do not ask whose son you are; they ask what you know. If you pass, you will wear the robes of an official, and our name will be honored in the village.",
   "Do not envy the merchant's son with his silks. Wealth can be lost in one bad voyage, but learning stays with a man. Honor your mother and me by your effort, and one day you will serve the emperor."),
 "S2": ps("A traveler in Córdoba", "Practice passage in the voice of a visiting scholar in al-Andalus.",
   "In this city the library holds more books than I could read in ten lifetimes: works of the ancient Greeks, translated into Arabic, beside new books of medicine and mathematics. Muslim, Jewish and Christian scholars sit at the same tables.",
   "The Jews and Christians here keep their own houses of worship. They pay a tax that Muslims do not pay, and in return the ruler protects them."),
 "S3": ps("An Inca official's report", "Practice passage in the voice of an Inca provincial official.",
   "This year our province sent its share of men to labor on the road through the mountain pass, as every province must. The bridge over the river has been rebuilt, and the emperor's soldiers can now cross in a single day.",
   "The keepers of the knotted cords have recorded every household and every worker, so that no family gives more than its share and none gives less."),
 "S4": ps("A manor in a hard year", "Practice passage in the voice of a steward on a European manor.",
   "The serfs have planted the three fields in turn, as is the custom, leaving one to rest. Yet the cold came early this year and the harvest was thin. Some families have fled to the town, where the burghers pay for labor, and the lord fears there will be too few hands for the spring plowing."),
 "S5": ps("A griot's song", "Practice passage in the style of a West African griot's praise song.",
   "Listen, for I keep the words of the fathers. Before the merchants came with their camels and their salt, before the gold road reached the north, our people were families under their elders. From those families grew a kingdom, and from that kingdom a king whose gold was known across the desert."),
}

# (section, src, skill, topic, stem, right, [(wrong, why)] * 3, explanation)
MCQ = [
 ("A", "S1", "Claim in a source", "Song China", "Which claim does the father make about the examinations?",
  "They judge knowledge, not family", [("They are open only to sons of officials", "He says the exams do not ask whose son you are."), ("They mostly reward a family's wealth", "He contrasts learning with wealth."), ("They test skill in trade and sailing", "He tells his son to study the classics.")],
  "\"The examinations do not ask whose son you are; they ask what you know.\""),
 ("A", "S1", "Context", "Song China", "The father's hopes are best explained by which feature of Song China?",
  "Even peasants could sit the exam", [("Only noble families could hold office", "The passage shows a farming family hoping for office."), ("Merchants ranked above scholars", "The father ranks learning above wealth."), ("The Mongols chose all officials", "The Song chose officials by exam.")],
  "Song exams were open to peasants, which allowed some social mobility."),
 ("A", "S1", "Values", "Song China", "\"Honor your mother and me by your effort\" most directly reflects:",
  "Filial piety", [("Divine right", "That is about kings."), ("Bhakti devotion", "A Hindu movement."), ("Feudal loyalty to a lord", "He mentions no lord to serve.")],
  "Duty to parents is filial piety, a Neo-Confucian value."),
 ("A", "S2", "Claim in a source", "Dar al-Islam", "Which development does the first paragraph best illustrate?",
  "Muslim scholars preserving Greek works", [("The spread of woodblock printing to Spain", "The passage is about translated books, not printing."), ("The Crusades ending learning in Spain", "Learning is thriving."), ("The caste system in al-Andalus", "Not related.")],
  "Greek works translated into Arabic sat in Córdoba's library."),
 ("A", "S2", "Causation", "Dar al-Islam", "The arrangement in the second paragraph is best explained by:",
  "Muslim rule over protected peoples", [("Feudal ties between lords and vassals", "It is a tax for protection, not land for service."), ("A Christian king ruling al-Andalus", "Al-Andalus was Muslim-ruled."), ("The tributary system of China", "Different region and system.")],
  "Jews and Christians kept their faith by paying a tax."),
 ("A", "S2", "Comparison", "Dar al-Islam", "Compared with medieval Europe, the treatment of Jews in the passage is:",
  "More tolerant", [("More hostile", "The passage shows protection."), ("The same as in Europe", "Europe saw antisemitism."), ("Ruled by caste", "Not related.")],
  "Muslim states treated Jews as protected people; Europe saw antisemitism."),
 ("A", "S3", "Claim in a source", "The Americas", "The road work described in the first paragraph is an example of:",
  "The mita system", [("The Aztec tribute system", "The province gives labor, not goods."), ("Manorialism", "That is a European estate system."), ("The tributary system", "That is China's system.")],
  "Provinces sending workers for public projects is the mita."),
 ("A", "S3", "Purpose", "The Americas", "Why did the Inca need the \"knotted cords\" in the second paragraph?",
  "To keep records of people and labor", [("To write religious poetry and stories", "They recorded households and workers."), ("To trade with China", "No contact."), ("To replace the road network", "They tracked labor for the roads.")],
  "Quipu kept number records without a written alphabet."),
 ("A", "S3", "Comparison", "The Americas", "The passage best supports which comparison?",
  "Inca rule was more centralized than Maya rule", [("The Maya had a stronger central government than the Inca", "The Maya were separate city-states."), ("Both relied on tribute in goods", "The Inca used labor."), ("Neither built roads", "The Inca built roads.")],
  "Provinces, governors, roads and records show a strong center."),
 ("A", "", "Comparison", "Africa", "Which was a similarity between Mali and Song China in this period?",
  "Both grew rich from trade", [("Both chose officials by Confucian exams", "Only China did."), ("Both were feudal states with serfs", "That describes Europe."), ("Both practiced foot binding", "Only China.")],
  "Mali's trans-Saharan trade and Song exports both brought wealth."),
 # ----- Mock -----
 ("M", "S4", "Claim in a source", "Europe", "The farming method in the passage is the:",
  "Three-field system", [("Chinampa floating garden system", "That is Aztec."), ("Terrace farming", "That is Inca."), ("Mita labor system", "That is Inca labor.")],
  "Rotating three fields, leaving one to rest."),
 ("M", "S4", "Causation", "Europe", "Which development best explains the thin harvest?",
  "The Little Ice Age", [("The Great Schism in the Church", "A religious split."), ("The Crusades", "Not about weather."), ("Magna Carta", "A political document.")],
  "Colder temperatures cut harvests."),
 ("M", "S4", "Effect", "Europe", "Serfs leaving for towns where burghers paid for labor most likely:",
  "Weakened the manor system", [("Strengthened the lord's control", "Fewer serfs weakens the lord."), ("Ended trade in the towns", "Towns grew."), ("Restored the Abbasid Caliphate", "Not related.")],
  "Losing labor undermined manorialism and feudalism."),
 ("M", "S5", "Sourcing", "Africa", "The griot's song is best used as evidence that West African history was:",
  "Passed on orally", [("Recorded in Chinese characters", "Not West African."), ("Written on quipu strings", "That is Inca."), ("Kept only in Arabic books", "The song is oral history.")],
  "Griots kept history by memory and song."),
 ("M", "S5", "Continuity and change", "Africa", "The song describes a change from:",
  "Kin-based families to a kingdom", [("A kingdom to scattered city-states", "It is the reverse."), ("Islam to animism", "Not described."), ("Sea trade to farming", "Not described.")],
  "Kin-based networks grew into larger kingdoms."),
 ("M", "S5", "Context", "Africa", "The \"gold road\" to the north refers to:",
  "Trans-Saharan trade routes", [("The Silk Roads across Central Asia", "That is in Asia."), ("The Inca road network", "Wrong continent."), ("The Grand Canal", "That is in China.")],
  "Camel caravans carried gold north across the Sahara."),
 ("M", "", "Comparison", "South Asia", "Which is the BEST comparison of Srivijaya and the Khmer Empire?",
  "One was sea-based, the other land-based", [("Both were Muslim sultanates in India", "Both were in Southeast Asia, not Muslim."), ("Both ruled through China's civil service exam", "That is China."), ("Both were feudal European states", "Wrong region.")],
  "Srivijaya ruled the sea; the Khmer were a land empire."),
 ("M", "", "Causation", "South Asia", "Why did many people in India convert to Islam?",
  "To escape low caste status", [("To take China's civil service exam", "Not relevant."), ("Because Islam required a caste", "Islam had no caste."), ("To join the Rajput nobles", "Not the reason given.")],
  "Islam offered a way out of the rigid caste system."),
 ("M", "", "Continuity and change", "East Asia", "Which is the best example of continuity in Japan?",
  "Shinto beliefs lasting beside Buddhism", [("Adopting Confucian ideas from Song China", "That is change."), ("Learning woodblock printing", "That is change."), ("The rise of the shogun", "That is change.")],
  "Shinto continued even as Japan borrowed from China."),
 ("M", "", "Causation", "Dar al-Islam", "Which factor best explains why Islam spread into South and Southeast Asia?",
  "Trade carried by Muslim merchants", [("Forced conversion by Abbasid armies", "Conversion was rarely forced."), ("The civil service exam", "That is China."), ("Inca roads", "Wrong continent.")],
  "Respected Muslim merchants carried their faith along trade routes."),
]

SAQ = [
 {"id": "SAQ1", "type": "saq", "src": "S1", "lead": "Using the passage, answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Identify one way the father believes his son can improve the family's status.", "skill": "Identifying a claim from a source",
   "model": "The father believes his son can improve the family's status by passing the civil service examinations. He says the exams ask what you know, not whose son you are. Passing would make his son an official and bring honor to the family.",
   "earns": "You name passing the exams (or studying the classics) to become an official.", "weak": "\"By working hard.\" Too general; name the exam or official post."},
  {"k": "B", "prompt": "Explain one reason the Song Dynasty chose officials through examinations.", "skill": "Explaining a cause",
   "model": "The Song chose officials through the civil service exam because it created a meritocracy. Officials earned their posts by ability, so they owed their position to the state rather than to powerful families, which kept them loyal to the dynasty.",
   "earns": "You name merit (a meritocracy, ability) or loyalty to the state and explain how exams helped.", "weak": "\"Because it was a rule.\" Explain why the rule helped the state."},
  {"k": "C", "prompt": "Explain one limit on social mobility in Song China.", "skill": "Explaining a limit",
   "model": "One limit was that studying for the exam took years, and most peasant families could not afford to spare a son from farm work. So even though peasants were allowed to take the exam, few could actually rise.",
   "earns": "You name the cost or time of study (or that women could not take the exam) and explain why it limited mobility.", "weak": "\"Peasants were poor.\" Connect poverty to the years of study."}]},
 {"id": "SAQ2", "type": "saq", "src": "S2", "lead": "Using the passage, answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Describe one way the passage shows Dar al-Islam as a center of learning.", "skill": "Describing a source",
   "model": "The passage shows Dar al-Islam as a center of learning through Córdoba's huge library. It holds Greek works translated into Arabic and new books on medicine and mathematics, which shows scholars collecting and adding to knowledge.",
   "earns": "You describe the library, translated Greek works, or books on medicine and mathematics.", "weak": "\"There were books.\" Say what kind and why it matters."},
  {"k": "B", "prompt": "Explain how the arrangement in the second paragraph helped Muslim rulers govern diverse peoples.", "skill": "Explaining a policy",
   "model": "Letting Jews and Christians keep their faith if they paid a tax helped Muslim rulers govern diverse peoples because it avoided forced conversion. This toleration reduced resistance, and the tax also brought in revenue for the state.",
   "earns": "You name toleration or the tax on protected peoples and explain how it helped (less resistance, revenue).", "weak": "\"They were nice.\" Explain how the policy helped rulers."},
  {"k": "C", "prompt": "Explain one effect of Muslim scholarship on another region.", "skill": "Explaining an effect",
   "model": "Muslim scholars preserved Greek and Latin works, which later reached Europe. These texts helped make Europe's Renaissance possible, as Europeans rediscovered classical philosophy and science.",
   "earns": "You name an effect elsewhere (the Renaissance in Europe, the spread of Indian numerals) and explain the link.", "weak": "\"It helped the world.\" Name the region and effect."}]},
 {"id": "SAQ3", "type": "saq", "lead": "Answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Identify one way the Aztec Empire controlled conquered peoples.", "skill": "Identifying a method of rule",
   "model": "The Aztec Empire controlled conquered peoples by demanding tribute. The capital, Tenochtitlan, collected crops, goods and sacrificial victims from the provinces.",
   "earns": "You name tribute (or sacrifice used as a threat).", "weak": "\"By being strong.\" Name the method."},
  {"k": "B", "prompt": "Explain one difference between Aztec and Inca methods of rule.", "skill": "Comparison",
   "model": "The Aztecs took tribute in goods, while the Inca required labor through the mita system. Because the Inca also had four provinces with governors linked by roads, their rule was more centralized than the Aztecs'.",
   "earns": "You contrast tribute with mita labor (or loose Aztec rule with Inca provinces and governors).", "weak": "\"The Inca were bigger.\" Compare the methods."},
  {"k": "C", "prompt": "Explain one reason for the decline of either the Aztec or the Inca Empire.", "skill": "Explaining a cause",
   "model": "The Inca declined because the emperor split the empire between his sons, which caused a civil war. This war weakened the Inca just as Spanish disease and violence arrived, so they could not resist.",
   "earns": "You name a cause (Aztec: rebellion against tribute and sacrifice, Spanish disease and violence; Inca: civil war, Spanish disease and violence) and explain it.", "weak": "\"They lost.\" Give a cause."}]},
]

TIPS_MCQ = ["Read the attribution line first: who is speaking, and from where. These are practice passages written from your notes.",
            "Find the main idea of each paragraph before you look at the choices.",
            "For \"best explained by\" questions, name the bigger development first (exams, tribute, mita, toleration, feudalism), then match it."]
TIPS_SAQ = ["Use TEA for every part: T = Topic sentence (answer the question directly), E = Evidence (a specific person, place, term or detail), A = Analysis (explain how it proves your point, using \"because,\" \"which led to\" or \"this allowed\").",
            "Label your answers A, B and C and write in complete sentences. No introduction or thesis.",
            "\"Identify\" means name it. \"Explain\" means show how or why.",
            "Stay inside about 1200 to 1450 unless the question says otherwise."]


def mcqs(sec, seed):
    items = [m for m in MCQ if m[0] == sec]; order = ([0, 1, 2, 3] * len(items))[:len(items)]
    random.Random(seed).shuffle(order); out = []
    for i, (_, s, skill, topic, stem, right, wrongs, exp) in enumerate(items):
        m = max(len(w[0]) for w in wrongs)
        assert len(right) < m <= max(1.6 * len(right), len(right) + 15), f"{sec}{i+1} lengths: {right}"
        t = order[i]; opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]; opts.insert(t, right); why.insert(t, "")
        q = {"id": f"{sec}-{i+1}", "type": "mcq", "skill": skill, "topic": topic, "stem": stem, "options": opts, "ans": t, "exp": exp, "why": why}
        if s: q["src"] = s
        out.append(q)
    return out


def used(qs): return {k: SRC[k] for k in dict.fromkeys(q["src"] for q in qs if q.get("src"))}


def main():
    a, m = mcqs("A", 101), mcqs("M", 102)
    for s in SAQ:
        for p in s["parts"]:
            sents = [x.strip() + "." for x in p["model"].rstrip(".").split(". ")]
            p["tea"] = sents if len(sents) == 3 else [sents[0], " ".join(sents[1:-1]) or sents[0], sents[-1]]
    saq_src = {k: SRC[k] for k in ("S1", "S2")}
    practice = {"sections": [
        {"name": "MCQ Set A", "mode": "practice", "tips": TIPS_MCQ, "sources": used(a), "questions": a},
        {"name": "SAQs", "mode": "practice", "tips": TIPS_SAQ, "sources": saq_src, "questions": SAQ},
        {"name": "Mock MCQs", "mode": "exam", "exam": "Mock test", "examTips": ["Treat this like the real test: Timer on, Shuffle off, all questions without looking anything up.", "Aim for about one minute per question. Flag hard ones and come back.", "Then use Retest Missed Questions."], "tips": TIPS_MCQ, "sources": used(m), "questions": m},
    ]}
    # Sections written by other scripts (the LAQ from scripts/saq-src/laqs.py) are kept.
    try: old = json.load(open(os.path.join(ROOT, "practice.json")))["sections"]
    except Exception: old = []
    practice["sections"] += [s for s in old if s["name"] not in {x["name"] for x in practice["sections"]}]
    json.dump(practice, open(os.path.join(ROOT, "practice.json"), "w"), indent=1, ensure_ascii=False)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cheat-src"))
    from cheat import CHEAT  # the cheat sheet lives in scripts/cheat-src/cheat.py
    GUIDE["cheat"] = CHEAT["unit-01"]
    json.dump(GUIDE, open(os.path.join(ROOT, "guide.json"), "w"), indent=1, ensure_ascii=False)
    json.dump([], open(os.path.join(ROOT, "scenarios.json"), "w"))
    open(os.path.join(ROOT, "watch.md"), "w").write("""# Watch out

Notes where your Unit 1 sources disagree or are easy to misread. Each starts with the deck it belongs to.

- (deck 4) The cheat sheet calls Srivijaya Hindu and Majapahit Buddhist; the study guide calls Majapahit a Hindu-Buddhist empire. Safest label on the test: both were Hindu-Buddhist sea-based kingdoms. VERIFY with your teacher.
- (deck 5) The cheat sheet names the Inca road network "Carpa Nan." It is usually spelled Qhapaq Ñan. The kit just says "Inca roads." VERIFY the spelling your teacher uses.
- (deck 4) The numerals we call "Arabic" began in India; Muslim scholars and traders carried them west. Your cheat sheet lists them under South Asia.
- (deck 7) The study guide says monarchs were "absolute" while building Parliament and the Estates-General. In this period kings were growing stronger, but true absolutism comes in Unit 3. Safe version: monarchs grew stronger and claimed divine right.
- (deck 1) Champa rice and proto-industrialization appear on your Unit 1 cheat sheet too; the kit covers them in Unit 2.
- (deck 6) The cheat sheet lists Mali's rulers Sundiata and Mansa Musa without details. Mansa Musa is covered in Unit 2.
""")
    open(os.path.join(ROOT, "trees.md"), "w").write("""# Trees

One fenced block per hierarchy.

```
SONG SOCIETY (top to bottom)
├─ Scholar-gentry
├─ Farmers
├─ Artisans
├─ Merchants
└─ Peasants and urban poor
```

```
AZTEC SOCIETY (top to bottom)
├─ Emperor (Great Speaker)
├─ Land-owning nobles
├─ Scribes and healers
├─ Craftspeople and traders
├─ Peasants and soldiers
└─ Slaves
```

```
FEUDAL EUROPE
├─ King
├─ Lords (nobles)
├─ Knights
└─ Serfs (on the manor)
```
""")
    print("A", len(a), "M", len(m), "SAQ", len(SAQ))


main()
