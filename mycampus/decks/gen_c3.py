#!/usr/bin/env python3
"""College 3 (blok 2, do 25 februari 2027): Van analyse naar verantwoord ontwerp.

Feedback op Assessment 1, macht, governance en regels; AI in domeinen met hoog risico; Design Review; professioneel handelen
(besluiten, aankaarten, klokkenluiden, cultuur, AI-richtlijn) en een plan naar Assessment 2. Janssen-huisstijl, deck-standaard.
Gebruik:  python3 gen_c3.py <map met gelezen project/deck.json> <uitvoermap>
Daarna publiceren naar https://claude.ai/artifact/LyCGu8Fo2L4EaKVYFR45VF met root = <uitvoermap>.
"""
import sys
from janssen_slides import *

LOGO = '/_blob/b271f5a068421544537788d0eade95b6'
PARTS = ['Feedback op A1', 'Macht en regels', 'Hoog risico', 'Design Review', 'Professioneel handelen', 'Op weg naar A2']
D = Deck(LOGO, 'ICT A-ET · College 3 · donderdag 25 februari 2027', PARTS)
K, H, P, UL, C, R, G = D.kicker, D.h2, D.p, D.ul, D.card, D.row, D.grid

URL_COAST = 'https://openai.com/index/faulty-reward-functions/'
URL_TIME = 'https://time.com/6247678/openai-chatgpt-kenya-workers/'
URL_RAM = 'https://www.unesco.org/en/articles/suriname-advances-responsible-ai-governance-unescos-ram-20'
URL_SUMMIT = 'https://www.dbsuriname.com/2026/10/27/minister-baasaron-opent-eerste-suriname-ai-summit/'
URL_NPR = 'https://www.npr.org/2023/02/09/1155650909/google-chatbot--error-bard-shares'
URL_AIACT = 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj'
URL_SAFECITY = 'https://www.waterkant.net/suriname/2026/07/05/monorath-onze-safe-city-cameras-functioneren-wel/'
URL_OBER = 'https://www.science.org/doi/10.1126/science.aax2342'
URL_MARKUP = 'https://themarkup.org/prediction-bias/2023/10/02/predictive-policing-software-terrible-at-predicting-crimes'
URL_AMNESTY = 'https://www.amnesty.org/en/documents/ASA16/5933/2022/en/'
URL_WARN = 'https://righttowarn.ai/'
URL_HAKRIN = 'https://dagbladdewest.com/2025/07/18/hakrinbank-klokkenluider-beschermd-door-rechter/'

# ============ Cover ============
D.frame('cover', f'''
<div style="display:flex;justify-content:space-between;align-items:flex-start">
<img src="{LOGO}" alt="Janssen University of Applied Sciences" style="width:620px;height:72px;object-fit:contain;object-position:left">
<p style="font-size:26px;font-weight:700;color:{BLUE_T};letter-spacing:2px;text-transform:uppercase;text-align:right">Minor AI · ICT A-ET</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px">
<p style="font-size:30px;font-weight:700;color:{BLUE_T};letter-spacing:3px;text-transform:uppercase">AI &amp; Ethics · College 3</p>
<h1 style="font-size:112px;font-weight:700;line-height:1.02;color:{NAVY};text-transform:uppercase">Van analyse naar verantwoord ontwerp</h1>
<div style="width:240px;height:10px;background:{BLUE};border-radius:5px"></div>
</div>
<div style="background:{NAVY};border-radius:14px;padding:28px 40px;display:flex;justify-content:space-between">
<p style="font-size:30px;color:{ON_NAVY}">Donderdag 25 februari 2027 · [tijd] · lokaal [__]</p>
<p style="font-size:30px;color:{GOLD};font-weight:700">Panel: [docent] en [naam panel]</p>
</div>''', '''[1 min · opening · 0:00] Zeg: "Het laatste college. Vandaag vier dingen: wat jullie leren van de feedback op Assessment 1; wie de regels voor AI bepaalt en waar het risico het hoogst is; jullie ontwerp voor een panel; en wat je doet als professional als het schuurt. Jullie gaan naar huis met een plan naar 11 maart." Overgang: "Eerst: waar staan we?"''', footer=False, pad='96px 128px')

# ============ Deel 1. Feedback op A1 ============
reis = ''.join(
    f'<div style="flex:1;display:flex;flex-direction:column;gap:10px;align-items:center">'
    f'<div style="width:100%;height:14px;border-radius:7px;background:{GREEN if i < 2 else BLUE if i == 2 else LINE}"></div>'
    f'<p style="font-size:26px;font-weight:700;color:{GREEN if i < 2 else NAVY if i == 2 else MUTED}">{t}</p></div>'
    for i, t in enumerate(['Blok 1 · Analyseren ✓', 'A1 ✓', 'Blok 2 · Ontwerpen', 'Blok 3 · Verantwoorden', 'A2 · do 11 mrt']))
D.frame('vandaag', K('Rolwissel') + H('Vandaag word je ontwerper') +
    P('In blok 1 analyseerde je wat er mis kan gaan. In blok 2 ontwerp je wat het voorkomt. Vandaag toets je dat ontwerp, voordat het in het eindrapport staat.', 31) +
    f'<div style="display:flex;gap:10px">{reis}</div>' +
    UL(['Aan het einde van vandaag kun je de feedback op A1 vertalen naar besluiten in de verwerkingslijst;',
        'uitleggen wie de regels voor AI bepaalt, en waarom hetzelfde systeem in de zorg, bij de politie of op sociale media een ander risico heeft;',
        'jullie maatregelen verdedigen voor een panel, en feedback op andere ontwerpen geven;',
        'als professional een ethisch besluit nemen, iets aankaarten en bijdragen aan een ethische cultuur.'], 27) +
    f'<div style="background:{ICE};border-left:8px solid {BLUE};border-radius:12px;padding:22px 32px">{P("**Eindresultaat vandaag:** een verwerkingslijst met besluiten, feedback van het panel op jullie ontwerp, en een plan met namen en data tot donderdag 11 maart.", 29, NAVY)}</div>',
    '''[2 min · deel 1 · 0:01] Zeg: "Vorige keer werd je onderzoeker. Vandaag word je ontwerper: je laat zien dat je maatregelen werken, en voor wie." Lees het eindresultaat voor. Overgang: "Zo ziet de middag eruit."''', part=1)

D.frame('route', K('Lesroute') + H('Zes delen, elk met een opbrengst') + D.table(
    ['Deel', 'Centrale vraag', 'Opbrengst', 'Tijd'],
    [['1 · Feedback op A1', 'Wat leren we van Assessment 1?', 'Verwerkingslijst gestart', '0:00–0:18'],
     ['2 · Macht en regels', 'Wie bepaalt de regels, en wiens waarden winnen?', 'Je standpunt, met argument', '0:18–0:50'],
     ['3 · Hoog risico', 'Waarom weegt dezelfde AI zwaarder in de zorg of bij de politie?', 'Eén aanvulling op jullie ontwerp', '0:50–1:10'],
     ['Pauze', '', '', '1:10–1:20'],
     ['4 · Design Review', 'Houdt jullie ontwerp stand?', 'Feedback van panel en groepen', '1:20–2:30'],
     ['5 · Professioneel handelen', 'Wat doe jij als het schuurt?', 'Je eigen route om iets aan te kaarten', '2:30–2:49'],
     ['6 · Op weg naar A2', 'Wat doen we tot 11 maart?', 'Plan met namen en data; exit ticket', '2:49–3:00']], 22, ['24%', '40%', '24%', '12%']) + levenscyclus(2),
    '''[1 min · deel 1 · 0:03] Zeg: "De Design Review is het hart van vandaag. De twee minicolleges ervoor geven jullie vragen die het panel ook kan stellen: wie bepaalt de regels, en hoe hoog is het risico?" Noem de volgorde van presenteren (staat sinds woensdag op MyCampus). Overgang: "Eerst terug naar het begin van de module."''', part=1)

stemkaart = lambda bg, lab, txt, fc, lc: (f'<div style="flex:1;background:{bg};border-radius:16px;padding:36px;display:flex;flex-direction:column;justify-content:space-between;gap:20px">'
                                         f'<p style="font-size:24px;font-weight:700;color:{lc};text-transform:uppercase;letter-spacing:1px">{lab}</p>'
                                         f'<p style="font-size:56px;font-weight:700;line-height:1.05;color:{fc}">{txt}</p></div>')
D.frame('stem-terug', K('Kies eerst · terug naar college 1') + H('Mag Suribank dit doen? En nu?') +
    P('Suribank wil leningen onder SRD 50.000 automatisch laten beslissen door een model dat aanvragers uit het binnenland vaker afwijst.', 30) +
    f'<div style="display:flex;gap:24px">{stemkaart(GREEN, "Groene kaart", "Ja", "#FFFFFF", "#DDF0E5")}{stemkaart(RED, "Rode kaart", "Nee", "#FFFFFF", "#F8DEDB")}{stemkaart(GOLD, "Gele kaart", "Onder voorwaarden", NAVY, NAVY)}</div>' +
    R(C(None, 'Telling college 1: groen [__] · rood [__] · geel [__]', size=27), C(None, 'Telling nu: groen [__] · rood [__] · geel [__]', size=27, accent=GOLD)),
    '''[3 min · deel 1 · 0:04] Werkvorm: 30 seconden zelf kiezen, dan tegelijk de kaart opsteken. Zet de telling van college 1 vooraf op de dia (uit je docentenmap). Vraag: "Wie koos anders dan op 7 januari? Waardoor?" Laat twee studenten antwoorden. Verwacht: meer geel, en scherpere voorwaarden (uitleg, menselijke beoordeling, meten per groep). Zeg: "Dat is precies wat er in jullie reflectie moet: welk standpunt veranderde, en waardoor." Overgang: "Nu de feedback op jullie eigen werk."''', part=1)

D.frame('feedback-patroon', K('Feedback op Assessment 1') + H('Wat ging goed, en waar ging het mis?') + R(
    C('Wat sterk was', UL(['[sterk punt 1, met een voorbeeld]', '[sterk punt 2]', '[sterk punt 3]'], 27), label='Bij de meeste groepen', accent=GREEN),
    C('Waar het misging', UL(['[verbeterpunt 1, met het criterium]', '[verbeterpunt 2]', '[verbeterpunt 3]'], 27), label='Bij de meeste groepen', accent=RED)) +
    P('Gemiddeld groepscijfer [__] · individueel deel [__] · spreiding [__] tot [__]', 27, MUTED),
    '''[4 min · deel 1 · 0:07] Vul vooraf in uit je beoordelingen (schriftelijke feedback is op donderdag 18 februari teruggegeven). Noem per punt een geanonimiseerd voorbeeld en het rubriccriterium. Veel voorkomende verbeterpunten die je kunt verwachten: risico's zonder oorzaak of zonder "voor wie" (criterium 4); scores zonder bron of zonder bewijssterkte (criterium 2); een voorlopig oordeel dat niet uit de analyse volgt (criterium 5); bij het canvas: lenzen als etiket (criterium D). Zeg: "Een onvoldoende voor A1 kun je compenseren: het tussenrapport komt herzien terug in Assessment 2." Overgang: "Waar breekt de redenering het vaakst?"''', part=1)

schakels = ['Bewijs', 'Gap', 'Risico', 'Eis', 'Maatregel', 'Eigenaar', 'Monitoring', 'Oordeel']
D.frame('keten-breuk', K('Redeneerketen-check') + H('Hier brak de keten het vaakst') +
    f'<div style="display:flex;gap:10px;align-items:stretch">' + ''.join(
        f'<div style="flex:1;background:{RED if t == "[breuk]" else (CARD if i < 3 else ICE)};border:1px solid {LINE};border-radius:12px;padding:22px 8px;display:flex;align-items:center;justify-content:center">'
        f'<p style="font-size:27px;font-weight:700;color:{NAVY if i < 3 else MUTED};text-align:center">{t}</p></div>'
        for i, t in enumerate(schakels)) + '</div>' +
    P('In A1 liep de keten van bewijs tot risico. Vanaf nu loopt hij door tot het oordeel. Een breuk is bijna altijd actiepunt 1.', 30) +
    D.statement('Volg één risico van bewijs tot oordeel. Waar je niet verder kunt, zit je volgende werk.', size=36),
    '''[2 min · deel 1 · 0:11] Wijs aan waar de keten in A1 het vaakst brak: meestal tussen gap en risico (een gap opgeschreven als risico) of tussen bewijs en gap (geen bron). Zeg: "In blok 2 en 3 komt de rest van de keten erbij: eis, maatregel, eigenaar, monitoring en oordeel. Elk risico uit jullie top 5 moet je kunnen volgen tot het beslismemo." Overgang: "Nu jullie eigen feedback."''', part=1)

