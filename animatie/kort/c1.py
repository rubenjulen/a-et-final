import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 1: van deel 1 naar AI & Ethics.", 2.0),
("V1", "In deel 1 heb je een prototype gebouwd, met data gewerkt en een proces geautomatiseerd. Je weet hoe een model leert, en hoe je een chatbot of agent in elkaar zet. In deel 2 maak je die oplossing beter in A-AI2, en regel je in A-DG de data eromheen.", 0.6),
("V2", "In AI & Ethics stel je de vraag die daaronder ligt. A-AI2 vraagt vooral: werkt het, en kan het groter? A-DG vraagt: zijn de data op orde, en mag het van de regels? A-ET vraagt: is het goed om het zo te doen, en voor wie gaat het mis?", 0.5),
("V3", "Een oplossing kan werken en toegestaan zijn, en toch niet verantwoord. Denk aan een chatbot die snel antwoordt, maar mensen zonder smartphone buitensluit.", 0.9),
("Q1", "Tussenvraag. Welke vraag hoort bij AI & Ethics? A, kan het model sneller antwoorden? B, voor wie gaat het mis als het model zich vergist?", 8),
("Q1b", "Het antwoord is B. In AI & Ethics kijk je naar de mensen die de gevolgen merken.", 0.9),
("V4", "Je begint niet bij nul. In A-AI1 heb je de ethische kant van je prototype al besproken. Zoek die evaluatie op. Wat jullie toen zagen, is het begin van de nulmeting in blok 1. Nu gaan we dieper: met bewijs, met de mensen die de gevolgen merken, en met maatregelen die jullie echt inbouwen.", 0.6),
("V5", "Aan het eind van de module beantwoord je één vraag over jullie eigen oplossing: is die verantwoord inzetbaar, en onder welke voorwaarden? De maatregelen die jullie bedenken, bouwen jullie in A-AI2 in, en laten jullie zien op de AI Solutions Day.", 0.9),
("Q2", "Tussenvraag. Wat is het eindproduct van AI & Ethics? A, een nieuw prototype. B, een onderbouwd oordeel: is jullie oplossing verantwoord inzetbaar, en onder welke voorwaarden?", 8),
("Q2b", "Het antwoord is B. Het prototype maak je in A-AI2. Hier geef je het oordeel, met bewijs.", 0.9),
("N1", "Nu jij. Zoek de ethische evaluatie uit A-AI1 op. Schrijf in één zin wat jullie oplossing doet, en voor wie. En noteer één groep die er misschien minder goed van wordt.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Wat je al kunt", "title": "Van prototype naar verantwoorde inzet",
  "panels": [{"kind": "flow", "items": [{"t": "Deel 1", "s": "prototype, data, automatisering", "w": "In deel 1"}, {"t": "A-AI2", "s": "de oplossing beter maken", "w": "A-AI2"}, {"t": "A-DG", "s": "de data eromheen regelen", "w": "A-DG"}]}]},
 {"key": "V2", "kicker": "Drie vragen", "title": "Werkt het, mag het, is het verantwoord?",
  "panels": [{"kind": "cards", "cols": 3, "items": [
     {"label": "A-AI2", "t": "Werkt het, en kan het groter?", "w": "A-AI2 vraagt", "accent": "blue"},
     {"label": "A-DG", "t": "Zijn de data op orde, en mag het?", "w": "A-DG vraagt", "accent": "gold"},
     {"label": "A-ET", "t": "Is het goed, en voor wie gaat het mis?", "w": "A-ET vraagt", "dark": True}]}],
  "banner": {"k": "V3", "t": "Werken en mogen is nog niet hetzelfde als verantwoord.", "w": "Een oplossing"}},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Welke vraag hoort bij AI & Ethics?", "options": ["A. Kan het model sneller antwoorden?", "B. Voor wie gaat het mis als het model zich vergist?"], "good": 1, "note": "Je kijkt naar de mensen die de gevolgen merken"},
 {"key": "V4", "kicker": "Je begint niet bij nul", "title": "Van evaluatie in A-AI1 naar nulmeting",
  "panels": [{"kind": "flow", "items": [{"t": "Evaluatie A-AI1", "s": "wat jullie toen zagen", "w": "In A-AI1"}, {"t": "Nulmeting", "s": "blok 1", "w": "nulmeting"}, {"t": "Bewijs en getroffenen", "s": "dieper kijken", "w": "met bewijs"}, {"t": "Maatregelen", "s": "echt ingebouwd", "w": "maatregelen", "hi": True}]}]},
 {"key": "V5", "kicker": "Het eindproduct", "title": "Eén vraag over jullie eigen oplossing",
  "panels": [{"kind": "quote", "label": "Assessment 2", "text": "Is onze oplossing verantwoord inzetbaar, en onder welke voorwaarden?", "w": "is die verantwoord", "sub": "Maatregelen ingebouwd in A-AI2, en te zien op de AI Solutions Day.", "subW": "De maatregelen"}]},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Wat is het eindproduct van AI & Ethics?", "options": ["A. Een nieuw prototype", "B. Een onderbouwd oordeel: verantwoord inzetbaar, en onder welke voorwaarden?"], "good": 1, "note": "Het oordeel, met bewijs"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Zoek de ethische evaluatie uit A-AI1 op.", "w": "Zoek"}, {"t": "Schrijf in één zin wat jullie oplossing doet, en voor wie.", "w": "Schrijf"}, {"t": "Noteer één groep die er minder goed van kan worden.", "w": "En noteer"}]},
]
build("1", {"clip": "Kennisclip 1", "blok": "blok 0", "title": ["Van deel 1 naar", "AI & Ethics"]}, R, scenes, "Studiewijzer A-ET 2026-2027.")
