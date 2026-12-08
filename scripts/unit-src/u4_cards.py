"""AP World Unit 4 (Transoceanic Interconnections, 1450 to 1750), topics 4.1 and 4.2: cards and one applied question per card.
Sources: David's Drive, AP World History/Unit 4: "4.1 Technological Innovations Study Sheet" and "4.2 Exploration Causes
and Events Study Sheet". Facts come only from those; anything else is marked VERIFY in watch.md.
Writes content/unit-04/cards.md and content/unit-04/asks.json. Run: python3 scripts/unit-src/u4_cards.py"""
import json, os

# Each card: (term, definition, hook, (question, right, [(wrong, why)] * 3, explanation))
DECKS = [
 ("Ships and borrowed knowledge", "Topic 4.1. Europe's ocean voyages ran on borrowed knowledge: Islamic scholars kept and grew Greek and Roman learning, China gave the compass, and Asian and Islamic shipbuilders the sternpost rudder. Europeans combined and improved these, and ocean crossings became possible.", [
  ("Where the knowledge came from", "Trade, travel and scholarship carried ideas to Europe. The chain: cross-cultural contact, then knowledge spreads, then Europeans combine and improve it, then ocean crossings, then new trade routes and empires.", [
   ("Cross-cultural diffusion (4.1)", "The spread of tools and know-how from one culture to another through trade, travel and scholarship.", "Ideas travel with traders.",
    ("European ships used a compass from China and an astrolabe improved by Islamic scholars. What does this best show?", "Technology spreading between cultures",
     [("Europe inventing all of its sea tools alone", "Your sheet says Europe adopted and improved most of them."), ("China refusing all contact with Europe", "The compass did reach Europe."), ("Sailors giving up on ocean navigation", "These tools made ocean voyages possible.")],
     "Tools from China and the Islamic world reached Europe through contact: cross-cultural diffusion.")),
   ("Islamic scholarship (4.1)", "Muslim scholars kept and expanded Greek and Roman astronomy, math and geography, learning that European sailors later used.", "Kept, grown, passed on.",
    ("Why did Muslim scholars matter to Portuguese sailors in the 1400s?", "They preserved and grew sea-useful science",
     [("They captained most Portuguese ships to Asia", "Not in your sheet."), ("They built the first galleons for Spain", "The galleon came from Spain."), ("They banned the astrolabe in Europe", "They improved the astrolabe.")],
     "Astronomy, math and geography from the Islamic world fed European navigation.")),
   ("Al-Idrisi's world map", "A world map from 1154, an example of Islamic geography and mapmaking that influenced Europeans looking for new trade routes.", "An old map points to new routes.",
    ("A map made in 1154 helped shape European plans centuries later. What does this show?", "Islamic geography shaped exploration",
     [("Europe had no interest in maps before 1500", "Europeans used earlier maps."), ("Maps were only useful on land", "Sailors used them to plan routes."), ("Chinese mapmakers drew the 1154 map", "It was al-Idrisi's map, from Islamic geography.")],
     "Al-Idrisi's map shows Islamic mapmaking influencing Europeans.")),
   ("Zacuto's astronomical tables", "Tables made in 1496 by Abraham Zacuto, a Jewish astronomer who fled Spain in 1492; sailors used them with the astrolabe to find latitude.", "Tables plus astrolabe equals latitude.",
    ("A sailor has an astrolabe reading but needs to turn it into a position. What would help him most?", "Zacuto's astronomical tables",
     [("A marine chronometer from England", "That finds longitude, and was proven only in 1761."), ("A larger cargo hold", "That carries goods; it doesn't find position."), ("A map of the Gulf Stream", "That shows a current, not latitude.")],
     "Zacuto's tables were used with the astrolabe to find latitude.")),
   ("Adopted, not invented", "Europe took tools such as the compass and the astrolabe from other cultures and improved them; it did not invent them alone.", "Borrowed and improved.",
    ("A student writes: \"Europeans invented the compass and the astrolabe.\" What is the best correction?", "Europe adopted and improved them",
     [("Both came from the Aztecs of Mexico", "Not true; the compass came from China."), ("Both were invented after the year 1750", "Both were in use well before then."), ("Neither tool was used at sea", "Both were key sea tools.")],
     "The compass came from China; the astrolabe was ancient and improved by Islamic scholars.")),
  ]),
  ("Ships", "Each ship had a job: caravels explored, galleons hauled cargo, and the Dutch fluyt made trade cheaper.", [
   ("Caravel", "A fast, nimble Portuguese exploring ship with square sails for speed and a triangular sail to work closer into the wind.", "Small, quick, an explorer.",
    ("Portugal wants a quick ship that can feel its way down an unknown coast. Which ship fits best?", "A caravel",
     [("A galleon loaded with heavy cargo", "A galleon was big and built for hauling."), ("A Dutch fluyt for bulk trade", "A fluyt was a cargo ship."), ("A river canoe", "Not built for the open ocean.")],
     "Caravels were fast and nimble, made for exploring; Dias and da Gama used them.")),
   ("Lateen sail", "A triangular sail that let a ship sail closer into the wind.", "Triangle into the wind.",
    ("Why did adding a triangular sail help Portuguese captains?", "They could sail closer into the wind",
     [("It let the ship carry much more cargo", "That was the job of galleons and fluyts."), ("It showed them their latitude", "That was the astrolabe."), ("It kept exact time at sea", "That was the chronometer.")],
     "The lateen sail let ships work against the wind, not only with it.")),
   ("Sternpost rudder", "A rudder fixed at the back of the ship, taken from Asian and Islamic ship designs, that gave much better steering and control.", "Steer from the stern.",
    ("Europe's ocean-going ships steered better because of a design borrowed from Asian and Islamic shipbuilders. Which one?", "The sternpost rudder",
     [("The square sail of the Portuguese caravel", "Square sails gave speed, not steering."), ("The marine chronometer", "That kept time."), ("The Gulf Stream", "That is a current.")],
     "The sternpost rudder came from Asian and Islamic designs and improved control.")),
   ("Galleon", "A large, armed Spanish ship built to haul heavy cargo across oceans.", "Big, armed, a hauler.",
    ("Spain needs to move large loads of goods across an ocean and defend them. Which ship fits best?", "A galleon",
     [("A caravel built for scouting coasts", "Caravels were for exploring, not heavy cargo."), ("A small fishing boat", "Too small for transoceanic trade."), ("A canoe", "Not an ocean cargo ship.")],
     "Galleons were large and armed, made for transoceanic trade on a large scale.")),
   ("Carrack", "A large three- or four-masted Portuguese and Spanish ocean ship; two of da Gama's ships to India were this kind.", "Many masts, long voyages.",
    ("Two of da Gama's ships to India were large three- or four-masted ships. What were they?", "Carracks",
     [("Dutch fluyts with very small crews", "Fluyts were Dutch cargo ships of the 1600s."), ("Galleys rowed by oarsmen", "Not on your sheet."), ("Junks", "Not on your sheet.")],
     "Da Gama's fleet included two carracks.")),
   ("Fluyt", "A Dutch cargo ship that carried big loads with a small crew, which made trade cheaper.", "Big hold, small crew.",
    ("How did the fluyt help the Dutch East India Company dominate trade in the 1600s?", "It cut the cost of shipping goods",
     [("It was the fastest ship for exploring coasts", "That describes the caravel."), ("It carried the most cannons of any ship", "It was a cargo ship."), ("It found longitude", "That was the chronometer.")],
     "Big loads with a small crew meant cheaper trade.")),
  ]),
 ]),
 ("Finding the way", "Topic 4.1. Sailors needed to know which way they were going and where they were. The astrolabe found latitude, the compass gave direction, and the chronometer, very late, found longitude. Winds and currents set the routes.", [
  ("Navigation tools", "Latitude is north–south; longitude is east–west. The astrolabe solved latitude; longitude waited until 1761.", [
   ("Astrolabe", "An ancient tool, improved by Islamic scholars, that measured the angle of the sun or stars to find how far north or south a ship was.", "Angle of the stars gives latitude.",
    ("A navigator measures the North Star's angle to find how far north he is. Which tool is he using?", "An astrolabe",
     [("A marine chronometer from England", "That keeps time to find longitude."), ("A magnetic compass", "That shows direction, not position."), ("A lateen sail", "That is a sail.")],
     "The astrolabe measured the angle of the sun or stars to find latitude.")),
   ("Magnetic compass", "A tool from China that showed direction, so ships could hold a steady course on the open sea.", "Points the way.",
    ("Why was a tool from China important to da Gama's 1498 voyage to India?", "It let him hold a steady course",
     [("It told him his exact longitude", "Longitude needed the chronometer, proven in 1761."), ("It made his ships carry more cargo", "It was a direction tool."), ("It sped up the Gulf Stream", "A tool can't change a current.")],
     "The compass showed direction, so ships could stay on course on the open sea.")),
   ("Marine chronometer", "A clock made in England by John Harrison that kept exact time at sea, so sailors could find longitude; proven at sea in 1761.", "Exact time gives longitude.",
    ("Which invention finally let sailors find how far east or west they were?", "The marine chronometer",
     [("The astrolabe improved by Islamic scholars", "That found latitude (north–south)."), ("The sternpost rudder", "That steered the ship."), ("The caravel", "That is a ship.")],
     "The chronometer, proven in 1761, solved longitude.")),
   ("Latitude", "How far north or south of the equator a place is; the astrolabe measured it.", "North–south.",
    ("A Portuguese captain sailing down Africa's coast wants to know how far south he has gone. What is he measuring?", "His latitude",
     [("His longitude, east to west", "Longitude is east–west."), ("The speed of the trade winds", "That is not a position."), ("The size of his crew", "Not related.")],
     "How far north or south = latitude, found with the astrolabe.")),
   ("Longitude", "How far east or west a place is; sailors could not measure it well until 1761.", "East–west, solved late.",
    ("Why could sailors in 1500 know how far south they were but not how far west?", "Longitude needed exact time at sea",
     [("Nobody had sailed west of Europe yet", "Columbus sailed west in 1492."), ("The compass did not work at sea", "It worked; it gave direction."), ("Latitude was illegal to measure", "Not true.")],
     "Finding longitude needed exact time, which came with the 1761 chronometer.")),
  ]),
  ("Winds and currents", "Trade winds take you west to the Americas; westerlies bring you back east; the Gulf Stream speeds the trip home.", [
   ("Trade winds", "Winds that blow from east to west near the equator and carried ships from Europe and Africa west to the Americas.", "West to the Americas.",
    ("Why did Columbus sail southwest from Spain in 1492 before heading west?", "To catch winds blowing west",
     [("To follow the westerlies back to Spain", "The westerlies carried ships east, home to Europe."), ("To reach the Cape of Good Hope", "That is around Africa, a different route."), ("To avoid using a compass", "Not related.")],
     "He sailed southwest to catch the trade winds, which blow east to west.")),
   ("Westerlies", "Winds that blow from west to east farther north and carried ships back to Europe, completing the round trip.", "Back east, home.",
    ("A ship in the Caribbean wants to return to Spain. Which winds should it look for?", "The westerlies, farther north",
     [("The trade winds near the equator", "They blow west, away from Europe."), ("No winds; it must row", "Ships used the westerlies."), ("Monsoons", "Not on your sheet for the Atlantic.")],
     "The westerlies blow west to east and brought ships home.")),
   ("Gulf Stream", "A powerful ocean current that flows north along America and then east, speeding eastbound Atlantic crossings; later charted by Benjamin Franklin.", "A fast lane home.",
    ("Why would an eastbound captain want to ride the current that runs north along America and then east?", "It sped up the trip to Europe",
     [("It carried ships west toward Asia", "It flows east, toward Europe."), ("It let him measure his latitude", "That needed the astrolabe."), ("It kept the ship's clock exact", "That was the chronometer.")],
     "The Gulf Stream sped up eastbound crossings.")),
  ]),
 ]),
 ("Why Europe explored", "Topic 4.2. European states paid for exploration to gain wealth, power and direct access to Asian trade. Portugal built a trading-post empire around Africa to Asia.", [
  ("Causes", "Maritime technology, knowledge and a desire to trade with the East pushed Europeans to seek a direct sea route to China and India. The goal: cut out overland middlemen and their prices.", [
   ("Economic motive for exploration", "The wish to trade directly with China and India for wealth, especially Asian spices, without paying others along the way.", "Follow the money to Asia.",
    ("Which was the main economic reason European states looked for a sea route to Asia?", "To buy Asian goods directly",
     [("To find new places to grow wheat", "Your sheet stresses Asian trade."), ("To spread the use of the astrolabe", "The astrolabe was a tool, not a goal."), ("To escape the Little Ice Age", "Not on your sheet.")],
     "States wanted direct access to Asian trade, cutting out middlemen.")),
   ("Overland middlemen", "Traders along the land routes between Europe and Asia who each added to the price of Asian goods.", "Every stop adds a price.",
    ("Why would a sea route to India make pepper cheaper in Lisbon?", "Fewer traders along the way",
     [("Ships sailed faster than every caravan", "Not the point on your sheet."), ("Pepper grew in Portugal by then", "It came from Asia."), ("The Ottomans gave it away free", "They taxed trade.")],
     "Going by sea cut out the overland middlemen and their prices.")),
   ("Ottoman taxes on trade", "The Ottomans did not close the trade routes to Asia; they taxed them, which raised the cost of goods for Europeans.", "Taxed, not closed.",
    ("A student says the Ottomans \"closed\" trade, so Europe had to explore. What is the best correction?", "They taxed trade, raising costs",
     [("They opened every route to Europe free", "They taxed the trade."), ("They had no role in Asian trade at all", "They taxed routes they controlled."), ("They funded Columbus", "Spain sponsored Columbus.")],
     "The Ottomans taxed trade; Europeans went by sea to avoid the cost.")),
   ("State-sponsored exploration", "Kings and princes paid for costly, risky voyages, funding experts, shipbuilding and expeditions, because they expected wealth, power and trade in return.", "The crown pays, the crown profits.",
    ("Why did voyages of exploration usually need a king or prince behind them?", "They were costly and risky",
     [("Sailors were not allowed to own ships", "Not on your sheet."), ("Only rulers could use the compass", "Not true."), ("Merchants had no interest in Asia", "Merchants wanted Asian goods.")],
     "Only a state could cover the cost and risk, hoping for wealth and power in return.")),
   ("Prince Henry the Navigator", "A prince of Portugal who funded voyages down Africa's west coast and gathered experts such as the mapmaker Jehuda Cresques.", "Portugal's sponsor.",
    ("Prince Henry the Navigator is best used as an example of:", "A state supporting exploration",
     [("A merchant who sailed alone to China", "He was a prince who funded others' voyages."), ("Spain's conquest of the Americas", "He was Portuguese, and focused on Africa."), ("The Dutch East India Company", "That came in 1602.")],
     "He shows a ruler paying for voyages and experts.")),
   ("Jehuda Cresques", "A mapmaker gathered by Prince Henry to help Portugal's voyages.", "Henry's mapmaker.",
    ("Why would Prince Henry bring a skilled mapmaker to Portugal?", "To help ships find new routes",
     [("To build the ships' sternpost rudders", "A mapmaker made maps."), ("To collect taxes in the colonies", "Not his job."), ("To lead Spain's armies", "Not related.")],
     "Gathering experts like Jehuda Cresques was part of state support.")),
  ]),
  ("Portugal's trading-post empire", "Portugal's model: control trade, not land.", [
   ("Dias (1488)", "The Portuguese captain who rounded the Cape of Good Hope in 1488, finding the sea route around Africa.", "Around Africa, 1488.",
    ("Which voyage made da Gama's 1498 trip to India possible?", "Dias rounding the Cape in 1488",
     [("Columbus sailing west from Spain in 1492", "That reached the Caribbean, not a route to India."), ("Magellan–Elcano in 1519", "That came after 1498."), ("Cartier in 1534", "That came after 1498.")],
     "Dias found the sea route around Africa that da Gama followed to India.")),
   ("Cape of Good Hope", "The point ships had to round to sail around Africa toward Asia.", "Africa's corner.",
    ("Why did the Dutch set up a supply station at the Cape in 1652?", "Ships to Asia passed it",
     [("It was the start of the Silk Roads", "That is in Central Asia."), ("Spain's silver mines were there", "Spain's colonies were in the Americas."), ("Cartier founded it in 1534", "Cartier was in Canada.")],
     "Ships sailing around Africa to Asia needed to stop and resupply at the Cape.")),
   ("Da Gama (1498)", "The Portuguese captain who reached India by sea in 1498, opening direct sea trade between Europe and Asia.", "India by sea, 1498.",
    ("What was the most important economic effect of da Gama's voyage?", "Direct sea trade with Asia",
     [("Spain's conquest of the Caribbean islands", "That followed Columbus."), ("The first trip around the world", "That was Magellan–Elcano."), ("The founding of New Amsterdam", "That was Dutch, in North America.")],
     "Da Gama opened direct sea trade between Europe and Asia.")),
   ("Trading-post empire", "Fortified posts along the coasts of Africa, India and Southeast Asia that controlled trade chokepoints instead of ruling large areas of land.", "Hold the ports, not the land.",
    ("How did Portugal's empire differ from Spain's?", "Portugal controlled trade, not land",
     [("Portugal conquered more land than Spain did", "Spain built the land empire."), ("Portugal relied on encomienda labor", "That was Spain."), ("Portugal never left Europe", "It built posts from Africa to Asia.")],
     "Portugal's model was fortified trading posts; Spain's was conquest of land.")),
   ("Strait of Malacca", "A narrow sea passage in Southeast Asia, one of the chokepoints Portugal's fortified posts controlled.", "Hold the narrows, hold the trade.",
    ("Why would Portugal put a fort at a narrow sea passage instead of conquering inland?", "To control the trade passing through",
     [("To start sugar farms along the whole coast", "Not Portugal's model in Asia."), ("To build Spanish galleons", "Not related."), ("To find longitude", "That was solved in 1761.")],
     "Holding chokepoints like the Strait of Malacca let Portugal control trade.")),
   ("Bypassing overland routes", "Portugal's sea route connected European markets to the Asian spice trade and went around the land routes run by Islamic powers.", "Around, not through.",
    ("Which group lost business when Portugal began shipping spices around Africa?", "Overland traders in Islamic lands",
     [("Spanish miners in the Americas", "They were not part of the spice route."), ("English colonists in North America", "Not in the spice trade."), ("Inca road builders", "Different region.")],
     "The sea route bypassed overland routes run by Islamic powers.")),
  ]),
 ]),
 ("Spain and the North Atlantic", "Topic 4.2. Spain built a land empire in the Americas. England, France and the Dutch crossed the North Atlantic looking for another route to Asia.", [
  ("Spain's land empire", "Spain's model: conquer land, then pull out its wealth.", [
   ("Columbus (1492)", "An Italian navigator Spain sponsored to reach Asia by sailing west; he reached the Caribbean instead, opening the Americas to conquest.", "Aimed at Asia, found the Americas.",
    ("Which statement about Columbus's 1492 voyage is most accurate?", "He was trying to reach Asia",
     [("He was trying to find the Americas", "The Americas were an accident."), ("He sailed for Portugal around Africa", "Spain sponsored him, and he sailed west."), ("He sailed east along Africa", "He sailed west.")],
     "Columbus sailed west to reach Asia and reached the Caribbean by accident.")),
   ("Spanish colonies", "Lands Spain ruled in the Americas, which sent wealth home from mining and farming and spread European culture and Catholicism.", "Mine it, farm it, convert it.",
    ("Which pair best describes Spain's goals in its American colonies?", "Wealth and spreading Catholicism",
     [("Trading posts and control of sea chokepoints", "That was Portugal's model."), ("A northern passage to Asia", "That was England's and France's search."), ("Fur trade only", "Spain mined and farmed.")],
     "Spain pulled out wealth through mining and agriculture and spread Catholicism.")),
   ("Encomienda system", "A Spanish system that forced Native people to work, producing wealth for Spain.", "Forced Native labor.",
    ("Which detail best shows the economic motive behind Spain's empire?", "Forced Native labor that made Spain rich",
     [("Spreading the Catholic faith in the colonies", "That is religious, not economic."), ("Sailing west to reach Asia", "That is a route, not how the colonies made money."), ("Charting the St. Lawrence", "That was France.")],
     "The encomienda used forced Native labor to produce wealth for Spain.")),
   ("Magellan–Elcano expedition (1519–1522)", "The first voyage around the world; one ship of a five-ship fleet returned to Spain in 1522, proving the Atlantic and Pacific connect.", "Around the world, one ship home.",
    ("What did the voyage that returned to Spain in 1522 prove?", "The Atlantic and Pacific connect",
     [("The Americas were part of Asia", "It showed an ocean beyond the Americas."), ("Longitude could be measured", "That came in 1761."), ("Africa could not be sailed around", "Dias had done it in 1488.")],
     "The first circumnavigation proved the oceans connect.")),
  ]),
  ("North Atlantic crossings", "England, France and the Dutch looked for a northern route to Asia, then made money from colonies, trading companies and the fur trade.", [
   ("John Cabot", "An explorer for England who searched for a Northwest Passage to Asia.", "England's search north.",
    ("Why did England send John Cabot across the North Atlantic?", "To find a northern way to Asia",
     [("To conquer the Aztec Empire in Mexico", "Not on your sheet; Spain was in Mexico."), ("To round the Cape of Good Hope", "That was Portugal's route."), ("To found Cape Town", "That was Dutch, in 1652.")],
     "Cabot searched for a Northwest Passage to Asia.")),
   ("Northwest Passage", "A hoped-for sea route to Asia through or around North America.", "A shortcut that wasn't there.",
    ("England and France both sent explorers into North American waters. What were they hoping to find?", "A northern sea route to Asia",
     [("The Cape of Good Hope in southern Africa", "That is in Africa."), ("Gold and silver mines like Spain's", "Your sheet says they wanted a passage to Asia."), ("The Strait of Malacca", "That is in Southeast Asia.")],
     "Both searched for a Northwest Passage.")),
   ("Jacques Cartier", "A French explorer who charted the St. Lawrence River (1534–1535), opening the way for French settlements in Canada.", "France's river, Canada's start.",
    ("A French captain sails up a great river in Canada searching for a passage to Asia. Who is he, and what was one effect?", "Cartier; French settlement in Canada",
     [("Cabot; English colonies in the Caribbean", "Cabot sailed for England, not up the St. Lawrence."), ("Dias; the sea route around Africa", "Dias was Portuguese, in Africa."), ("Columbus; Spain reaches Asia", "Columbus never reached Asia.")],
     "Cartier charted the St. Lawrence, opening the way for French Canada.")),
   ("Dutch East India Company (1602)", "A Dutch trading company founded in 1602 that came to dominate Southeast Asian trade.", "Dutch trade in Asia.",
    ("Which development best shows a European state making money in Asia by trade rather than by conquering land?", "The Dutch East India Company",
     [("The encomienda system in New Spain", "That was Spain's forced labor."), ("Columbus's voyage across the Atlantic", "That was Spain."), ("Cartier's river charts", "That was France.")],
     "The Dutch East India Company dominated Southeast Asian trade.")),
   ("New Amsterdam", "A Dutch holding in North America.", "The Dutch foothold in America.",
    ("New Amsterdam shows that the Dutch:", "Also held land in North America",
     [("Traded only in Southeast Asian ports", "They also held New Amsterdam."), ("Conquered the Inca", "That was Spain."), ("Never crossed the Atlantic", "New Amsterdam is in North America.")],
     "The Dutch were active in both Southeast Asia and North America.")),
   ("Cape Town (1652)", "A Dutch supply station founded at the Cape in 1652.", "A Dutch rest stop on the way to Asia.",
    ("Cape Town's founding in 1652 is best explained by:", "Dutch trade in Asia expanding",
     [("Spain's silver mines in the Americas", "Not related to the Cape."), ("Cartier's search for a passage", "That was in Canada."), ("Portugal's first voyage around Africa", "That was Dias in 1488.")],
     "As Dutch trade in Asia grew, ships needed a supply station on the way.")),
   ("Fur trade", "One way England, France and the Dutch made money in North America.", "Furs from the north.",
    ("Compared with Spain's mines, how did the French in North America mainly make money?", "Through the fur trade",
     [("Through gold and silver mines", "That describes Spain."), ("Through fortified spice posts", "That describes Portugal."), ("Through the encomienda", "That was Spain.")],
     "England, France and the Dutch made money from colonies, trading companies and the fur trade.")),
  ]),
 ]),
]