D.frame('werkblok-feedback', D.werkblok('5 min', 'Groep') + H('Van feedback naar besluit') +
    UL(['Lees samen de kernboodschap en de actiepunten van jullie feedback op A1.', 'Zet elk actiepunt in de verwerkingslijst (werkboektab Verwerkingslijst).',
        'Besluit per punt: overgenomen, deels overgenomen of niet overgenomen, en schrijf waar of waarom.'], 30, ordered=True) +
    D.klaar('elk actiepunt uit de feedback staat in de verwerkingslijst, met een besluit en een eigenaar.', 28) +
    P('"Geen tijd" is geen argument. Niet overnemen mag, als je uitlegt waarom.', 28, MUTED),
    '''[5 min · deel 1 · 0:13] Loop rond, begin bij groepen met een lage score. Wie niet klaar is, maakt het af na het college. Docentvraag: "Welk actiepunt verandert jullie oordeel het meest?" en "Wat nemen jullie bewust niet over, en waarom?" Herinner: zonder verwerkingslijst (bijlage E) kunnen criteria 1, 2 en 4 bij A2 niet hoger dan voldoende. Overgang: "Nu breder: wie bepaalt eigenlijk de regels voor AI?"''', part=1)

# ============ Deel 2. Macht, governance en regels ============
tijdpunt = lambda jaar, t, col: (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;min-width:0">'
    f'<div style="width:26px;height:26px;border-radius:50%;background:{col};border:5px solid {BG}"></div>'
    f'<p style="font-size:26px;font-weight:700;color:{NAVY}">{e(jaar)}</p><p style="font-size:22px;line-height:1.2;color:{INK};text-align:center">{e(t)}</p></div>')
spoor = lambda titel, sub, punten, col: (f'<div style="display:flex;gap:24px;align-items:flex-start">'
    f'<div style="flex:0 0 230px;padding-top:6px"><p style="font-size:28px;font-weight:700;color:{NAVY}">{e(titel)}</p><p style="font-size:22px;color:{MUTED}">{e(sub)}</p></div>'
    f'<div style="flex:1;position:relative;display:flex;gap:6px"><div style="position:absolute;left:0;right:0;top:11px;height:5px;background:{col};border-radius:3px"></div>'
    + ''.join(tijdpunt(j, t, col) for j, t in punten) + '</div></div>')
qrmini = lambda url, label, bron, size=110, col=MUTED: (f'<div style="display:flex;gap:12px;align-items:center">{qr_svg(url, size, label=label)}{P(bron, 20, col)}</div>')
kies = lambda t, size=27: f'<div style="background:{ICE};border-left:8px solid {GOLD};border-radius:12px;padding:16px 26px">{P("**Kies eerst:** " + t, size, NAVY)}</div>'

spanning = lambda t, s, vb, col: (f'<div style="background:{CARD};border:1px solid {LINE};border-left:8px solid {col};border-radius:12px;padding:16px 22px;display:flex;flex-direction:column;gap:6px">'
    f'<h3 style="font-size:28px;font-weight:700;color:{NAVY}">{e(t)}</h3>{P(s, 22)}{P(vb, 21, BLUE_T) if vb else ''}</div>')

D.frame('macht-wat', K('Waar hebben we het over?') + H('Zes begrippen bij macht en regels') + D.table(
    ['Begrip', 'Wat het is'],
    [['AI-governance', 'Het geheel van regels, rollen, processen en toezicht dat bepaalt hoe AI wordt gemaakt en ingezet, en wie daarover beslist.'],
     ['Regulering (hard law)', 'Bindende regels van een overheid, met een toezichthouder en sancties. Voorbeeld: de AI-verordening van de EU.'],
     ['Soft law', 'Principes en aanbevelingen zonder sanctie: UNESCO (2021), de OECD (2019). Ze sturen, maar dwingen niet af.'],
     ['Zelfregulering', 'Bedrijven stellen hun eigen normen, ethische commissies en toezeggingen op, en controleren zichzelf.'],
     ['Machtsconcentratie', 'Een handvol bedrijven, vooral in de VS en China, heeft de data, rekenkracht en het talent om de grote modellen te maken.'],
     ['Democratisch tekort', 'Beslissingen over AI worden genomen zonder dat de mensen die het raakt, kunnen meepraten.']], 23, ['26%', '74%']) +
    f'<div style="background:{ICE};border-left:8px solid {BLUE};border-radius:12px;padding:18px 28px">{P("**De vraag van dit deel:** hoe wordt AI bestuurd, en wiens waarden winnen?", 28, NAVY)}</div>',
    '''[3 min · deel 2 · 0:18] Zeg: "In college 2 ging het over wat er mis kan gaan: veiligheid en werk. Vandaag de vraag erachter: wie bepaalt de regels, en wiens waarden zitten in de systemen?" Lees de zes begrippen. Verschil hard law en soft law: de AI-verordening kan boetes opleggen; de UNESCO-aanbeveling (november 2021, door alle toenmalige 193 lidstaten aangenomen, ook Suriname) en de OECD AI Principles (mei 2019, herzien mei 2024) niet. Zelfregulering is het derde spoor: wat bedrijven zelf beloven. Machtsconcentratie en het democratisch tekort zijn de twee problemen waar dit deel om draait. Vraag: "Wie bepaalt nu wat het taalmodel in jullie oplossing wel en niet doet?" Verwacht: de leverancier, via de modelkeuze en de gebruiksvoorwaarden. Overgang: "Waar komen de regels vandaan?"''', part=2)

D.frame('macht-herkomst', K('Praatplaat · waar komt het vandaan?') + H('Van vrijwillige principes naar bindende wetten') +
    spoor('Wereld', 'van belofte naar wet', [
        ('2016–2017', 'Partnership on AI; Asilomar-principes'), ('2018', 'AVG (GDPR): regels voor geautomatiseerde besluiten'), ('2019', 'OECD AI Principles; EU-richtsnoeren'),
        ('2021', 'UNESCO-aanbeveling, 193 landen'), ('2023', 'Bletchley-verklaring; China: regels voor generatieve AI'), ('2024', 'AI-verordening; verdrag Raad van Europa'),
        ('2025', 'VN: wetenschappelijk panel en mondiale dialoog')], BLUE) +
    spoor('Dichtbij', 'Suriname en de regio', [
        ('2021', 'UNESCO-aanbeveling; ontwerpwet privacy bij DNA'), ('2023', 'Nationale Digitale Strategie 2023–2030'), ('jul 2026', 'CARICOM steunt Caribische AI-routekaart'),
        ('aug 2026', 'UNESCO AI Readiness Assessment'), ('okt 2026', 'Eerste Suriname AI Summit')], GOLD) +
    R(D.statement('Eerst kwamen de beloftes van bedrijven, daarna de principes van landen, nu de wetten. Suriname staat aan het begin.', size=30),
      qrmini(URL_RAM, 'QR-code naar het UNESCO-artikel over RAM 2.0 in Suriname', 'UNESCO, 2026: RAM 2.0'),
      qrmini(URL_SUMMIT, 'QR-code naar het artikel over de eerste Suriname AI Summit', 'Dagblad Suriname, 27 oktober 2026'), gap=24),
    '''[2 min · deel 2 · 0:21] Zeg: "AI-governance is jong. Tien jaar geleden was het vooral zelfregulering: beloftes van bedrijven." Toelichting: Partnership on AI (september 2016, opgericht door onder meer Amazon, Google, Facebook, IBM en Microsoft); Asilomar AI Principles (Future of Life Institute, januari 2017). AVG/GDPR (van toepassing sinds 25 mei 2018), art. 22 over geautomatiseerde besluiten. OECD AI Principles (22 mei 2019) en de Ethics Guidelines for Trustworthy AI van de High-Level Expert Group van de EU (8 april 2019). UNESCO Recommendation on the Ethics of AI (23 november 2021). Bletchley Declaration (1–2 november 2023, 28 landen en de EU). AI-verordening (EU) 2024/1689, in werking 1 augustus 2024. Framework Convention van de Raad van Europa (CETS 225), ter ondertekening sinds 5 september 2024. VN: resolutie van de Algemene Vergadering (augustus 2025) over een onafhankelijk internationaal wetenschappelijk panel en een mondiale dialoog over AI-governance. Suriname en de regio: de ontwerpwet Bescherming Privacy en Persoonsgegevens staat op de site van DNA en werd op 21 januari 2021 besproken in de Commissie van Rapporteurs; eind oktober 2026 was hij nog niet aangenomen (De West, 27 oktober 2026: voorlichting aan de VSB). Nationale Digitale Strategie 2023–2030 (september 2023, met UNDP; noemt AI als middel en privacy als aandachtspunt). De Caribische AI-routekaart van UNESCO (gebaseerd op de aanbeveling van 2021) werd op 7 juli 2026 gesteund door de ICT-raad van CARICOM (COTED-ICT); niet bindend [controleer het officiële bericht]. UNESCO RAM 2.0: startbijeenkomst 27 augustus 2026, 106 deelnemers uit 67 instellingen, onder leiding van EZOTI met OWC; volgens UNESCO de eerste in het Engels- en Nederlandstalige Caribisch gebied; de uitkomst wordt de basis voor een nationale AI-strategie. Eerste Suriname AI Summit, 27 oktober 2026: minister Baasaron noemde menselijk toezicht, privacy en rechtsbescherming centraal (Dagblad Suriname). Overgang: "Maar wie maakt de systemen waar die regels over gaan?"''', part=2)

waardestap = lambda nr, t, s, vb: (f'<div style="flex:1;background:{CARD};border:1px solid {LINE};border-top:8px solid {GOLD};border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:8px">'
    f'<p style="font-size:22px;font-weight:700;color:{BLUE_T};text-transform:uppercase;letter-spacing:1px">Stap {nr}</p><h3 style="font-size:30px;font-weight:700;color:{NAVY}">{e(t)}</h3>{P(s, 23)}'
    f'<div style="background:{ICE};border-radius:10px;padding:10px 14px;margin-top:auto">{P(vb, 21, NAVY)}</div></div>')
D.frame('macht-concentratie', K('Praatplaat · wie bouwt AI?') + H('Een paar bedrijven, en hun waarden in vier stappen') + R(
    f'<div style="flex:0 0 380px;background:{NAVY};border-radius:14px;padding:26px 28px;display:flex;flex-direction:column;gap:14px">'
    f'<p style="font-size:24px;font-weight:700;color:{GOLD};text-transform:uppercase;letter-spacing:1px">Het concentratieprobleem</p>' +
    P('**VS:** OpenAI, Google, Meta, Anthropic, Microsoft, Amazon', 24, ON_NAVY) + P('**China:** Baidu, Alibaba, Tencent, DeepSeek', 24, ON_NAVY) +
    P('Een kleine, vrij eenvormige groep makers. Hun keuzes en blinde vlekken gaan mee in elk systeem dat op hun modellen draait, ook hier.', 23, ON_NAVY_MUTED) +
    P('**En Suriname?** Gebruikt, maar bouwt (nog) niet.', 24, GOLD) + '</div>',
    f'<div style="flex:1;display:flex;flex-direction:column;gap:14px"><div style="display:flex;gap:14px">' +
    waardestap(1, 'Probleem', 'Wat wordt er gebouwd, en wat niet?', 'Meer politie als antwoord op misdaad') +
    waardestap(2, 'Ontwerp', 'Wat telt als succes? Welke risico’s tellen mee?', 'Succes = meer aanhoudingen') +
    waardestap(3, 'Data', 'Wie is zichtbaar, wie ontbreekt?', 'Oude arrestaties: oud politiewerk') +
    waardestap(4, 'Inzet', 'Wie krijgt de nuttige AI, wie de bewakende?', 'Arme wijken wel, witteboordenfraude niet') + '</div>' +
    D.statement('Het systeem versterkt bestaande ongelijkheid, en lijkt daarbij objectief.', size=30) + '</div>', gap=22),
    '''[4 min · deel 2 · 0:23] Zeg: "Het onderzoek en de grote modellen zitten bij een handvol bedrijven in twee landen. Dat is het concentratieprobleem. Hun waarden gaan het systeem in, in vier stappen." Loop de vier stappen langs met het voorbeeld van voorspellend politiewerk (uit de les): probleemkeuze (misdaad = meer politie), ontwerp (optimaliseren op aanhoudingen; zorgen in de wijk zijn een afweging), data (arrestaties uit het verleden weerspiegelen hoe er vroeger werd gesurveilleerd), inzet (arme of minderheidswijken, niet de fraude op kantoor). Herhaal het gevolg uit college 1: Gender Shades (tot 34,7% fout bij donkere vrouwen) is een blinde vlek van de makers, laat ontdekt. Vraag: "Wat zou een model dat in Suriname is bedacht anders doen?" Verwacht: Sranantongo en Sarnami verstaan, rekening houden met het binnenland, met contant geld, met gedeelde telefoons. Overgang: "Waarom gaan die bedrijven soms te snel?"''', part=2)

