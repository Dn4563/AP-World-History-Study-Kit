"""AP World Unit 4 (topics 4.1 to 4.8): guide, practice (MCQ set, SAQs, mock), watch notes.
Built from the same Drive sources as u4_cards.py and u4_more.py (the 4.1 and 4.2 study sheets, the 4.3 to 4.8 TLDR sheets, the midterm guide chart). Passages are practice passages written for
the kit and labeled so; SAQ checklists live in scripts/saq-src/checks.py (run apply.py after this).
Run: python3 scripts/unit-src/u4_rest.py"""
import json, os, sys, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content/unit-04")
LAB = "Practice passage written from your class materials (the Unit 4 study sheets and TLDR sheets); not a real quotation."
def ps(title, attr, *paras): return {"title": title, "attr": attr, "label": LAB, "paras": list(paras)}

GUIDE = {
 "flows": [
  {"id": "FC1", "title": "How borrowed tools opened the oceans", "deck": 1, "steps": ["Cross-cultural contact", "Knowledge and tools spread", "Europeans combine and improve them", "Ocean crossings possible", "New trade routes and empires"]},
  {"id": "FC2", "title": "The Atlantic round trip", "deck": 2, "steps": ["Sail southwest from Europe", "Trade winds carry you west", "Reach the Americas", "Sail north to the westerlies and Gulf Stream", "Carried back east to Europe"]},
  {"id": "FC3", "title": "Why states paid for exploration", "deck": 3, "steps": ["Asian goods cost more at every overland stop", "Ottomans tax the routes", "States fund experts, ships and voyages", "Direct sea route to Asia", "Wealth and power for the state"]},
  {"id": "FC4", "title": "Portugal's route to Asia", "deck": 3, "steps": ["Prince Henry funds voyages down Africa", "Dias rounds the Cape (1488)", "Da Gama reaches India (1498)", "Fortified trading posts", "Control of the spice trade"]},
  {"id": "FC5", "title": "Spain's land empire", "deck": 4, "steps": ["Columbus sails west for Asia (1492)", "Reaches the Caribbean", "Conquest of land", "Mining, farming, encomienda", "Wealth and Catholicism"]},
  {"id": "FC6", "title": "From disease to the slave trade", "deck": 5, "steps": ["Smallpox and measles cross the Atlantic", "Indigenous populations collapse", "Plantations need workers", "Demand for coerced labor", "Millions of Africans enslaved and shipped"]},
  {"id": "FC7", "title": "How American silver reached China", "deck": 7, "steps": ["Forced mit'a labor at Potosí", "Silver shipped out of Spanish America", "Merchants carry it to Asia", "Strong Chinese demand for silver", "Silk and porcelain bought for Atlantic markets"]},
  {"id": "FC8", "title": "Mercantilism in one chain", "deck": 7, "steps": ["Wealth is seen as limited", "Export more than you import; pile up bullion", "Colonies supply raw materials and buy home goods", "One state's gain is another's loss", "Trade disputes turn into wars"]},
  {"id": "FC9", "title": "Why rulers faced revolts", "deck": 8, "steps": ["States centralize and expand", "Higher taxes, lost land, forced labor or banned religion", "Nobles, peasants, Cossacks or colonized peoples revolt", "Most revolts are crushed", "Rulers change how they govern"]},
  {"id": "FC10", "title": "Accommodate or suppress?", "deck": 9, "steps": ["A ruler governs many peoples", "Accommodate (Ottomans, Mughals): keep taxes, skills, loyalty", "or Suppress (Qing over the Han, Tokugawa bans on Christianity)", "Either way, a strategy for control", "Hierarchies shift"]},
 ],
 "tables": [
  {"title": "Compare the models", "deck": 4, "rows": [["", "Portugal", "Spain", "England, France, Dutch"], ["Goal", "Direct sea access to Asian spices", "Reach Asia by sailing west; found the Americas", "A northern route to Asia"], ["How they made money", "Fortified trading posts, controlling sea trade", "Conquest, mining, agriculture, forced labor", "Colonies, trading companies, fur trade"], ["Where", "Coasts of Africa, India, Southeast Asia", "The Americas", "North America; Dutch also in Southeast Asia"], ["Key example", "Da Gama, 1498", "Columbus, 1492; encomienda", "Cabot; Cartier; Dutch East India Co."]]},
  {"title": "Which tool finds what", "deck": 2, "rows": [["Tool", "From", "What it gave sailors"], ["Astrolabe", "Ancient, improved by Islamic scholars", "Latitude (north–south)"], ["Magnetic compass", "China", "Direction"], ["Marine chronometer", "England (John Harrison), 1761", "Longitude (east–west)"], ["Zacuto's tables", "Abraham Zacuto, 1496", "Latitude, used with the astrolabe"]]},
  {"title": "Which way did it cross?", "deck": 5, "rows": [["Direction", "Plants and animals", "Diseases and people"], ["Afro-Eurasia to the Americas", "Horses, pigs, cattle; sugar, wheat, citrus; okra and rice (carried by enslaved Africans)", "Smallpox, measles, malaria; enslaved Africans; Europeans"], ["Americas to Afro-Eurasia", "Maize, potatoes, tomatoes, cacao, tobacco", "None in your sheets"]]},
  {"title": "Labor systems in the Americas", "deck": 6, "rows": [["System", "Who", "Key point"], ["Chattel slavery", "Enslaved Africans", "Property for life; passed to children"], ["Indentured servitude", "Mostly Europeans", "A set number of years, then free"], ["Encomienda", "Indigenous people", "Spanish crown grant of Native labor"], ["Hacienda", "Indigenous and mixed workers", "Large estate using coerced labor"], ["Mit'a under Spain", "Indigenous Andeans", "Inca rotating labor, reused for silver mines (Potosí)"]]},
  {"title": "Who resisted whom", "deck": 8, "rows": [["Revolt", "Where, when", "Against", "Result"], ["Fronde", "France, 1648–1653", "Royal taxes and power (Mazarin)", "Failed; Louis XIV distrusts nobles"], ["Stenka Razin", "Russia (Volga), 1670–71", "The tsar", "Crushed; Razin executed"], ["Pugachev", "Russia", "The Russian state", "Failed"], ["Ana Nzinga", "Ndongo and Matamba (Angola)", "Portuguese colonization and slave trade", "Diplomacy, war, Dutch alliance"], ["Pueblo Revolt", "New Mexico, 1680", "Spanish religious suppression and forced labor", "Spanish driven out for a time"], ["Metacom's War", "New England, 1675–1678", "British colonists taking land", "Ended largely in defeat"], ["Maroons", "Caribbean and Brazil", "Slavery", "Some won treaties"]]},
  {"title": "Casta ranks, top to bottom", "deck": 9, "rows": [["Rank", "Who"], ["1", "Peninsulares: born in Spain or Portugal"], ["2", "Creoles: Europeans born in the Americas"], ["3", "Mixed ancestry: mestizos (Indigenous + European), mulattoes (African + European), zambos (African + Indigenous)"], ["4", "Indigenous peoples"], ["5", "Enslaved Africans"]]},
  {"title": "Syncretic religions", "deck": 7, "rows": [["Religion", "Where", "Blends"], ["Santería", "Cuba", "Yoruba traditions + Catholicism"], ["Vodun", "Haiti", "West African spirit worship + Christianity"], ["Candomblé", "Brazil", "Bantu and Yoruba traditions + Catholicism"], ["Virgin of Guadalupe", "Mexico", "Indigenous traditions + devotion to Mary"]]},
  {"title": "Ships and their jobs", "deck": 1, "rows": [["Ship", "From", "Job"], ["Caravel", "Portugal", "Exploring: fast and nimble"], ["Carrack", "Portugal and Spain", "Long ocean voyages (two of da Gama's ships)"], ["Galleon", "Spain", "Hauling heavy cargo, armed"], ["Fluyt", "The Dutch", "Cheap cargo: big loads, small crew"]]},
 ],
 "cheat": [
  {"title": "Unit 4 in two sentences", "kind": "list", "items": ["Using tools borrowed from China and the Islamic world, European states paid for voyages to reach Asian trade directly: Portugal built trading posts around Africa to Asia, Spain built a land empire in the Americas, and England, France and the Dutch searched the North Atlantic.", "The voyages started the Columbian Exchange and the first global trade network: disease emptied the Americas, plantations and silver mines ran on coerced and enslaved labor, mercantilist rivals fought over trade, and states faced revolts while social hierarchies (like the casta system) were rebuilt around new elites."]},
  {"title": "Timeline", "kind": "table", "rows": [["Year", "Event"], ["1488", "Dias rounds the Cape of Good Hope"], ["1492", "Columbus sails west; Spain reaches the Caribbean"], ["1498", "Da Gama reaches India by sea"], ["1519–1522", "Magellan–Elcano: first voyage around the world"], ["1534", "Cartier's first voyage"], ["1602", "Dutch East India Company founded"], ["1652", "Dutch supply station at the Cape (Cape Town)"], ["1761", "Chronometer proven at sea"]]},
  {"title": "Timeline, 4.3 to 4.8", "kind": "table", "rows": [["Year", "Event"], ["1492, 1497", "Spain, then Portugal, expel their Jews; many go to the Ottoman Empire"], ["1494", "Treaty of Tordesillas"], ["1591", "Morocco invades Songhai"], ["1648–1653", "Fronde in France"], ["1670–71", "Stenka Razin's rebellion"], ["1675–1678", "Metacom's War"], ["1680", "Pueblo Revolt"], ["1756–1763", "Seven Years' War (after 1750, but on your sheet)"]]},
  {"title": "Don't mix these up", "kind": "list", "items": ["Latitude (astrolabe, north–south) vs. longitude (chronometer, east–west, 1761).", "Caravel = exploring. Galleon = hauling cargo.", "Trade winds take you west. Westerlies bring you back east.", "Invented vs. adopted: Europe adopted and improved the compass and the astrolabe.", "Columbus was trying to reach Asia, not America.", "The Ottomans taxed trade; they didn't close it.", "Disease, not war, caused most Native deaths.", "Encomienda = Spain's grant of Native labor. Mit'a = the Inca system Spain reused. Hacienda = the estate.", "Chattel slavery is for life and inherited; indentured servitude ends after a set term.", "Peninsulares (born in Europe) outrank creoles (Europeans born in the Americas).", "Accommodating diversity was a strategy for taxes and loyalty, not modern tolerance.", "Mercantilism: wealth is limited, so trade is a contest."]},
 ],
}

