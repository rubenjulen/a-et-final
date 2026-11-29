import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 19: bezwaar en herstel.", 2.0),
("V1", "Elk systeem maakt fouten. De vraag is: wat gebeurt er dan met de mens die geraakt wordt?", 0.5),
("V2", "Een goede bezwaarroute heeft zes kenmerken. Bekend: het staat in het besluit zelf. Laagdrempelig: geen advocaat of formulier van vijf pagina's nodig. Met uitleg: je weet waartegen je bezwaar maakt. Onafhankelijk: iemand die niet bij het eerste besluit betrokken was. Snel: met een vaste termijn. En herstellend: krijg je gelijk, dan wordt de schade goedgemaakt.", 0.9),
("Q1", "Tussenvraag. Een klant moet een formulier van vijf pagina's invullen, en weet niet waarom ze is afgewezen. Welke kenmerken ontbreken? A, laagdrempelig en met uitleg. B, snel en onafhankelijk.", 8),
("Q1b", "Het antwoord is A. Zonder uitleg weet je niet waartegen je bezwaar maakt.", 0.9),
("V3", "Er is een zevende: leren. Elk gegrond bezwaar is een signaal. Hoeveel bezwaren komen er, waarover, en wat doen we ermee in het model en het proces? Zonder die terugkoppeling komt dezelfde fout steeds terug.", 0.6),
("V4", "In de toeslagenaffaire kregen ouders lang geen inzicht in hun dossier. En als ze het kregen, was veel zwartgelakt. Ze wisten niet waartegen ze bezwaar maakten.", 0.6),
("V5", "En herstel is meer dan geld. Een excuus. Het besluit herzien. Gegevens corrigeren. Een label verwijderen. Vraag je af: wat is herstel voor jouw getroffene?", 0.9),
("Q2", "Tussenvraag. Een bank telt elk gegrond bezwaar, en past het model aan als dezelfde fout vaak terugkomt. Welk kenmerk is dat? A, leren. B, onafhankelijk.", 8),
("Q2b", "Het antwoord is A, leren. Elk gegrond bezwaar is een signaal.", 0.9),
("N1", "Nu jij. Ontwerp de bezwaarroute voor jullie getroffene. Toets hem aan de zes kenmerken, plus leren. En schrijf op wat herstel voor deze persoon betekent.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Elk systeem maakt fouten", "title": "Wat gebeurt er met wie geraakt wordt?",
  "panels": [{"kind": "quote", "label": "De vraag", "text": "Wat gebeurt er met de mens die door een fout wordt geraakt?", "w": "De vraag"}]},
 {"key": "V2", "kicker": "Zes kenmerken", "title": "Een bezwaarroute die werkt",
  "panels": [{"kind": "cards", "cols": 3, "minH": 160, "size": 40, "items": [{"t": "Bekend", "s": "staat in het besluit", "w": "Bekend"}, {"t": "Laagdrempelig", "s": "geen advocaat nodig", "w": "Laagdrempelig"}, {"t": "Met uitleg", "s": "waartegen bezwaar?", "w": "Met uitleg"},
     {"t": "Onafhankelijk", "s": "niet de eerste beslisser", "w": "Onafhankelijk", "accent": "gold"}, {"t": "Snel", "s": "vaste termijn", "w": "Snel", "accent": "gold"}, {"t": "Herstellend", "s": "schade goedmaken", "w": "herstellend", "accent": "gold"}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Een formulier van vijf pagina's, en geen uitleg waarom je bent afgewezen. Welke kenmerken ontbreken?", "options": ["A. Laagdrempelig en met uitleg", "B. Snel en onafhankelijk"], "good": 0, "note": "Zonder uitleg geen echt bezwaar"},
 {"key": "V3", "kicker": "De zevende", "title": "Leren van elk bezwaar",
  "panels": [{"kind": "flow", "items": [{"t": "Bezwaar", "w": "Elk gegrond"}, {"t": "Tellen", "s": "hoeveel, waarover?", "w": "Hoeveel"}, {"t": "Aanpassen", "s": "model en proces", "w": "wat doen we"}, {"t": "Minder fouten", "hi": True, "w": "Zonder die"}]},
   {"at": "V4", "kind": "quote", "label": "Kerncasus · de toeslagenaffaire", "text": "Ouders kregen lang geen inzicht in hun dossier. Wat ze kregen, was vaak zwartgelakt.", "w": "In de toeslagenaffaire", "sub": "Ze wisten niet waartegen ze bezwaar maakten.", "subW": "Ze wisten"}]},
 {"key": "V5", "kicker": "Herstel", "title": "Herstel is meer dan geld",
  "panels": [{"kind": "cards", "cols": 4, "items": [{"t": "Een excuus", "w": "Een excuus"}, {"t": "Besluit herzien", "w": "Het besluit"}, {"t": "Gegevens corrigeren", "w": "Gegevens"}, {"t": "Label verwijderen", "w": "Een label", "dark": True}]}],
  "banner": {"t": "Wat is herstel voor jouw getroffene?", "w": "Vraag je af"}},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Een bank telt gegronde bezwaren en past het model aan als een fout vaak terugkomt. Welk kenmerk is dat?", "options": ["A. Leren", "B. Onafhankelijk"], "good": 0, "note": "Elk gegrond bezwaar is een signaal"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Ontwerp de bezwaarroute voor jullie getroffene.", "w": "Ontwerp"}, {"t": "Toets hem aan de zes kenmerken, plus leren.", "w": "Toets"}, {"t": "Schrijf op wat herstel voor deze persoon betekent.", "w": "En schrijf"}]},
]
build("19", {"clip": "Kennisclip 19", "blok": "blok 2", "title": ["Bezwaar", "en herstel"]}, R, scenes, "Parlementaire ondervragingscommissie Kinderopvangtoeslag (2020), Ongekend onrecht; AI-verordening art. 86.")
