import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 20: transparantie en rolverdeling.", 2.0),
("V1", "Transparantie is niet: alles publiceren. Het is: elke doelgroep weet wat ze nodig heeft om te begrijpen, te controleren, of bezwaar te maken.", 0.5),
("V2", "Er zijn drie doelgroepen. Getroffenen: dat er een systeem meebeslist, waarvoor, en hoe bezwaar werkt. Medewerkers: wat het systeem kan en niet kan, en waarom het dit adviseert. Toezicht en directie: hoe het werkt, hoe het presteert, en wat er is gelogd. In blok 2 schrijven jullie de verklaring voor de eerste groep.", 0.6),
("V3", "Schrijf begrijpelijk: korte zinnen, geen vakjargon, de belangrijkste informatie eerst. Bij een chatbot moeten mensen weten dat ze met AI praten, aan het begin van het gesprek. En de organisatie blijft verantwoordelijk voor wat haar chatbot zegt.", 0.9),
("Q1", "Tussenvraag. Waar meldt een chatbot het best dat hij AI is? A, in de privacyverklaring op de website. B, aan het begin van het gesprek.", 8),
("Q1b", "Het antwoord is B. Mensen moeten het weten op het moment dat het speelt.", 0.9),
("V4", "Dan de rolverdeling, in een RACI. Per besluit of activiteit: Responsible voert uit. Accountable is eindverantwoordelijk, en dat is er precies één. Consulted wordt vooraf gevraagd. Informed hoort het achteraf.", 0.6),
("V5", "De belangrijkste vragen voor de RACI: wie mag het systeem stoppen? Wie besluit over hertraining? Wie accepteert het restrisico? Bij Suribank wist niemand het. Ik neem aan de directie, zei een medewerker.", 0.9),
("Q2", "Tussenvraag. Bij het besluit om het systeem te stoppen staan drie mensen als Accountable. Wat is het probleem? A, er moet precies één eindverantwoordelijke zijn. B, er moeten meer mensen Consulted zijn.", 8),
("Q2b", "Het antwoord is A. Met drie eindverantwoordelijken is niemand het echt.", 0.9),
("N1", "Nu jij. Schrijf een transparantieverklaring van één A4 voor de getroffenen. Maak een RACI met minstens acht activiteiten. En zet bij stoppen, hertrainen en restrisico precies één A.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Transparantie", "title": "Niet alles publiceren, maar het juiste delen",
  "panels": [{"kind": "flow", "items": [{"t": "Begrijpen", "w": "begrijpen"}, {"t": "Controleren", "w": "controleren"}, {"t": "Bezwaar maken", "w": "bezwaar te maken", "hi": True}]}]},
 {"key": "V2", "kicker": "Drie doelgroepen", "title": "Wie moet wat weten?",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Getroffenen", "t": "Dat er AI meebeslist, en hoe bezwaar werkt", "w": "Getroffenen", "dark": True},
     {"label": "Medewerkers", "t": "Wat het kan en niet kan, en waarom dit advies", "w": "Medewerkers", "accent": "gold"}, {"label": "Toezicht en directie", "t": "Hoe het werkt, presteert en wat is gelogd", "w": "Toezicht"}]},
   {"at": "V3", "kind": "compare", "left": {"label": "Begrijpelijk", "t": "Korte zinnen, geen jargon", "items": [{"t": "belangrijkste informatie eerst", "w": "de belangrijkste"}], "w": "Schrijf"},
     "right": {"label": "Bij een chatbot", "t": "AI-melding aan het begin", "items": [{"t": "de organisatie blijft verantwoordelijk voor wat de chatbot zegt", "w": "verantwoordelijk"}], "w": "Bij een chatbot", "dark": True}}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Waar meldt een chatbot het best dat hij AI is?", "options": ["A. In de privacyverklaring op de website", "B. Aan het begin van het gesprek"], "good": 1, "note": "Op het moment dat het speelt"},
 {"key": "V4", "kicker": "Rolverdeling", "title": "De RACI",
  "panels": [{"kind": "cards", "cols": 4, "items": [{"label": "R", "t": "Responsible", "s": "voert uit", "w": "Responsible"}, {"label": "A", "t": "Accountable", "s": "eindverantwoordelijk: precies één", "w": "Accountable", "dark": True},
     {"label": "C", "t": "Consulted", "s": "vooraf gevraagd", "w": "Consulted", "accent": "gold"}, {"label": "I", "t": "Informed", "s": "achteraf geïnformeerd", "w": "Informed", "accent": "green"}]},
   {"at": "V5", "kind": "table", "head": ["Beslissing", "A"], "widths": ["70%", "30%"], "rows": [
     {"c": ["Het systeem stoppen", "?"], "w": "wie mag"}, {"c": ["Besluiten over hertraining", "?"], "w": "Wie besluit"}, {"c": ["Het restrisico accepteren", "?"], "w": "Wie accepteert"}, {"c": ["Suribank: “Ik neem aan de directie.”", "niemand"], "w": "Ik neem", "hi": True}]}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Bij het besluit om het systeem te stoppen staan drie mensen als Accountable. Wat is het probleem?", "options": ["A. Er moet precies één eindverantwoordelijke zijn", "B. Er moeten meer mensen Consulted zijn"], "good": 0, "note": "Met drie eindverantwoordelijken is niemand het echt"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Een transparantieverklaring van één A4.", "w": "Schrijf"}, {"t": "Een RACI met minstens acht activiteiten.", "w": "Maak"}, {"t": "Precies één A bij stoppen, hertrainen en restrisico.", "w": "En zet"}]},
]
build("20", {"clip": "Kennisclip 20", "blok": "blok 2", "title": ["Transparantie", "en rolverdeling"]}, R, scenes, "AI-verordening art. 13 en 50; Moffatt v. Air Canada (2024); Suribank-dossier D7 (fictief).")