SRC = {
 "S1": ps("A pilot's notes", "Practice passage in the voice of a Portuguese ship's pilot, about 1500.",
   "At noon I take the height of the sun with the astrolabe and read the tables of the learned Zacuto, and so I know how far south we have come. The needle of the compass, which they say came to us from the far east, keeps our heading through the night.",
   "But how far east or west we are, no man aboard can say. We guess it by our speed and the days we have sailed, and many a ship has been lost by a wrong guess."),
 "S2": ps("A merchant's complaint", "Practice passage in the voice of a European spice merchant, before 1498.",
   "The pepper I sell has passed through many hands before it reaches me. Each trader on the long road from the Indies adds his price, and the Ottoman officials take their tax at every port they hold. By the time it comes to my shop, a sack costs many times what it cost where it grew.",
   "If a ship could sail straight to the Indies and back, the man who owned that route would grow richer than any king."),
 "S3": ps("A royal chronicler", "Practice passage in the voice of a chronicler at the Portuguese court.",
   "Our prince spent his fortune on ships and on learned men. He brought to his court mapmakers, among them the skilled Jehuda Cresques, and men who knew the stars, and he sent out his captains, year after year, farther down the coast of Africa.",
   "Some at court called it waste. But the prince said that whoever found the way around Africa would bring the wealth of the Indies to Portugal."),
 "S4": ps("A Spanish official's report", "Practice passage in the voice of a Spanish colonial official in the Americas.",
   "The Native people of this district are assigned to labor for the Spanish settlers, in the mines and in the fields, as the crown has granted. The silver and the harvests they produce are sent to Spain.",
   "The priests also teach them the Catholic faith, so that the crown may say it brings both wealth and the true religion to these lands."),
 "S6": ps("A Spanish priest's report", "Practice passage in the voice of a Spanish priest in New Spain, about 1580.",
   "In the towns where I preach, half the people I baptized ten years ago are in their graves. The fever and the spots come, and whole families die in a week; our own people take the same sickness and most of them recover.",
   "The settlers complain that there are too few hands for the fields and the mines, and they send to the coast for Africans. Meanwhile the horses and cattle we brought have multiplied on the plains beyond counting."),
 "S7": ps("A queen's envoy", "Practice passage in the voice of an envoy of Queen Nzinga of Ndongo and Matamba, about 1640.",
   "Our queen does not come to the Portuguese as a subject but as a ruler equal to their governor. She will trade with them, but she will not let them take her people in chains or build forts in her lands.",
   "When the Portuguese broke their word, she made friends of their enemies, the Dutch, and her soldiers fought beside them. Let the governor know that the queen will defend her kingdoms with treaties or with arms."),
 "S8": ps("A traveler in Istanbul", "Practice passage in the voice of a European traveler in the Ottoman Empire, about 1550.",
   "In this city live many Jews whom the kings of Spain and Portugal drove from their lands. The sultan received them, and they live in their own community under their own leaders.",
   "Among them are physicians, printers and merchants, and the sultan profits from their skill and their trade. Christians too keep their churches here, for the sultan finds it wiser to use his many peoples than to force them into one faith."),
 "S5": ps("A Dutch trader's letter", "Practice passage in the voice of a Dutch merchant, early 1600s.",
   "Our new ships are broad in the belly and need only a few sailors, so we carry more goods for less money than any rival. The Company now holds the trade of the spice islands, and our ships stop at the Cape to take on water and food before the long run to Asia."),
}

