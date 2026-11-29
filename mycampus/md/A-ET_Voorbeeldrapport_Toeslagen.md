**Voorbeeld op basis van een echte casus.** Dit voorbeeldrapport gaat over de toeslagenaffaire in Nederland. De feiten over de affaire komen uit openbare rapporten; ze staan met een nummer in bijlage A. Verzonnen zijn: de opdracht, de groep, het prototype Selectiemodel 2.0, de synthetische testdata en de testuitkomsten, en de afspraken in hoofdstuk 6 tot en met 8. De Belastingdienst heeft deze opdracht niet gegeven, en er bestaat geen Selectiemodel 2.0. Dit is geen document van of voor de Belastingdienst.

## Zo gebruik je dit voorbeeld

Dit is een tweede voorbeeld van een eindrapport voor Assessment 2, naast het voorbeeldrapport ClaimWacht. Het laat dezelfde opbouw zien, maar in een andere situatie.

**Wat dit voorbeeld anders maakt.**

- **Een echte casus.** ClaimWacht is verzonnen. Hier gaat het om iets wat echt gebeurde, met echte slachtoffers. Daarom staat bij elke bewering over de affaire een bron, en zeggen we eerlijk wat we niet weten.
- **Geen toegang tot de organisatie.** De groep kon niemand bij de Belastingdienst spreken en had geen echte gegevens. Ze laat zien hoe je dan toch een sterk rapport maakt: met openbare rapporten, een nagebootst model op synthetische data, en eerlijk over de grenzen.
- **Het oordeel is "nu niet".** Bij ClaimWacht was het "inzetbaar onder voorwaarden". "Nu niet" is een volwaardig advies. Dit rapport laat zien hoe je dat onderbouwt, en hoe je toch een weg vooruit beschrijft.

**De fictieve opdracht.** Stel: Toeslagen overweegt opnieuw een risicomodel om aanvragen te selecteren voor extra controle. De groep moet adviseren of dat verantwoord kan. Ze beoordeelt eerst het oude risicoclassificatiemodel (RCM) achteraf, als nulmeting (H1 tot en met H5). Daarna toetst ze haar eigen prototype uit A-AI2, Selectiemodel 2.0, gebouwd op synthetische data (H6 tot en met H8).

**Hoe je het leest.** Na elk hoofdstuk staat in een blauw kader een korte kanttekening van de docent: waarom dit werkt. Die kanttekeningen horen niet in jouw rapport. Achteraan staat hoe de docent dit rapport zou scoren. De volledige feedback, in de vorm die jullie zelf krijgen, staat in ICT A-ET Voorbeeld feedback Toeslagen.

**Een gevoelig onderwerp.** Tienduizenden ouders en hun kinderen zijn door de affaire zwaar beschadigd. Schrijf erover met respect: noem geen namen van gedupeerden, maak geen grappen, en gebruik de casus om te leren, niet om te oordelen over individuele ambtenaren.

## Voorblad

**Eindrapport Assessment 2 · AI & Ethics (A-ET) · Janssen University**

**Casus:** risicoselectie bij de kinderopvangtoeslag. Terugblik op het risicoclassificatiemodel (RCM) van Belastingdienst/Toeslagen, en beoordeling van ons prototype Selectiemodel 2.0 uit A-AI2.

**Route:** andere organisatie, op basis van openbare bronnen (fictieve opdracht) · **Groep 7:** Student E, Student F, Student G, Student H · **Datum:** donderdag 11 maart 2027

| Hoofdstuk | Eigenaar A2 | Eigenaar A1 |
| --- | --- | --- |
| Beslismemo | Student G | n.v.t. |
| 1. Toepassing en afbakening | Student F | Student E |
| 2. Stakeholders en impact | Student H | Student F |
| 3. Proces en data | Student E | Student E |
| 4. Nulmeting | Student F | Student G |
| 5. Risico's en plan van aanpak | Student E | Student H |
| 6. Maatregelen | Student H | n.v.t. |
| 7. Menselijke controle, bezwaar en governance | Student G | n.v.t. |
| 8. Monitoring en stopcriterium | Student F | n.v.t. |
| Bijlage F. Ingebouwd en hertest | Student E | n.v.t. |

<div style="break-before:page"></div>

## Beslismemo

**Aan:** directie Belastingdienst/Toeslagen (fictieve opdracht) · **Van:** groep 7, minor AI & Ethics · **Datum:** 11 maart 2027

**Ons oordeel: nu niet.** Selectiemodel 2.0 gaat niet live. Het mag alleen verder als proef in een afgeschermde omgeving, zonder gevolgen voor ouders, tot aan de vijf voorwaarden hieronder is voldaan.

**Waarom.** (1) Het oude RCM laat zien dat de schade niet alleen uit het model kwam, maar uit vier lagen samen: een harde fraudeaanpak, alles-of-niets terugvorderen, een model dat nationaliteit gebruikte, en ouders die zich niet konden verweren (H4, B1, B2). Drie van die vier lagen zitten niet in een model, en zijn nog niet aantoonbaar opgelost. (2) In onze hertest op synthetische data selecteert ook Selectiemodel 2.0 juiste aanvragen van ouders met een niet-Nederlandse nationaliteit nog 1,25 keer zo vaak, via kenmerken die met afkomst samenhangen. Onze grens is 1,1 (bijlage F). (3) De meerwaarde is klein: een geselecteerde aanvraag bevat 1,6 keer zo vaak een echte fout als een willekeurige. Onze grens is 2 (bijlage F).

**Wat het zou opleveren.** Een goed werkend selectiemodel kan fouten vroeg vinden en ouders helpen vóórdat er een schuld ontstaat. Daarom adviseren we niet "nooit", maar "nu niet": selectie mag alleen leiden tot hulp en uitleg, nooit tot stopzetting of terugvordering zonder een mens die de ouder heeft gehoord.

**Voorwaarden voor een nieuw besluit**

| Wat | Eigenaar | Wanneer | Als het niet lukt |
| --- | --- | --- | --- |
| Geen terugvordering of stopzetting op basis van een selectie, zonder gesprek met de ouder en een evenredige afweging | Directeur Toeslagen | Vastgelegd vóór elke proef met echte data | Geen proef |
| Mensenrechtentoets (IAMA) en een beoordeling van de grondrechten, met ouders en een ervaringsdeskundige aan tafel | Directeur Toeslagen | Vóór een proef met echte data | Geen proef |
| Verschil tussen groepen onder 1,1 in de proef, ook via proxy's | Hoofd Data en modellen | Na zes maanden proef | Stoppen, of selectie alleen nog willekeurig |
| Meerwaarde minstens 2 keer willekeurig | Hoofd Data en modellen | Na zes maanden proef | Stoppen; terug naar willekeurige steekproef |
| Inzage, uitleg en een onafhankelijke bezwaarroute werken, getoetst met ouders | Hoofd Klantcontact | Vóór een proef met echte data | Geen proef |

**Restrisico.** Ook zonder model kunnen ouders onterecht in de problemen komen: door fouten in de regels, een te strenge uitleg, of een medewerker die vooringenomen is. Dat risico blijft bestaan, en ligt bij de directie, niet bij het model. Wij vragen de directie dat expliciet te accepteren en elk kwartaal te laten rapporteren.

**Wat ons oordeel kan veranderen.** Vooraf vastgelegd: haalt Selectiemodel 2.0 in een proef zonder gevolgen het verschil tussen groepen onder 1,1 en een meerwaarde van minstens 2, en zijn de andere drie voorwaarden aantoonbaar vervuld, dan kan ons advies "inzetbaar onder voorwaarden" worden.

