"""AP World long essays (LAQ), one per unit, written for the kit from each unit's cards. On the real exam an LAQ is one essay
scored on 6 rubric points; here each point gets its own box (an "saq" question with "laq": true and parts A–F), so students
can check them one at a time with the key-word checklist (checks.py), self-marking or Gemini.
Writes a "Long essay (LAQ)" section into content/unit-0N/practice.json. Run this, then apply.py:
  python3 scripts/saq-src/laqs.py && python3 scripts/saq-src/apply.py"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content")
NAME = "Long essay (LAQ)"

# The six rubric points, the same for every LAQ: (key, box label, skill, placeholder, earns the point if)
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

LAQ = {
 "unit-01": ("In the period c. 1200 to c. 1450, states in East Asia and the Americas developed ways to keep and grow their power. Develop an argument that evaluates the extent to which methods of rule in the Americas differed from methods of rule in Song China.", [
  "Methods of rule in the Americas differed a great deal from Song China, because the Aztecs and Inca relied on tribute and forced labor from conquered peoples while the Song relied on trained officials chosen by exam. However, all of these states used religion or belief systems to support their rulers.",
  "Between about 1200 and 1450, states in every region looked for ways to hold large territories together. In China the Song built on long Confucian traditions, while in the Americas the Aztecs and Inca built empires by conquering neighboring peoples.",
  "Song China ruled through a bureaucracy of officials chosen by the civil service exam on Confucian learning. Because officials earned their posts by merit, they were loyal to the dynasty rather than to noble families, which helped the Song govern a huge territory.",
  "The Aztecs instead ruled through tribute: Tenochtitlan collected crops, goods and sacrificial victims from conquered provinces. The Inca used the mita system, in which subjects gave labor such as building roads, and they split the empire into four provinces with governors.",
  "In comparison, the Song controlled people through educated officials, while the Aztecs and Inca controlled people by taking their goods or labor. This difference meant Aztec rule rested on fear and payment, so provinces rebelled against tribute and sacrifice.",
  "However, the methods were not completely different. The Inca were also centralized, with governors and a bureaucracy like the Song, and both Maya kings who claimed descent from gods and Song rulers guided by Neo-Confucianism used belief systems to support their power.",
 ]),
 "unit-02": ("In the period c. 1200 to c. 1450, trade networks connected much of Afro-Eurasia. Develop an argument that evaluates the extent to which the Mongol Empire increased the exchange of goods and ideas across Eurasia.", [
  "The Mongol Empire greatly increased the exchange of goods and ideas across Eurasia because the Pax Mongolica made trade routes safer and the khans tolerated many religions. However, Mongol conquest also destroyed cities and helped spread the Black Death.",
  "Before the Mongols, the Silk Roads already carried luxury goods such as silk and porcelain, and Chinese innovations such as paper money and flying cash made long-distance trade easier. The Mongols conquered the lands along these routes and brought much of Eurasia under one authority.",
  "During the Pax Mongolica, about 1250 to 1350, the Mongols kept roads in good repair and punished banditry. Safer routes led to more merchants crossing Eurasia, and the yam relay system linked the far ends of the empire.",
  "Ideas moved along with goods. Greek medicine advanced by Islamic scholars such as Ibn Sina and Hindu-Arabic numerals from India both reached Europe through Mongol-era contact, and Kublai Khan welcomed foreigners such as Marco Polo.",
  "These were effects of Mongol rule: because the khans allowed many religions and protected merchants, trade grew faster than before. Mongol control caused routes to stay open across thousands of miles.",
  "However, the Mongols were destroyers as well as connectors. Hulegu destroyed Baghdad in 1258, and the same routes carried the Black Death, which killed about a third of Europe. The empire also split into rival khanates, so its connecting role did not last.",
 ]),
 "unit-03": ("In the period 1450 to 1750, rulers of land-based empires used many methods to legitimize their power. Develop an argument that evaluates the extent to which these rulers used similar methods to legitimize their power.", [
  "Rulers of land-based empires used largely similar methods to legitimize their power, because they tied their rule to religion and built great monuments. However, the religions they used were different, and each empire adapted these methods to its own people.",
  "After the Mongol Empire broke apart, a power vacuum opened across Asia. New land-based empires such as the Ottomans, Safavids and Mughals expanded with gunpowder weapons, and their rulers needed ways to convince diverse peoples to accept them.",
  "In France, Louis XIV claimed divine right, the idea that a king's power comes directly from God, and he built Versailles to glorify himself and watch his nobles.",
  "In the Ottoman Empire, the sultans called themselves caliphs, successors to the Prophet as leaders of the Muslim community, and Suleiman I ordered the Suleymaniye Mosque built in Istanbul. In China, the Qing relied on the Mandate of Heaven and imperial portraits showing the emperor's Confucian virtue.",
  "In comparison, all of these rulers claimed that a higher power approved their rule and used buildings or art to show it. This similarity shows that religion was the most common source of legitimacy in this period.",
  "However, the methods differed in which belief system they used: Louis XIV used Christianity, the Ottomans Islam, and the Qing Confucian ideas. The Mexica even used human sacrifice to show they could please the gods, a method no Eurasian empire used.",
 ]),
 "unit-04": ("In the period 1450 to 1750, European states sponsored voyages across the world's oceans. Develop an argument that evaluates the extent to which economic motives caused European maritime exploration.", [
  "Economic motives were the main cause of European maritime exploration, because states wanted direct access to Asian trade and wealth from new lands. However, exploration was only possible because of technology borrowed from other cultures, and some states also wanted to spread Catholicism.",
  "Before 1450, Asian goods such as spices reached Europe over land routes, and each middleman added to the price while the Ottomans taxed the trade. At the same time, tools such as the compass from China and the astrolabe improved by Islamic scholars spread to Europe.",
  "Portugal sponsored voyages around Africa because it wanted the Asian spice trade without overland middlemen. Da Gama reached India by sea in 1498, and Portugal then built fortified trading posts to control the trade.",
  "Spain sponsored Columbus in 1492 to reach Asia by sailing west. After he reached the Caribbean, Spain conquered land and used the encomienda system, forcing Native people to labor in mines and fields to produce wealth for Spain.",
  "These examples show causation: the high cost of Asian goods led states to pay for costly and risky voyages, because they expected wealth, power and trade in return. Even the Dutch East India Company, founded in 1602, was a trading company built to profit from Southeast Asian trade.",
  "However, economic motives alone do not explain exploration. Without borrowed technology such as the compass, the sternpost rudder and the astrolabe, ocean crossings would not have been possible, and Spain also spread Catholicism in its colonies.",
 ]),
}

TIPS = ["On the real exam the LAQ is one essay. Here each of the six rubric points has its own box so you can check them one at a time.",
        "Thesis (A) and context (B) are your introduction. Evidence (C, D) are your body paragraphs. Reasoning (E) and complexity (F) can be part of the body or your conclusion.",
        "Name specific evidence: a person, place, policy or date. \"Trade grew\" is not evidence; \"the Pax Mongolica punished banditry\" is.",
        "Complexity is the hardest point: show the other side (\"However…\"), a similarity and a difference, or more than one cause."]


def main():
    for unit, (prompt, model) in LAQ.items():
        p = os.path.join(ROOT, unit, "practice.json")
        raw = open(p).read(); d = json.loads(raw)
        q = {"id": "LAQ1", "type": "saq", "laq": True, "title": NAME, "lead": prompt, "parts": [
            {"k": k, "prompt": label, "skill": skill, "ph": ph, "model": m, "earns": earns}
            for (k, label, skill, ph, earns), m in zip(POINTS, model)]}
        sec = {"name": NAME, "mode": "practice", "tips": TIPS, "questions": [q]}
        d["sections"] = [s for s in d["sections"] if s["name"] != NAME] + [sec]
        ind = 1 if raw.startswith('{\n "') else 2
        open(p, "w").write(json.dumps(d, indent=ind, ensure_ascii=False) + "\n")
    print("LAQs written:", len(LAQ))


main()