# (section, src, skill, topic, stem, right, [(wrong, why)] * 3, explanation)
MCQ = [
 ("A", "S1", "Claim in a source", "Navigation", "The pilot uses the astrolabe and Zacuto's tables to find:",
  "How far south the ship is", [("How far east or west the ship has sailed", "He says no one aboard can tell that."), ("The speed of the westerlies", "He doesn't measure wind."), ("The size of the cargo", "Not about cargo.")],
  "Astrolabe plus Zacuto's tables gave latitude (north–south)."),
 ("A", "S1", "Context", "Navigation", "The problem in the second paragraph was not solved until:",
  "The chronometer, proven in 1761", [("Da Gama's voyage to India in 1498", "He sailed without a way to find longitude."), ("The founding of Cape Town in 1652", "That was a supply station."), ("Dias rounded the Cape", "That was 1488.")],
  "Longitude needed exact time at sea, which the marine chronometer gave in 1761."),
 ("A", "S1", "Causation", "Navigation", "The compass \"from the far east\" is best used as evidence of:",
  "Technology spreading from China", [("Europe inventing navigation tools on its own", "The pilot says it came from the far east."), ("The Ottomans closing trade routes", "Not related; and they taxed, not closed."), ("Spain's encomienda", "Not related.")],
  "The compass came to Europe from China through contact."),
 ("A", "S2", "Claim in a source", "Causes of exploration", "Why, according to the merchant, is pepper so expensive?",
  "Many traders and taxes add costs", [("Pepper grows only in Portugal and Spain", "He says it comes from the Indies."), ("Ships carry too little cargo", "He describes a land route."), ("Kings forbid its sale", "Not in the passage.")],
  "Each middleman and Ottoman tax adds to the price."),
 ("A", "S2", "Effect", "Causes of exploration", "Which development most directly answered the merchant's wish in the second paragraph?",
  "Da Gama reaching India by sea", [("Cartier charting the St. Lawrence River", "That was a search in Canada."), ("The encomienda system", "That was labor in the Americas."), ("Westerlies", "That is a wind.")],
  "Da Gama's 1498 voyage opened direct sea trade with Asia."),
 ("A", "S3", "Purpose", "State support", "The chronicler's main point is that the prince:",
  "Paid for experts and voyages", [("Opposed exploring the coast of Africa", "He funded it."), ("Sailed around the world himself", "He sent captains."), ("Conquered the Caribbean", "That was Spain.")],
  "Prince Henry shows state-sponsored exploration."),
 ("A", "S3", "Causation", "State support", "Why did the prince keep paying even though some called it waste?",
  "He expected Asian wealth in return", [("He wanted to settle all of Africa's coast with farmers", "Your sheet says the goal was wealth from trade."), ("He wanted to find the Northwest Passage", "That was England and France."), ("The Ottomans paid him", "Not in the passage.")],
  "States funded costly voyages expecting wealth, power and trade."),
 ("A", "S4", "Claim in a source", "Spain", "The labor system in the first paragraph is the:",
  "Encomienda system", [("Portuguese trading-post system", "That was about trade, not forced labor."), ("Fur trade", "That was in North America."), ("Fluyt", "That is a ship.")],
  "Native people forced to labor for settlers: the encomienda."),
 ("A", "S4", "Comparison", "Spain", "Compared with Portugal in Asia, Spain in this passage is:",
  "Ruling land and its people", [("Holding a few fortified coastal posts", "That was Portugal's model."), ("Searching for a northern passage", "That was England and France."), ("Avoiding religion", "The priests teach Catholicism.")],
  "Spain conquered land and pulled out wealth; Portugal controlled trade."),
 ("A", "", "Comparison", "Ships", "Which pair matches each ship to its job?",
  "Caravel: exploring; galleon: cargo", [("Caravel: hauling cargo; galleon: exploring", "It is the other way around."), ("Fluyt: warship; carrack: canoe", "The fluyt was a cargo ship."), ("Galleon: river boat", "It was an ocean ship.")],
  "Caravels explored; galleons hauled cargo."),
("B", "S6", "Claim in a source", "Columbian Exchange", "The priest's description of \"the fever and the spots\" BEST supports which claim?",
  "Disease hit Native people hardest", [("Spanish soldiers killed most Native people in battle", "He describes a sickness, not war."), ("Native people had more immunity than Spaniards", "Most Spaniards recovered; Native families died."), ("Famine came from the horses and cattle", "He blames the fever.")],
  "Eastern Hemisphere diseases killed Indigenous people who had no immunity; the Spanish mostly recovered."),
 ("B", "S6", "Causation", "Columbian Exchange", "The settlers sending \"to the coast for Africans\" is BEST explained by:",
  "Native deaths creating labor shortages", [("A Spanish law freeing all Native workers", "Not in the passage."), ("Africans asking to work in the mines", "They were enslaved, not volunteers."), ("Falling demand for silver", "Demand for workers rose.")],
  "Disease cut the Native workforce, so settlers turned to enslaved Africans."),
 ("B", "S6", "Effect", "Columbian Exchange", "The horses and cattle in the last sentence are an example of:",
  "Afro-Eurasian animals changing America", [("American animals spreading to Europe's farms", "They were brought from Europe."), ("Disease vectors crossing by accident", "They were brought on purpose."), ("Cash crops", "They are animals.")],
  "Europeans brought horses and cattle, which changed Indigenous life and the land."),
 ("B", "S7", "Claim in a source", "Resistance", "The envoy's main point is that Nzinga:",
  "Would resist Portugal by any means", [("Wanted to become a subject of the Portuguese king", "She comes as an equal, not a subject."), ("Had stopped all trade with Europeans", "She will trade with them."), ("Was Dutch", "She allied with the Dutch.")],
  "She used diplomacy, war and a Dutch alliance to resist Portuguese colonization and the slave trade."),
 ("B", "S7", "Context", "Resistance", "Nzinga's alliance with the Dutch is BEST understood in the context of:",
  "Rivalry among European powers", [("Dutch efforts to end the Atlantic slave trade", "Not in your sheets."), ("Mughal expansion", "Wrong region."), ("The Columbian Exchange", "Not the context.")],
  "European rivals competed for trade and posts, and African rulers could use that rivalry."),
 ("B", "S7", "Comparison", "Resistance", "Nzinga's resistance is MOST similar to which other development?",
  "The Pueblo Revolt against Spain", [("The Fronde against the French king's taxes", "That was internal, by French nobles."), ("Cossack revolts against the tsar", "Internal resistance in Russia."), ("The casta system", "A hierarchy, not resistance.")],
  "Both resisted colonization by an outside European power."),
 ("B", "S8", "Claim in a source", "Social hierarchies", "The Jews described in the passage came to Istanbul because they had been:",
  "Expelled from Spain and Portugal", [("Invited by the Spanish king to trade in Istanbul", "The kings drove them out."), ("Captured in war by the sultan", "He received them."), ("Sent as missionaries", "No.")],
  "Spain (1492) and Portugal (1497) expelled their Jews; many settled in the Ottoman Empire."),
 ("B", "S8", "Purpose", "Social hierarchies", "The passage suggests the sultan welcomed Jews MAINLY because:",
  "Their skills and trade profited him", [("Ottoman law treated every religion exactly the same", "The passage shows separate communities, not equal treatment."), ("He planned to convert them", "Not in the passage."), ("Spain asked him to", "No.")],
  "Accommodating diversity was a strategy for taxes and skills, not kindness."),
 ("B", "S8", "Comparison", "Social hierarchies", "The Ottoman policy in the passage is BEST contrasted with:",
  "Qing restrictions on the Han", [("The Mughal emperor Akbar removing the jizya", "That's another accommodation, not a contrast."), ("Millets for Christians", "That's the same policy."), ("Tolerance in Poland", "Similar, not a contrast.")],
  "The Ottomans accommodated minorities; the Qing imposed customs on the Han majority."),
 ("B", "", "Continuity and change", "Continuity and change", "Which pairing BEST shows continuity and change, 1450 to 1750?",
  "Farming stayed central; plantations grew", [("Industry replaced farming; slavery ended", "Neither happened in this period."), ("Indian Ocean trade collapsed; Asia closed", "Indian Ocean trade kept flourishing."), ("Nothing changed", "Much changed.")],
  "Agriculture remained the backbone while plantation agriculture and the Atlantic slave trade expanded."),
 # ----- Mock -----
 ("M", "S5", "Claim in a source", "North Atlantic and the Dutch", "The \"new ships\" in the passage are most likely:",
  "Fluyts", [("Caravels", "Caravels were small exploring ships; these carry big loads with few sailors."), ("Galleons", "Galleons were Spanish and armed; the writer is Dutch."), ("Carracks", "Carracks were Portuguese and Spanish ships, like two of da Gama's.")],
  "Broad cargo ships with small crews: the fluyt."),
 ("M", "S5", "Context", "North Atlantic and the Dutch", "\"The Company\" in the passage is the:",
  "Dutch East India Company", [("Spanish encomienda in the Americas", "That was a labor system."), ("Portuguese court", "The writer is Dutch."), ("Fur trade", "That was in North America.")],
  "The Dutch East India Company (1602) dominated Southeast Asian trade."),
 ("M", "S5", "Causation", "North Atlantic and the Dutch", "Why did the Dutch need a stop at the Cape?",
  "Ships to Asia passed it", [("Their silver mines were at the Cape", "No silver mines on your sheet."), ("Cartier had claimed it for France", "Cartier was in Canada."), ("The Gulf Stream", "That is in the Atlantic near America.")],
  "Ships on the long run around Africa to Asia stopped at the Cape for supplies."),
 ("M", "", "Causation", "Navigation", "Columbus sailed southwest from Spain in 1492 mainly to:",
  "Catch the trade winds west", [("Ride the westerlies toward the Americas", "The westerlies blow east, back to Europe."), ("Reach the Cape of Good Hope", "That was the route around Africa."), ("Find the Gulf Stream", "That speeds eastbound trips.")],
  "Trade winds near the equator blow east to west."),
 ("M", "", "Comparison", "Comparing empires", "Which is the BEST comparison of Portugal and Spain in this period?",
  "Portugal held trade; Spain held land", [("Both built fortified trading posts in Asia", "Only Portugal did."), ("Both searched for a Northwest Passage", "That was England and France."), ("Spain held trade; Portugal held land", "Reversed.")],
  "Portugal: trading-post empire. Spain: land empire in the Americas."),
 ("M", "", "Continuity and change", "Causes of exploration", "Which is the best example of continuity from earlier periods into the 1400s?",
  "Europe still wanted Asian goods", [("Europe stopped trading with Asia entirely", "Europe wanted more trade, not less."), ("The Ottomans closed all routes", "They taxed them."), ("China banned the compass", "Not on your sheet.")],
  "Demand for Asian goods continued; what changed was the route."),
 ("M", "", "Effect", "Spain", "What did the voyage that returned to Spain in 1522 show?",
  "The Atlantic and Pacific connect", [("Africa could not be sailed around", "Dias had done it in 1488."), ("Asia was reached by Columbus", "He reached the Caribbean."), ("Longitude was solved", "That was 1761.")],
  "Magellan–Elcano's first circumnavigation proved the oceans connect."),
 ("M", "", "Causation", "Borrowed knowledge", "Which best explains why Europeans could make long ocean voyages after 1450?",
  "They combined tools from other cultures", [("They invented every tool they needed alone", "Your sheet says Europe adopted and improved most."), ("The Ottomans gave them maps", "Not on your sheet."), ("They had found longitude", "That came in 1761.")],
  "Tools from China and the Islamic world, combined and improved, made ocean crossings possible."),
 ("M", "", "Comparison", "North Atlantic", "England and France differed from Spain in the Americas mainly because they:",
  "Sought a northern route to Asia", [("Built fortified spice posts in India", "That was Portugal."), ("Used the encomienda", "That was Spain."), ("Sailed around Africa", "That was Portugal.")],
  "Cabot and Cartier searched the North Atlantic for a passage to Asia."),
]