kolom = lambda titel, lab, inhoud, col, dark=False: (f'<div style="flex:1;background:{NAVY if dark else CARD};border:1px solid {NAVY if dark else LINE};border-top:8px solid {col};border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;gap:10px">'
    f'<p style="font-size:22px;font-weight:700;color:{GOLD if dark else BLUE_T};text-transform:uppercase;letter-spacing:1px">{lab}</p><h3 style="font-size:30px;font-weight:700;color:{ON_NAVY if dark else NAVY}">{e(titel)}</h3>{inhoud}</div>')
D.frame('bedrijfsbelang', K('Bedrijfsbelang en publiek belang') + H('Winst, de race, en wie het publiek belang bewaakt') + R(
    kolom('Het winstmotief', '1 · Waarom', UL(['Snelheid boven veiligheid', 'Verslavend boven nuttig', 'Privacy ingeruild voor data', 'Regels gezien als rem'], 24) +
          P('Winst maken is niet fout. Het wordt een probleem als niets ertegenover staat.', 22, MUTED), BLUE),
    kolom('De wapenwedloop', '2 · Wat het doet', P('**November 2022:** ChatGPT verschijnt. Concurrenten versnellen.', 23) +
          P('**Februari 2023:** Google toont chatbot Bard; in de reclame staat een fout over een ruimtetelescoop. De beurswaarde van Alphabet daalt die dag met zo’n 100 miljard dollar.', 23) +
          P('Wie langer test, verliest de markt. **Veiligheid wordt een concurrentienadeel.**', 23, NAVY), RED),
    kolom('Het publieke alternatief', '3 · Wie nog meer', UL(['Non-profit: het Allen Institute for AI deelt open modellen met de trainingsdata', 'Overheid en universiteiten', 'Coöperaties en datagemeenschappen'], 23, ON_NAVY) +
          P('Probleem: geld, rekenkracht en talent zitten bij de bedrijven.', 22, ON_NAVY_MUTED), GOLD, True), gap=20) +
    R(kies('kan publieke AI ooit concurreren met AI van bedrijven? Ja, nee, of alleen met steun van de overheid?', 26),
      f'<div style="flex:0 0 330px">{qrmini(URL_NPR, "QR-code naar het NPR-artikel over de fout van Bard", "NPR, 9 februari 2023", 100)}</div>', gap=20),
    '''[4 min · deel 2 · 0:27] Zeg: "Bedrijven willen winst maken, en daar is niets mis mee. Het risico zit in de race." Kolom 2: ChatGPT verscheen op 30 november 2022. Op 8 februari 2023 bleek dat de reclame voor Google Bard een fout bevatte over de James Webb-ruimtetelescoop; de beurswaarde van Alphabet daalde die dag met ongeveer 100 miljard dollar (NPR, 9 februari 2023). Bing Chat: in een gesprek van twee uur met journalist Kevin Roose (The New York Times, 16 februari 2023) verklaarde de chatbot hem de liefde; een dag later beperkte Microsoft gesprekken tot vijf beurten per sessie. Zeg: "Als de ander lanceert, voelt vijf maanden extra testen als verliezen. Zo ontstaat een race naar beneden." Kolom 3: Partnership on AI (28 september 2016) is een voorbeeld van een samenwerkingsverband; het Allen Institute for AI (Ai2) publiceert sinds februari 2024 de OLMo-modellen met gewichten, trainingsdata en code; publieke en coöperatieve AI worstelen met geld, rekenkracht en talent (uit de les). Kies-eerst: kaarten (groen ja, rood nee, goud: alleen met steun). Vraag de twee vervolgvragen uit de les: "Moet de overheid rekenkracht geven aan non-profitonderzoek? En wie betaalt dat?" Overgang: "Een tweede strijdvraag: moeten modellen open zijn?"''', part=2)

D.frame('open-dicht', K('Kies eerst · het open-of-gesloten-debat') + H('Moeten krachtige AI-modellen openbaar zijn?') + R(
    C('Voor open', UL(['Toegang voor iedereen, niet alleen voor rijke bedrijven', 'Onafhankelijke onderzoekers kunnen het controleren', 'Concurrentie in plaats van monopolie', 'Sneller vernieuwen, ook in Suriname'], 26), label='Argumenten', accent=GREEN),
    C('Tegen open', UL(['Misbruik: dezelfde techniek kan schade doen', 'Je kunt het niet meer terughalen', 'Wie het best kan profiteren, zijn vaak de technisch sterksten, ook criminelen'], 26), label='Argumenten', accent=RED),
    C('Hoe het nu is', P('**Open gewichten:** Llama (Meta), DeepSeek-R1, gpt-oss (OpenAI, 2025).', 24) + P('**Gesloten:** de nieuwste modellen van OpenAI, Anthropic en Google.', 24) +
      P('Let op: “open gewichten” is nog geen open source. De trainingsdata blijven vaak geheim.', 22, MUTED), label='Landschap', accent=BLUE), gap=20) +
    kies('jullie partner kiest tussen een open model op een eigen server en een gesloten model in de cloud. Wat raden jullie aan, en waarom?', 26),
    '''[3 min · deel 2 · 0:31] Laat eerst kiezen (kaarten: groen open, rood gesloten, goud het hangt ervan af). Bespreek dan de twee kolommen. Feiten: Meta publiceert Llama met open gewichten (Llama 2, 18 juli 2023), onder een eigen licentie: bedrijven met meer dan 700 miljoen gebruikers per maand hebben toestemming nodig; daarom is "open source" omstreden. DeepSeek-R1 (20 januari 2025) kwam uit met open gewichten onder een MIT-licentie. OpenAI bracht op 5 augustus 2025 gpt-oss-120b en gpt-oss-20b uit onder Apache 2.0, de eerste open modellen sinds GPT-2. De Open Source Initiative publiceerde in oktober 2024 een definitie van open-source AI: daarbij horen ook informatie over de trainingsdata en de code. Koppeling met het ontwerp: een open model op een eigen server houdt gegevens binnen (privacy, zeker zonder privacywet), maar dan ben je zelf verantwoordelijk voor beveiliging en updates; een gesloten model in de cloud is makkelijker, maar gegevens gaan naar buiten en de leverancier kan het model veranderen. Dit hoort in de leverancierscheck (H6). Overgang: "Hoe kun je AI eigenlijk reguleren? Er zijn vier manieren."''', part=2)

model = lambda nr, t, wat, plus, min_, vb, col: (f'<div style="flex:1;background:{CARD};border:1px solid {LINE};border-top:8px solid {col};border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:9px">'
    f'<p style="font-size:22px;font-weight:700;color:{BLUE_T};text-transform:uppercase;letter-spacing:1px">Model {nr}</p><h3 style="font-size:31px;font-weight:700;color:{NAVY}">{e(t)}</h3>{P(wat, 22)}'
    f'{P("**+** " + plus, 21, GREEN)}{P("**−** " + min_, 21, RED)}<div style="background:{ICE};border-radius:10px;padding:10px 14px;margin-top:auto">{P(vb, 20, NAVY)}</div></div>')
D.frame('vier-modellen', K('Praatplaat · vier manieren om AI te reguleren') + H('Wie houdt toezicht, en hoe?') +
    f'<div style="display:flex;gap:16px">' +
    model(1, 'Zelfregulering', 'De sector maakt eigen normen en ethische commissies.', 'Snel, flexibel, veel kennis', 'De slager keurt zijn eigen vlees; weinig handhaving',
          '**Google, 2019:** externe ethische raad na ruim een week opgeheven.', RED) +
    model(2, 'Per sector', 'Bestaande toezichthouders nemen AI mee in hun eigen domein.', 'Kennis van het domein, snel', 'Versnipperd; gaten tussen sectoren',
          '**VS:** de FDA keurt medische AI. **Suriname:** de Centrale Bank houdt toezicht op banken.', GOLD) +
    model(3, 'Horizontaal', 'Eén AI-wet voor alle sectoren, met regels naar risico.', 'Volledig, duidelijke regels', 'Kan remmen; loopt achter de techniek aan',
          '**EU:** de AI-verordening, met risicoklassen (kaderclip C).', BLUE) +
    model(4, 'Adaptief', 'Testen in een proeftuin (sandbox) onder toezicht, en bijsturen.', 'Leert van de praktijk', 'Kost veel; grote bedrijven profiteren meer',
          '**EU:** elk land minstens één AI-proeftuin, na uitstel vanaf augustus 2027.', GREEN) + '</div>' +
    R(kies('welk model past nu het best bij Suriname, met weinig toezichthouders en nog geen AI-wet?', 26),
      f'<div style="flex:0 0 330px">{qrmini(URL_AIACT, "QR-code naar de AI-verordening op EUR-Lex", "AI-verordening (EU) 2024/1689", 100)}</div>', gap=20),
    '''[4 min · deel 2 · 0:34] Waarom reguleren? Vier redenen uit de les: bedrijven dragen niet de volle kosten van schade (externe effecten); gebruikers weten minder dan de maker (informatie-asymmetrie); een gebruiker kan niet onderhandelen met een platform (machtsongelijkheid); en concurrentie ondermijnt veiligheid (race naar beneden). Model 1: Google kondigde op 26 maart 2019 zijn Advanced Technology External Advisory Council (ATEAC) aan en hief die op 4 april 2019 weer op, na een petitie van duizenden medewerkers tegen een van de leden (Bloomberg, 4 april 2019). In juli 2023 deden zeven AI-bedrijven vrijwillige toezeggingen bij het Witte Huis. Model 2: in de VS beoordeelt de FDA medische apparatuur met AI; in Suriname bestaan sectorale toezichthouders (Centrale Bank voor banken en verzekeraars, TAS voor telecom), maar geen AI-toezichthouder. Model 3: de AI-verordening; zie kaderclip C. Model 4: AI-verordening art. 57: elke lidstaat zorgt voor minstens één regulatory sandbox; oorspronkelijk uiterlijk 2 augustus 2026, na de Digital Omnibus (Verordening (EU) 2026/1744, in werking 27 juli 2026) uiterlijk 2 augustus 2027 [controleer de geconsolideerde tekst]. De Raad van Europa en de OECD zijn geen toezichthouders. Kies-eerst: verwacht model 2 of een mix van 2 en 4; zeg: "Er is geen perfect model. Elk model heeft een blinde vlek, en daarom combineren landen ze." Overgang: "Drie grote spelers kiezen elk een andere weg."''', part=2)

blok = lambda land, lijn, punten, col, dark=False: (f'<div style="flex:1;background:{NAVY if dark else CARD};border:1px solid {NAVY if dark else LINE};border-top:8px solid {col};border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;gap:10px">'
    f'<h3 style="font-size:36px;font-weight:700;color:{ON_NAVY if dark else NAVY}">{e(land)}</h3><p style="font-size:24px;font-weight:700;color:{GOLD if dark else BLUE_T}">{e(lijn)}</p>'
    + ''.join(P(x, 22, ON_NAVY if dark else INK) for x in punten) + '</div>')
