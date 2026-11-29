import json
# Kennisclip 20c · Zelfde techniek, ander risico (blok 2, bij college 3 deel 3 en kennispakket 2 "Verdieping bij college 3: AI in domeinen met hoog risico")
R=[
("V0","Titelkaart navy.","Kennisclip 20c: zelfde techniek, ander risico.",2.2),
("V1","Telefoon gaat open met gezichtsherkenning.","Je kijkt naar je telefoon, en hij gaat open. Gezichtsherkenning. Een fout is vervelend, maar je hebt je pincode.",0.5),
("V2","Risicoladder: telefoon, camera's, vliegtuig, militair.","Dezelfde techniek hangt ook in camera's in de stad. Volgens de minister herkennen de nieuwe camera's van Safe City in Suriname kentekens, voertuigen en gezichten. Een fout kan hier betekenen dat je ten onrechte wordt gevolgd. Bij het instappen in een vliegtuig kost een fout je je reis. En wie gezichtsherkenning gebruikt om een doelwit te kiezen bij een militaire aanval, riskeert een leven.",0.6),
("V3","Twee aanbevelingen: film en behandeling.","De techniek is steeds dezelfde. Wat verandert, is de context, en wat er op het spel staat. Dat geldt ook voor aanbevelingen: een film voor vanavond, of een medische behandeling.",0.6),
("V4","Zes factoren.","Zes factoren maken het risico hoger. De schade is niet terug te draaien. Het raakt veel mensen tegelijk. Niemand kan zien hoe het systeem beslist. Geen mens kijkt mee. Wie het raakt, heeft weinig macht. En het systeem handelt zelf, zoals een agent die mails verstuurt of dossiers aanpast.",0.5),
("V5","AI-verordening: toepassingen met hoog risico.","Zo werkt ook de Europese AI-verordening. Hoog risico hangt niet aan een techniek, maar aan de toepassing: krediet, werving, onderwijs, politie en migratie.",0.9),
("Q1","Tussenvraag 1.","Tussenvraag. Welke toepassing heeft het hoogste risico? A, een chatbot die films aanraadt. B, een systeem dat bepaalt welke patiënt als eerste een specialist ziet.",8),
("Q1b","B licht op.","Het antwoord is B. De schade kan onomkeerbaar zijn, en de patiënt heeft weinig macht.",0.9),
("V6","Zorg: kosten als proxy; balk 17,7 naar 46,5 procent.","Neem de zorg. In de Verenigde Staten schatte een veelgebruikt algoritme de zorgbehoefte van patiënten in aan de hand van hun zorgkosten. Aan zwarte patiënten werd minder uitgegeven, dus leken ze gezonder dan ze waren. Zonder die vertekening zou het aandeel zwarte patiënten in het programma voor extra zorg stijgen van bijna achttien naar ruim zesenveertig procent.",0.5),
("V7","Sepsismodel mist twee derde; EPD Suriname.","En de beste modellen zijn vaak het minst uitlegbaar. Een sepsismodel dat in honderden Amerikaanse ziekenhuizen werd gebruikt, miste in een onafhankelijke test twee derde van de patiënten met sepsis. In Suriname stappen het AZP en de RGD over op het digitale patiëntdossier. Mag dat later een model trainen? Er is nog geen privacywet.",0.6),
("V8","Politie: feedbacklus; minder dan 0,5%; EU-verbod.","Bij de politie kost een fout je vrijheid. Een model dat leert van oude politiecijfers, stuurt meer patrouilles naar dezelfde wijken. Dat geeft meer registraties, en dus nog meer patrouilles: een feedbacklus. In een Amerikaanse stad klopte minder dan een half procent van de voorspellingen. In de Europese Unie is het sinds 2025 verboden om te voorspellen of iemand een strafbaar feit pleegt, alleen op basis van een profiel.",0.6),
("V9","Sociale media: tijdlijn, Myanmar, AI-video Suriname.","Op sociale media raakt een fout een hele samenleving. Een tijdlijn die stuurt op reacties, laat boze berichten winnen. In Myanmar versterkten de algoritmes van Facebook de haat tegen de Rohingya, aldus Amnesty International. En in Suriname deed een politica in 2025 aangifte om een AI-video met haar nagemaakte stem, zes weken voor de verkiezingen.",0.9),
("Q2","Tussenvraag 2.","Tussenvraag. Een politiesysteem stuurt patrouilles naar wijken waar vroeger veel is geregistreerd. Daar wordt dan nog meer geregistreerd. Hoe heet dit? A, een feedbacklus. B, een adversarial aanval.",8),
("Q2b","A licht op.","Het antwoord is A, een feedbacklus. Het systeem bevestigt zijn eigen verleden.",0.9),
("V10","Vier vragen.","Stel daarom bij elke toepassing vier vragen. Wie profiteert? Wie kan schade lijden? Wat gebeurt er als het misgaat? En wie draagt dan het risico?",0.8),
("N1","Nu jij.","Nu jij. Hoe hoog staat jullie oplossing op de ladder? Welke van de zes factoren gelden? En welke maatregel past daarbij?",0.8),
]
n=sum(len(t) for _,_,t,_ in R)
json.dump([[k,t,p] for k,_,t,p in R],open('zinnen.json','w'),ensure_ascii=False,indent=0)
md=["## Kennisclip 20c · Zelfde techniek, ander risico (ongeveer 4 minuten, blok 2)","","Bronnen: Waterkant (5 juli 2026), Safe City; Verordening (EU) 2024/1689, art. 5 en bijlage III; Obermeyer e.a., Science (2019); Wong e.a., JAMA Internal Medicine (2021); Suriname Herald (24 oktober 2026), digitaal patiëntdossier; The Markup (2 oktober 2023), PredPol; Amnesty International (2022), The Social Atrocity; Suriname Herald (10 april 2025).","","| Sleutel | Beeld | Gesproken tekst |","| --- | --- | --- |"]
md+=[f"| {k} | {b} | {t} |" for k,b,t,p in R]
md+=["",f"Gesproken tekst: {n} tekens"]
open('script.md','w').write("\n".join(md)+"\n"); print(n,len(R))
