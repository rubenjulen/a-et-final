import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 17: maatregelen ontwerpen, en wat overblijft.", 2.0),
("V1", "Maak beleid, en zorg voor transparantie, zijn geen maatregelen. In deze clip: wat wel.", 0.5),
("V2", "Een maatregel heeft een functie. Voorkomen: het gaat niet mis, zoals geslacht uit het model halen. Opsporen: je merkt het als het misgaat, zoals een test per groep, elk kwartaal. Herstellen: je maakt het goed, zoals een herbeoordeling van afgewezen aanvragen. Een sterk ontwerp heeft per belangrijk risico minstens twee van de drie.", 0.6),
("V3", "Er zijn vijf soorten: techniek, data en model, proces, mens, en governance. Een risico dat ontstaat door hoe mensen werken, los je niet alleen met techniek op. Bij een chatbot zijn typische maatregelen: een AI-melding, overdracht aan een mens, en geen persoonsgegevens naar een externe dienst.", 0.9),
("Q1", "Tussenvraag. Een kwartaaltest die verschillen tussen groepen laat zien. Welke functie heeft die maatregel? A, voorkomen. B, opsporen.", 8),
("Q1b", "Het antwoord is B, opsporen. Je merkt het als het misgaat.", 0.9),
("V4", "Wanneer is een maatregel bruikbaar? Stel zes vragen. Wat is het doel? Wie is eigenaar? Hoe werkt het precies? Welk bewijs laat zien dat het gebeurt? Hoe controleer je dat het werkt? En wie bouwt het in: het team in A-AI2, of de partner?", 0.6),
("V5", "Dan het restrisico. Schat na de maatregelen opnieuw de kans en de impact. Maatregelen die voorkomen, verlagen vooral de kans. Maatregelen die opsporen of herstellen, verlagen vaak de impact. Blijft de impact op rechten hoog, dan blijft het besluit bij de directie. En een restrisico van één bij alles, is niet geloofwaardig.", 0.9),
("Q2", "Tussenvraag. Een groep zet het restrisico van alle risico's op één. Wat zeg je? A, prima, de maatregelen werken. B, niet geloofwaardig: wat kan er ondanks de maatregelen nog misgaan?", 8),
("Q2b", "Het antwoord is B. Eerlijk restrisico maakt een ontwerp juist sterker.", 0.9),
("N1", "Nu jij. Kies twee tot drie maatregelen per risico, met een eigenaar en een controle. Maak een afspraak met A-AI2 over wat jullie inbouwen. En schat eerlijk het restrisico.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Geen maatregelen", "title": "“Maak beleid” is geen maatregel",
  "panels": [{"kind": "compare", "left": {"label": "Geen maatregel", "t": "“Maak beleid.” · “Zorg voor transparantie.”", "accent": "red", "w": "Maak beleid"}, "right": {"label": "Wel", "t": "Wie doet wat, wanneer, en hoe zie je dat?", "accent": "green", "dark": True, "w": "wat wel"}}]},
 {"key": "V2", "kicker": "Drie functies", "title": "Voorkomen, opsporen, herstellen",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Voorkomen", "t": "Het gaat niet mis", "s": "geslacht uit het model", "w": "Voorkomen"}, {"label": "Opsporen", "t": "Je merkt het", "s": "test per groep, elk kwartaal", "w": "Opsporen", "accent": "gold"},
     {"label": "Herstellen", "t": "Je maakt het goed", "s": "herbeoordeling van afwijzingen", "w": "Herstellen", "accent": "green"}]}],
  "banner": {"t": "Per belangrijk risico: minstens twee van de drie.", "w": "Een sterk ontwerp"}},
 {"key": "V3", "kicker": "Vijf soorten", "title": "Niet alles is techniek",
  "panels": [{"kind": "flow", "size": 34, "items": [{"t": "Techniek", "w": "techniek"}, {"t": "Data en model", "w": "data en model"}, {"t": "Proces", "w": "proces"}, {"t": "Mens", "w": "mens,"}, {"t": "Governance", "w": "governance", "hi": True}],
     "extra": {"kind": "quote", "light": True, "size": 34, "label": "Bij een chatbot", "text": "AI-melding · overdracht aan een mens · geen persoonsgegevens naar een externe dienst", "w": "Bij een chatbot"}}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Een kwartaaltest laat verschillen tussen groepen zien. Welke functie heeft die maatregel?", "options": ["A. Voorkomen", "B. Opsporen"], "good": 1, "note": "Je merkt het als het misgaat"},
 {"key": "V4", "kicker": "Bruikbaar?", "title": "Zes vragen bij elke maatregel",
  "panels": [{"kind": "cards", "cols": 3, "minH": 140, "size": 40, "items": [{"t": "Wat is het doel?", "w": "Wat is het doel"}, {"t": "Wie is eigenaar?", "w": "Wie is eigenaar"}, {"t": "Hoe werkt het?", "w": "Hoe werkt"},
     {"t": "Welk bewijs?", "w": "Welk bewijs"}, {"t": "Hoe controleer je het?", "w": "Hoe controleer"}, {"t": "Wie bouwt het in?", "w": "wie bouwt", "dark": True}]}]},
 {"key": "V5", "kicker": "Restrisico", "title": "Wat blijft er over?",
  "panels": [{"kind": "compare", "left": {"label": "Voorkomen", "t": "verlaagt vooral de kans", "w": "voorkomen, verlagen"}, "right": {"label": "Opsporen en herstellen", "t": "verlagen vaak de impact", "w": "opsporen of herstellen"}}],
  "banner": {"t": "Impact op rechten blijft hoog? Dan beslist de directie. Overal 1 is niet geloofwaardig.", "w": "Blijft de impact"}},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Een groep zet het restrisico van alle risico's op 1. Wat zeg je?", "options": ["A. Prima, de maatregelen werken", "B. Niet geloofwaardig: wat kan er nog misgaan?"], "good": 1, "note": "Eerlijk restrisico maakt een ontwerp sterker"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Twee tot drie maatregelen per risico, met eigenaar en controle.", "w": "Kies"}, {"t": "Spreek met A-AI2 af wat jullie inbouwen.", "w": "Maak een afspraak"}, {"t": "Schat eerlijk het restrisico.", "w": "En schat"}]},
]
build("17", {"clip": "Kennisclip 17", "blok": "blok 2", "title": ["Maatregelen", "ontwerpen"], "sub": "en wat overblijft"}, R, scenes, "Werkboek A-ET, tabbladen K7 en Control_Catalog; ISO/IEC 42001:2023 Annex A.")