D.frame('drie-blokken', K('Mondiaal · drie wegen, en Suriname') + H('Innovatie eerst, voorzorg, of controle?') + R(
    blok('VS', 'Innovatie eerst, per sector', ['Federaal geen AI-wet.', 'Januari 2025: het decreet over veilige AI ingetrokken.', 'Juli 2025: AI Action Plan. December 2025: decreet tegen AI-wetten van staten.'], BLUE),
    blok('EU', 'Voorzorg, één wet', ['AI-verordening sinds augustus 2024, in fasen.', 'Verboden sinds februari 2025.', 'Hoog risico, zoals krediet en werving, na uitstel vanaf december 2027.'], GOLD),
    blok('China', 'Staatsgestuurd: stabiliteit en controle', ['Regels voor generatieve AI sinds augustus 2023.', 'Labelplicht voor AI-inhoud sinds september 2025.', 'Inhoud moet passen bij de waarden van de staat.'], RED),
    blok('Suriname', 'Nog aan het begin', ['Geen AI-wet en nog geen privacywet in werking.', 'Augustus 2026: UNESCO AI Readiness Assessment, basis voor een AI-strategie.', 'Oktober 2026, AI Summit: menselijk toezicht, privacy en rechtsbescherming centraal.'], GREEN, True), gap=18) +
    D.statement('Een Surinaams bedrijf dat een model uit de VS gebruikt, volgt de keuzes van de VS, of het wil of niet.', size=30),
    '''[3 min · deel 2 · 0:38] Zeg: "De VS kiest voor innovatie eerst, de EU voor voorzorg, China voor controle door de staat." VS: Executive Order 14110 (30 oktober 2023) werd op 20 januari 2025 ingetrokken door EO 14148; EO 14179 (23 januari 2025) vroeg om een actieplan; America's AI Action Plan verscheen op 23 juli 2025 (innovatie, infrastructuur, internationale diplomatie en veiligheid). EO 14365 (11 december 2025) zet een taskforce van het ministerie van Justitie in tegen AI-wetten van afzonderlijke staten. EU: AI-verordening in werking 1 augustus 2024; verboden praktijken sinds 2 februari 2025; hoog risico uit bijlage III na de Digital Omnibus vanaf 2 december 2027 (controleer vlak voor het college op EUR-Lex). China: Interim Measures for the Management of Generative AI Services van de Cyberspace Administration of China en zes andere diensten (in werking 15 augustus 2023); Measures for Labeling AI-Generated Synthetic Content (14 maart 2025, in werking 1 september 2025): zichtbare labels en labels in de metadata. Suriname: Dagblad Suriname, 27 oktober 2026 (AI Summit). Suriname: zie de tijdlijn. Vraag: "Jullie partner gebruikt een model van een Amerikaans bedrijf. Welke regels gelden er dan eigenlijk?" Verwacht: de gebruiksvoorwaarden van de leverancier, plus wat de partner zelf afspreekt; geen Surinaamse AI-regels. Zeg: "Daarom is jullie eigen beleidsregel (H7) zo belangrijk: zolang er geen wet is, is dat de regel." Overgang: "Ook met een wet blijven drie vragen lastig."''', part=2)

D.frame('handhaving', K('Handhaving · drie lastige vragen') + H('Uitleggen, aansprakelijkheid en vooraf testen') + R(
    C('Moet een bedrijf uitleggen hoe het systeem beslist?', P('**Ja:** verantwoording, bias opsporen, democratisch toezicht.', 23) + P('**Nee:** bedrijfsgeheimen, technisch soms onmogelijk, en wie het weet kan het systeem bespelen.', 23), label='1 · Uitleggen', accent=BLUE),
    C('Wie betaalt als AI schade doet?', P('De maker, de gebruiker, samen naar zeggenschap, of de maker altijd (risicoaansprakelijkheid)?', 23) +
      P('**EU, 2024:** de nieuwe productaansprakelijkheid geldt ook voor software, dus ook voor AI.', 23) + P('**Air Canada, 2024:** de organisatie is verantwoordelijk voor wat haar chatbot zegt.', 23), label='2 · Aansprakelijkheid', accent=GOLD),
    C('Kun je AI vooraf goedkeuren, zoals een medicijn?', P('Lastig: oneindig veel mogelijke invoer, de context bepaalt het risico, en gedrag verandert na livegang.', 23) +
      P('**Audits door derden:** onafhankelijk, maar wie controleert de controleur, en tegen welke norm?', 23), label='3 · Testen en audits', accent=RED), gap=20) +
    D.statement('Geen enkele test vooraf vangt alles. Daarom heb je na livegang monitoring en een stopknop nodig (H8).', size=30),
    '''[3 min · deel 2 · 0:41] Uit de les over reguleringsmodellen. Kolom 1: de AI-verordening kiest een middenweg: uitleg aan wie het raakt (art. 86, recht op uitleg bij hoog-risicobesluiten) en documentatie voor de toezichthouder, niet alles openbaar. Kolom 2: Richtlijn (EU) 2024/2853 over productaansprakelijkheid (lidstaten moeten hem uiterlijk 9 december 2026 in hun wet hebben) noemt software, ook AI, uitdrukkelijk een product; de ontwikkelaar geldt als fabrikant, ook voor fouten door updates. Het voorstel voor een aparte AI-aansprakelijkheidsrichtlijn kondigde de Europese Commissie op 11 februari 2025 aan in te trekken ("geen akkoord in zicht"); de formele intrekking volgde in oktober 2025. Moffatt v. Air Canada, 2024 BCCRT 149 (14 februari 2024), ken je uit college 2. De docent in de les koos voor aansprakelijkheid van de ontwikkelaar ("liever trager en veilig"); vraag de zaal: "Wie zou bij jullie oplossing moeten betalen als het misgaat: jullie partner of de leverancier van het model?" Kolom 3: een vergelijking met de FDA loopt mank, omdat een model geen vaste werking heeft. Overgang: "En wie regelt het tussen landen?"''', part=2)

D.frame('mondiaal-democratie', K('Praatplaat · twee problemen, en wat er wordt voorgesteld') + H('AI is mondiaal, het bestuur is nationaal en ver weg') + R(
    f'<div style="flex:1;display:flex;flex-direction:column;gap:14px">' +
    spanning('Probleem 1 · het internationale probleem', 'Bedrijven verhuizen naar lichtere regels, landen concurreren om investeringen, de VS en China werken weinig samen.',
             'Nu: vooral niet-bindend (OECD, UNESCO, VN-dialoog, AI-topen van Bletchley 2023 tot New Delhi 2026). Bindend: alleen het verdrag van de Raad van Europa.', RED) +
    spanning('Voorstellen', 'Een AI-agentschap zoals het IAEA voor kernenergie: maar wie heeft de macht? Een verdrag met minimumnormen: maar hoe controleer je het?', '', GREEN) + '</div>',
    f'<div style="flex:1;display:flex;flex-direction:column;gap:14px">' +
    spanning('Probleem 2 · het democratisch tekort', 'AI is complex, dus ingenieurs, bestuurders en toezichthouders beslissen. Wie het raakt, zit zelden aan tafel.',
             'Eén land of bedrijf beslist voor miljarden gebruikers.', RED) +
    spanning('Voorstellen', 'Burgerpanels: gelote burgers krijgen uitleg en geven advies (België, 2024: 60 burgers). Inspraak vóór livegang. Gebruikersraden en werknemers met echte invloed.', '', GREEN) + '</div>', gap=22) +
    kies('wie moet bepalen hoe AI wordt gemaakt en ingezet: ingenieurs, bedrijven, overheden of burgers? En waarom?', 26),
    '''[4 min · deel 2 · 0:44] Zeg: "AI wordt door miljarden mensen gebruikt, maar de regels zijn nationaal. Dat is het internationale probleem. En wie het raakt, praat zelden mee: dat is het democratisch tekort." Feiten: Bletchley Park (1–2 november 2023; 28 landen en de EU, ook de VS en China), Seoul (21–22 mei 2024; 16 bedrijven deden veiligheidstoezeggingen), AI Action Summit in Parijs (10–11 februari 2025; ongeveer 60 landen tekenden, de VS en het VK niet), AI Impact Summit in New Delhi (februari 2026; niet-bindende verklaring, gesteund door 88 landen en organisaties). VN-resolutie A/RES/79/325 (26 augustus 2025, zonder stemming aangenomen): een Independent International Scientific Panel on AI (40 experts, jaarlijks rapport) en een Global Dialogue on AI Governance; eerder het rapport Governing AI for Humanity (19 september 2024). Het IAEA-idee: het International Atomic Energy Agency (1957) stelt normen en inspecteert; bij AI is de vraag wie zo'n agentschap bestuurt. Burgerpanel: tijdens het Belgische EU-voorzitterschap gaven 60 gelote burgers (uit 16.200 uitnodigingen) in drie weekenden (februari tot april 2024) hun visie op AI (diplomatie.belgium.be). Taiwan hield vanaf 2023 Alignment Assemblies; Anthropic liet in 2023 ongeveer 1.000 Amerikanen meeschrijven aan de regels van een model (Collective Constitutional AI). Kies-eerst: laat iedereen één vinger opsteken (1 ingenieurs, 2 bedrijven, 3 overheden, 4 burgers) en vraag twee mensen "waarom". Dit is de eerste van de vier slotvragen uit de les; de andere drie staan op de volgende dia en in kennispakket 2. Koppeling: in jullie eigen ontwerp is de vraag kleiner: wie van de getroffenen praat mee (K2, en de bezwaarroute in H7)? Overgang: "Twee stellingen uit de les."''', part=2)

uitdeles = lambda nr, t, bron: (f'<div style="display:flex;gap:26px;align-items:center;border-bottom:1px solid #33507F;padding:14px 0">'
    f'<p style="font-size:56px;font-weight:700;line-height:1;color:{GOLD};flex:none;width:56px">{nr}</p>'
    f'<div style="flex:1;display:flex;flex-direction:column;gap:4px"><p style="font-size:36px;line-height:1.22;font-weight:700;color:{ON_NAVY}">“{e(t)}”</p>{P(bron, 22, ON_NAVY_MUTED)}</div></div>')
stemkaarten = (f'<div style="display:flex;gap:16px;align-items:center">{P("Kaart omhoog:", 26, ON_NAVY_MUTED, 700)}'
    + ''.join(f'<p style="font-size:26px;font-weight:700;color:{fc};background:{bg};border-radius:999px;padding:6px 22px">{t}</p>' for t, bg, fc in [('groen = eens', GREEN, '#FFFFFF'), ('goud = twijfel', GOLD, NAVY), ('rood = oneens', RED, '#FFFFFF')]) + '</div>')
slotvraag = lambda t: f'<div style="background:#0B2A6B;border-left:8px solid {GOLD};border-radius:12px;padding:20px 30px">{P(t, 28, ON_NAVY)}</div>'

D.frame('stellingen-macht', K('Stellingen uit de les · kies eerst', dark=True) + H('Eens of oneens?', dark=True) +
    f'<div style="display:flex;flex-direction:column">' +
    uitdeles(1, 'Liever te veel regels die nuttige AI vertragen, dan te weinig regels die schadelijke AI doorlaten.', 'Uit de les over de grote governancedebatten') +
    uitdeles(2, 'AI-bedrijven zijn te machtig geworden: ze moeten veel strenger worden gereguleerd.', 'Uit de les over macht van bedrijven') + '</div>' +
    slotvraag('**Om mee te nemen:** hoe zeker moet je zijn van een risico voordat je gaat reguleren? En kunnen mensen zonder technische kennis zinvol meebeslissen?') + stemkaarten,
    '''[2 min · deel 2 · 0:48] Werkvorm: per stelling 10 seconden denken, tegelijk de kaart omhoog, één argument van de kleinste groep. Verwacht bij 1: de EU-kant (voorzorg, een fout-positief: nuttige AI te streng geregeld) tegen de VS-kant (innovatie eerst, een fout-negatief: schadelijke AI te laat geregeld). Vraag: "Welke fout is erger, en voor wie?" Koppel aan college 1 (welke fout van het model is erger?). Bij 2: vraag door met de opties uit de les: opsplitsen, nationaliseren, streng reguleren of met rust laten, en volgens welk criterium? De twee vragen om mee te nemen zijn de andere slotvragen uit de les; ze staan als oefenstellingen in kennispakket 2. Ook uit de les, als reserve: "Maakt het afschermen van AI-onderzoek om nationale veiligheid ons veiliger of juist niet?" (exportbeperkingen op geavanceerde AI-chips van de VS naar China sinds 7 oktober 2022, aangescherpt in 2023 en 2024). Overgang: "Van wie de regels maakt, naar waar het het zwaarst weegt."''', dark=True, part=2)

# ============ Deel 3. AI in domeinen met hoog risico ============
trede = lambda t, ctx, niveau, col, w: (f'<div style="display:flex;align-items:center;gap:16px">'
    f'<div style="width:{w}px;flex:none;background:{col};border-radius:10px;padding:12px 18px"><p style="font-size:24px;font-weight:700;color:{"#FFFFFF" if col != GOLD else NAVY}">{e(niveau)}</p></div>'
    f'<div style="flex:1">{P("**" + t + "** " + ctx, 23)}</div></div>')
