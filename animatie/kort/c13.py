import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 13: risico's scoren en escaleren.", 2.0),
("V1", "Dit is het risicoregister. Elke rij is één risico. Je geeft elk risico een kans en een impact.", 0.5),
("V2", "De kans scoor je van één tot vijf: zeldzaam, onwaarschijnlijk, mogelijk, waarschijnlijk, bijna zeker. Onderbouw je kans met iets: een cijfer uit het dossier, een vergelijkbaar geval, of een uitkomst uit practicum 2 of 4.", 0.5),
("V3", "De impact scoor je ook van één tot vijf, op vier dimensies: het individu, een groep of de samenleving, rechten en waardigheid, en de organisatie. De totale impact is de hoogste van de vier, niet het gemiddelde. Een risico dat de organisatie weinig kost, maar iemands rechten zwaar raakt, is een zwaar risico.", 0.9),
("Q1", "Tussenvraag. Een risico scoort impact één voor de organisatie, maar vijf op rechten en waardigheid. Wat is de totale impact? A, drie, het gemiddelde. B, vijf, de hoogste.", 8),
("Q1b", "Het antwoord is B. De totale impact is altijd de hoogste van de vier dimensies.", 0.9),
("V4", "De score is kans maal impact. Eén tot vier is laag. Vijf tot negen is gemiddeld. Tien tot veertien is hoog. Vijftien tot negentien is zeer hoog. En twintig tot vijfentwintig is kritiek.", 0.5),
("V5", "Sommige risico's escaleer je, los van de score. Als de impact op rechten vier of hoger is. Als de schade onomkeerbaar is. Als een kwetsbare groep wordt geraakt met een impact van vier of hoger. Of als er geen bezwaarmogelijkheid is, en de impact drie of hoger.", 0.9),
("Q2", "Tussenvraag. Een risico scoort kans één en impact vier, op rechten. De score is vier: laag. Wat doe je? A, niets, de score is laag. B, escaleren, want de impact op rechten is vier.", 8),
("Q2b", "Het antwoord is B. Een lage score betekent niet dat het risico licht is.", 0.9),
("N1", "Nu jij. Kies jullie vijf belangrijkste risico's. Scoor ze inherent, dus zonder maatregelen die er nog niet zijn. En zet bij elk risico of het escaleert, en waarom.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Het risicoregister", "title": "Elke rij is één risico",
  "panels": [{"kind": "table", "head": ["Risico", "Kans", "Impact", "Score"], "widths": ["55%", "15%", "15%", "15%"], "rows": [
     {"c": ["R-01 · Binnenland vaker onterecht afgewezen", "4", "4", "16"]}, {"c": ["R-02 · Geen uitleg bij afwijzing", "5", "3", "15"]}, {"c": ["R-03 · Geen bezwaarroute", "4", "4", "16"]}]}]},
 {"key": "V2", "kicker": "Kans", "title": "Van zeldzaam tot bijna zeker",
  "panels": [{"kind": "flow", "size": 34, "items": [{"t": "1", "s": "zeldzaam", "w": "zeldzaam"}, {"t": "2", "s": "onwaarschijnlijk", "w": "onwaarschijnlijk"}, {"t": "3", "s": "mogelijk", "w": "mogelijk"}, {"t": "4", "s": "waarschijnlijk", "w": " waarschijnlijk"}, {"t": "5", "s": "bijna zeker", "w": "bijna zeker", "hi": True}]}],
  "banner": {"t": "Onderbouw de kans: dossier, vergelijkbaar geval, practicum 2 of 4.", "w": "Onderbouw"}},
 {"key": "V3", "kicker": "Impact op vier dimensies", "title": "De hoogste telt, niet het gemiddelde",
  "panels": [{"kind": "cards", "cols": 4, "items": [{"t": "Het individu", "w": "het individu"}, {"t": "Groep of samenleving", "w": "een groep", "accent": "gold"}, {"t": "Rechten en waardigheid", "w": "rechten en waardigheid", "dark": True}, {"t": "De organisatie", "w": "en de organisatie", "accent": "green"}]}],
  "banner": {"t": "Totale impact = de hoogste van de vier.", "w": "De totale"}},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Impact 1 voor de organisatie, maar 5 op rechten en waardigheid. Wat is de totale impact?", "options": ["A. 3, het gemiddelde", "B. 5, de hoogste"], "good": 1, "note": "De hoogste van de vier"},
 {"key": "V4", "kicker": "Score = kans × impact", "title": "Vijf klassen",
  "panels": [{"kind": "flow", "size": 32, "items": [{"t": "1–4", "s": "laag", "w": "laag"}, {"t": "5–9", "s": "gemiddeld", "w": "gemiddeld"}, {"t": "10–14", "s": "hoog", "w": "is hoog"}, {"t": "15–19", "s": "zeer hoog", "w": "zeer hoog"}, {"t": "20–25", "s": "kritiek", "w": "kritiek", "hi": True}]}]},
 {"key": "V5", "kicker": "Escaleren, los van de score", "title": "Vier vlaggen",
  "panels": [{"kind": "cards", "cols": 2, "minH": 150, "items": [{"t": "Impact op rechten 4 of hoger", "w": "Als de impact", "accent": "red"}, {"t": "Schade onomkeerbaar", "w": "onomkeerbaar", "accent": "red"},
     {"t": "Kwetsbare groep, impact 4 of hoger", "w": "kwetsbare", "accent": "red"}, {"t": "Geen bezwaar, impact 3 of hoger", "w": "geen bezwaarmogelijkheid", "accent": "red"}]}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Kans 1, impact 4 op rechten. Score 4: laag. Wat doe je?", "options": ["A. Niets: de score is laag", "B. Escaleren: de impact op rechten is 4"], "good": 1, "note": "Een lage score is niet altijd een licht risico"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Kies jullie vijf belangrijkste risico's.", "w": "Kies"}, {"t": "Scoor ze inherent: zonder maatregelen die er nog niet zijn.", "w": "Scoor"}, {"t": "Zet erbij of het escaleert, en waarom.", "w": "En zet"}]},
]
build("13", {"clip": "Kennisclip 13", "blok": "blok 1", "title": ["Risico's scoren", "en escaleren"]}, R, scenes, "Werkboek A-ET, tabblad Risicoregister; NIST AI RMF 1.0 (MAP en MEASURE).")