SAQ = [
 {"id": "SAQ1", "type": "saq", "src": "S1", "lead": "Using the passage, answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Identify one navigation tool in the passage that Europeans adopted from another culture.", "skill": "Identifying evidence in a source",
   "model": "The pilot uses the magnetic compass, which came to Europe from China. He says the needle came from the far east and keeps the ship's heading at night.",
   "earns": "You name the compass (from China) or the astrolabe (improved by Islamic scholars).", "weak": "\"A tool.\" Name it and where it came from."},
  {"k": "B", "prompt": "Explain one way cross-cultural interaction contributed to European maritime exploration in the period 1450–1750.", "skill": "Explaining a cause",
   "model": "The magnetic compass, which spread to Europe from China, let sailors hold a steady course on the open ocean. This made long voyages like da Gama's 1498 trip to India possible, opening direct sea trade between Europe and Asia.",
   "earns": "You name a specific innovation, say where it came from, and explain its effect on trade or travel.", "weak": "\"Europe learned from others.\" Name the tool, its origin and its effect."},
  {"k": "C", "prompt": "Explain one limit on navigation described in the second paragraph.", "skill": "Explaining a limit",
   "model": "Sailors could not measure longitude, how far east or west they were. They had to guess from speed and days sailed, so ships were often lost until the chronometer was proven in 1761.",
   "earns": "You name longitude (east–west position) and explain why it was a problem.", "weak": "\"Sailing was hard.\" Name longitude."}]},
 {"id": "SAQ2", "type": "saq", "src": "S2", "lead": "Using the passage, answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Identify one reason the merchant gives for the high price of pepper.", "skill": "Identifying a claim",
   "model": "The merchant says pepper is expensive because many traders on the overland road each add their price. The Ottomans also tax it at every port they hold.",
   "earns": "You name the middlemen or the Ottoman taxes.", "weak": "\"It is far away.\" Name who adds the cost."},
  {"k": "B", "prompt": "Explain one economic cause of maritime exploration by a European state in the period 1450–1750.", "skill": "Explaining a cause",
   "model": "Portugal sponsored voyages around Africa because it wanted direct access to the Asian spice trade without paying overland middlemen. For example, Vasco da Gama reached India by sea in 1498, and Portugal then built fortified trading posts to control that trade.",
   "earns": "You name a state, its economic goal and a specific voyage or development.", "weak": "\"They wanted money.\" Name the state, the goal and an example."},
  {"k": "C", "prompt": "Explain one difference between how Portugal and Spain made money from their empires.", "skill": "Comparison",
   "model": "Portugal made money by controlling trade through fortified trading posts on the coasts of Africa, India and Southeast Asia. Spain instead conquered land in the Americas and pulled out wealth through mining, agriculture and the forced labor of the encomienda system.",
   "earns": "You contrast Portugal's trading posts with Spain's conquest, mining, farming or encomienda.", "weak": "\"Spain was bigger.\" Compare how each made money."}]},
]