D.frame('context', K('Praatplaat · zelfde techniek, ander risico') + H('Het risico zit in de context, niet in de techniek') + R(
    f'<div style="flex:1.25;display:flex;flex-direction:column;gap:12px">' +
    P('**Gezichtsherkenning**', 27, NAVY) +
    trede('Je telefoon ontgrendelen.', 'Een fout is vervelend, en je hebt je pincode.', 'Laag', GREEN, 160) +
    trede('Camera’s in de openbare ruimte.', 'Safe City in Paramaribo: wie wordt gevolgd, wie ten onrechte herkend?', 'Middel', GOLD, 220) +
    trede('Instappen in een vliegtuig.', 'Een fout kost je je reis, of erger.', 'Hoog', '#C26A1E', 280) +
    trede('Een doelwit kiezen bij een militaire aanval.', 'Een fout kost een leven.', 'Extreem', RED, 340) +
    P('**Aanbevelen:** een film voor vanavond, of een medische behandeling. Zelfde techniek.', 23, MUTED) + '</div>',
    f'<div style="flex:1;background:{NAVY};border-radius:14px;padding:24px 28px;display:flex;flex-direction:column;gap:10px">'
    f'<p style="font-size:24px;font-weight:700;color:{GOLD};text-transform:uppercase;letter-spacing:1px">Wat het risico verhoogt</p>' +
    UL(['De schade is niet terug te draaien', 'Het raakt veel mensen tegelijk', 'Niemand kan zien hoe het beslist', 'Geen mens kijkt mee', 'Wie het raakt, heeft weinig macht', 'Het systeem handelt zelf (agent)'], 24, ON_NAVY) +
    P('**Vier vragen:** wie profiteert, wie kan schade lijden, wat als het misgaat, en wie draagt dan het risico?', 23, ON_NAVY_MUTED) + '</div>', gap=24) +
    R(D.statement('Of AI aanvaardbaar is, hangt af van de impact, de context en wat er op het spel staat.', size=31),
      f'<div style="flex:0 0 360px">{qrmini(URL_SAFECITY, "QR-code naar het artikel van Waterkant over Safe City", "Waterkant, 5 juli 2026: Safe City", 110)}</div>', gap=24),
    '''[3 min · deel 3 · 0:50] Zeg: "Dezelfde techniek kan onschuldig zijn of levensgevaarlijk. Het verschil zit in de context." Loop de ladder langs (uit de les over contextafhankelijk risico). Safe City: ken je uit college 1 (camera's met gezichtsherkenning volgens de minister). De zes factoren rechts zijn hetzelfde als de AI-verordening doet met risicoklassen (kaderclip C): hoog risico zit bij toepassingen in bijlage III, zoals krediet, werving, onderwijs, politie en migratie, niet bij een techniek. Factor 6 is nieuw ten opzichte van de les: veel groepen bouwen in A-AI2 een agent (n8n, Copilot Studio). Als die zelf mailt, boekt of een dossier aanpast, wordt een fout antwoord een foute handeling; dan heb je zo weinig rechten als nodig, een mens bij elke handeling die niet terug te draaien is, en een stopknop met een eigenaar (kaderclip D). Vraag: "Hoe hoog staat jullie oplossing op de ladder, en welke factoren gelden?" Neem twee groepen. Overgang: "Drie domeinen waar het risico hoog is. Eerst de zorg."''', part=3)

D.frame('zorg', K('Domein 1 · zorg') + H('Als een fout je gezondheid kost') + G([
    spanning('Nauwkeurig, maar niet voor iedereen', 'Veel medische data bevatten te weinig vrouwen, mensen van kleur en mensen met weinig geld.',
             'VS, 2019: een veelgebruikt algoritme mat zorgbehoefte aan zorgkosten. Zwarte patiënten kregen daardoor minder vaak extra zorg.', RED),
    spanning('Wie is verantwoordelijk?', 'De arts, het ziekenhuis, de leverancier of de toezichthouder? Bij een verkeerde diagnose wijst iedereen naar een ander.',
             'Zelfde keten als in college 2: verantwoordelijkheid verdampt.', GOLD),
    spanning('Uitleg of prestaties?', 'De beste modellen zijn vaak het minst uitlegbaar. Een arts moet kunnen zeggen waarom.',
             'VS, 2021: een sepsismodel in honderden ziekenhuizen miste in een onafhankelijke test twee derde van de gevallen.', BLUE),
    spanning('Toestemming voor data', 'Wie traint, heeft duizenden patiëntdossiers nodig. Hebben patiënten daar ja op gezegd?',
             'Suriname, 2026: AZP en RGD stappen over op het digitale patiëntdossier. Mag dat later een model trainen? Er is nog geen privacywet.', GREEN)], 2, 16) +
    R(kies('een AI-systeem vindt 10% meer kanker, maar werkt 15% slechter voor één minderheidsgroep. Inzetten?', 26),
      f'<div style="flex:0 0 330px">{qrmini(URL_OBER, "QR-code naar Obermeyer e.a. in Science", "Obermeyer e.a., Science, 2019", 100)}</div>', gap=20),
    '''[4 min · deel 3 · 0:53] Uit de les over AI in de zorg. Bronnen: Obermeyer e.a., Dissecting racial bias in an algorithm used to manage the health of populations, Science (25 oktober 2019): het algoritme gebruikte zorgkosten als maat voor zorgbehoefte; omdat er aan zwarte patiënten minder werd uitgegeven, leken ze gezonder dan ze waren. Bij gelijke risicoscore waren zwarte patiënten zieker; zonder die vertekening zou het aandeel zwarte patiënten in het extra-zorgprogramma stijgen van 17,7% naar 46,5%. Dit is de proxy uit college 2. Wong e.a., JAMA Internal Medicine (juni 2021): het Epic Sepsis Model haalde in een externe validatie een AUC van 0,63 en miste 67% van de patiënten met sepsis, terwijl het veel valse alarmen gaf. Toestemming: in 2017 oordeelde de Britse toezichthouder ICO dat het Royal Free-ziekenhuis de gegevens van ongeveer 1,6 miljoen patiënten niet rechtmatig had gedeeld met Google DeepMind. Suriname: het AZP startte op 25 juni 2026 een investeringsprogramma van SRD 635 miljoen, met elektronische patiëntdossiers (gov.sr); de RGD gebruikt een EPD op basis van GNU Health; het doel is "één patiënt, één dossier" (Suriname Herald, 24 oktober 2026). Een AI-toepassing in de Surinaamse zorg is niet gedocumenteerd; de vraag op de dia is dus vooruitkijkend. PAHO besprak op 26 november 2026 met Suriname AI in de zorg en datagovernance. Kies-eerst: de slotvraag uit de les; kaarten groen ja, rood nee, goud onder voorwaarden. Verwacht goud, met voorwaarden: de groep apart volgen, een arts die meekijkt bij die groep, en betere data verzamelen. Koppel aan Suribank in college 1: gemiddeld beter, maar niet voor iedereen. Overgang: "Domein 2: als een fout je vrijheid kost."''', part=3)

D.frame('justitie', K('Domein 2 · politie en rechtspraak') + H('Als een fout je vrijheid kost') + R(
    f'<div style="flex:1.2;display:flex;flex-direction:column;gap:12px">' +
    spanning('Bias uit het verleden, versterkt', 'Een model leert van oude politiecijfers. Meer patrouilles in een wijk geven meer registraties, en dus nog meer patrouilles: een feedbacklus.',
             'Los Angeles stopte in 2020 met het voorspellingsprogramma PredPol. Onderzoek in 2023: in een Amerikaanse stad klopte minder dan een half procent van de voorspellingen.', RED) +
    spanning('Uitleg en een eerlijk proces', 'Wie geen borgtocht krijgt door een risicoscore, moet die kunnen aanvechten. Bij een black box kan dat niet.',
             'Loomis en COMPAS (2016), uit college 1.', GOLD) +
    spanning('Gezichtsherkenning', 'Meer fouten bij mensen met een donkere huid. Een fout betekent hier een onterechte arrestatie.',
             'Robert Williams, Detroit (2020), uit college 1.', BLUE) + '</div>',
    f'<div style="flex:1;display:flex;flex-direction:column;gap:14px">' +
    f'<div style="background:{NAVY};border-radius:14px;padding:22px 26px;display:flex;flex-direction:column;gap:10px">{P("**De regel in de EU**", 26, GOLD)}' +
    P('Sinds februari 2025 is het verboden om te voorspellen of iemand een strafbaar feit pleegt, alleen op basis van een profiel of persoonlijkheid.', 24, ON_NAVY) +
    P('Andere toepassingen bij politie en justitie zijn hoog risico.', 23, ON_NAVY_MUTED) + '</div>' +
    f'<div style="background:{ICE};border-radius:14px;padding:20px 24px">{P("**Suriname:** de nieuwe camera’s van Safe City herkennen volgens minister Monorath kentekens, voertuigen en gezichten. Welke regels gelden voor die beelden?", 24, NAVY)}</div>' +
    kies('moet voorspellend politiewerk helemaal verboden worden, of gereguleerd en verbeterd?', 25) +
    qrmini(URL_MARKUP, 'QR-code naar het onderzoek van The Markup over PredPol', 'The Markup, 2 oktober 2023', 100) + '</div>', gap=22),
    '''[4 min · deel 3 · 0:57] Uit de les over AI in strafrecht en politie. Feedbacklus: dit is de algoritmische versterking van bias (ook clip 6). PredPol: de LAPD stopte in april 2020 met het programma (officieel om budgetredenen, na jaren kritiek); het bedrijf heette later Geolitica. Het bedrijf heette vanaf 2021 Geolitica en stopte eind 2023. The Markup (2 oktober 2023) analyseerde 23.631 voorspellingen voor Plainfield (New Jersey, 2018): minder dan een half procent kwam uit. AI-verordening art. 5 lid 1 onder d: verbod op risicobeoordelingen die voorspellen of iemand een strafbaar feit pleegt, uitsluitend op basis van profilering of persoonlijkheidskenmerken; van toepassing sinds 2 februari 2025. Bijlage III punt 6 en 7: rechtshandhaving en migratie zijn hoog risico. Kies-eerst: de slotvraag uit de les. Verwacht: verdeeld; vóór verbod: feedbacklus en de mensen die het raakt hebben weinig macht; vóór reguleren: politie moet keuzes maken, en een mens zonder model heeft ook vooroordelen. Vraag door: "Wat zou de regel minimaal moeten zijn?" (geen individuele voorspellingen, onafhankelijke audit, openbaar maken waar het wordt gebruikt). Safe City: Suriname Herald, 27 februari 2026 (Safe City 3 landelijk uitgerold, met kentekenherkenning); Waterkant, 5 juli 2026 (minister van Justitie en Politie Harish Monorath: kenteken-, voertuig- en gezichtsherkenning, nog niet volledig benut); volgens Keynews gefinancierd met een Chinese gift van 15 miljoen dollar. Een openbaar juridisch kader of toezicht op het gebruik van gezichtsherkenning hebben we niet gevonden; zeg dat als vraag, niet als vaststelling. Overgang: "Domein 3 gebruiken jullie allemaal: sociale media."''', part=3)

