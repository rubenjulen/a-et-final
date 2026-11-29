import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 15: de gewenste situatie bepalen.", 2.0),
("V1", "In blok 1 maten jullie waar de organisatie staat. Nu de vraag: waar moet ze staan? Het antwoord is niet: overal op niveau drie.", 0.5),
("V2", "De norm haal je uit twee bronnen. Eén: wat de norm vraagt. De UNESCO-aanbeveling, het NIST AI RMF, en in Suriname de Grondwet, met artikel 8 over non-discriminatie. Een privacywet is er nog niet, het ontwerp wel. Twee: wat er op het spel staat. Dat zijn de risico's uit jullie register.", 0.6),
("V3", "Dan de proportionaliteit. Een vuistregel. Doelniveau drie voor domeinen met een hoog risico of een escalatievlag. Niveau twee waar een basis genoeg is. Niveau één alleen als het domein nauwelijks speelt, en zeg dan waarom. Overal niveau drie is niet ambitieus, maar onrealistisch. Het kost geld en aandacht die naar de echte risico's moet.", 0.9),
("Q1", "Tussenvraag. Een groep zet het doelniveau op drie voor alle elf domeinen. Wat is het probleem? A, er is geen probleem: hoe hoger, hoe beter. B, het is onrealistisch, en de aandacht gaat niet naar de echte risico's.", 8),
("Q1b", "Het antwoord is B. Een goed doel is proportioneel: zwaar waar het risico groot is.", 0.9),
("V4", "De gap is het doelniveau min het huidige niveau. Maar prioriteit is niet hetzelfde als de grootte van de gap. Een gap van één in een domein met een kritisch risico gaat voor een gap van twee in een domein zonder groot risico.", 0.6),
("V5", "Een voorbeeld bij Suribank. Menselijke controle en bezwaar: nu één, doel drie, prioriteit hoog, want vier risico's escaleren omdat bezwaar ontbreekt. Security: nu twee, doel twee. Geen gap. Dat mag.", 0.9),
("Q2", "Tussenvraag. Welke gap gaat voor? A, een gap van twee in een domein zonder groot risico. B, een gap van één in een domein met een kritisch risico.", 8),
("Q2b", "Het antwoord is B. Prioriteit volgt het risico, niet de grootte van de gap.", 0.9),
("N1", "Nu jij. Geef voor alle elf domeinen een doelniveau, de gap en een prioriteit. Onderbouw elk domein met één zin. En gebruik dat als basis voor de eisen in hoofdstuk 6.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Van nulmeting naar doel", "title": "Waar moet de organisatie staan?",
  "panels": [{"kind": "quote", "label": "Niet overal op 3", "text": "Waar staat de organisatie, en waar moet ze staan?", "w": "Nu de vraag"}]},
 {"key": "V2", "kicker": "Twee bronnen voor de norm", "title": "Wat de norm vraagt, wat er op het spel staat",
  "panels": [{"kind": "compare", "left": {"label": "Bron 1", "t": "Wat de norm vraagt", "items": [{"t": "UNESCO-aanbeveling (2021)", "w": "UNESCO"}, {"t": "NIST AI RMF", "w": "NIST"}, {"t": "Grondwet Suriname, art. 8", "w": "Grondwet"}, {"t": "ontwerpwet privacy", "w": "privacywet"}], "w": "Eén: wat"},
     "right": {"label": "Bron 2", "t": "Wat er op het spel staat", "items": [{"t": "de risico's uit jullie register", "w": "Dat zijn"}], "w": "Twee: wat", "dark": True}}]},
 {"key": "V3", "kicker": "Proportionaliteit", "title": "Zwaar waar het moet, licht waar het kan",
  "panels": [{"kind": "cards", "cols": 3, "items": [{"label": "Doel 3", "t": "Hoog risico of escalatievlag", "w": "Doelniveau drie", "accent": "red"}, {"label": "Doel 2", "t": "Een basis is genoeg", "w": "Niveau twee", "accent": "gold"}, {"label": "Doel 1", "t": "Speelt nauwelijks: zeg waarom", "w": "Niveau één", "accent": "green"}]}],
  "banner": {"t": "Overal niveau 3 is niet ambitieus, maar onrealistisch.", "w": "Overal niveau"}},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Een groep zet het doelniveau op 3 voor alle elf domeinen. Wat is het probleem?", "options": ["A. Geen probleem: hoe hoger, hoe beter", "B. Onrealistisch; de aandacht gaat niet naar de echte risico's"], "good": 1, "note": "Een goed doel is proportioneel"},
 {"key": "V4", "kicker": "Gap en prioriteit", "title": "Gap = doel − nu. Prioriteit volgt het risico.",
  "panels": [{"kind": "compare", "left": {"label": "Gap van 1", "t": "Domein met een kritisch risico", "items": [{"t": "prioriteit: hoog", "w": "gaat voor"}], "accent": "red", "dark": True, "w": "Een gap van één"},
     "right": {"label": "Gap van 2", "t": "Domein zonder groot risico", "items": [{"t": "prioriteit: lager", "w": "zonder groot"}], "accent": "green", "w": "een gap van twee"}}]},
 {"key": "V5", "kicker": "Voorbeeld · Suribank", "title": "Twee domeinen",
  "panels": [{"kind": "table", "head": ["Domein", "Nu", "Doel", "Prioriteit"], "widths": ["46%", "14%", "14%", "26%"], "rows": [
     {"c": ["Menselijke controle en bezwaar", "1", "3", "hoog"], "w": "Menselijke controle", "hi": True}, {"c": ["Security", "2", "2", "geen gap"], "w": "Security"}]}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Welke gap gaat voor?", "options": ["A. Een gap van 2 in een domein zonder groot risico", "B. Een gap van 1 in een domein met een kritisch risico"], "good": 1, "note": "Prioriteit volgt het risico"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Doelniveau, gap en prioriteit voor alle elf domeinen.", "w": "Geef"}, {"t": "Eén zin onderbouwing per domein.", "w": "Onderbouw"}, {"t": "Gebruik het als basis voor de eisen in H6.", "w": "En gebruik"}]},
]
build("15", {"clip": "Kennisclip 15", "blok": "blok 2", "title": ["De gewenste", "situatie bepalen"]}, R, scenes, "UNESCO (2021); NIST AI RMF 1.0; Grondwet van Suriname, art. 8; Suribank-casus (fictief).")