SAQ.append(
 {"id": "SAQ3", "type": "saq", "src": "S6", "lead": "Using the passage, answer (A), (B), and (C).", "parts": [
  {"k": "A", "prompt": "Identify one effect of the Columbian Exchange described in the passage.", "skill": "Identifying evidence in a source",
   "model": "The passage describes Native people dying of \"the fever and the spots,\" diseases from the Eastern Hemisphere. Whole families died while most Spaniards recovered.",
   "earns": "You name disease killing Native people, the labor shortage, or the spread of horses and cattle.", "weak": "\"People got sick.\" Say who died and why."},
  {"k": "B", "prompt": "Explain one way the developments in the passage contributed to the growth of the Atlantic slave trade in the period 1450–1750.", "skill": "Explaining a cause",
   "model": "Disease killed so many Native workers that settlers could not find enough labor for their mines and plantations. Because demand for coerced labor kept growing, Europeans turned to enslaved Africans, shipping millions across the Middle Passage.",
   "earns": "You link Native population collapse to the demand for coerced labor and to enslaved Africans.", "weak": "\"They needed workers.\" Explain why, and who replaced them."},
  {"k": "C", "prompt": "Explain one way the Columbian Exchange affected Afro-Eurasia differently from the Americas.", "skill": "Comparison",
   "model": "American crops such as maize and potatoes became staples in Europe, Asia and Africa, improving nutrition and supporting population growth. The Americas instead lost much of their Indigenous population to disease, so the exchange's effects were uneven.",
   "earns": "You contrast new foods and population growth in Afro-Eurasia with population collapse in the Americas.", "weak": "\"Both sides traded things.\" Show how the effects differed."}]})

