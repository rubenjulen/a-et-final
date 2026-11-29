import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 18: menselijke controle die werkt.", 2.0),
("V1", "Bijna elk AI-ontwerp zegt: er zit een mens tussen. Maar wanneer betekent dat iets, en wanneer is het een stempel?", 0.5),
("V2", "Er zijn drie posities. Mens in de lus: elk besluit gaat langs een mens. Mens op de lus: het systeem beslist, een mens houdt toezicht en kan ingrijpen. Mens aan het roer: een mens bepaalt of, waar en hoe het systeem wordt ingezet. Welke past, hangt af van de impact van het besluit.", 0.6),
("V3", "Het gevaar is automation bias. Mensen volgen een systeem vaker dan goed is, vooral bij tijdsdruk. Bij Suribank weken medewerkers bij 4 van de 211 dossiers af. Een medewerker zei: als het model het zegt, ligt het niet bij mij.", 0.9),
("Q1", "Tussenvraag. Bij welke positie beslist het systeem zelf, en kijkt een mens mee om in te grijpen? A, mens in de lus. B, mens op de lus.", 8),
("Q1b", "Het antwoord is B, mens op de lus.", 0.9),
("V4", "Zes voorwaarden maken controle echt. Informatie: zie je waarom het systeem dit adviseert? Tijd: genoeg om echt te kijken. Kennis: weet je wanneer het systeem niet te vertrouwen is? Bevoegdheid: mag je afwijken? Cultuur: is afwijken normaal? En registratie: worden afwijkingen bijgehouden? Mist er één, dan wordt de mens een stempel.", 0.6),
("V5", "Leg vooraf vast welke gevallen altijd naar een mens gaan: afwijzingen, scores dicht bij de drempel, kwetsbare groepen. Bij een chatbot betekent controle vooral: wanneer draagt hij over aan een mens? Bij bezwaar, bij boosheid, bij een kwetsbare situatie, en altijd als de gebruiker erom vraagt.", 0.6),
("V6", "En test of het werkt. Leg medewerkers een dossier voor waarin het model aantoonbaar fout zit. Wijken ze af? Zo niet, dan werkt de controle niet.", 0.9),
("Q2", "Tussenvraag. Medewerkers hebben vijftien seconden per dossier, en worden afgerekend op elke afwijking. Welke voorwaarden ontbreken? A, tijd en cultuur. B, informatie en kennis.", 8),
("Q2b", "Het antwoord is A. Zonder tijd, en met een cultuur die afwijken bestraft, wordt de mens een stempel.", 0.9),
("N1", "Nu jij. Kies de belangrijkste beslissing in jullie toepassing. Kies de positie van de mens. En ontwerp de controle met alle zes voorwaarden, en een test die laat zien of het werkt.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Een mens ertussen", "title": "Controle, of een stempel?",
  "panels": [{"kind": "quote", "label": "De vraag", "text": "Wanneer betekent “er zit een mens tussen” iets, en wanneer is het een stempel?", "w": "Maar wanneer"}]},
 {"key": "V2", "kicker": "Drie posities", "title": "In, op of aan het roer",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "In de lus", "t": "Elk besluit langs een mens", "w": "Mens in de lus"}, {"label": "Op de lus", "t": "Systeem beslist, mens kan ingrijpen", "w": "Mens op de lus", "accent": "gold"},
     {"label": "Aan het roer", "t": "Mens bepaalt of, waar en hoe", "w": "Mens aan het roer", "dark": True}]},
   {"at": "V3", "kind": "compare", "left": {"label": "Automation bias", "t": "Mensen volgen het systeem vaker dan goed is", "items": [{"t": "vooral bij tijdsdruk", "w": "tijdsdruk"}], "accent": "red"},
     "right": {"label": "Suribank", "t": "4 van de 211 dossiers: afgeweken", "items": [{"t": "“Als het model het zegt, ligt het niet bij mij.”", "w": "Een medewerker"}], "dark": True, "w": "Bij Suribank"}}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Het systeem beslist zelf, en een mens kijkt mee om in te grijpen. Welke positie?", "options": ["A. Mens in de lus", "B. Mens op de lus"], "good": 1, "note": "Mens op de lus"},
 {"key": "V4", "kicker": "Zes voorwaarden", "title": "Mist er één, dan wordt de mens een stempel",
  "panels": [{"kind": "cards", "cols": 3, "minH": 150, "size": 40, "items": [{"t": "Informatie", "w": "Informatie"}, {"t": "Tijd", "w": "Tijd"}, {"t": "Kennis", "w": "Kennis"},
     {"t": "Bevoegdheid", "w": "Bevoegdheid", "accent": "gold"}, {"t": "Cultuur", "w": "Cultuur", "accent": "gold"}, {"t": "Registratie", "w": "registratie", "accent": "gold"}]}]},
 {"key": "V5", "kicker": "Wanneer kijkt een mens?", "title": "Vooraf vastleggen, en testen",
  "panels": [{"kind": "compare", "left": {"label": "Altijd naar een mens", "t": "Reviewtrigger", "items": [{"t": "afwijzingen", "w": "afwijzingen"}, {"t": "scores bij de drempel", "w": "drempel"}, {"t": "kwetsbare groepen", "w": "kwetsbare groepen"}]},
     "right": {"label": "Bij een chatbot", "t": "Overdracht aan een mens", "items": [{"t": "bezwaar, boosheid, kwetsbare situatie", "w": "Bij bezwaar"}, {"t": "altijd als de gebruiker erom vraagt", "w": "altijd als"}], "w": "Bij een chatbot", "dark": True}}],
  "banner": {"k": "V6", "t": "Test: een dossier waarin het model fout zit. Wijken medewerkers af?", "w": "En test"}},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Vijftien seconden per dossier, en afgerekend op elke afwijking. Welke voorwaarden ontbreken?", "options": ["A. Tijd en cultuur", "B. Informatie en kennis"], "good": 0, "note": "Zonder tijd en veilige cultuur: een stempel"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Kies de belangrijkste beslissing.", "w": "Kies de belangrijkste"}, {"t": "Kies de positie van de mens.", "w": "Kies de positie"}, {"t": "Ontwerp de zes voorwaarden, en een test.", "w": "En ontwerp"}]},
]
build("18", {"clip": "Kennisclip 18", "blok": "blok 2", "title": ["Menselijke controle", "die werkt"]}, R, scenes, "AI-verordening art. 14; Parasuraman & Manzey (2010), automation bias; Suribank-dossier D8 (fictief).")