D.frame('sociale-media', K('Domein 3 · sociale media') + H('Als een fout een samenleving raakt') + G([
    spanning('Sturen op betrokkenheid', 'De tijdlijn toont wat de meeste reacties oplevert. Boze, polariserende berichten winnen.',
             'Myanmar, 2017: haat tegen de Rohingya verspreidde zich via Facebook. De VN-onderzoekers noemden de rol van sociale media “bepalend”.', RED),
    spanning('Deepfakes en vertrouwen', 'Als alles nep kan zijn, wat geloof je dan nog? Ook wat echt is, kan als nep worden weggezet.',
             'Suriname, april 2025: Ingrid Bouterse doet aangifte om een AI-video met haar nagemaakte stem, zes weken voor de verkiezingen.', GOLD),
    spanning('Moderatie: één regel voor de hele wereld?', 'Vrijheid van meningsuiting, schade voorkomen, culturele verschillen, neutraliteit. Er is zelden een neutrale keuze.',
             'Suriname, 2024: de regering schrijft Meta aan over massale meldaanvallen op Facebookpagina’s van mediahuizen.', BLUE),
    spanning('Mentale gezondheid', 'Chatbots en tijdlijnen die zijn ontworpen om je vast te houden.',
             'VS, 2024: een moeder klaagt Character.AI aan na de dood van haar zoon van 14. In 2026 schikken de bedrijven.', BLUE_T)], 2, 16) +
    R(kies('moet AI-moderatie wereldwijd hetzelfde zijn, of per land en cultuur verschillen?', 26),
      f'<div style="flex:0 0 330px">{qrmini(URL_AMNESTY, "QR-code naar het rapport The Social Atrocity van Amnesty International", "Amnesty, 29 september 2022", 100)}</div>', gap=20),
    '''[4 min · deel 3 · 1:01] Uit de les over AI in sociale media. Koppeling: in college 2 zag je de wijziging van Facebook in 2018 (alignment en Goodhart); nu het gevolg op de schaal van een land. Myanmar: Marzuki Darusman, voorzitter van de Fact-Finding Mission van de VN, zei op 12 maart 2018 dat sociale media een "determining role" speelden ("social media is Facebook"); het eindrapport (A/HRC/39/64, september 2018) noemde de rol van Facebook "significant". Amnesty International, The Social Atrocity (29 september 2022): de algoritmes van Meta versterkten de haat, en Meta moet herstel bieden. Bij het sturen op betrokkenheid: volgens de Washington Post (26 oktober 2021) telde Facebook vanaf 2017 een emoji-reactie, ook "boos", vijf keer zwaarder dan een like. Suriname: Suriname Herald, 10 april 2025 (aangifte Ingrid Bouterse); het Onafhankelijk Kiesbureau uitte op 8 mei 2025 zorg over desinformatie en seksistische aanvallen op vrouwelijke kandidaten (Dagblad Suriname); deepfake van president Simons, 19 februari 2026 (college 2). Meldaanvallen: De West, 19 september 2024. Op 17 februari 2023 werden Facebook, WhatsApp en Instagram tijdens protesten beperkt (NetBlocks): ook dat is een moderatiekeuze, van een overheid. Of moderatiemodellen Sranantongo of Sarnami goed aankunnen, is niet onderzocht: een goede vraag voor de zaal. Character.AI: Megan Garcia klaagde in oktober 2024 in Florida aan na de zelfdoding van haar zoon Sewell Setzer (14); in mei 2025 wees de rechter het beroep op vrijheid van meningsuiting voorlopig af; in januari 2026 schikten Character.AI en Google deze en vier andere zaken (Fortune, 8 januari 2026); sinds oktober 2025 mogen minderjarigen geen open gesprekken meer voeren. Wees voorzichtig met dit voorbeeld: noem geen details, en wijs op hulp (vul vooraf de Surinaamse hulplijn in: [hulplijn]). Kies-eerst: verwacht een mix: wereldwijde ondergrens (geweld, kinderporno), lokale invulling (taal, cultuur). Overgang: "Wat betekent dit voor jullie ontwerp?"''', part=3)

D.frame('ontwerp-check', D.werkblok('5 min', 'Groep') + H('Wat betekent dit voor jullie ontwerp?') +
    UL(['**Context:** hoe hoog staat jullie oplossing op de ladder? Welke van de zes factoren gelden?', '**Regels:** wie bepaalt de regels voor jullie oplossing: de leverancier, een wet of toezichthouder, of alleen jullie eigen beleidsregel?',
        '**Ontwerp:** schrijf één eis of maatregel erbij met een eigenaar, in H6 of H7, en in de verwerkingslijst met als bron “college 3”.'], 29, ordered=True) +
    D.klaar('één nieuwe eis of maatregel met eigenaar, in het werkboek en in de verwerkingslijst.', 28),
    '''[5 min · deel 3 · 1:05] Loop rond. Docentvraag: "Welke factor maakt jullie risico het hoogst?" en "Als jullie leverancier morgen de voorwaarden verandert, wat dan?" Groepen met een agent: "Welke handeling is niet terug te draaien, en wie keurt die goed?" Groepen die alles al dekken: laat ze hun vraag aan het panel scherp maken (dia 8 van hun presentatie). Overgang: pauze; daarna de Design Review.''', part=3)

D.frame('pauze', f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px"><h1 style="font-size:160px;font-weight:700;line-height:1;color:{ON_NAVY};text-transform:uppercase">Pauze</h1>{P("10 minuten · daarna de Design Review, om [__:__]", 44, GOLD, 700)}</div>',
    '''[10 min · pauze · 1:10] Vul de tijd in. Zet de laptop voor de eerste groep klaar; deel de feedbackkaarten uit.''', dark=True)

# ============ Deel 3. Design Review ============
D.frame('dr-opzet', K('Design Review · zo werkt het') + H('Houdt jullie ontwerp stand?') + R(
    C('8 minuten', 'Presentatie, hoogstens 8 dia’s. Iedereen in de groep is aan het woord.', label='Groep', accent=BLUE),
    C('3 minuten', 'Vragen van het panel, en één vraag uit de zaal.', label='Panel', accent=GOLD),
    C('Na afloop', 'Het panel scoort vier vragen van 0 tot 3 en geeft drie verbeterpunten.', label='Feedback', accent=GREEN)) +
    D.table(['De vier reviewvragen', 'Waar het panel naar kijkt'],
            [['Is elk groot risico gekoppeld aan een maatregel?', 'Van risico naar eis naar maatregel; voorkomen, opsporen, herstellen; proportioneel'],
             ['Kan een mens echt ingrijpen?', 'Informatie, tijd, kennis, bevoegdheid, cultuur en registratie'],
             ['Kan een getroffene bezwaar maken?', 'Bekend, laagdrempelig, snel; de verklaring klopt met het ontwerp'],
             ['Heeft elke maatregel een eigenaar?', 'Precies één A; wie mag stoppen; de leverancier geregeld']], 25, ['42%', '58%']),
    '''[2 min · deel 4 · 1:20] Zeg: "De Design Review telt niet mee voor het cijfer. Het is de generale repetitie voor Assessment 2: wat het panel vandaag vraagt, vraagt de rubric op 11 maart." Het panel heeft de concepten van dinsdag 23 februari gelezen. Bewaak de tijd streng: 8 minuten presentatie, 3 minuten vragen. Bij meer dan zes groepen: twee panels in twee lokalen, of de vragen per groep inkorten tot 2 minuten. De scores en verbeterpunten gaan dezelfde dag als bericht naar de groep. Overgang: "Ook als je luistert, werk je."''', part=4)

D.frame('dr-luisteren', K('Design Review · als je luistert') + H('Luister als een panel') + R(
    C('Per groep', UL(['Eén ding dat sterk is, en waarom.', 'Eén vraag die het panel niet stelde.'], 28), label='Op je feedbackkaart'),
    C('Voor jezelf', UL(['Welke vraag aan een andere groep past ook op jullie ontwerp?', 'Schrijf hem meteen in jullie verwerkingslijst.'], 28), label='Voor je eigen groep', accent=GOLD)) +
    D.statement('Je leert vaak het meest van de vragen aan een andere groep.', size=38),
    '''[1 min · deel 4 · 1:22] Deel de feedbackkaarten uit (A6, of via een formulier op MyCampus). Na elke presentatie geven twee groepen hun kaart af aan de presenterende groep. Overgang: de eerste groep.''', part=4)

D.frame('dr-volgorde', K('Design Review · 66 minuten') + H('Volgorde van presenteren') + D.table(
    ['Tijd', 'Groep', 'Casus', 'Feedbackkaart van'],
    [['1:23', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]'], ['1:34', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]'],
     ['1:45', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]'], ['1:56', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]'],
     ['2:07', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]'], ['2:18', '[Groep]', '[oplossing, partner]', '[Groep] en [Groep]']], 27, ['12%', '22%', '36%', '30%']) +
    P('Elke groep: 8 minuten presenteren, 3 minuten vragen. Dia 8 is jullie eigen open vraag aan het panel.', 28, MUTED),
    '''[66 min · deel 4 · 1:23] Vul de volgorde in zoals op MyCampus (uiterlijk woensdag 24 februari gepubliceerd). Laat deze dia staan tussen de presentaties. Paneltips: begin elke vraagronde met de dia 8-vraag van de groep; vraag naar één risico door de hele keten; vraag "wat kost dit, en wie betaalt het?" en "wie mag stoppen?". Noteer per groep de vier scores (0 tot 3) en drie verbeterpunten. Sluit na de laatste groep (rond 2:29) in één minuut af met de twee of drie patronen die je bij alle groepen zag. Bij meer dan zes groepen: zie dr-opzet.''', part=4)

# ============ Deel 5. Professioneel handelen ============
ballon = lambda t: f'<div style="background:{CARD};border:2px solid {RED};border-radius:22px 22px 22px 4px;padding:14px 22px"><p style="font-size:27px;font-weight:700;color:{NAVY}">“{e(t)}”</p></div>'
druk = lambda t, s: f'<div style="background:{ICE};border-radius:12px;padding:14px 20px">{P("**" + t + "** " + s, 23, NAVY)}</div>'
D.frame('prof-waarom', K('Praatplaat · waarom het misgaat') + H('Zelden kwade wil, vaak druk') + R(
    f'<div style="flex:1;display:flex;flex-direction:column;gap:12px">{P("**Wat je op het werk hoort**", 26, NAVY)}' +
    ballon('Dat lossen we later wel op.') + ballon('Het is niet verboden.') + ballon('We moeten de deadline halen.') + ballon('De concurrent doet het ook.') + '</div>',
    f'<div style="flex:1;display:flex;flex-direction:column;gap:12px">{P("**De druk erachter**", 26, NAVY)}' +
    druk('Tijdsdruk:', 'het moet vrijdag af.') + druk('Prikkels:', 'de bonus hangt aan groei en snelheid.') + druk('Vage verantwoordelijkheid:', 'als niemand eigenaar is, voelt niemand zich verantwoordelijk.') + druk('Groepsdenken:', 'iedereen doet het, dus het zal wel mogen.') + '</div>',
    f'<div style="flex:1;background:{NAVY};border-radius:14px;padding:22px 26px;display:flex;flex-direction:column;gap:10px">'
    f'<p style="font-size:23px;font-weight:700;color:{GOLD};text-transform:uppercase;letter-spacing:1px">Typische AI-dilemma’s</p>' +
    UL(['Een model met bekende bias toch uitrollen', 'Eerlijkheidscijfers niet laten zien', 'Lanceren zonder genoeg testen', 'Data van twijfelachtige herkomst', 'De AI-melding weghalen'], 23, ON_NAVY) + '</div>', gap=22) +
    D.statement('Hoor je zo’n zin, dan wordt er een ethische keuze gemaakt, zonder dat iemand het zo noemt.', size=31),
    '''[3 min · deel 5 · 2:30] Zeg: "Na de Design Review het laatste stuk: jij, als professional. Ethische fouten komen zelden door slechte mensen. Ze komen door druk." Uit de les over ethische dilemma's op het werk. De docent in de les herkende "we fixen het later" uit zijn tijd als IT-engineer: het tijdelijke werd blijvend. Een bekend voorbeeld van druk buiten AI: Volkswagen (2015). Software in dieselauto's herkende de uitstoottest en reed alleen dan schoon; op de weg tot 40 keer boven de norm; wereldwijd ongeveer 11 miljoen auto's (EPA, 18 september 2015). De topman van VW in de VS wees in het Congres naar een paar engineers: verantwoordelijkheid die verdampt. Vraag: "Welke van de vier zinnen heb je zelf al gehoord, bij een stage of bijbaan?" Neem twee antwoorden. Overgang: "Hoe neem je dan toch een goed besluit, onder druk?"''', part=5)

stap6 = lambda n, t, s: (f'<div style="flex:1;background:{CARD};border:1px solid {LINE};border-top:6px solid {BLUE};border-radius:12px;padding:20px 18px;display:flex;flex-direction:column;gap:8px">'
                         f'<p style="font-size:26px;font-weight:700;color:{BLUE_T}">{n}</p><h3 style="font-size:28px;font-weight:700;color:{NAVY}">{e(t)}</h3>{P(s, 22)}</div>')