from u4_more import MORE  # topics 4.3 to 4.8
DECKS += MORE


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../content/unit-04")
    os.makedirs(root, exist_ok=True)
    md, asks, seen = [], {}, set()
    for d, (deck, dintro, secs) in enumerate(DECKS, 1):
        md += [f"# Deck {d}: {deck}", "", f"> {dintro}", ""]
        for sname, sintro, cards in secs:
            md += [f"## {sname}", "", f"> {sintro}", "", "| Term | Definition | Hook |", "|---|---|---|"]
            for term, dfn, hook, (q, right, wrongs, exp) in cards:
                assert term not in seen, term; seen.add(term)
                assert term.split(" (")[0].lower() not in dfn.lower(), f"definition repeats its term: {term}"
                assert len(right) <= max(len(w[0]) for w in wrongs), f"right is longest: {term}"
                assert all(w[1] for w in wrongs)
                md.append(f"| {term} | {dfn} | {hook} |")
                asks[term] = [{"q": q, "right": right, "wrong": [list(w) for w in wrongs], "exp": exp}]
            md.append("")
    open(os.path.join(root, "cards.md"), "w").write("\n".join(md))
    json.dump(asks, open(os.path.join(root, "asks.json"), "w"), indent=1, ensure_ascii=False)
    print("cards", len(seen))


main()