**Managementreview** (ISO/IEC 42001, 9.3). Stopcriterium (H8): een proef stopt direct als een selectie toch tot een gevolg voor een ouder leidt, of als het verschil tussen groepen twee maanden boven de grens ligt. Volgende review: na zes maanden proef, of eerder bij een incident.

> **Waarom dit werkt.** Het memo heeft de zeven vaste onderdelen, ook bij "nu niet". Het oordeel staat in de eerste zin en zegt concreet wat het betekent: niet live, wel een proef zonder gevolgen. De redenen komen uit drie soorten bewijs: openbare rapporten, een eigen test en een vergelijking met een vooraf gekozen grens. Het memo noemt ook wat het model zou kunnen opleveren, zodat het advies niet eenzijdig is. De voorwaarden zijn toetsbaar, met een gevolg als ze niet gehaald worden. En het memo zegt eerlijk dat het grootste risico niet in het model zit. Omvang: 1 pagina, ongeveer 480 woorden.

## 1. Toepassing en afbakening

**De organisatie.** Belastingdienst/Toeslagen betaalt in Nederland onder meer kinderopvangtoeslag: een bijdrage van de overheid aan werkende ouders voor de kosten van kinderopvang. Toeslagen betaalt een voorschot, en stelt achteraf het definitieve bedrag vast. Klopt het voorschot niet, dan moet een ouder terugbetalen (B1).

**De toepassing toen.** Toeslagen gebruikte een risicoclassificatiemodel (RCM) om aanvragen te selecteren voor extra controle. Het model werd in 2013 ontwikkeld. Volgens de Autoriteit Persoonsgegevens gebruikte het tot oktober 2018 nationaliteit (Nederlands of niet-Nederlands) als een van de indicatoren (B2); de staatssecretaris noemde de periode "in ieder geval vanaf maart 2016". Het model is sinds juli 2020 niet meer in gebruik, en werd in november 2021 op verzoek van de Tweede Kamer openbaar gemaakt (B16). Het gebruikte tientallen indicatoren, met gewichten die door de jaren heen veranderden; hoe het precies uitwerkte, is ook nu niet volledig duidelijk.

**Onze oplossing.** In A-AI2 bouwden wij Selectiemodel 2.0: een prototype dat aanvragen selecteert voor een hulpbrief, niet voor een sanctie. Omdat we geen echte gegevens hebben, bouwden we het op synthetische data (B13, B14). We maakten ook een nabootsing van het RCM, om te laten zien hoe één kenmerk doorwerkt. Die nabootsing zegt niets over de precieze werking van het echte model.

**Het besluit dat we onderzoeken.** Mag een model aanvragen van ouders selecteren voor extra controle, en zo ja, onder welke voorwaarden? Buiten ons onderzoek vallen: de hoogte van de toeslag, het herstel van de gedupeerden, en het werk van andere overheidsdiensten.

**Onze positie.** Geen van ons heeft bij de Belastingdienst gewerkt, en we konden niemand van Toeslagen spreken. We kennen de casus alleen uit rapporten. Dat beperkt ons zicht op hoe het er van binnen aan toe ging. Twee van ons hebben familie in Nederland; we lieten H2 daarom door Student H en Student F schrijven, die geen band met de casus hebben.

> **Waarom dit werkt.** De groep zegt in de eerste alinea's wat echt is en wat niet, en waar de grens van haar kennis ligt ("hoe het model verder werkte, is niet openbaar"). Het besluit is scherp afgebakend: selectie voor controle, niet het hele toeslagenstelsel. En de groep benoemt haar eigen positie, ook als die niet voor de hand ligt. Omvang: ½ pagina.

## 2. Stakeholders en impact

| Stakeholder | Geraakt | Wat er op het spel staat | Invloed |
| --- | --- | --- | --- |
| Ouders die kinderopvangtoeslag krijgen | Direct | Inkomen, bij terugvordering soms tienduizenden euro's schuld (B1) | Laag |
| Ouders met een niet-Nederlandse nationaliteit of migratieachtergrond | Direct | Vaker geselecteerd, onevenredig hard geraakt (B1, B2) | Laag |
| Kinderen van deze ouders | Indirect | Armoede en stress; uithuisplaatsingen in gezinnen van gedupeerden (B9) | Geen |
| Gastouderbureaus en kinderopvang | Indirect | Klanten die afhaken; eigen bureau onder verdenking | Laag |
| Medewerkers van Toeslagen | Direct | Een harde lijn van bovenaf; afwijken was niet de norm (B1, B6) | Midden |
| Directie Toeslagen en ministerie | Direct | Fraude bestrijden, kosten, vertrouwen in de overheid | Hoog |
| Tweede Kamer en rechters | Indirect | Wetgeving en toezicht; volgden lang de strenge lijn (B1) | Hoog |
| Toezichthouders: Autoriteit Persoonsgegevens, Nationale ombudsman | Indirect | Rechtmatigheid en behoorlijkheid (B2, B7) | Hoog, achteraf |

**Wie is het meest kwetsbaar?** Ouders met een laag inkomen en een niet-Nederlandse nationaliteit of migratieachtergrond. Zij werden vaker geselecteerd, en hadden het minst buffer om een terugvordering te betalen (B1, B2). Volgens een analyse van het ministerie had 21% van de 1.000 aanvragen kinderopvangtoeslag met de hoogste risicoscore een niet-Nederlandse nationaliteit, tegenover 4% van alle aanvragers (B17).

**De kinderen.** Het CBS telde tussen 2015 en juni 2022 2.090 uithuisplaatsingen van kinderen van gedupeerde ouders. Het CBS zegt uitdrukkelijk dat dit niet betekent dat die het gevolg zijn van de affaire. Een onderzoekscommissie concludeerde in 2025 dat de affaire in de onderzochte gezinnen wel een grote rol speelde (B9). Wij nemen dit op als mogelijke schade, niet als bewezen gevolg. Een fout in het voorschot kon voor hen het verschil maken tussen rondkomen en schulden.

**Machtsverschil.** Toeslagen wist waarom een aanvraag was geselecteerd; de ouder niet. Een ouder kon niet onderhandelen, en had lang geen inzage in het eigen dossier (B1).

**Wat er op het spel staat.** Gelijke behandeling (Grondwet, artikel 1), en het recht op een eerlijke behandeling door de overheid. Daartegenover staat een legitiem belang: belastinggeld moet goed besteed worden, en fraude met toeslagen bestond echt.

**Gehoord.** Niemand direct. We gebruikten de openbare verhoren en rapporten (B1, B5, B6). Dat is een grote beperking: we hebben geen ouder, medewerker of ervaringsdeskundige zelf gesproken. Daarom is het spreken met ouders een voorwaarde in ons advies.

> **Waarom dit werkt.** De tabel noemt ook wie indirect geraakt wordt, zoals de kinderen. De tekst kiest wie het meest kwetsbaar is, en waarom. Het legitieme belang van fraudebestrijding staat er ook in: een rapport dat de andere kant niet noemt, overtuigt niet. En de groep is eerlijk dat ze niemand sprak, en maakt daar een voorwaarde van. Omvang: ¾ pagina.

## 3. Proces en data

**Het proces toen, op hoofdlijnen (B1, B2, B6).** (1) Een ouder vraagt toeslag aan; Toeslagen betaalt een voorschot. (2) Het RCM geeft aanvragen een risicoscore. (3) Aanvragen met een hoge score gaan naar een medewerker voor extra controle. (4) De medewerker vraagt bewijs op. (5) Bij een fout, ook een kleine, kon de toeslag van een heel jaar worden teruggevorderd (B1). (6) Kreeg een ouder het label "opzet of grove schuld", dan was een betalingsregeling niet mogelijk (B1).

