import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 16: van risico naar toetsbare eis.", 2.0),
("V1", "Een risico zegt wat er mis kan gaan. Een eis zegt wat er waar moet zijn om dat te voorkomen. In deze clip de stap daartussen.", 0.5),
("V2", "Per risico kies je eerst een respons. Vermijden: het risicovolle deel stoppen, zoals geslacht niet meer gebruiken. Verminderen: kans of impact kleiner maken met maatregelen. Delen: een deel van de gevolgen bij een ander leggen, zoals via een contract. Of accepteren: bewust niets extra doen, met een eigenaar die dat besluit draagt.", 0.6),
("V3", "Let op: delen is zelden genoeg. Een contract met de leverancier verschuift kosten. Maar de klant die onterecht wordt afgewezen, heeft daar niets aan.", 0.9),
("Q1", "Tussenvraag. Een bank sluit een contract waarin de leverancier de kosten van fouten betaalt. Welke respons is dat? A, verminderen. B, delen.", 8),
("Q1b", "Het antwoord is B, delen. En voor de getroffen klant verandert er niets.", 0.9),
("V4", "Dan het ontwerpdoel: het risico omgedraaid, in gewone taal. Aanvragers uit het binnenland worden niet vaker onterecht afgewezen dan aanvragers aan de kust.", 0.5),
("V5", "En de eis: wat er aantoonbaar waar moet zijn, met een acceptatiecriterium. Vóór ingebruikname worden de prestaties per groep getest. Wordt een vooraf bepaalde grens overschreden, dan gaat het systeem niet live.", 0.5),
("V6", "De toets voor een eis: kan iemand anders over drie maanden zeggen of hieraan is voldaan? Zo nee, dan is het een wens. Het model moet eerlijk zijn, is een wens. En een grens, zoals een maximaal verschil tussen groepen, is een bestuurlijke keuze. Stel er een voor, met een reden, en zeg wie hem vaststelt.", 0.9),
("Q2", "Tussenvraag. Welke zin is een toetsbare eis? A, het model moet eerlijk zijn. B, vóór livegang wordt per regio getest, en bij meer dan vijf procentpunt verschil in onterechte afwijzingen gaat het systeem niet live.", 8),
("Q2b", "Het antwoord is B. Iemand anders kan nagaan of eraan is voldaan.", 0.9),
("N1", "Nu jij. Kies voor elk van je vijf risico's een respons. Schrijf het ontwerpdoel. En formuleer één of twee eisen, met een acceptatiecriterium.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "De stap ertussen", "title": "Van wat mis kan gaan naar wat waar moet zijn",
  "panels": [{"kind": "flow", "items": [{"t": "Risico", "s": "wat kan misgaan", "w": "Een risico"}, {"t": "Respons", "s": "wat doe je ermee"}, {"t": "Ontwerpdoel", "s": "het risico omgedraaid"}, {"t": "Eis", "s": "wat waar moet zijn", "hi": True}]}]},
 {"key": "V2", "kicker": "Vier responsen", "title": "Vermijden, verminderen, delen of accepteren",
  "panels": [{"kind": "cards", "cols": 4, "items": [{"t": "Vermijden", "s": "het risicovolle deel stoppen", "w": "Vermijden", "accent": "red"}, {"t": "Verminderen", "s": "kans of impact kleiner", "w": "Verminderen"},
     {"t": "Delen", "s": "gevolgen bij een ander, via contract", "w": "Delen", "accent": "gold"}, {"t": "Accepteren", "s": "bewust, met een eigenaar", "w": "accepteren", "accent": "green"}]}],
  "banner": {"k": "V3", "t": "Delen is zelden genoeg: de getroffen klant heeft niets aan een contract.", "w": "Let op"}},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Een bank laat de leverancier per contract de kosten van fouten betalen. Welke respons is dat?", "options": ["A. Verminderen", "B. Delen"], "good": 1, "note": "Voor de getroffen klant verandert er niets"},
 {"key": "V4", "kicker": "Ontwerpdoel en eis", "title": "Het risico omgedraaid, en toetsbaar gemaakt",
  "panels": [{"kind": "quote", "light": True, "size": 40, "label": "Ontwerpdoel", "text": "Aanvragers uit het binnenland worden niet vaker onterecht afgewezen dan aanvragers aan de kust.", "w": "Aanvragers"},
   {"at": "V5", "kind": "quote", "size": 38, "label": "Eis, met acceptatiecriterium", "text": "Vóór ingebruikname worden de prestaties per groep getest. Wordt een vooraf bepaalde grens overschreden, dan gaat het systeem niet live.", "w": "Vóór"}]},
 {"key": "V6", "kicker": "De toets", "title": "Kan iemand anders nagaan of eraan is voldaan?",
  "panels": [{"kind": "compare", "left": {"label": "Wens", "t": "“Het model moet eerlijk zijn.”", "accent": "red", "w": "Het model moet"},
     "right": {"label": "Grens", "t": "Een bestuurlijke keuze", "items": [{"t": "stel er een voor, met een reden", "w": "Stel er"}, {"t": "zeg wie hem vaststelt", "w": "zeg wie"}], "w": "En een grens", "dark": True}}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Welke zin is een toetsbare eis?", "options": ["A. Het model moet eerlijk zijn.", "B. Vóór livegang per regio testen; bij meer dan 5 procentpunt verschil gaat het niet live."], "good": 1, "note": "Iemand anders kan het nagaan"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Kies per risico een respons.", "w": "Kies"}, {"t": "Schrijf het ontwerpdoel.", "w": "Schrijf"}, {"t": "Formuleer één of twee eisen met een acceptatiecriterium.", "w": "En formuleer"}]},
]
build("16", {"clip": "Kennisclip 16", "blok": "blok 2", "title": ["Van risico naar", "toetsbare eis"]}, R, scenes, "ISO 31000:2018 (risicobehandeling); NIST AI RMF 1.0 (MANAGE); Suribank-casus (fictief).")
