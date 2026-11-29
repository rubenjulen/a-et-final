import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 22: het beslismemo.", 2.0),
("V1", "Een directeur leest jullie rapport van twaalf pagina's niet. Wel één pagina. Wat moet daar staan?", 0.5),
("V2", "Eerst het oordeel. Er zijn er drie. Verantwoord inzetbaar: de risico's zijn beheerst, doorgaan met monitoring. Inzetbaar onder voorwaarden: doorgaan mag, mits bepaalde maatregelen er op tijd zijn. En nu niet: de risico's zijn te groot, of niet te beheersen binnen redelijke tijd. Nu niet telt even zwaar als de andere twee.", 0.6),
("V3", "Het memo heeft zeven vaste onderdelen. Het oordeel in de eerste zin. Waarom, met twee of drie redenen, waarvan minstens één uit een eigen test. Wat het oplevert. De voorwaarden. Het restrisico, en wie het accepteert. Wat het oordeel kan veranderen. En de volgende review, met het stopcriterium.", 0.9),
("Q1", "Tussenvraag. Waar staat het oordeel in het beslismemo? A, in de eerste zin. B, aan het eind, na de onderbouwing.", 8),
("Q1b", "Het antwoord is A. Een directeur moet het oordeel meteen zien.", 0.9),
("V4", "Maak de voorwaarden toetsbaar. De bezwaarroute werkt binnen drie maanden, is beter dan: er komt een bezwaarroute. Nog beter: werkt de bezwaarroute op 1 juli niet, dan gaan alle afwijzingen weer handmatig.", 0.6),
("V5", "Noem ook de baten. Een memo dat alleen risico's noemt, overtuigt geen directeur. Bij Suribank ging de doorlooptijd van veertien naar 1,6 werkdagen. Dat is voor klanten echt iets waard. En verwijs naar het rapport, in plaats van het te herhalen.", 0.9),
("Q2", "Tussenvraag. Welke voorwaarde is het sterkst? A, er komt een bezwaarroute. B, werkt de bezwaarroute op 1 juli niet, dan gaan alle afwijzingen weer handmatig.", 8),
("Q2b", "Het antwoord is B. Een termijn, en een gevolg als het niet lukt.", 0.9),
("N1", "Nu jij. Schrijf het memo op één pagina. Kies het oordeel dat uit het rapport volgt, niet het oordeel dat de organisatie wil horen. En lees het voor aan iemand die het rapport niet kent.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Eén pagina", "title": "Wat leest een directeur wel?",
  "panels": [{"kind": "compare", "left": {"label": "Niet gelezen", "t": "Rapport van 12 pagina's", "accent": "red", "w": "Een directeur"}, "right": {"label": "Wel gelezen", "t": "Het beslismemo: 1 pagina", "dark": True, "w": "Wel één"}}]},
 {"key": "V2", "kicker": "Drie oordelen", "title": "Kies het oordeel dat uit het rapport volgt",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Oordeel 1", "t": "Verantwoord inzetbaar", "s": "doorgaan, met monitoring", "w": "Verantwoord inzetbaar", "accent": "green"},
     {"label": "Oordeel 2", "t": "Onder voorwaarden", "s": "mits maatregelen op tijd", "w": "onder voorwaarden", "accent": "gold"}, {"label": "Oordeel 3", "t": "Nu niet", "s": "te groot of niet te beheersen", "w": "En nu niet", "accent": "red"}]}],
  "banner": {"t": "“Nu niet” telt even zwaar als de andere twee.", "w": "Nu niet telt"}},
 {"key": "V3", "kicker": "Zeven vaste onderdelen", "title": "De opbouw van het memo",
  "panels": [{"kind": "table", "size": 30, "pad": 11, "head": ["", "Onderdeel"], "widths": ["8%", "92%"], "rows": [
     {"c": ["1", "Het oordeel, in de eerste zin"], "w": "Het oordeel in"}, {"c": ["2", "Waarom: twee of drie redenen, één uit een eigen test"], "w": "Waarom"}, {"c": ["3", "Wat het oplevert"], "w": "Wat het oplevert"},
     {"c": ["4", "De voorwaarden"], "w": "De voorwaarden"}, {"c": ["5", "Restrisico, en wie het accepteert"], "w": "Het restrisico"}, {"c": ["6", "Wat het oordeel kan veranderen"], "w": "Wat het oordeel"}, {"c": ["7", "Volgende review, met stopcriterium"], "w": "En de volgende"}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Waar staat het oordeel in het beslismemo?", "options": ["A. In de eerste zin", "B. Aan het eind, na de onderbouwing"], "good": 0, "note": "Het oordeel meteen zichtbaar"},
 {"key": "V4", "kicker": "Toetsbare voorwaarden", "title": "Van belofte naar afspraak",
  "panels": [{"kind": "ladder", "items": [{"t": "“Er komt een bezwaarroute.”", "w": "er komt", "accent": "red"}, {"t": "“De bezwaarroute werkt binnen drie maanden.”", "w": "De bezwaarroute werkt", "accent": "gold"}, {"t": "“Werkt hij op 1 juli niet, dan weer handmatig.”", "w": "Nog beter", "accent": "green"}]}]},
 {"key": "V5", "kicker": "Ook de baten", "title": "Wat levert het op?",
  "panels": [{"kind": "quote", "label": "Suribank", "text": "Doorlooptijd van 14 naar 1,6 werkdagen.", "w": "Bij Suribank", "sub": "Verwijs naar het rapport, in plaats van het te herhalen.", "subW": "En verwijs"}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Welke voorwaarde is het sterkst?", "options": ["A. Er komt een bezwaarroute.", "B. Werkt de bezwaarroute op 1 juli niet, dan gaan alle afwijzingen weer handmatig."], "good": 1, "note": "Een termijn, en een gevolg"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Schrijf het memo op één pagina.", "w": "Schrijf"}, {"t": "Kies het oordeel dat uit het rapport volgt.", "w": "Kies"}, {"t": "Lees het voor aan iemand die het rapport niet kent.", "w": "En lees"}]},
]
build("22", {"clip": "Kennisclip 22", "blok": "blok 3", "title": ["Het", "beslismemo"]}, R, scenes, "ISO/IEC 42001:2023, clausule 9.3 (managementreview); voorbeeldrapport ClaimWacht; Suribank-casus (fictief).")