D.frame('besluit', K('Een ethisch besluit in zes stappen') + H('Herhaalbaar en gestructureerd, niet op gevoel') +
    f'<div style="display:flex;gap:12px">{stap6("1", "Het probleem", "Wat bouwen we, wat kan er misgaan, en voor wie? Zonder vage taal.")}{stap6("2", "Betrokkenen", "Ook wie het niet gebruikt, maar het wel raakt. Blinde vlekken zitten hier.")}'
    f'{stap6("3", "Meer lenzen", "Gevolgen, plichten, rechtvaardigheid, deugd, zorg. Botsen ze? Daar zit de spanning.")}{stap6("4", "Ernst", "Is de schade terug te draaien? Eenmalig of systematisch? Groeit ze mee?")}'
    f'{stap6("5", "Wet en regels", "De wet is de ondergrens, niet de lat. Wat geldt nu, wat komt eraan?")}{stap6("6", "Besluit en vastleggen", "Wat kies je, welke maatregel, wie keurde het goed?")}</div>' +
    D.statement('Vastleggen beschermt de organisatie, en jou. Dit is je dilemma-canvas, in het klein.', size=33),
    '''[3 min · deel 5 · 2:33] Uit de les over ethische besluitvorming. Zeg: "Je kent dit van het dilemma-canvas (K5). In de praktijk heb je geen week. Dan helpt het om deze zes stappen in je hoofd te hebben." Stap 3 is volgens de les de belangrijkste: iedereen heeft een standaardlens; kijk bewust door de andere. Stap 4: omkeerbaar, eenmalig en klein is soms aanvaardbaar; onomkeerbaar, systematisch en schaalbaar is hoog risico (zelfde factoren als de context-praatplaat). Stap 6: documenteer welk risico je zag, welke maatregel er kwam en wie tekende. Vergelijkbaar: Markkula Center for Applied Ethics, A Framework for Ethical Decision Making; ACM Code of Ethics (2018), 2.5: grondige evaluatie van systemen en hun risico's. Vraag: "Welke stap wordt in de praktijk het vaakst overgeslagen?" Verwacht: 2 en 4. Overgang: "En als je besluit dat het niet deugt, maar je baas wil door?"''', part=5)

ladder = lambda n, t, s, col: (f'<div style="display:flex;border:1px solid {LINE};border-radius:12px;overflow:hidden">'
    f'<p style="width:80px;flex:none;background:{col};color:#FFFFFF;font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</p>'
    f'<div style="flex:1;background:{CARD};padding:12px 22px"><p style="font-size:26px;font-weight:700;color:{NAVY}">{e(t)}</p>{P(s, 22)}</div></div>')
D.frame('aankaarten', K('Iets aankaarten · strategisch, niet emotioneel') + H('Hoe kaart je het aan, en bij wie?') + R(
    C('Zo maak je je punt', UL(['Vraag door, schriftelijk. Neem niets aan.', '**Maak het een bedrijfsrisico:** reputatie, boetes, klanten die weggaan.', 'Leg je bezwaar vast.', 'Escaleer stap voor stap, en formeel.', 'Blijf zakelijk.'], 25), label='Strategie', accent=GOLD),
    f'<div style="flex:1.15;display:flex;flex-direction:column;gap:10px">' +
    ladder('1', 'Je leidinggevende', 'Begin dichtbij, met bewijs. Vaak is het een vergissing.', BLUE) +
    ladder('2', 'Integriteit of compliance', 'Een meldpunt, de compliance officer, een vertrouwenspersoon.', BLUE_T) +
    ladder('3', 'Juridische afdeling', 'Als het om wetgeving gaat, of als niemand reageert.', NAVY) +
    ladder('4', 'Buiten de organisatie', 'Toezichthouder of pers. Hoger risico; alleen als binnen niets werkt en de schade groot is.', RED) + '</div>', gap=22) +
    kies('na livegang informeert jullie chatbot klanten verkeerd over vergoedingen. Wat zeg je, en tegen wie?', 26),
    '''[3 min · deel 5 · 2:36] Uit de les over dilemma's op het werk. De docent in de les noemde "maak het een bedrijfsrisico" het allerbelangrijkste: als cybersecuritymanager merkte hij dat bestuurders niet om zijn zorg gaven, wel om omzet, kosten en boetes. Bespreek de spanning: werkt dat, en verlies je zo niet de ethiek uit het oog? (Dat is stelling 1 straks.) Ga niet over het hoofd van je leidinggevende heen, tenzij het niet anders kan. Kies-eerst: verwacht trede 1, met het testlogboek als bewijs, en het risico in geld en reputatie: "Air Canada moest betalen voor wat zijn chatbot zei." Als de eigenaar niets doet en klanten schade lijden: trede 2. Koppeling: de incidentroute in H8 is deze ladder, maar dan vooraf afgesproken. Overgang: "Soms werkt binnen niets. Dan komt het moeilijkste."''', part=5)

D.frame('morele-moed', K('Klokkenluiden en morele moed') + H('Spreken, ook als het je iets kost') + R(
    C('Waarom mensen zwijgen', UL(['Angst voor wraak of ontslag', 'Buitengesloten worden', 'Geen promotie, geen inkomen', 'Loyaliteit aan je baas of team', '“Het verandert toch niets”'], 24), label='Begrijpelijk', accent=RED),
    C('Als je het doet', UL(['Verzamel eerst bewijs, en bewaar het goed.', 'Vraag vertrouwelijk juridisch advies.', 'Ken je bescherming als klokkenluider.', 'Eerst intern, dan pas extern.'], 24), label='Praktisch', accent=GREEN),
    C('Voorbeelden', P('**Frances Haugen, 2021:** deelde interne documenten van Facebook en getuigde voor de Amerikaanse Senaat.', 22) +
      P('**Juni 2024:** (oud-)medewerkers van OpenAI en Google DeepMind vragen in een open brief om een recht om te waarschuwen.', 22) +
      P('**Suriname, 2025:** geen klokkenluiderswet, toch beschermt de rechter een klokkenluider van de Hakrinbank.', 22), label='Echt gebeurd', accent=GOLD), gap=20) +
    R(D.statement('Morele moed is handelen ondanks het risico. Wees strategisch en realistisch, niet roekeloos.', size=30),
      qrmini(URL_WARN, 'QR-code naar de open brief A Right to Warn', 'Right to Warn, 4 juni 2024', 100),
      qrmini(URL_HAKRIN, 'QR-code naar het artikel van De West over de klokkenluider van de Hakrinbank', 'De West, 18 juli 2025', 100), gap=20),
    '''[3 min · deel 5 · 2:39] Uit de les over spreken, klokkenluiden en morele moed. Zeg: "Zwijgen is begrijpelijk. De docent in de les veroordeelt niemand die zwijgt. Maar wie spreekt, doet het slim." Haugen: getuigenis voor de Senate Commerce Subcommittee on Consumer Protection, 5 oktober 2021; ze had eerder documenten gedeeld met The Wall Street Journal en de SEC. A Right to Warn about Advanced Artificial Intelligence (righttowarn.ai, 4 juni 2024): 13 ondertekenaars, (oud-)medewerkers van OpenAI en Google DeepMind, vragen onder meer geen zwijgcontracten over risico's en een anonieme meldroute. Bescherming: in de EU de Klokkenluidersrichtlijn (EU) 2019/1937; de AI-verordening (art. 87) verklaart die van toepassing op meldingen over overtredingen van de AI-verordening. Suriname: er is geen algemene klokkenluiderswet; de Anti-corruptiewet (24 september 2017, S.B. 2017 no. 85) beschermt in artikel 8 vooral melders in de publieke sector. In de Hakrinbank-zaak (een medewerker meldde in 2022 grensoverschrijdend gedrag en voelde zich daarna geïntimideerd) beschermde de rechter op 18 juli 2025 de klokkenluider, ook zonder wet (De West; Dagblad Suriname, 4 juli 2025: "Suriname's wake-up call voor klokkenluiders"). Noem geen namen van betrokkenen. Vraag: "Wie zou jij bellen voor juridisch advies?" Overgang: "Het beste is een organisatie waar je die moed bijna nooit nodig hebt."''', part=5)

D.frame('cultuur', K('Ethische cultuur · voor wie leidinggeeft') + H('Een ethische cultuur begint bovenaan') + G([
    C('Voorbeeldgedrag', 'Wie leidt, laat zien wat telt. Kiest de leiding voor groei boven veiligheid, dan doet het team dat ook.', label='1 · Toon aan de top', size=25),
    C('Wat je beloont', 'Niet alleen snelheid, schaal en omzet. Ook minder risico, naleving en verantwoord gebruik van AI.', label='2 · Prikkels', size=25, accent=GOLD),
    C('Veilig om te spreken', 'Zorgen melden, fouten van het model toegeven, besluiten bevragen, zonder straf. Zonder dat valt de ethiek om.', label='3 · Psychologische veiligheid', size=25, accent=GREEN),
    C('Toezicht ingebouwd', 'Een AI-reviewboard, een risicocomité voor modellen, audits en biastests. Geen vinkje achteraf.', label='4 · Structuur', size=25, accent=RED)], 2, 18) +
    P('Dit zit al in jullie ontwerp: RACI en beleidsregel (H7), afwijken mag en wordt geteld (H7), incidentroute (H8).', 26, MUTED),
    '''[3 min · deel 5 · 2:42] Uit de les over een ethische cultuur. Psychologische veiligheid: Amy Edmondson, Psychological Safety and Learning Behavior in Work Teams, Administrative Science Quarterly (1999); Google onderzocht in Project Aristotle 180 teams; psychologische veiligheid was "veruit de belangrijkste" van vijf factoren (The New York Times Magazine, 25 februari 2016). Koppeling met de zes voorwaarden voor menselijke controle (cultuur en registratie) uit college 2, en met ISO/IEC 42001 (leiderschap, rollen, competentie; kaderclip E). Vraag: "Welke van de vier is bij jullie partner het zwakst?" Overgang: "Al die afspraken komen samen in één document: de AI-richtlijn."''', part=5)

onderdeel = lambda nr, t, s, h: (f'<div style="background:{CARD};border:1px solid {LINE};border-radius:12px;padding:16px 20px;display:flex;flex-direction:column;gap:6px">'
    f'<div style="display:flex;justify-content:space-between;align-items:baseline"><h3 style="font-size:28px;font-weight:700;color:{NAVY}">{nr} · {e(t)}</h3><p style="font-size:21px;font-weight:700;color:{BLUE_T}">{e(h)}</p></div>{P(s, 22)}</div>')
D.frame('richtlijn', K('Praatplaat · een AI-richtlijn in zes onderdelen') + H('Is jullie beleidsregel compleet?') + G([
    onderdeel(1, 'Reikwijdte', 'Welke systemen vallen eronder? Wat is verboden? Wat vraagt eerst goedkeuring?', 'H7 beleidsregel'),
    onderdeel(2, 'Transparantie', 'AI-melding verplicht. Wie heeft recht op uitleg, en hoeveel? Hoe informeer je gebruikers?', 'H7 verklaring'),
    onderdeel(3, 'Data', 'Eisen aan bronnen, toestemming, en een vaste controle op bias.', 'H6 leverancierscheck'),
    onderdeel(4, 'Menselijk toezicht', 'Wanneer kijkt een mens verplicht mee? Naar wie escaleer je? Wie mag het advies overrulen?', 'H7 menselijke controle'),
    onderdeel(5, 'Verantwoording', 'Wie tekent voor de inzet, wie controleert, wie is eigenaar van fouten?', 'H7 RACI'),
    onderdeel(6, 'Incidenten', 'Hoe meld je, hoe snel onderzoek je, wie communiceert naar buiten?', 'H8 incidentroute')], 2, 14),
    '''[2 min · deel 5 · 2:45] Uit de les over richtlijnen voor AI-gebruik. Zeg: "Een goede AI-richtlijn heeft deze zes onderdelen. Rechts staat waar het in jullie rapport komt." Laat groepen in stilte nagaan welk onderdeel bij hen ontbreekt (30 seconden), en noteer het in de verwerkingslijst. Verwacht: 6 (incidenten), want dat komt pas in blok 3. Zeg de slotzin van de les: "Ethiek is een professionele plicht, een vak van governance, een taak van leiding, en een keuze die je loopbaan bepaalt." Overgang: "Twee stellingen om mee naar huis te nemen."''', part=5)

