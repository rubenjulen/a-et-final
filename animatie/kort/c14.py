import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 14: van diagnose naar plan van aanpak.", 2.0),
("V1", "Jullie rapport heeft nu vier hoofdstukken analyse en een risicoregister. Het laatste deel van hoofdstuk 5 zegt: wat betekent dit, en wat gaan we nu doen?", 0.5),
("V2", "Volg de keten: bewijs, gap, dilemma, risico. Het voorlopig oordeel staat aan het eind van die keten, niet ernaast. Elke zin in het oordeel moet terug te voeren zijn op iets eerder in het rapport.", 0.5),
("V3", "Er zijn drie oordelen: verantwoord inzetbaar, inzetbaar onder voorwaarden, en nu niet. In Assessment 1 is het oordeel voorlopig. Zeg welk oordeel je nu verwacht, en wat het nog kan veranderen.", 0.5),
("V4", "Een voorbeeld bij Suribank. Voorlopig: nu niet in de huidige vorm, wel onder voorwaarden. Voorwaarden: een bezwaarroute, een menselijke beoordeling van afwijzingen, en testen per regio. Onzeker: of de verschillen tussen regio's deels terecht zijn.", 0.9),
("Q1", "Tussenvraag. Wat hoort in een voorlopig oordeel? A, wat je nu verwacht, en wat het oordeel nog kan veranderen. B, een definitief eindoordeel, zonder twijfel.", 8),
("Q1b", "Het antwoord is A. Het oordeel is voorlopig, en eerlijk over wat nog onzeker is.", 0.9),
("V5", "Dan het plan. Vijf vragen. Welke drie risico's pakken we eerst aan, en waarom? Welk bewijs ontbreekt nog, en hoe krijgen we het? Welke maatregel bouwen we in A-AI2 in? Wie is eigenaar van welk hoofdstuk? En wat doen we wanneer, tot 11 maart?", 0.6),
("V6", "Een plan is geen lijst met goede voornemens. We gaan meer onderzoek doen, is geen plan. We vragen vóór 15 februari het afwijzingscijfer per filiaal op bij de afdeling krediet, wel.", 0.9),
("Q2", "Tussenvraag. Welke regel is een echt plan? A, we gaan beter kijken naar de data. B, Ravi vraagt vóór 15 februari bij de afdeling krediet het afwijzingscijfer per filiaal op.", 8),
("Q2b", "Het antwoord is B. Er staan een wie, een wat en een wanneer in.", 0.9),
("N1", "Nu jij. Schrijf jullie voorlopig oordeel, met de voorwaarden en wat onzeker is. Beantwoord de vijf vragen. En houd het kort: een halve pagina tot een pagina.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Hoofdstuk 5", "title": "Wat betekent dit, en wat gaan we doen?",
  "panels": [{"kind": "flow", "items": [{"t": "H1–H4", "s": "analyse", "w": "vier hoofdstukken"}, {"t": "Register", "s": "risico's", "w": "risicoregister"}, {"t": "H5", "s": "oordeel en plan", "w": "hoofdstuk 5", "hi": True}]}]},
 {"key": "V2", "kicker": "De keten", "title": "Het oordeel staat aan het eind, niet ernaast",
  "panels": [{"kind": "flow", "items": [{"t": "Bewijs", "w": "bewijs"}, {"t": "Gap", "w": "gap"}, {"t": "Dilemma", "w": "dilemma"}, {"t": "Risico", "w": "risico."}, {"t": "Oordeel", "w": "voorlopig oordeel", "hi": True}]},
   {"at": "V3", "kind": "cards", "cols": 3, "items": [{"label": "Oordeel 1", "t": "Verantwoord inzetbaar", "w": "verantwoord inzetbaar", "accent": "green"}, {"label": "Oordeel 2", "t": "Inzetbaar onder voorwaarden", "w": "onder voorwaarden", "accent": "gold"}, {"label": "Oordeel 3", "t": "Nu niet", "w": "nu niet", "accent": "red"}]}]},
 {"key": "V4", "kicker": "Voorbeeld · Suribank", "title": "Een voorlopig oordeel",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Voorlopig", "t": "Nu niet zo; wel onder voorwaarden", "w": "Voorlopig", "dark": True},
     {"label": "Voorwaarden", "t": "Bezwaarroute, mens bij afwijzingen, testen per regio", "w": "Voorwaarden", "accent": "gold"}, {"label": "Onzeker", "t": "Zijn de verschillen tussen regio's deels terecht?", "w": "Onzeker", "accent": "red"}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Wat hoort in een voorlopig oordeel?", "options": ["A. Wat je nu verwacht, en wat het nog kan veranderen", "B. Een definitief eindoordeel, zonder twijfel"], "good": 0, "note": "Voorlopig, en eerlijk over wat onzeker is"},
 {"key": "V5", "kicker": "Het plan van aanpak", "title": "Vijf vragen",
  "panels": [{"kind": "table", "size": 32, "head": ["", "Vraag"], "widths": ["10%", "90%"], "rows": [
     {"c": ["1", "Welke drie risico's pakken we eerst aan, en waarom?"], "w": "Welke drie"}, {"c": ["2", "Welk bewijs ontbreekt nog, en hoe krijgen we het?"], "w": "Welk bewijs"},
     {"c": ["3", "Welke maatregel bouwen we in A-AI2 in?"], "w": "Welke maatregel"}, {"c": ["4", "Wie is eigenaar van welk hoofdstuk?"], "w": "Wie is"}, {"c": ["5", "Wat doen we wanneer, tot 11 maart?"], "w": "En wat"}]}]},
 {"key": "V6", "kicker": "Plan of voornemen?", "title": "Wie, wat en wanneer",
  "panels": [{"kind": "compare", "left": {"label": "Voornemen", "t": "“We gaan meer onderzoek doen.”", "accent": "red", "w": "We gaan"},
     "right": {"label": "Plan", "t": "“Vóór 15 februari vragen we het afwijzingscijfer per filiaal op.”", "accent": "green", "dark": True, "w": "We vragen"}}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Welke regel is een echt plan?", "options": ["A. We gaan beter kijken naar de data.", "B. Ravi vraagt vóór 15 februari het afwijzingscijfer per filiaal op."], "good": 1, "note": "Wie, wat en wanneer"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Schrijf het voorlopig oordeel, met voorwaarden en onzekerheid.", "w": "Schrijf"}, {"t": "Beantwoord de vijf vragen.", "w": "Beantwoord"}, {"t": "Houd het kort: een halve tot een hele pagina.", "w": "En houd"}]},
]
build("14", {"clip": "Kennisclip 14", "blok": "blok 1", "title": ["Van diagnose naar", "plan van aanpak"]}, R, scenes, "Kennispakket 1, Voorlopig oordeel en plan; Suribank-casus (fictief).")