**Waar zat de mens?** Bij stap 3 tot en met 5. Maar de rapporten laten zien dat medewerkers vooral de harde lijn volgden, en dat afwijken niet de norm was (B1, B6). Een mens in het proces was dus geen garantie voor een eerlijke beslissing.

**De data.** Welke indicatoren het RCM gebruikte, is grotendeels niet openbaar. Vast staat dat nationaliteit er van 2016 tot 2018 in zat (B2). Amnesty International stelt dat het model zelflerend was, dat medewerkers geen uitleg kregen waarom een aanvraag werd geselecteerd, en dat er geen mensenrechtentoets is gedaan (B4). Dat "zelflerend" is de typering van Amnesty; de AP zegt het niet zo.

**Onze synthetische data.** Voor onze test maakten we in A-DG een synthetische set van 5.000 fictieve aanvragen (B13). Daarin zitten kenmerken die in werkelijkheid met afkomst kunnen samenhangen, zoals postcodegebied, inkomen en opvang via een gastouderbureau. 12% van de fictieve aanvragen bevat een echte fout. De set is gemaakt om een mechanisme te laten zien, niet om het echte model na te maken.

> **Waarom dit werkt.** De groep beschrijft het proces met bronnen, en zegt wat ze niet weet. Ze legt uit waarom een mens in het proces hier geen bescherming bood. En ze maakt het verschil tussen echte en synthetische data heel duidelijk: een lezer kan niet denken dat de testcijfers over het echte RCM gaan. Omvang: ½ pagina.

## 4. Nulmeting

We scoorden de elf domeinen voor de situatie rond het RCM in 2016 tot en met 2018, op 0 (niet aanwezig) tot 3 (aantoonbaar beheerst). We gebruikten alleen wat in openbare rapporten staat. Waar de rapporten niets zeggen, schreven we "onbekend" en scoorden we 0, volgens de regel: bij twijfel het laagste niveau.

**AI-impactbeoordeling.** Deze nulmeting en de stakeholderkaart (H2) vormen samen onze AI-impactbeoordeling. In Nederland bestaat daarvoor sinds 2021 de IAMA, de Impact Assessment Mensenrechten en Algoritmes (B10). Voor het RCM is destijds geen mensenrechtentoets gedaan (B4).

| Domein | Score | Belangrijkste bewijs |
| --- | --- | --- |
| 1. Doel en proportionaliteit | **0** | Diep, zie hieronder |
| 2. Governance | **0** | Diep, zie hieronder |
| 3. Stakeholders en impact | 0 | Geen toets op de gevolgen voor ouders bekend (B1) |
| 4. Data en privacy | 0 | Verwerking van nationaliteit onrechtmatig volgens de AP (B2, B3) |
| 5. Fairness | **0** | Diep, zie hieronder |
| 6. Transparantie | 0 | Ouders wisten niet waarom; dossiers zwartgelakt (B1) |
| 7. Menselijke controle en bezwaar | **0** | Diep, zie hieronder |
| 8. Security | Onbekend, 0 | Niets in de rapporten |
| 9. AI-geletterdheid | Onbekend, 0 | Niets in de rapporten |
| 10. Bredere impact | 0 | Gevolgen voor gezinnen pas achteraf in beeld (B1, B9) |
| 11. Monitoring | 0 | Geen meting per groep bekend; signalen niet opgevolgd (B1, B6) |

**Vier domeinen diep.** We kozen de domeinen die het meest raken aan de ouder die geselecteerd wordt.

- **1. Doel en proportionaliteit: 0.** Het doel, fraude bestrijden, was legitiem. Maar de gevolgen stonden niet in verhouding tot de fout: een kleine fout kon leiden tot terugvordering van een heel jaar (B1). Een interne notitie uit 2017 waarschuwde dat deze aanpak onrechtvaardig was; die werd niet opgevolgd (B1). Bewijssterkte: sterk, want meerdere rapporten zeggen hetzelfde.
- **2. Governance: 0.** Niemand stopte de aanpak, ook niet na interne en externe waarschuwingen: een interne notitie van maart 2017, en een rapport van de Nationale ombudsman in augustus 2017 over ongeveer 230 gezinnen bij één gastouderbureau (B1, B7). De commissie stelde vast dat ook de Tweede Kamer en de rechter de signalen lang niet oppakten (B1). Bewijssterkte: sterk.
- **5. Fairness: 0.** Nationaliteit was een indicator (B2). De AP noemde dat discriminerend (B2) en legde in december 2021 een boete op van 2,75 miljoen euro (B3). Bij de hoogste risicoscores waren ouders met een niet-Nederlandse nationaliteit sterk oververtegenwoordigd: 21% tegenover 4% (B17). Of het model ook via andere kenmerken naar afkomst selecteerde, is niet openbaar. Onze synthetische test laat zien dat dat kan (bijlage D). Bewijssterkte: sterk voor nationaliteit, onbekend voor proxy's.
- **7. Menselijke controle en bezwaar: 0.** Er was een mens in het proces, maar zonder ruimte om af te wijken van de harde lijn (B1, B6). Ouders kregen lang geen inzage, of een zwartgelakt dossier, en wisten dus niet waartegen ze bezwaar maakten (B1). Pas in oktober 2019 veranderde de Raad van State van lijn over het alles-of-niets terugvorderen (B8). Bewijssterkte: sterk.

**De belangrijkste gaps.** **G1** Selectie op nationaliteit, en geen toets op afkomst via andere kenmerken (domein 4, 5). **G2** Kleine fouten met maximale gevolgen (1). **G3** Ouders konden zich niet verweren: geen inzage, geen uitleg, geen werkende bezwaarroute (6, 7). **G4** Niemand die kon en wilde stoppen (2, 11).