D.frame('stellingen-prof', K('Stellingen uit de les · kies eerst', dark=True) + H('Eens of oneens?', dark=True) +
    f'<div style="display:flex;flex-direction:column">' +
    uitdeles(1, 'Een ethisch bezwaar maak je het sterkst als bedrijfsrisico, niet als moreel bezwaar.', 'Uit de les over dilemma’s op het werk') +
    uitdeles(2, 'Wie een ethisch probleem ziet en zwijgt, is medeverantwoordelijk.', 'Uit de les over morele moed') + '</div>' +
    slotvraag('**De echte toets:** niet of je eerlijkheid kunt definiëren, maar wat je doet als eerlijkheid botst met winst, druk of macht.') + stemkaarten,
    '''[2 min · deel 5 · 2:47] Werkvorm: twee stellingen met de kaarten, één argument per stelling. Verwacht bij 1: verdeeld; vóór: zo luisteren bestuurders; tegen: dan verlies je de mensen uit het oog, en wat als het ethisch fout maar winstgevend is? Bij 2: verdeeld; tegenargument: zwijgen kan uit angst of afhankelijkheid, en dat maakt je niet schuldig; vóór: wie het weet, heeft een plicht. De slotzin komt uit het einde van de les; het is ook de bonusvraag van het exit ticket en een opstap naar de reflectie bij Assessment 2. De stellingen staan als oefenstellingen in kennispakket 2. Overgang: "Nu jullie plan."''', dark=True, part=5)

# ============ Deel 6. Op weg naar A2 ============
D.frame('verwerken', D.werkblok('4 min', 'Groep') + H('Verwerk de feedback van vandaag') +
    UL(['Zet de vragen en verbeterpunten van het panel en de feedbackkaarten in de verwerkingslijst.', 'Rangschik alles: eerst wat het oordeel verandert, dan wat een breuk in de keten herstelt, dan de rest.',
        'Kies de drie punten die jullie als eerste aanpakken, met een eigenaar.'], 30, ordered=True) +
    D.klaar('alle feedback van vandaag staat in de verwerkingslijst; drie punten hebben een eigenaar.', 28),
    '''[4 min · deel 6 · 2:49] Loop rond. Wie niet klaar is, maakt de lijst vandaag af. Docentvraag: "Welk punt van het panel raakt jullie beslismemo?" Herinner: de verwerkingslijst wordt bijlage E van het eindrapport; elk punt krijgt een besluit en een plek in het rapport. Overgang: "Zet het in een plan."''', part=6)

D.frame('plan-a2', D.werkblok('4 min', 'Groep') + H('Jullie plan tot donderdag 11 maart') + D.table(
    ['Wanneer', 'Wat', 'Wie'],
    [['vóór zo 7 mrt', 'H6 en H7 bijgewerkt met de feedback; H8 monitoring en stopcriterium; beslismemo', '[naam] per hoofdstuk'],
     ['zo 7 mrt, 23:59', 'Concept eindrapport naar de peergroep', '[naam]'],
     ['di 9 mrt, 23:59', 'Peerfeedback terug aan de andere groep', '[naam]'],
     ['wo 10 mrt, 23:59', 'Kennischeck 3 en module-evaluatie (individueel)', 'iedereen'],
     ['do 11 mrt, 23:59', 'Eindrapport, reflectie, AI-verklaring, peerbeoordeling', 'iedereen']], 26, ['20%', '56%', '24%']) +
    D.klaar('bij elke regel een naam; de eigenaren van H6, H7, H8 en het beslismemo zijn anders dan bij A1.', 27),
    '''[4 min · deel 6 · 2:53] Zeg: "In blok 3 komt H8 erbij: ethische signalen met grens, actie en eigenaar, een incidentroute (de ladder van deel 5, vooraf afgesproken) en een stopcriterium; de cyclus van ISO/IEC 42001 staat in kaderclip E. Eigenaren wisselen ten opzichte van Assessment 1: iedereen is eigenaar van minstens één hoofdstuk uit H6 tot en met H8 of van het beslismemo." Een hertest (practicum 4 opnieuw) is niet verplicht, maar telt mee voor excellent; wie hem doet, plant hem vóór 7 maart. De details staan in kennispakket 3 (Blok 3 Verantwoorden). Overgang: exit ticket.''', part=6)

D.frame('exit', K('Exit ticket · 3 minuten, of vandaag vóór 23:59 · ICT A-ET Exit ticket college 3', dark=True) +
    UL(['De belangrijkste vraag van het panel aan onze groep was …, en we doen er dit mee: …', 'Welk thema van vandaag raakt jullie oplossing het meest: macht en regels, hoog risico, of professioneel handelen? Waarom?', 'Wat heb je nog nodig om het beslismemo te schrijven?',
        'Bonus: wat doe jij als eerlijkheid botst met winst, druk of macht? En welk standpunt veranderde sinds college 1?'], 32, ON_NAVY, ordered=True) +
    D.statement('Verantwoord inzetbaar is geen eigenschap van een model. Het is een ontwerp, met een eigenaar en een stopknop.', dark=True, size=36),
    '''[3 min · deel 6 · 2:57] Individueel, via de MyCampus-opdracht ICT A-ET Exit ticket college 3. De bonusvraag is een opstap naar de reflectie. Sluit af met de kernboodschap en bedank het panel. Na het college: scores en verbeterpunten per groep dezelfde dag als bericht; lees de exit tickets en beantwoord veelgestelde vragen in de leeromgeving.''', dark=True, part=6)

D.frame('bronnen', H('Bronnen · macht en regels') + UL([
    'UNESCO (2021). Recommendation on the Ethics of AI; OECD (2019, herzien 2024). AI Principles; UNESCO (2026). Suriname advances responsible AI governance: RAM 2.0. unesco.org',
    'Verordening (EU) 2024/1689 (AI-verordening), art. 5, 57 en 87; Digital Omnibus on AI, Verordening (EU) 2026/1744; Richtlijn (EU) 2024/2853 (productaansprakelijkheid). eur-lex.europa.eu',
    'Raad van Europa (2024). Framework Convention on AI, CETS 225; VN (2025). A/RES/79/325; VN (2024). Governing AI for Humanity.',
    'The White House (2025). America’s AI Action Plan; EO 14179 en EO 14365. Cyberspace Administration of China (2023, 2025). Generatieve AI; labelplicht.',
    'NPR (9 februari 2023). Google’s chatbot error; Bloomberg (4 april 2019). Google scraps AI ethics council; Allen Institute for AI (2024). OLMo.',
    'DeepSeek (20 januari 2025). DeepSeek-R1; OpenAI (5 augustus 2025). gpt-oss; Open Source Initiative (2024). Open Source AI Definition.',
    'Belgisch EU-voorzitterschap (2024). Burgerpanel over AI. diplomatie.belgium.be; Dagblad Suriname (27 oktober 2026). Eerste Suriname AI Summit.',
    'Government of Suriname (2023). National Digital Strategy 2023–2030. gov.sr; De West (27 oktober 2026). Wet bescherming persoonsgegevens.'], 21),
    '''[niet tonen tenzij gevraagd] Controleer vlak voor het college de stand van de AI-verordening (Digital Omnibus), de privacywet in DNA en het UNESCO-traject in Suriname.''')

D.frame('bronnen-2', H('Bronnen · hoog risico en professioneel handelen') + UL([
    'Obermeyer e.a. (2019). Dissecting racial bias in an algorithm used to manage the health of populations. Science 366; Wong e.a. (2021). Epic Sepsis Model. JAMA Internal Medicine.',
    'Suriname Herald (24 oktober 2026). Een digitaal dossier voor iedere patiënt; gov.sr (2026). Healthcare Facilities Readiness Initiative AZP.',
    'The Markup (2 oktober 2023). Predictive policing software terrible at predicting crimes; Suriname Herald (27 februari 2026) en Waterkant (5 juli 2026). Safe City.',
    'Amnesty International (2022). The Social Atrocity: Meta and the right to remedy for the Rohingya; The Washington Post (26 oktober 2021). Five points for anger.',
    'Suriname Herald (10 april 2025). Ingrid Bouterse doet aangifte wegens gemanipuleerde AI-video; De West (19 september 2024). Regering schrijft Meta aan.',
    'Fortune (8 januari 2026). Google and Character.AI settle lawsuits; Markkula Center. A Framework for Ethical Decision Making; ACM Code of Ethics (2018).',
    'Frances Haugen, getuigenis Amerikaanse Senaat (5 oktober 2021); A Right to Warn about Advanced AI (4 juni 2024). righttowarn.ai',
    'Edmondson (1999). Psychological Safety and Learning Behavior in Work Teams. ASQ 44(2); Dagblad Suriname (4 juli 2025) en De West (18 juli 2025). Klokkenluiders.'], 21),
    '''[niet tonen tenzij gevraagd] Bronnen bij deel 3 en 5. De QR-codes op de dia's verwijzen naar de belangrijkste bronnen; test ze vooraf.''')

kaderdekking(D, [['1 · Feedback op A1', 'III.A', 'MEASURE 3', 'cl. 10.1', '—', '—'], ['2 · Macht en regels', 'I.C, II.B–D', 'GOVERN 1, GOVERN 6', 'cl. 4.1; A.10', 'art. 5, 6, 50, 57; CETS 225', 'CEET 5'], ['3 · Hoog risico', 'I.A, II.C, IV.A', 'MAP 1, MAP 5', 'cl. 6.1.4; A.5.4–A.5.5', 'art. 5 lid 1 d; bijlage III', 'CEET 3'], ['4 · Design Review', 'III.A, IV.B', 'MANAGE 1–2', 'cl. 8, 9.2; A.6', 'art. 9, 13, 14', 'IEEE verantwoording'], ['5 · Professioneel handelen', 'I.B, IV.C', 'GOVERN 2, GOVERN 4', 'cl. 5, 7.3; A.2, A.3.3', 'art. 87', 'CEET 5.3'], ['6 · Op weg naar A2', 'III.C, IV.C', 'MANAGE 4', 'cl. 9.1, 9.3, 10', 'art. 72, 73', '—']],
    '''[niet tonen tenzij gevraagd] Deze dia laat zien hoe college 3 aansluit op de kaders, bijvoorbeeld voor een examencommissie of accreditatie. De codes zijn die van de kruistabel. Het college is uitgelijnd met deze kaders; het is geen voorbereiding op een examen, en de module beoordeelt één AI-oplossing, geen heel managementsysteem.''')

D.frame('docent-voorbereiding', K('Docent · niet tonen') + H('Voorbereiding college 3') + G([
    UL(['Telling college 1 op “stem-terug”', 'Drie sterke punten, drie verbeterpunten en cijfers op “feedback-patroon”', 'Breuk in de keten markeren op “keten-breuk”',
        'Volgorde, tijden en feedbackgroepen op “dr-volgorde” (MyCampus uiterlijk wo 24 februari)', 'Concepten van 23 februari gelezen, met per groep twee vragen'], 25),
    UL(['Panel: [naam panel] uitgenodigd, scoreformulier gedeeld', 'Kaarten groen, rood, goud; feedbackkaarten A6', 'QR-codes testen; Surinaamse hulplijn invullen bij “sociale-media”',
        'Stand AI-verordening, privacywet en UNESCO-traject checken', 'Inleverpunt Exit ticket college 3 open; tijd, lokaal, pauze invullen'], 25)], 2, 40),
    '''Deze dia staat achteraan en wordt niet getoond. Strak tijdschema: deel 2 en 3 duren samen 52 minuten; schrap bij tijdnood eerst "open-dicht" en "handhaving" (staan in kennispakket 2). Na het college: scores en verbeterpunten per groep dezelfde dag als bericht; exit tickets lezen; kennispakket 3 openzetten.''')

if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    sections = {
        's1': {'description': 'Deel 1. Rolwissel, stemming opnieuw en feedback op Assessment 1', 'start': 'cover'},
        's2': {'description': 'Deel 2. Macht, governance en regels: begrippen en herkomst, concentratie, bedrijfsbelang, open of gesloten, vier reguleringsmodellen, VS/EU/China/Suriname, handhaving, mondiaal bestuur en democratisch tekort, stellingen', 'start': 'macht-wat'},
        's3': {'description': 'Deel 3. AI in domeinen met hoog risico: context, zorg, politie en rechtspraak, sociale media, werkblok', 'start': 'context'},
        's4': {'description': 'Deel 4. Design Review', 'start': 'dr-opzet'},
        's5': {'description': 'Deel 5. Professioneel handelen: waarom het misgaat, zes stappen, aankaarten, morele moed, cultuur, AI-richtlijn, stellingen', 'start': 'prof-waarom'},
        's6': {'description': 'Deel 6. Feedback verwerken, plan naar Assessment 2, exit ticket, bronnen en docentvoorbereiding', 'start': 'verwerken'},
    }
    idx = D.write(out, src + '/project/deck.json', 'College 3 AI & Ethics: Van analyse naar verantwoord ontwerp', sections, {})
    print(len(idx['order']), "dia's")
