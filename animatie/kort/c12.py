import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 12: van dilemma naar risico.", 2.0),
("V1", "In verslagen zie ik vaak één grote lijst met problemen. Daarin staan waarden, klachten, keuzes en risico's door elkaar. In deze clip halen we ze uit elkaar.", 0.5),
("V2", "Een waarde is wat we belangrijk vinden, zoals gelijke kansen. Een kwestie: een waarde staat onder druk. Aanvragers uit het binnenland worden vaker afgewezen. Een dilemma: een keuze tussen twee waarden die allebei zwaar wegen. Snel en goedkoop beslissen, of iedere aanvrager persoonlijk beoordelen.", 0.5),
("V3", "Een hazard is een bron van mogelijke schade, zoals een model dat leert van oude goedkeuringen. Een risico is een hazard, met een kans en een schade. Een control is een maatregel die de kans of de schade kleiner maakt. Wat daarna overblijft, is het restrisico.", 0.9),
("Q1", "Tussenvraag. Snel en goedkoop beslissen, of iedere aanvrager persoonlijk beoordelen. Is dat een dilemma of een risico? A, een dilemma. B, een risico.", 8),
("Q1b", "Het antwoord is A. Het is een keuze tussen twee waarden. Kan iets gebeuren, met een kans en een schade? Dan is het een risico.", 0.9),
("V4", "Schrijf een risico altijd in dezelfde vorm: door oorzaak kan gebeurtenis optreden, met als gevolg schade, voor wie. Bijvoorbeeld: door het leren van oude goedkeuringen kan het model aanvragers uit het binnenland vaker onterecht afwijzen, met als gevolg dat een groep die al minder krediet krijgt, verder buiten de boot valt.", 0.6),
("V5", "Elk dilemma levert risico's op, aan beide kanten van de keuze. Kies je voor snelheid, dan is het risico onterechte afwijzing zonder menselijke blik. Kies je voor persoonlijke beoordeling, dan is het risico langere wachttijden, en willekeur tussen medewerkers. Beide horen in het register.", 0.9),
("Q2", "Tussenvraag. Welke zin is een goed geschreven risico? A, het model is niet eerlijk. B, door ontbrekende inkomensgegevens kan het model mensen met informeel werk vaker afwijzen, met als gevolg dat zij geen krediet krijgen.", 8),
("Q2b", "Het antwoord is B. Er staan een oorzaak, een gebeurtenis, een schade, en wie het raakt in.", 0.9),
("N1", "Nu jij. Kies ieder een eigen dilemma voor je canvas. Leid uit elk dilemma minstens één risico af, aan beide kanten van de keuze. En schrijf het in de vaste vorm in het register van de groep.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Eén grote lijst met problemen?", "title": "Waarden, keuzes en risico's uit elkaar halen",
  "panels": [{"kind": "quote", "label": "Wat vaak misgaat", "text": "Waarden, klachten, keuzes en risico's door elkaar, in één lijst.", "w": "Daarin"}]},
 {"key": "V2", "kicker": "Begrippen", "title": "Van waarde naar dilemma",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Waarde", "t": "Wat we belangrijk vinden", "s": "gelijke kansen", "w": "Een waarde"},
     {"label": "Kwestie", "t": "Een waarde onder druk", "s": "het binnenland vaker afgewezen", "w": "Een kwestie", "accent": "gold"},
     {"label": "Dilemma", "t": "Een keuze tussen twee waarden", "s": "snel beslissen of persoonlijk beoordelen", "w": "Een dilemma", "dark": True}]},
   {"at": "V3", "kind": "flow", "items": [{"t": "Hazard", "s": "bron van schade", "w": "Een hazard"}, {"t": "Risico", "s": "hazard + kans + schade", "w": "Een risico is"}, {"t": "Control", "s": "maakt kans of schade kleiner", "w": "Een control"}, {"t": "Restrisico", "s": "wat overblijft", "w": "restrisico", "hi": True}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Snel en goedkoop beslissen, of iedere aanvrager persoonlijk beoordelen. Dilemma of risico?", "options": ["A. Een dilemma", "B. Een risico"], "good": 0, "note": "Een keuze tussen twee waarden"},
 {"key": "V4", "kicker": "De vaste vorm", "title": "Zo schrijf je een risico",
  "panels": [{"kind": "flow", "size": 36, "items": [{"t": "Door …", "s": "oorzaak", "w": "door oorzaak"}, {"t": "kan …", "s": "gebeurtenis", "w": "kan gebeurtenis"}, {"t": "met als gevolg …", "s": "schade", "w": "met als gevolg schade"}, {"t": "voor …", "s": "wie", "w": "voor wie", "hi": True}],
     "extra": {"kind": "quote", "light": True, "size": 34, "label": "Suribank", "text": "Door het leren van oude goedkeuringen kan het model aanvragers uit het binnenland vaker onterecht afwijzen, met uitsluiting van krediet als gevolg.", "w": "Bijvoorbeeld"}}]},
 {"key": "V5", "kicker": "Een dilemma, twee kanten", "title": "Elke keuze heeft eigen risico's",
  "panels": [{"kind": "compare", "left": {"label": "Kies je snelheid", "t": "Risico", "items": [{"t": "onterechte afwijzing zonder menselijke blik", "w": "onterechte"}], "w": "Kies je voor snelheid"},
     "right": {"label": "Kies je persoonlijke beoordeling", "t": "Risico", "items": [{"t": "langere wachttijden", "w": "langere"}, {"t": "willekeur tussen medewerkers", "w": "willekeur"}], "w": "Kies je voor persoonlijke"}}],
  "banner": {"t": "Beide horen in het register.", "w": "Beide horen"}},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Welke zin is een goed geschreven risico?", "options": ["A. Het model is niet eerlijk.", "B. Door ontbrekende inkomensgegevens kan het model mensen met informeel werk vaker afwijzen, waardoor zij geen krediet krijgen."], "good": 1, "note": "Oorzaak, gebeurtenis, schade, en voor wie"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Kies ieder een eigen dilemma voor je canvas.", "w": "Kies ieder"}, {"t": "Leid aan beide kanten minstens één risico af.", "w": "Leid"}, {"t": "Schrijf het in de vaste vorm in het register.", "w": "En schrijf"}]},
]
build("12", {"clip": "Kennisclip 12", "blok": "blok 1", "title": ["Van dilemma", "naar risico"]}, R, scenes, "ISO 31000:2018 (begrippen risico en beheersmaatregel); Suribank-casus (fictief).")