TIPS_MCQ = ["Read the attribution line first: who is speaking, and from where. These are practice passages written from your study sheets.",
            "Find the main idea of each paragraph before you look at the choices.",
            "For \"best explained by\" questions, name the bigger development first (borrowed technology, state support, trading posts, land empire), then match it."]
TIPS_SAQ = ["Use TEA for every part: T = Topic sentence (answer the question directly), E = Evidence (a specific person, place, term or date), A = Analysis (explain how it proves your point, using \"because,\" \"which led to\" or \"this allowed\").",
            "Label your answers A, B and C and write in complete sentences. No introduction or thesis.",
            "Your study sheets give a frame: [State] sponsored exploration because it wanted [economic goal]. For example, [specific voyage].",
            "Stay inside 1450 to 1750 unless the question says otherwise."]


BAD = []
def mcqs(sec, seed):
    items = [m for m in MCQ if m[0] == sec]; order = ([0, 1, 2, 3] * len(items))[:len(items)]
    random.Random(seed).shuffle(order); out = []
    for i, (_, s, skill, topic, stem, right, wrongs, exp) in enumerate(items):
        m = max(len(w[0]) for w in wrongs)
        if not (len(right) < m <= max(1.6 * len(right), len(right) + 15)): print(f"{sec}{i+1} lengths: {right!r} {len(right)} {[(w[0], len(w[0])) for w in wrongs]}"); BAD.append(1)
        t = order[i]; opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]; opts.insert(t, right); why.insert(t, "")
        q = {"id": f"{sec}-{i+1}", "type": "mcq", "skill": skill, "topic": topic, "stem": stem, "options": opts, "ans": t, "exp": exp, "why": why}
        if s: q["src"] = s
        out.append(q)
    return out


