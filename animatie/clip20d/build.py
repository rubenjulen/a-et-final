import json
# Kennisclip 20d · Iets aankaarten (blok 2, bij college 3 deel 5 en kennispakket 2 "Verdieping bij college 3: professioneel handelen")
R=[
("V0","Titelkaart navy.","Kennisclip 20d: iets aankaarten, van twijfel naar actie.",2.2),
("V1","Shanti achter een laptop; chatbot geeft fout antwoord; manager met tekstballon.","Shanti werkt als data-analist bij een verzekeraar. Ze test de nieuwe chatbot, en ziet dat die klanten verkeerd informeert over vergoedingen. Haar manager zegt: dat lossen we later wel op. De lancering is vrijdag.",0.6),
("V2","Vier soorten druk.","Zo gaat het vaak. Ethische fouten komen zelden door kwade wil. Ze komen door druk. Tijdsdruk: het moet vrijdag af. Prikkels: de bonus hangt aan groei. Vage verantwoordelijkheid: niemand is eigenaar. En groepsdenken: de concurrent doet het ook.",0.5),
("V3","Vier tekstballonnen met signaalzinnen.","Let op zinnen als: dat lossen we later op. Het is niet verboden. We moeten de deadline halen. De concurrent doet het ook. Hoor je zo'n zin, dan wordt er een ethische keuze gemaakt, zonder dat iemand het zo noemt.",0.6),
("V4","Zes stappen, eerste drie.","Hoe neem je dan toch een goed besluit? In zes stappen. Eén: beschrijf het probleem scherp. Wat bouwen we, wat kan misgaan, en voor wie? Twee: wie zijn de betrokkenen, ook wie het niet gebruikt maar het wel raakt? Drie: kijk door meer lenzen, zoals gevolgen, plichten en rechtvaardigheid.",0.4),
("V5","Zes stappen, laatste drie.","Vier: weeg de ernst. Is de schade terug te draaien? Is het eenmalig, of systematisch? Vijf: wat zegt de wet? De wet is de ondergrens, niet de lat. En zes: besluit, en leg het vast. Wat koos je, en wie keurde het goed?",0.9),
("Q1","Tussenvraag 1.","Tussenvraag. Shanti ziet dat de fout bij elke klant met dezelfde vraag terugkomt. Welke stap helpt haar het meest om dat te benoemen? A, de ernst: systematisch en schaalbaar. B, de wet: de ondergrens.",8),
("Q1b","A licht op.","Het antwoord is A. Een fout die bij elke klant terugkomt, is systematisch, en groeit mee met het aantal gesprekken.",0.9),
("V6","Strategie: schriftelijk, bedrijfsrisico, vastleggen; Air Canada.","Shanti besluit het aan te kaarten. Ze doet dat strategisch, niet emotioneel. Ze stelt haar vragen schriftelijk. Ze maakt er een bedrijfsrisico van: klanten die verkeerd worden geïnformeerd, kunnen schade claimen. Air Canada moest in 2024 betalen voor wat zijn chatbot beloofde. En ze legt haar bezwaar vast.",0.5),
("V7","Ladder met vier treden.","Dan de ladder. Ze begint bij haar leidinggevende, met bewijs uit het testlogboek. Gebeurt er niets, dan gaat ze naar een integriteitsmeldpunt, de compliance officer of een vertrouwenspersoon. Daarna de juridische afdeling. Pas als binnen niets werkt en de schade groot is, ga je naar buiten: een toezichthouder, of de pers.",0.9),
("Q2","Tussenvraag 2.","Tussenvraag. Shanti's manager reageert niet op haar mail. Wat is de logische volgende stap? A, direct naar de pers. B, het integriteitsmeldpunt of de compliance officer.",8),
("Q2b","B licht op.","Het antwoord is B. Je gaat stap voor stap omhoog. Naar buiten ga je pas als binnen niets werkt, en de schade groot is.",0.9),
("V8","Waarom mensen zwijgen; wat helpt.","Naar buiten gaan vraagt morele moed. Mensen zwijgen uit angst voor ontslag, om hun inkomen, of uit loyaliteit. Dat is begrijpelijk. Wie toch spreekt, verzamelt eerst bewijs, vraagt vertrouwelijk juridisch advies, en kent zijn bescherming.",0.5),
("V9","Drie voorbeelden: Haugen, Right to Warn, Suriname.","Frances Haugen deelde in 2021 interne documenten van Facebook, en getuigde voor de Amerikaanse Senaat. In 2024 vroegen medewerkers van OpenAI en Google DeepMind om een recht om te waarschuwen. Suriname heeft geen algemene klokkenluiderswet. Toch beschermde de rechter in 2025 een klokkenluider van een Surinaamse bank.",0.6),
("V10","Vier bouwstenen van een ethische cultuur.","Het beste is een organisatie waar je die moed bijna nooit nodig hebt. Daar geeft de leiding het goede voorbeeld, wordt ook minder risico beloond in plaats van alleen snelheid, mag je fouten melden zonder straf, en is toezicht ingebouwd. En de incidentroute is vooraf afgesproken.",0.8),
("N1","Nu jij.","Nu jij. Wie is bij jullie oplossing eigenaar van fouten? Waar meldt een medewerker een probleem? En staat die route in jullie beleidsregel, en straks in H8?",0.8),
]
n=sum(len(t) for _,_,t,_ in R)
json.dump([[k,t,p] for k,_,t,p in R],open('zinnen.json','w'),ensure_ascii=False,indent=0)
md=["## Kennisclip 20d · Iets aankaarten (ongeveer 5 minuten, blok 2)","","Bronnen: Moffatt v. Air Canada, 2024 BCCRT 149; Frances Haugen, getuigenis Amerikaanse Senaat (5 oktober 2021); A Right to Warn about Advanced AI (4 juni 2024); De West (18 juli 2025), klokkenluider Hakrinbank; Markkula Center, A Framework for Ethical Decision Making. Shanti en de verzekeraar zijn een denkvoorbeeld.","","| Sleutel | Beeld | Gesproken tekst |","| --- | --- | --- |"]
md+=[f"| {k} | {b} | {t} |" for k,b,t,p in R]
md+=["",f"Gesproken tekst: {n} tekens"]
open('script.md','w').write("\n".join(md)+"\n"); print(n,len(R))