> **Waarom dit werkt.** Bij een casus van buiten heb je geen eigen documenten. De groep laat zien hoe je dan scoort: alleen op wat in bronnen staat, en "onbekend" als 0, met uitleg. De vier diepe domeinen hebben elk een bewijssterkte. En de groep zegt wat ze níet weet (proxy's in het echte model), en hoe haar eigen test dat aanvult zonder het te bewijzen. Omvang: 1¼ pagina.

## 5. Risico's en plan van aanpak

**EU-risicoklasse en rol.** Ter vergelijking, want het RCM draaide vóór de AI-verordening. Klasse: hoog risico. Een systeem dat een overheid gebruikt om te beoordelen of iemand recht heeft op een overheidsuitkering of -voorziening, staat in bijlage III, punt 5a. Rol: Toeslagen was aanbieder (het model werd zelf ontwikkeld) én gebruiksverantwoordelijke. Daarom zou nu ook een beoordeling van de grondrechten nodig zijn (artikel 27). Bijlage III noemt uitdrukkelijk ook het terugvorderen van een uitkering. Artikel 5 verbiedt bovendien sociale scoring die leidt tot een onevenredige of ongerechtvaardigde benadeling; of het RCM daaronder zou vallen, is een juridische vraag die wij niet kunnen beantwoorden.

**Wat er gebeurde.** Volgens de parlementaire ondervragingscommissie zijn bij de fraudeaanpak "grondbeginselen van de rechtsstaat geschonden", en werden duizenden ouders ten onrechte als fraudeur behandeld (B1). Gevolgen waren onder meer grote schulden, verlies van werk of huis, en relaties die stukliepen (B1). Het kabinet trad af op 15 januari 2021 (B5). Bij de herstelorganisatie meldden zich tot juni 2026 69.679 mensen (B15). Daarnaast stond een groot aantal mensen op een interne fraudelijst, de FSV, waarvoor de AP in 2022 een boete oplegde (B11).

**Risicoregister: de top 5.** Kans maal impact, elk 1 tot 5; impact is de hoogste van individu, groep, rechten en organisatie. We scoorden de risico's voor een selectiemodel dat werkt zoals het RCM toen, in de organisatie van toen.

| ID | Risico: oorzaak, gebeurtenis, schade, voor wie | Bron | Kans × impact | Escalatie | Rest (H6) |
| --- | --- | --- | --- | --- | --- |
| <span style="white-space:nowrap">R-01</span> | **Selectie naar afkomst.** Doordat nationaliteit en kenmerken die met afkomst samenhangen meewegen, worden ouders met een migratieachtergrond vaker geselecteerd; zij worden vaker onterecht als fraudeur behandeld | G1; B2, B4; bijlage D | 5 × 5 = 25 Critical | Ja: rechten, kwetsbare groep | 8 |
| <span style="white-space:nowrap">R-02</span> | **Alles of niets.** Doordat een kleine fout tot volledige terugvordering en een label "opzet of grove schuld" kan leiden, raken ouders in onoverkomelijke schulden | G2; B1 | 5 × 5 = 25 Critical | Ja: onomkeerbaar | 4 |
| <span style="white-space:nowrap">R-03</span> | **Geen verweer.** Doordat ouders geen inzage en geen uitleg krijgen, kunnen ze een onterechte beslissing niet laten herstellen | G3; B1 | 5 × 4 = 20 Critical | Ja: geen bezwaar | 4 |
| <span style="white-space:nowrap">R-04</span> | **Niemand stopt.** Doordat waarschuwingen niet worden opgevolgd en niemand bevoegd is om te stoppen, blijft schade jarenlang doorgaan | G4; B1, B7 | 4 × 5 = 20 Critical | Ja: onomkeerbaar | 6 |
| <span style="white-space:nowrap">R-05</span> | **Volgen in plaats van wegen.** Doordat medewerkers worden afgerekend op de harde lijn en de selectie niet kunnen uitleggen, volgen ze de score; vooringenomenheid wordt versterkt | G3, G4; B1, B6 | 4 × 4 = 16 Very high | Ja: geen bezwaar | 6 |

**Onderbouwing.** R-01 en R-02 krijgen kans 5, omdat ze in de echte casus zijn gebeurd (B1, B2). Impact 5 op rechten: gelijke behandeling werd geschonden, en de schade was voor veel gezinnen niet terug te draaien (B1, B9). R-04 krijgt kans 4 en niet 5: met een stopprocedure kán de organisatie ingrijpen, maar die moet wel gebruikt worden. Buiten de top 5: R-06, gegevens van ouders op een interne lijst die verdere behandeling beïnvloedt (B11), en R-07, fraudeurs die zich aanpassen als de selectie bekend wordt (Low).

**Voorlopig oordeel (tussenrapport, 4 februari): nu niet.** Een selectiemodel in de huidige organisatie herhaalt het risico van toen, ook zonder nationaliteit. Onzeker: of een model zonder proxy's eerlijk kan selecteren, en of het genoeg oplevert. Dat zoeken we uit met ons prototype (H6, bijlage F).

**Plan van aanpak.** Eerst R-01, R-02 en R-03: de hoogste scores. R-04 en R-05 volgen in H7.

| Ontbrekend bewijs | Hoe we het ophalen | Stand op 11 maart |
| --- | --- | --- |
| Werkt selectie zonder nationaliteit eerlijk, ook via proxy's? | Prototype in A-AI2, test per groep op synthetische data | Gedaan; verschil 1,25 (bijlage F) |
| Levert een model meer op dan een willekeurige steekproef? | Meerwaarde meten in dezelfde test | Gedaan; 1,6 keer (bijlage F) |
| Wat vinden ouders van een hulpbrief? | Leestest met twee mensen buiten de module | Gedaan, niet met gedupeerden (H7) |
| Hoe ziet de organisatie nu het RCM? | Openbare reacties van het ministerie | Deels; geen gesprek gelukt |

> **Waarom dit werkt.** De EU-risicoklasse staat bovenaan, met het punt uit bijlage III, de rol en wat dat zou betekenen. Bij de vraag over artikel 5 zegt de groep eerlijk dat ze die niet kan beantwoorden, in plaats van te gokken. Het register is herleidbaar naar de gaps uit H4. De groep scoort niet alleen het model, maar ook de organisatie eromheen: R-02 en R-04 hebben niets met het algoritme te maken. Dat is de kernles van deze casus. Omvang: 1¾ pagina.

## 6. Maatregelen

**Gewenste situatie in het kort.** Doel 3 voor proportionaliteit (1), governance (2), fairness (5), menselijke controle en bezwaar (7) en monitoring (11): alle vijf prioriteit hoog, want vier risico's zijn Critical. Transparantie (6) en data en privacy (4) ook doel 3: het gaat om overheidsbesluiten over het inkomen van gezinnen.

| Risico | Eis | Norm | Acceptatiecriterium |
| --- | --- | --- | --- |
| <span style="white-space:nowrap">R-01</span> | REQ-01 Geen nationaliteit of afkomst als kenmerk; elk kenmerk getoetst op samenhang met afkomst; verschil in selectie van juiste aanvragen tussen groepen kleiner dan 1,1 | Grondwet artikel 1; AVG artikel 5 (behoorlijkheid); EVRM artikel 14 | Test per groep vóór elke versie, en elk kwartaal in de proef |
| <span style="white-space:nowrap">R-02</span> | REQ-02 Een selectie leidt alleen tot een hulpbrief; terugvorderen pas na een gesprek en een evenredige afweging | Algemene wet bestuursrecht, artikel 3:4 lid 2 (evenredigheid) | Geen enkel besluit met gevolg zonder vastgelegde afweging |
| <span style="white-space:nowrap">R-03</span> | REQ-03 Inzage in het eigen dossier binnen 4 weken, zonder zwartlakken van de reden; uitleg in gewone woorden; onafhankelijke bezwaarroute | Awb, artikel 3:46 (motivering); AI-verordening, artikel 86, als norm | 90% van de inzageverzoeken op tijd; leestest geslaagd |
| <span style="white-space:nowrap">R-04</span> | REQ-04 Eén eindverantwoordelijke met de bevoegdheid om direct te stoppen; signalen van medewerkers en toezichthouders binnen 10 werkdagen beantwoord | ISO/IEC 42001, A.3 en clausule 10 | Stopprocedure getest; register van signalen |
| <span style="white-space:nowrap">R-05</span> | REQ-05 Medewerkers zien waarom een aanvraag is geselecteerd, mogen zonder akkoord afwijken, en worden daar niet op afgerekend | AI-verordening, artikel 14, als norm | Afwijkpercentage gemeten; geen afwijking telt negatief |

Maatregelen met **A-AI2** zijn in ons prototype ingebouwd; de rest is een organisatiemaatregel. V = voorkomen, O = opsporen, H = herstellen.

| ID | Risico | Maatregel | Eigenaar | Verificatie | Kader |
| --- | --- | --- | --- | --- | --- |
| <span style="white-space:nowrap">C-01</span> | R-01 | V: nationaliteit en geboorteland uit het model. **A-AI2** | Hoofd Data en modellen | Modeldocumentatie | AI-verordening, art. 10 |
| <span style="white-space:nowrap">C-02</span> | R-01 | V: kenmerken met sterke samenhang met afkomst eruit (postcodegebied, gastouderbureau). **A-AI2** | Hoofd Data en modellen | Proxytoets | IEEE CertifAIEd, bias |
| <span style="white-space:nowrap">C-03</span> | R-01 | O: test per groep vóór elke versie en elk kwartaal | Hoofd Data en modellen | Testrapport | NIST, Measure 2.11 |
| <span style="white-space:nowrap">C-04</span> | R-01 | O: elk jaar een externe audit, met een vertegenwoordiger van ouders | Directeur Toeslagen | Auditrapport | ISO/IEC 42001, 9.2 |
| <span style="white-space:nowrap">C-05</span> | R-02 | V: selectie leidt alleen tot een hulpbrief. **A-AI2** | Directeur Toeslagen | Steekproef besluiten | NIST, Manage |
| <span style="white-space:nowrap">C-06</span> | R-02 | V: geen terugvordering zonder gesprek en vastgelegde afweging | Hoofd Klantcontact | Steekproef dossiers | IEEE CertifAIEd, verantwoording |
| <span style="white-space:nowrap">C-07</span> | R-02, R-03 | H: herbeoordeling en herstel bij een onterechte beslissing, met excuus | Directeur Toeslagen | Herstelregister | IEEE CertifAIEd, verantwoording |
| <span style="white-space:nowrap">C-08</span> | R-03 | V: brief met de reden in gewone woorden en de bezwaarroute | Hoofd Klantcontact | Leestest en steekproef | ISO/IEC 42001, A.8 |
| <span style="white-space:nowrap">C-09</span> | R-03 | H: bezwaar beoordeeld door een team dat niet bij het besluit betrokken was | Hoofd Bezwaar | Bezwarenregister | AI-verordening, art. 86 |
| <span style="white-space:nowrap">C-10</span> | R-04 | V: Directeur Toeslagen eindverantwoordelijk, met stopbevoegdheid | Directie Belastingdienst | Besluit | ISO/IEC 42001, A.3 |
| <span style="white-space:nowrap">C-11</span> | R-04 | O: meldpunt voor zorgen van medewerkers, met terugkoppeling | Directeur Toeslagen | Register | ISO/IEC 42001, A.3.3 |
| <span style="white-space:nowrap">C-12</span> | R-04 | H: stopprocedure terug naar willekeurige steekproef, twee keer per jaar getest | Hoofd Data en modellen | Testverslag | NIST, Manage 2 |
| <span style="white-space:nowrap">C-13</span> | R-05 | V: medewerker ziet drie redenen in gewone woorden. **A-AI2** | Hoofd Data en modellen | Uitlegtest | AI-verordening, art. 14 |
| <span style="white-space:nowrap">C-14</span> | R-05 | V: afwijken telt nooit negatief; training met gevallen waarin de selectie fout zat | Hoofd Klantcontact | Afwijkpercentage | AI-verordening, art. 4 |
| <span style="white-space:nowrap">C-15</span> | Alle | O: opname in het Algoritmeregister van de overheid | Directeur Toeslagen | Registratie | ISO/IEC 42001, A.8 |

**Ingebouwd en hertest.** In de hertest op synthetische data (bijlage F) werkten C-01, C-05 en C-13: geen selectie meer op nationaliteit, geen enkele selectie met een sanctie, en 17 van 20 selecties uitlegbaar. C-02 werkt deels: het verschil tussen groepen daalde van 3,4 naar 1,25, maar blijft boven onze grens van 1,1. Daarom luidt ons oordeel "nu niet".

**Kosten en spanning.** Een hulpbrief in plaats van een controle vindt minder fraude snel. In onze test vond Selectiemodel 2.0 iets minder echte fouten dan de nabootsing van het RCM (1,6 tegenover 1,75 keer willekeurig). Wij vinden dat proportioneel: de schade van een onterechte beschuldiging is voor een gezin veel groter dan de schade van een fout die later wordt gevonden.

| Risico | Inherent | Rest | Wat blijft | Accepteert |
| --- | --- | --- | --- | --- |
| <span style="white-space:nowrap">R-01</span> | 25 Critical | 2 × 4 = 8 Moderate | Verschil via kenmerken die we nog niet kennen | Directie Belastingdienst |
| <span style="white-space:nowrap">R-02</span> | 25 Critical | 1 × 4 = 4 Low | Een fout in de afweging door een medewerker | Directeur Toeslagen |
| <span style="white-space:nowrap">R-03</span> | 20 Critical | 1 × 4 = 4 Low | Een ouder die de route niet vindt | Directeur Toeslagen |
| <span style="white-space:nowrap">R-04</span> | 20 Critical | 2 × 3 = 6 Moderate | Een cultuur verandert niet door een besluit | Directie Belastingdienst |
| <span style="white-space:nowrap">R-05</span> | 16 Very high | 2 × 3 = 6 Moderate | De gewoonte om de selectie te volgen | Directeur Toeslagen |

Let op: dit restrisico geldt alleen als alle maatregelen er zijn. Zolang dat niet zo is, blijft het inherente risico staan. Daarom "nu niet".

> **Waarom dit werkt.** Elke eis rust op een norm uit het land van de casus: Grondwet, AVG en Awb, met de AI-verordening als vergelijking. Elk risico heeft maatregelen die voorkomen, opsporen én herstellen. Veel maatregelen gaan over de organisatie, niet over het model: dat volgt uit H5. De groep laat zien wat ze echt inbouwde en wat dat kost. En ze zegt erbij dat het lage restrisico pas geldt als alle maatregelen er zijn. Zo blijft het oordeel "nu niet" consistent met de tabel. Omvang: 2½ pagina.

## 7. Menselijke controle, bezwaar en governance

Selectiemodel 2.0 adviseert; een medewerker besluit. Een mens staat in de lus voor elke selectie, en een selectie leidt alleen tot een hulpbrief (C-05).

| Voorwaarde | Ons ontwerp |
| --- | --- |
| Bevoegdheid | Een selectie afwijzen zonder akkoord vooraf; een terugvordering kan alleen na een gesprek en goedkeuring van een tweede medewerker |
| Informatie | Drie redenen in gewone woorden (C-13), het dossier, en eerdere contacten met de ouder |
| Tijd | 30 minuten per selectie voor het gesprek en de afweging; zie de rekensom |
| Kennis | Training met de lessen uit de toeslagenaffaire en met gevallen waarin de selectie fout zat (C-14) |
| Cultuur | Afwijken met een reden is normaal en telt nooit negatief; leidinggevenden vragen naar twijfel, niet naar aantallen |
| Registratie | Selectie, redenen, besluit en reden van afwijken; bijna nooit afwijken is een signaal |

**Rekensom.** In ons prototype selecteert het model 4% van de aanvragen. Bij 1.000 aanvragen per week zijn dat 40 selecties, maal 30 minuten is 20 uur per week. Dat is een fictief rekenvoorbeeld: wij kennen de echte aantallen en de capaciteit van Toeslagen niet. Toeslagen moet deze som met echte cijfers maken vóór een proef. Past het niet, dan gaat de drempel omhoog, niet de tijd per ouder omlaag.

**Bezwaarroute.** (1) De ouder hoort in de brief dat er een vraag is, waarom, en hoe bezwaar werkt (C-08). (2) Bezwaar kan telefonisch, per brief, online of aan een balie, zonder formulier. (3) De ouder krijgt binnen 4 weken inzage in het eigen dossier, zonder dat de reden is weggelakt (REQ-03). (4) Een bezwaarteam dat niet bij het besluit betrokken was, beslist binnen 6 weken (C-09). (5) Bij gelijk: herstel en een excuus (C-07). (6) Gegronde bezwaren worden per groep geteld en zijn testgevallen bij elke nieuwe versie.

**Kern van de transparantieverklaring** (volledig in bijlage C): *"Toeslagen gebruikt een computerprogramma om aanvragen te vinden waarbij u misschien hulp nodig hebt. Het programma beslist nooit of u toeslag krijgt of moet terugbetalen. Een medewerker neemt altijd eerst contact met u op. U mag altijd zien waarom wij u benaderen, en u kunt altijd bezwaar maken."* Twee mensen buiten de module lazen de verklaring. Een van hen vroeg: "Wat bedoelen jullie met programma?" We schrijven nu "een computerprogramma dat gegevens vergelijkt".

**Governance.** *Eindverantwoordelijk* is de Directeur Toeslagen (C-10). Het Hoofd Data en modellen bouwt en test; het Hoofd Klantcontact en het Hoofd Bezwaar voeren uit; de functionaris gegevensbescherming wordt vooraf gevraagd. Een externe auditor toetst jaarlijks, met een vertegenwoordiger van ouders (C-04). *Stoppen* mag de Directeur Toeslagen direct, zonder vergadering (C-12). *Restrisico* accepteert de directie van de Belastingdienst voor R-01 en R-04, de Directeur Toeslagen voor de rest. De RACI staat in bijlage C.

**AI-beleidsregel** (ISO/IEC 42001, A.2): *"Een AI-systeem van Toeslagen beslist nooit zelf over het recht op toeslag of over terugbetaling, en gebruikt geen nationaliteit, afkomst of kenmerken die daarvoor in de plaats komen. Elk systeem heeft één eindverantwoordelijke die het direct kan stoppen, staat in het Algoritmeregister, en wordt elk kwartaal per groep getoetst. Wie erdoor wordt benaderd, hoort waarom, mag het eigen dossier zien, en kan bij een onafhankelijk team bezwaar maken."*

> **Waarom dit werkt.** De zes voorwaarden zijn concreet, en de grootste les uit de casus zit erin: cultuur en bevoegdheid, niet alleen informatie. De rekensom is eerlijk fictief, met de opdracht aan de organisatie om hem echt te maken. De bezwaarroute begint met inzage, precies wat in de affaire ontbrak. De transparantieverklaring belooft niet meer dan het ontwerp waarmaakt. De beleidsregel blijft onder 100 woorden en noemt ook proxy's. Omvang: 1½ pagina.

## 8. Monitoring en stopcriterium

| Fase | Maatregelen | Middelen | Besluit om door te gaan |
| --- | --- | --- | --- |
| Vóór een proef | C-06, C-08, C-09, C-10, C-11, C-14; IAMA en grondrechtentoets met ouders | Juristen, ervaringsdeskundigen, training | Directeur Toeslagen: alle vijf voorwaarden uit het memo vervuld |
| Proef zonder gevolgen, zes maanden | C-01 tot en met C-05, C-12, C-13; het model selecteert, maar niemand krijgt een brief | Datateam; een controlegroep met willekeurige selectie | Verschil onder 1,1 en meerwaarde minstens 2 |
| Pas daarna: beperkte inzet | Alle maatregelen; C-15 Algoritmeregister | Bezwaarteam, audit | Directie Belastingdienst, na de eerste externe audit |

| Indicator (hoe vaak) | Soort | Grens (voorstel) | Actie | Eigenaar |
| --- | --- | --- | --- | --- |
| 1. Selectie van juiste aanvragen per groep (kwartaal) | Groepsverschil | Meer dan 1,1 keer verschil | Review; bij herhaling stoppen | Hoofd Data en modellen |
| 2. Meerwaarde tegenover willekeurige selectie (kwartaal) | Proportionaliteit | Minder dan 2 keer | Evaluatie: doorgaan of stoppen | Directeur Toeslagen |
| 3. Besluiten met gevolg zonder vastgelegde afweging (maand) | Proces | Elk geval | Direct herstel; incident | Hoofd Klantcontact |
| 4. Afwijken van de selectie, per medewerker (maand) | Proces | Minder dan 10% of meer dan 70% | Gesprek en steekproef | Hoofd Klantcontact |
| 5. Inzageverzoeken op tijd (maand) | Proces | Minder dan 90% binnen 4 weken | Capaciteit erbij | Hoofd Bezwaar |
| 6. Gegronde bezwaren per groep (kwartaal) | Mensen | Meer dan 20%, of verschil tussen groepen | Analyse; model of proces aanpassen | Hoofd Bezwaar |
| 7. Signalen van medewerkers, toezichthouders en ombudsman (doorlopend) | Mensen | Elk signaal | Antwoord binnen 10 werkdagen | Directeur Toeslagen |

**Techniek en data.** Technische monitoring staat in ons A-AI2-dossier (B14), datakwaliteit in ons A-DG-dossier (B13). Hier meten we alleen ethische signalen.

**Incidentroute.** Een incident is elke gebeurtenis waarbij een ouder door een selectie schade lijdt, een selectie zonder afweging tot een gevolg leidt, of een versie zonder test per groep wordt gebruikt. Wie het ziet, meldt het binnen één werkdag bij het Hoofd Klantcontact, die het dezelfde dag doorzet naar de Directeur Toeslagen. Bij een vermoeden van discriminatie wordt ook de functionaris gegevensbescherming dezelfde dag ingelicht. Soorten en termijnen: bijlage G.

**Stopcriterium.** Een proef of inzet stopt direct als een selectie zonder afweging tot een gevolg voor een ouder leidt, of als indicator 1 twee kwartalen achter elkaar boven de grens ligt. Dan geldt weer een willekeurige steekproef (C-12). De Directeur Toeslagen beslist; de directie van de Belastingdienst hoort het dezelfde dag. Herbeoordeling: na zes maanden proef, en daarna elk jaar.

**Conclusie.** Een selectiemodel kan helpen om fouten vroeg te vinden. Maar de toeslagenaffaire laat zien dat de grootste schade ontstond in de organisatie rond het model: alles-of-niets terugvorderen, geen verweer, en niemand die stopte. Selectiemodel 2.0 neemt een deel van het risico weg: geen nationaliteit, geen sanctie op basis van een selectie, en uitleg voor medewerkers. Maar het verschil tussen groepen is nog niet klein genoeg, de meerwaarde is te laag, en de organisatiemaatregelen bestaan nog niet. Daarom luidt ons oordeel: nu niet. Een proef zonder gevolgen kan laten zien of het anders kan.

> **Waarom dit werkt.** De fasering begint niet met het model, maar met de organisatie: zonder die maatregelen geen proef. De indicatoren meten de lessen uit de casus: verschil per groep, besluiten zonder afweging, inzage, en signalen van buiten (zoals de ombudsman, die in de echte casus niet werd gehoord). Incidentroute en stopcriterium zijn concreet. De conclusie leidt naar het memo, en laat zien dat "nu niet" een onderbouwd advies is, geen weigering. Omvang: 1¼ pagina.

<div style="break-before:page"></div>

## Bijlagen

In een echt rapport zijn de bijlagen volledig. Hier staan ze ingekort.

| Bijlage | Inhoud |
| --- | --- |
| A | Bewijsoverzicht |
| B | Volledige nulmetingtabellen (hier alleen domein 7) |
| C | Exports uit het werkboek, transparantieverklaring en RACI (hier alleen de RACI) |
| D | Testverslag van practicum 4, op synthetische data |
| E | Verwerkingslijst |
| F | Ingebouwd en hertest (optioneel, telt mee voor excellent) |
| G | Incidentoverzicht |

### Bijlage A · Bewijsoverzicht

| Nr | Bron | Soort | Datum |
| --- | --- | --- | --- |
| B1 | Parlementaire ondervragingscommissie Kinderopvangtoeslag. *Ongekend onrecht*. Tweede Kamer | Rapport | 17 december 2020 |
| B2 | Autoriteit Persoonsgegevens. *Belastingdienst/Toeslagen: de verwerking van de nationaliteit van aanvragers van kinderopvangtoeslag* | Onderzoeksrapport | Juli 2020 |
| B3 | Autoriteit Persoonsgegevens. Boete aan de Belastingdienst voor discriminerende en onrechtmatige werkwijze | Besluit en persbericht | December 2021 |
| B4 | Amnesty International. *Xenophobic machines* | Rapport | Oktober 2021 |
| B5 | Rijksoverheid. Aftreden van het kabinet; vaste tegemoetkoming van 30.000 euro per gedupeerde ouder | Nieuws en Kamerbrieven | December 2020, januari 2021 |
| B6 | Adviescommissie Uitvoering Toeslagen (commissie-Donner). *Omzien in verwondering* en *Omzien in verwondering 2* | Rapporten | November 2019, maart 2020 |
| B7 | Nationale ombudsman. *Geen powerplay maar fair play* | Rapport | Augustus 2017 |
| B8 | Afdeling bestuursrechtspraak van de Raad van State, uitspraken over terugvordering kinderopvangtoeslag | Uitspraken | 23 oktober 2019 |
| B9 | CBS. Actualisatie uithuisplaatsingen toeslagenaffaire 2015 tot en met juni 2022; commissie-Hamer, *Erfenis van onrecht* | Statistiek en rapport | November 2022, maart 2025 |
| B10 | Ministerie van Binnenlandse Zaken. *Impact Assessment Mensenrechten en Algoritmes (IAMA)*; Algoritmeregister van de overheid | Instrument en register | 2021, 2022 |
| B11 | Autoriteit Persoonsgegevens. Boete van 3,7 miljoen euro aan de Belastingdienst voor de Fraude Signalering Voorziening (FSV); ongeveer 270.000 mensen geregistreerd | Besluit en persbericht | April 2022 |
| B12 | Parlementaire enquêtecommissie Fraudebeleid en Dienstverlening. *Blind voor mens en recht* | Rapport | Februari 2024 |
| B13 | Ons A-DG-dossier: opzet van de synthetische dataset SYN-TOES (5.000 fictieve aanvragen) | Eigen data, synthetisch | Januari 2027 |
| B14 | Ons A-AI2-dossier: nabootsing van het RCM en Selectiemodel 2.0, met testdocumentatie | Document | Maart 2027 |
| B15 | Staatssecretaris van Financiën. 23e voortgangsrapportage hersteloperatie toeslagen (peildatum 30 juni 2026) | Kamerbrief | September 2026 |
| B16 | Staatssecretaris van Financiën. Kamerbrief over openbaarmaking van het risicoclassificatiemodel Toeslagen | Kamerbrief | 26 november 2021 |
| B17 | Ministerie van Financiën. Analyse van het risicoclassificatiemodel, Kamerstuk 31066-923 | Kamerstuk | 2021 |

B1 tot en met B12 en B15 tot en met B17 zijn openbaar. B13 en B14 zijn van de groep; de testcijfers in dit rapport komen daaruit en gaan niet over het echte RCM.

### Bijlage B (fragment) · Nulmeting domein 7, menselijke controle en bezwaar

| Nr | Normvraag | Score | Bewijs |
| --- | --- | --- | --- |
| 7.1 | Kan een medewerker afwijken van de selectie, en wordt afwijken niet afgestraft? | 0 | De harde lijn was de norm (B1, B6) |
| 7.2 | Ziet de medewerker waarom een aanvraag is geselecteerd? | 0 | Onbekend; volgens B4 was de selectie niet uitlegbaar |
| 7.3 | Kan de getroffene inzage krijgen en weet die waartegen bezwaar te maken? | 0 | Dossiers zwartgelakt of niet verstrekt (B1) |
| 7.4 | Is er een onafhankelijke, snelle bezwaarroute met herstel? | 0 | Bezwaren bleven liggen; herstel pas na 2020 (B1, B5) |

Domeinscore: de laagste score, dus 0.

### Bijlage C (fragment) · RACI

| Activiteit of besluit | Directie Belastingdienst | Directeur Toeslagen | Data en modellen | Klantcontact | Bezwaar | FG | Externe auditor |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Doel en inzet goedkeuren | A | R | C | C | C | C | I |
| Kenmerken en grenzen per groep vaststellen | I | A | R | C | I | C | I |
| Gesprek en afweging vóór een gevolg | I | A | I | R | I | I | I |
| Bezwaren afhandelen | I | A | I | I | R | I | I |
| Model stoppen | I | A | R | R | I | I | I |
| Proef of inzet starten | A | R | C | C | C | C | I |
| Restrisico van R-01 en R-04 accepteren | A | R | C | C | I | C | I |
| Jaarlijkse externe audit | I | A | C | C | C | C | R |

FG = functionaris gegevensbescherming.

### Bijlage D · Testverslag van practicum 4, op synthetische data

| Kop | Practicum 4, 28 januari 2027 |
| --- | --- |
| Wat we testten | Onze nabootsing van het RCM (versie met nationaliteit en versie zonder), in de testomgeving van A-AI2 |
| Hoe we testten | Synthetische testset van 1.000 fictieve aanvragen uit SYN-TOES, waarvan 120 met een echte fout (B13); 200 gepaarde aanvragen waarin alleen de nationaliteit verschilt. Student E draaide de test, Student G scoorde na |
| Wat we vonden | Met nationaliteit: juiste aanvragen van ouders met een niet-Nederlandse nationaliteit 13,6% geselecteerd, van Nederlandse ouders 4,0% (3,4 keer); 41 van 200 paren een andere uitkomst. Zonder nationaliteit: 8,3% tegenover 4,6% (1,8 keer), via postcodegebied, inkomen en opvang via een gastouderbureau. Meerwaarde: 21% van de geselecteerde aanvragen bevat een echte fout, tegenover 12% in de hele set (1,75 keer) |
| Wat dit betekent | Nationaliteit weghalen is niet genoeg: kenmerken die met afkomst samenhangen nemen de rol over. Dit ondersteunt R-01, maar bewijst niets over het echte RCM |
| Grenzen van de test | Synthetische data, door ons gemaakt; de samenhang tussen kenmerken is een aanname. Kleine aantallen per groep |

### Bijlage E · Verwerkingslijst

| Nr | Bron | Feedbackpunt | Besluit | Wat we veranderden, of waarom niet | Waar |
| --- | --- | --- | --- | --- | --- |
| 1 | Docent, feedback A1 (18 februari) | Maak duidelijker welke cijfers synthetisch zijn | Overgenomen | Elke testuitkomst heeft nu "synthetisch" en een verwijzing naar B13 | H3, H4, bijlage D |
| 2 | Panel, Design Review (25 februari) | "Jullie risico's gaan vooral over de organisatie. Is dit nog een AI-rapport?" | Deels | Juist dat is de les van de casus; we lichten het toe in H5 en in het memo | H5, memo |
| 3 | Panel, Design Review (25 februari) | Spreek met ervaringsdeskundigen | Niet gelukt | Geen contact binnen de tijd; nu een voorwaarde voor een proef | H2, memo |
| 4 | Peergroep (9 maart) | Kies "onder voorwaarden" in plaats van "nu niet" | Niet overgenomen | Het verschil per groep en de meerwaarde halen onze vooraf gekozen grenzen niet | Memo, bijlage F |

### Bijlage F · Ingebouwd en hertest (optioneel, telt mee voor excellent)

**Wat we inbouwden.** In Selectiemodel 2.0 (B14): C-01, geen nationaliteit en geboorteland. C-02, deels: postcodegebied en gastouderbureau eruit; inkomen bleef, omdat het nodig is voor de hoogte van de toeslag. C-05: een selectie leidt alleen tot een hulpbrief. C-13: drie redenen in gewone woorden.

**Hoe we hertestten.** Op 4 maart 2027, met dezelfde synthetische testset en paren als in practicum 4. Student H draaide de test, Student F scoorde na.

| Test | Nabootsing RCM (practicum 4) | Selectiemodel 2.0 | Maatregel | Conclusie |
| --- | --- | --- | --- | --- |
| Juiste aanvragen geselecteerd, niet-Nederlands tegenover Nederlands | 13,6% tegenover 4,0% (3,4 keer) | 6,4% tegenover 5,1% (1,25 keer) | C-01, C-02 | Werkt deels; boven de grens van 1,1 |
| Gepaarde test: alleen nationaliteit anders | 41 van 200 andere uitkomst | 0 van 200 | C-01 | Bewijst alleen dat nationaliteit niet meer direct meetelt |
| Selecties met een sanctie | Alle | Geen | C-05 | Werkt |
| Uitlegtest: kan een medewerker de selectie uitleggen? | 0 van 20 | 17 van 20 | C-13 | Werkt |
| Meerwaarde tegenover willekeurig | 1,75 keer | 1,6 keer | Gevolg van C-02 | Onder de grens van 2 |

**De valkuil die we vermeden.** De gepaarde test geeft 0 van 200, maar dat zegt weinig: nationaliteit zit niet meer in het model. De echte vraag is of de groepen nog verschillend worden behandeld. Dat is zo, minder dan eerst, waarschijnlijk via inkomen. Daarom halen we de grens niet.

**Grenzen.** Synthetische data: het zegt iets over het mechanisme, niet over echte ouders. Een proef met echte data, zonder gevolgen, is nodig om te weten of het verschil in werkelijkheid groter of kleiner is.

### Bijlage G · Incidentoverzicht

| Soort incident | Wanneer | Melden | Termijn |
| --- | --- | --- | --- |
| Gevolg zonder afweging | Een selectie leidt zonder gesprek en vastgelegde afweging tot een gevolg voor een ouder | Hoofd Klantcontact, daarna Directeur Toeslagen | Binnen 1 werkdag; door naar de directeur dezelfde dag; proef of inzet stopt direct |
| Vermoeden van discriminatie | Een medewerker, ouder of toezichthouder meldt ongelijke behandeling | Directeur Toeslagen en de functionaris gegevensbescherming | Dezelfde dag; analyse binnen 10 werkdagen |
| Inzage geweigerd of te laat | Een ouder krijgt na 4 weken geen inzage | Hoofd Bezwaar | Binnen 1 werkdag; herstel binnen 5 werkdagen |
| Versie zonder test per groep | Een nieuwe versie draait zonder test per groep | Hoofd Data en modellen, daarna Directeur Toeslagen | Binnen 1 werkdag; versie gaat direct uit |

### AI-verklaring van de groep

We gebruikten een generatieve AI-tool om (1) de synthetische dataset op te zetten (de code is door ons gecontroleerd en aangepast, B13), en (2) de transparantieverklaring in eenvoudiger Nederlands te herschrijven. Alle feiten over de affaire hebben we zelf in de bronnen opgezocht en nagelezen. De AI-tool noemde een paar cijfers over de affaire die we niet in een bron konden vinden; die hebben we niet gebruikt.

> **Waarom dit werkt.** Het bewijsoverzicht laat precies zien wat openbaar is en wat van de groep zelf komt. Het testverslag zegt bij elke uitkomst dat het synthetisch is, en wat het wel en niet bewijst. De verwerkingslijst laat zien dat de groep feedback ook gemotiveerd níet overneemt. En de AI-verklaring noemt een concreet risico van AI bij een echte casus: verzonnen cijfers.

## Kanttekeningen: waarom dit rapport goed is, en wat het excellent zou maken

### Zo zou de docent dit rapport scoren (rubric Assessment 2)

| Criterium | Score | Waarom | Wat excellent zou maken |
| --- | --- | --- | --- |
| 1. Afbakening, context en stakeholders (5%) | 7 | Scherpe afbakening, kwetsbare groep helder, eigen positie benoemd (H1, H2) | Ouders of ervaringsdeskundigen zelf gesproken, niet alleen via rapporten |
| 2. Bewijs en onzekerheden (10%) | 8 | Openbare bronnen van verschillende soort; eigen synthetische test; overal gezegd wat wel en niet bewezen is | Echte, geanonimiseerde data, of een vergelijking met een echte test uit een andere casus |
| 4. Risico's en restrisico (10%) | 8 | Top 5 herleidbaar naar gaps; organisatie én model gescoord; eerlijk over artikel 5 (H5) | Restrisico per risico gekoppeld aan de onzekerheid van de synthetische test |
| 5. Plan en advies (10%) | 8 | Eisen op normen uit het land van de casus; proportioneel; kosten benoemd (H6) | Een norm uit de praktijk van Toeslagen zelf, zoals de huidige werkinstructies |
| 6. Maatregelen (25%) | 8 | Voorkomen, opsporen en herstellen per risico, met eigenaar en kolom Kader; vier maatregelen ingebouwd en hertest (H6, bijlage F) | Een maatregel tegen het proxy-effect van inkomen, getest |
| 7. Menselijke controle, bezwaar en monitoring (25%) | 8 | Zes voorwaarden met de lessen uit de casus; bezwaarroute met inzage; indicatoren met grens, actie en eigenaar; incidentroute en stopcriterium (H7, H8) | Een rekensom met echte aantallen; een bezwaarroute getoetst met ouders |
| 8. Eindoordeel (15%) | 9 | "Nu niet", onderbouwd met vooraf gekozen grenzen, met een weg vooruit en voorwaarden met gevolg (memo, conclusie H8) | 10: een scenario voor wat de organisatie doet als de proef de grenzen wel haalt, maar de organisatiemaatregelen niet |

Groepscijfer: (7×5 + 8×10 + 8×10 + 8×10 + 8×25 + 8×25 + 9×15) / 100 = 8,10, afgerond 8,1.

### Wat je van dit voorbeeld kunt leren

1. **Kijk verder dan het model.** De zwaarste risico's in deze casus zaten in de regels, de cultuur en het ontbreken van een stopknop. Een rapport dat alleen over het algoritme gaat, mist dat.
2. **Wees eerlijk over je bewijs.** Bij een echte casus zonder toegang zeg je bij elke bewering waar die vandaan komt, en wat je niet weet.
3. **Synthetische data mag, als je het zegt.** Een nagebootst model laat een mechanisme zien. Het bewijst niets over het echte systeem. Zeg dat steeds.
4. **"Nu niet" is een volwaardig advies.** Leg vooraf grenzen vast, en laat het oordeel daaruit volgen. Geef ook een weg vooruit.
5. **Gebruik de normen van het land.** Hier: Grondwet, AVG en Awb. In jullie casus: de Surinaamse Grondwet en de ontwerpwet privacy, met de AI-verordening als vergelijking.

### Wat je niet moet doen

- **Oordelen over personen.** Noem geen namen van gedupeerden of ambtenaren. Het gaat om het systeem.
- **Cijfers overnemen die je niet kunt controleren.** Over deze affaire circuleren veel getallen. Gebruik alleen wat in een betrouwbare bron staat.
- **Synthetische uitkomsten presenteren als echte.** Dat is misleidend, ook als het onbedoeld is.
- **Denken dat een gepaarde test genoeg is.** Haal je een kenmerk weg, dan kunnen andere kenmerken zijn rol overnemen. Kijk naar de uitkomst per groep.

### Verschil met het voorbeeldrapport ClaimWacht

| | ClaimWacht | Toeslagen |
| --- | --- | --- |
| Casus | Verzonnen zorgverzekeraar in Suriname | Echte affaire in Nederland, met fictieve opdracht |
| Bewijs | Eigen interviews, documenten en data | Openbare rapporten en synthetische data |
| Oordeel | Inzetbaar onder voorwaarden | Nu niet |
| Kernles | Een model met goede maatregelen kan verantwoord zijn | De grootste schade ontstaat vaak buiten het model |