def used(qs): return {k: SRC[k] for k in dict.fromkeys(q["src"] for q in qs if q.get("src"))}


def main():
    a, b, m = mcqs("A", 401), mcqs("B", 403), mcqs("M", 402)
    assert not BAD, "fix choice lengths"
    for s in SAQ:
        for p in s["parts"]:
            sents = [x.strip() + "." for x in p["model"].rstrip(".").split(". ")]
            p["tea"] = sents if len(sents) == 3 else [sents[0], " ".join(sents[1:-1]) or sents[0], sents[-1]]
    old = {}
    try: old = {s["name"]: s for s in json.load(open(os.path.join(ROOT, "practice.json")))["sections"]}
    except Exception: pass
    practice = {"sections": [
        {"name": "MCQ Set A", "mode": "practice", "tips": TIPS_MCQ, "sources": used(a), "questions": a},
        {"name": "MCQ Set B (4.3 to 4.8)", "mode": "practice", "tips": TIPS_MCQ, "sources": used(b), "questions": b},
        {"name": "SAQs", "mode": "practice", "tips": TIPS_SAQ, "sources": {k: SRC[k] for k in ("S1", "S2", "S6")}, "questions": SAQ},
        {"name": "Mock MCQs", "mode": "exam", "exam": "Mock test", "examTips": ["Treat this like the real test: Timer on, Shuffle off, all questions without looking anything up.", "Aim for about one minute per question. Flag hard ones and come back.", "Then use Retest Missed Questions."], "tips": TIPS_MCQ, "sources": used(m), "questions": m},
    ]}
    # Sections written by other scripts (the LAQ from scripts/laq-src) are kept.
    practice["sections"] += [s for n, s in old.items() if n not in {x["name"] for x in practice["sections"]}]
    json.dump(practice, open(os.path.join(ROOT, "practice.json"), "w"), indent=1, ensure_ascii=False)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cheat-src"))
    from cheat import CHEAT  # the cheat sheet lives in scripts/cheat-src/cheat.py
    GUIDE["cheat"] = CHEAT["unit-04"]
    json.dump(GUIDE, open(os.path.join(ROOT, "guide.json"), "w"), indent=1, ensure_ascii=False)
    json.dump([], open(os.path.join(ROOT, "scenarios.json"), "w"))
    open(os.path.join(ROOT, "watch.md"), "w").write("""# Watch out

Notes on your Unit 4 study sheets. Each starts with the deck it belongs to.

- (deck 5) Topics 4.3 to 4.8 come from your TLDR sheets and the Unit 4 chart in the midterm study guide. Practice passages are written for the kit, not real quotations.
- (deck 5) Disease, not war, caused most of the Indigenous population collapse. Battles and conquest mattered, but smallpox and measles killed far more.
- (deck 6) Three labor words that get mixed up: encomienda (Spain's grant of Native labor to settlers), mit'a (the Inca rotating labor system that Spain reused for Potosí) and hacienda (the estate itself).
- (deck 6) Slavery in Africa is a continuity; the scale of Atlantic plantation demand is the change.
- (deck 7) Mercantilism treats wealth as limited, so one state's gain is another's loss. That's why trade rivalries turned into wars.
- (deck 8) Most revolts failed. On a test, "why they matter" is that they show the limits of state power and changed how rulers governed (Louis XIV after the Fronde).
- (deck 9) Casta order: peninsulares above creoles. Both were European; birthplace made the difference.
- (deck 9) Accommodating diversity (Ottomans, Mughals) was a strategy for taxes, skills and loyalty, not tolerance in the modern sense.
- (deck 10) The Seven Years' War (1756–1763) is on your 4.8 sheet, but it starts after 1750, the end of this period. Use it carefully in a 1450–1750 essay.
- (deck 2) Latitude vs. longitude: the astrolabe found latitude (north–south). Longitude (east–west) wasn't solved until the chronometer was proven at sea in 1761, near the end of this period.
- (deck 1) Invented vs. adopted: the compass came from China and the astrolabe was ancient, improved by Islamic scholars. Europe adopted and improved them; it didn't invent them alone.
- (deck 4) Columbus wasn't looking for America. He was trying to reach Asia by sailing west; the Americas were an accident.
- (deck 3) The Ottomans didn't "close" trade. They taxed it. Europeans went by sea to cut out the middlemen.
- (deck 3) Your sheet gives only last names for Dias and da Gama (the SAQ model uses "Vasco da Gama"). The kit uses the names as your sheet does.
""")
    print("A", len(a), "B", len(b), "M", len(m), "SAQ", len(SAQ))


main()
