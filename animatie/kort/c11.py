import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen_lib import build
R = [
("V0", "Kennisclip 11: volwassenheid meten.", 2.0),
("V1", "Met de snelle scan gaf je een eerste score per domein. Nu maak je die score hard. Eerst: waar komt het idee van volwassenheid vandaan?", 0.5),
("V2", "Eind jaren tachtig ontwikkelt de Carnegie Mellon University het Capability Maturity Model, kortweg CMM, in opdracht van het Amerikaanse ministerie van Defensie. De vraag was: kan deze leverancier betrouwbaar software opleveren? Het antwoord zat niet in beloftes, maar in vastgelegde, herhaalbare processen. Het opvolgende CMMI kijkt per onderdeel: hoe goed beheerst een organisatie precies dit domein?", 0.6),
("V3", "Onze scan leent dat idee. Per domein geef je een score. Nul: niet aanwezig of onbekend. Eén: ad hoc. Twee: gedeeltelijk beheerst. Drie: aantoonbaar beheerst.", 0.6),
("V4", "Drie regels. Eén: een score zonder bewijs telt niet. Twee: twijfel je tussen twee niveaus, kies dan het laagste, en schrijf op wat ontbreekt. Drie: er is geen totaalscore. Goede beveiliging maakt een ontbrekende bezwaarroute niet goed.", 0.9),
("Q1", "Tussenvraag. Je twijfelt bij een domein tussen niveau één en niveau twee. Wat doe je? A, je kiest niveau twee, want er is al iets geregeld. B, je kiest niveau één, en schrijft op wat er ontbreekt.", 8),
("Q1b", "Het antwoord is B. Bij twijfel kies je het laagste niveau, en je noteert wat er nodig is voor het volgende.", 0.9),
("V5", "Hoe sterk is je bewijs? Sterk: een document, en waarneming of data die het bevestigen. Goed: een document of een concreet voorbeeld. Beperkt: één interview of uitspraak. Zwak: een aanname.", 0.5),
("V6", "Een voorbeeld bij Suribank. De werkinstructie staat toe dat medewerkers afwijken van het advies. Dat is een document. Maar bij 4 van de 211 aanvragen die een medewerker in oktober beoordeelde, week die af. Dat is data. Het document zegt niveau twee. De praktijk zegt niveau één.", 0.9),
("V7", "Let op: volwassenheid is niet hetzelfde als risico. Een organisatie kan alles netjes geregeld hebben, en toch een toepassing draaien waarbij een fout onomkeerbaar is. En een organisatie die alles ad hoc doet, loopt met een onschuldige toepassing weinig risico. Daarom maak je ook een risicoregister.", 0.9),
("Q2", "Tussenvraag. Een organisatie scoort op alle domeinen een drie. Is haar AI-toepassing daarmee veilig? A, ja, alles is aantoonbaar beheerst. B, niet per se: volwassenheid zegt niets over hoe groot het risico van de toepassing is.", 8),
("Q2b", "Het antwoord is B. Daarom horen de nulmeting en het risicoregister bij elkaar.", 0.9),
("N1", "Nu jij. Kies drie of vier domeinen. Beantwoord per domein de normvragen. En noteer bij elke score je bron, en hoe sterk je bewijs is.", 0.8),
]
scenes = [
 {"key": "V1", "kicker": "Van snelle scan naar nulmeting", "title": "Een score die je kunt aantonen",
  "panels": [{"kind": "quote", "label": "Waar we staan", "text": "Met de snelle scan gaf je een eerste score per domein. Nu maak je die score hard.", "w": "Nu maak"}]},
 {"key": "V2", "kicker": "Waar komt het vandaan?", "title": "Volwassenheid: van CMM tot de Janssen-scan",
  "panels": [{"kind": "flow", "items": [{"t": "Eind jaren 80", "s": "Carnegie Mellon, voor Defensie", "w": "Eind jaren"}, {"t": "CMM", "s": "herhaalbare processen, geen beloftes", "w": "Het antwoord"}, {"t": "CMMI", "s": "per domein: hoe goed beheerst?", "w": "Het opvolgende"}, {"t": "Janssen-scan", "s": "elf domeinen, vier niveaus", "w": "dit domein", "hi": True}]},
             {"at": "V3", "kind": "cards", "cols": 4, "num": True, "numLabel": "Niveau ", "items": [
                {"t": "0 · Niet aanwezig", "s": "of onbekend", "w": "Nul", "accent": "red", "label": "Niveau 0"}, {"t": "1 · Ad hoc", "s": "hangt af van personen", "w": "Eén: ad", "accent": "gold", "label": "Niveau 1"},
                {"t": "2 · Gedeeltelijk", "s": "deels geregeld", "w": "Twee: gedeeltelijk", "accent": "blue", "label": "Niveau 2"}, {"t": "3 · Aantoonbaar", "s": "beheerst, met bewijs", "w": "Drie: aantoonbaar", "accent": "green", "label": "Niveau 3"}]}]},
 {"key": "V4", "kicker": "Drie regels", "title": "Zo geef je een score",
  "panels": [{"kind": "cards", "cols": 3, "num": True, "numLabel": "Regel ", "items": [
     {"t": "Geen score zonder bewijs", "w": "Eén: een score"}, {"t": "Bij twijfel: het laagste niveau", "s": "en schrijf op wat ontbreekt", "w": "Twee: twijfel"}, {"t": "Geen totaalscore", "s": "goede beveiliging maakt een ontbrekende bezwaarroute niet goed", "w": "Drie: er is"}]}]},
 {"kind": "quiz", "key": "Q1", "a": "Q1b", "question": "Je twijfelt bij een domein tussen niveau 1 en niveau 2. Wat doe je?", "options": ["A. Niveau 2: er is al iets geregeld", "B. Niveau 1, en opschrijven wat ontbreekt"], "good": 1, "note": "Bij twijfel: het laagste niveau"},
 {"key": "V5", "kicker": "Bewijssterkte", "title": "Hoe sterk is je bewijs?",
  "panels": [{"kind": "table", "head": ["Sterkte", "Wat je hebt"], "widths": ["28%", "72%"], "rows": [
     {"c": ["Sterk", "Document én waarneming of data die het bevestigen"], "w": "Sterk"}, {"c": ["Goed", "Een document of een concreet voorbeeld"], "w": "Goed:"},
     {"c": ["Beperkt", "Eén interview of uitspraak"], "w": "Beperkt"}, {"c": ["Zwak", "Een aanname: “dat zal wel”"], "w": "Zwak"}]},
     {"at": "V6", "kind": "compare", "left": {"label": "Document (D3)", "t": "De werkinstructie staat afwijken toe", "items": [{"t": "zegt: niveau 2", "w": "Het document"}], "w": "werkinstructie"},
      "right": {"label": "Data (D11)", "t": "4 van de 211 aanvragen: afgeweken", "items": [{"t": "zegt: niveau 1", "w": "De praktijk"}], "w": "Maar bij", "dark": True}}]},
 {"key": "V7", "kicker": "Let op", "title": "Volwassenheid is niet hetzelfde als risico",
  "panels": [{"kind": "compare", "left": {"label": "Alles geregeld", "t": "Niveau 3 overal", "items": [{"t": "en toch een fout die niet terug te draaien is", "w": "onomkeerbaar"}], "accent": "green", "w": "netjes"},
              "right": {"label": "Alles ad hoc", "t": "Niveau 1", "items": [{"t": "met een onschuldige toepassing: weinig risico", "w": "onschuldige"}], "accent": "gold", "w": "ad hoc"}}],
  "banner": {"t": "Daarom maak je naast de nulmeting een risicoregister.", "w": "Daarom"}},
 {"kind": "quiz", "key": "Q2", "a": "Q2b", "question": "Een organisatie scoort op alle domeinen een 3. Is haar AI-toepassing daarmee veilig?", "options": ["A. Ja, alles is aantoonbaar beheerst", "B. Niet per se: volwassenheid zegt niets over het risico van de toepassing"], "good": 1, "note": "Nulmeting en risicoregister horen bij elkaar"},
 {"kind": "nowyou", "key": "N1", "items": [{"t": "Kies drie of vier domeinen.", "w": "Kies drie"}, {"t": "Beantwoord per domein de normvragen.", "w": "Beantwoord"}, {"t": "Noteer bij elke score je bron en de sterkte van je bewijs.", "w": "En noteer"}]},
]
build("11", {"clip": "Kennisclip 11", "blok": "blok 1", "title": ["Volwassenheid", "meten"], "sub": "van CMM tot de Janssen-scan"}, R, scenes,
      "Paulk e.a. (1993), Capability Maturity Model for Software, SEI Carnegie Mellon; CMMI Institute; Suribank-dossier D3 en D11 (fictief).")
