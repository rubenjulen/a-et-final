import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 21: monitoren met grenzen en acties.", 2.0),
("V1", "Een model dat vandaag goed werkt, werkt over een jaar misschien niet meer. Andere klanten, inflatie, een nieuwe wet, een nieuw filiaal. Het model kent alleen het verleden waarvan het leerde.", 0.5),
("V2", "Wacht niet op de uitkomst. Of een lening wordt terugbetaald, zie je pas na maanden. Wie er aanvraagt, en wat er wordt besloten, zie je meteen. Monitor allebei.", 0.6),
("V3", "Er zijn drie soorten ethische signalen. Groepsverschillen: fouten en afwijzingen per groep. Proces: het aandeel afwijkingen door medewerkers, bezwaren op tijd afgehandeld, overdrachten aan een mens. En mensen: klachten, gegronde bezwaren, en signalen van medewerkers.", 0.9),
("Q1", "Tussenvraag. Het aandeel afwijzingen in het binnenland stijgt. Welk soort signaal is dat? A, een groepsverschil. B, een procesignaal.", 8),
("Q1b", "Het antwoord is A, een groepsverschil.", 0.9),
("V4", "Elk signaal heeft vijf onderdelen: wat meet je, hoe vaak, wie meet het, wat is de grens, en wat gebeurt er als die wordt overschreden, door wie? Zonder grens is het een getal. Zonder actie is het een alarm dat niemand hoort.", 0.6),
("V5", "Er zijn drie niveaus van actie. Onderzoeken. Bijsturen: de drempel aanpassen, of meer gevallen naar een mens. En stilzetten: terug naar handwerk.", 0.6),
("V6", "En twee vaste regels. De incidentroute: wat is een incident, wie meldt het aan wie, en binnen welke termijn? En het stopcriterium: wanneer gaat het systeem uit, en wie beslist dat?", 0.9),
("Q2", "Tussenvraag. Een groep meet elke maand het verschil in afwijzingen tussen regio's, maar spreekt geen grens af. Wat ontbreekt? A, een grens, en wat er gebeurt als die wordt overschreden. B, een tweede meting per week.", 8),
("Q2b", "Het antwoord is A. Zonder grens en actie is het alleen een getal.", 0.9),
("N1", "Nu jij. Kies vijf tot acht ethische signalen, uit alle drie de soorten. Geef elk signaal de vijf onderdelen. En schrijf een incidentroute en een stopcriterium. Dat is hoofdstuk 8.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "De wereld verandert", "title": "Werkt het over een jaar nog?",
  "panels": [{"kind": "cards", "cols": 4, "items": [{"t": "Andere klanten", "w": "Andere klanten"}, {"t": "Inflatie", "w": "inflatie"}, {"t": "Een nieuwe wet", "w": "een nieuwe wet"}, {"t": "Een nieuw filiaal", "w": "een nieuw filiaal", "accent": "gold"}]}],
  "banner": {"t": "Het model kent alleen het verleden waarvan het leerde.", "w": "Het model kent"}},
 {"key": "V2", "kicker": "Niet wachten", "title": "Monitor de invoer én de uitkomst",
  "panels": [{"kind": "compare", "left": {"label": "Later zichtbaar", "t": "De uitkomst", "items": [{"t": "terugbetaald? pas na maanden", "w": "pas na"}], "w": "Of een lening"},
     "right": {"label": "Meteen zichtbaar", "t": "Invoer en beslissing", "items": [{"t": "wie er aanvraagt, wat er wordt besloten", "w": "Wie er"}], "dark": True, "w": "zie je meteen"}}]},
 {"key": "V3", "kicker": "Drie soorten ethische signalen", "title": "Wat volg je?",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Groepen", "t": "Fouten en afwijzingen per groep", "w": "Groepsverschillen"}, {"label": "Proces", "t": "Afwijkingen, bezwaartermijnen, overdrachten", "w": "Proces", "accent": "gold"},
     {"label": "Mensen", "t": "Klachten, gegronde bezwaren, signalen", "w": "En mensen", "accent": "green"}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Het aandeel afwijzingen in het binnenland stijgt. Welk soort signaal is dat?", "options": ["A. Een groepsverschil", "B. Een procesignaal"], "good": 0, "note": "Een groepsverschil"},
 {"key": "V4", "kicker": "Vijf onderdelen per signaal", "title": "Een getal wordt pas een signaal met een grens en een actie",
  "titleSize": 54,
  "panels": [{"kind": "flow", "size": 34, "items": [{"t": "Wat", "w": "wat meet je"}, {"t": "Hoe vaak", "w": "hoe vaak"}, {"t": "Wie meet", "w": "wie meet"}, {"t": "Grens", "w": "wat is de grens"}, {"t": "Actie, door wie", "w": "wat gebeurt", "hi": True}]},
   {"at": "V5", "kind": "ladder", "items": [{"t": "Onderzoeken", "w": "Onderzoeken", "accent": "blue"}, {"t": "Bijsturen", "s": "drempel aanpassen, meer naar een mens", "w": "Bijsturen", "accent": "gold"}, {"t": "Stilzetten", "s": "terug naar handwerk", "w": "stilzetten", "accent": "red"}]}]},
 {"key": "V6", "kicker": "Twee vaste regels", "title": "Incidentroute en stopcriterium",
  "panels": [{"kind": "compare", "left": {"label": "Incidentroute", "t": "Wat is een incident?", "items": [{"t": "wie meldt aan wie", "w": "wie meldt"}, {"t": "binnen welke termijn", "w": "binnen welke"}], "w": "De incidentroute"},
     "right": {"label": "Stopcriterium", "t": "Wanneer gaat het uit?", "items": [{"t": "en wie beslist dat", "w": "wie beslist"}], "dark": True, "w": "het stopcriterium"}}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Een groep meet elke maand het verschil in afwijzingen tussen regio's, zonder grens. Wat ontbreekt?", "options": ["A. Een grens, en wat er gebeurt als die wordt overschreden", "B. Een tweede meting per week"], "good": 0, "note": "Zonder grens en actie: alleen een getal"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Vijf tot acht ethische signalen, uit alle drie de soorten.", "w": "Kies"}, {"t": "Elk signaal met de vijf onderdelen.", "w": "Geef"}, {"t": "Een incidentroute en een stopcriterium: hoofdstuk 8.", "w": "En schrijf"}]},
]
build("21", {"clip": "Kennisclip 21", "blok": "blok 3", "title": ["Monitoren met", "grenzen en acties"]}, R, scenes, "ISO/IEC 42001:2023, clausule 9 en 10; NIST AI RMF 1.0 (MEASURE, MANAGE).")
