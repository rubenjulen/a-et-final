// Kennisclip 20d · Iets aankaarten (blok 2). Script: clip20d/build.py; timing: src/timing_c20d.json.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';
import timing from './timing_c20d.json';
import { clamp, fade } from './wk1_kit';
import { J, FONT, JTitle, JBanner, makeJKit } from './janssen_kit';
import { sp, makeW, T, Kick, Person, Switch, Bub, PhoneFrame } from './janssen_parts';

const { cue, F, QuizN, Root } = makeJKit(timing);
const W = makeW(cue, F);
const at = (k, o = -0.2) => F(k, o);
const rise = (s) => ({ opacity: s, transform: `translateY(${(1 - s) * 30}px)` });

const Intro = () => {
  const frame = useCurrentFrame(); const s = sp(frame, 4);
  const g = interpolate(frame, [20, 80], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: `radial-gradient(1300px 900px at 78% 25%, #1A3D86 0%, ${J.navy} 62%)` }}>
      <div style={{ position: 'absolute', left: 140, top: 250, opacity: s }}><Kick color={J.gold} style={{ fontSize: 30 }}>Kennisclip 20d · AI &amp; Ethics · blok 2</Kick></div>
      <div style={{ position: 'absolute', left: 140, top: 300, fontFamily: FONT, fontWeight: 700, fontSize: 124, lineHeight: 1.02, color: '#fff', opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>Iets aankaarten</div>
      <div style={{ position: 'absolute', left: 140, top: 450, fontFamily: FONT, fontWeight: 700, fontSize: 56, color: J.gold, opacity: s }}>van twijfel naar actie</div>
      <svg width="520" height="460" style={{ position: 'absolute', left: 1260, top: 300, opacity: fade(frame, 18, 30) }}>
        {[0, 1, 2, 3].map((i) => <rect key={i} x={40 + i * 110} y={380 - (i + 1) * 85 * g} width="90" height="22" rx="8" fill={i === 3 ? '#E8857C' : '#8FB3DE'} />)}
        <line x1="20" y1="400" x2={20 + 470 * g} y2={400 - 360 * g} stroke={J.gold} strokeWidth="8" strokeLinecap="round" />
      </svg>
    </AbsoluteFill>
  );
};

const Story = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V1')} kicker="Denkvoorbeeld · een verzekeraar">“Dat lossen we later wel op”</JTitle>
      <PhoneFrame title="Verzekeraar · chat" sub="testomgeving" left={128} top={240} h={600}>
        <Bub at={F('V1', 3)} me size={24}>Wordt mijn tandarts vergoed?</Bub>
        <Bub at={F('V1', 5)} size={24} bg="#FBE9E7">Ja, volledig, zonder eigen bijdrage.</Bub>
        <div style={{ opacity: sp(frame, W('V1', 'verkeerd')), fontFamily: FONT, fontWeight: 700, fontSize: 24, color: J.red, marginTop: 6 }}>✗ klopt niet met de polis</div>
      </PhoneFrame>
      <svg viewBox="0 0 300 300" style={{ position: 'absolute', left: 700, top: 300, width: 300, height: 300 }}><Person x={150} y={220} s={3} col={J.blue} />
        <text x="150" y="40" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="30" fill={J.navy}>Shanti</text></svg>
      <svg viewBox="0 0 300 300" style={{ position: 'absolute', left: 1360, top: 300, width: 300, height: 300, opacity: sp(frame, W('V1', 'Haar manager')) }}><Person x={150} y={220} s={3} col={J.slate} />
        <text x="150" y="40" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="30" fill={J.navy}>manager</text></svg>
      <div style={{ position: 'absolute', left: 1040, top: 260, width: 360, opacity: sp(frame, W('V1', 'dat lossen')), background: J.card, border: `3px solid ${J.red}`, borderRadius: '22px 22px 4px 22px', padding: '18px 22px' }}>
        <T size={32} weight={700} color={J.navy}>“Dat lossen we later wel op.”</T></div>
      <JBanner at={W('V1', 'De lancering')} top={720} size={42}>Lancering: vrijdag.</JBanner>
    </AbsoluteFill>
  );
};

const Pressure = () => {
  const frame = useCurrentFrame();
  const d = [['Tijdsdruk', 'het moet vrijdag af', 'Tijdsdruk'], ['Prikkels', 'de bonus hangt aan groei', 'Prikkels'], ['Vage verantwoordelijkheid', 'niemand is eigenaar', 'Vage'], ['Groepsdenken', 'de concurrent doet het ook', 'groepsdenken']];
  const z = [['Dat lossen we later op.', 'dat lossen'], ['Het is niet verboden.', 'Het is niet'], ['We moeten de deadline halen.', 'We moeten'], ['De concurrent doet het ook.', 'De concurrent doet']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V2')} kicker="Waarom het misgaat">Zelden kwade wil, vaak druk</JTitle>
      <Switch style={{ left: 128, top: 250, width: 1664, height: 620 }} items={[
        [at('V2'), <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22 }}>{d.map(([t, s, w]) => { const a = sp(frame, W('V2', w)); return (
          <div key={t} style={{ ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${J.gold}`, borderRadius: 18, padding: '26px 32px' }}>
            <T size={42} weight={700} color={J.navy}>{t}</T><T size={32} color={J.slate} style={{ marginTop: 6 }}>{s}</T></div>); })}</div>],
        [at('V3'), <div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22 }}>{z.map(([t, w]) => { const a = sp(frame, W('V3', w)); return (
            <div key={t} style={{ ...rise(a), background: J.card, border: `3px solid ${J.red}`, borderRadius: '24px 24px 24px 4px', padding: '24px 30px' }}><T size={40} weight={700} color={J.navy}>“{t}”</T></div>); })}</div>
          <div style={{ marginTop: 34, opacity: sp(frame, W('V3', 'Hoor je')), background: J.navy, borderRadius: 18, padding: '26px 34px' }}><T size={38} weight={700} color="#fff">Hier wordt een ethische keuze gemaakt, <span style={{ color: J.gold }}>zonder dat iemand het zo noemt.</span></T></div></div>],
      ]} />
    </AbsoluteFill>
  );
};

const Steps = () => {
  const frame = useCurrentFrame();
  const S = [['Probleem', 'Wat, wat kan misgaan, voor wie?', 'V4', 'Eén'], ['Betrokkenen', 'Ook wie het niet gebruikt', 'V4', 'Twee'], ['Meer lenzen', 'Gevolgen, plichten, rechtvaardigheid', 'V4', 'Drie'],
    ['Ernst', 'Terug te draaien? Systematisch?', 'V5', 'Vier'], ['Wet', 'De ondergrens, niet de lat', 'V5', 'Vijf'], ['Besluit en vastleggen', 'Wat koos je, wie keurde goed?', 'V5', 'En zes']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V4')} kicker="Een ethisch besluit">Zes stappen, ook onder druk</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 260, width: 1664, display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 22 }}>
        {S.map(([t, s, k, w], i) => { const a = sp(frame, W(k, w)); return (
          <div key={t} style={{ ...rise(a), background: i === 5 ? J.navy : J.card, border: `2px solid ${i === 5 ? J.navy : J.line}`, borderTop: `10px solid ${i === 5 ? J.gold : J.blue}`, borderRadius: 18, padding: '24px 28px', minHeight: 230 }}>
            <T size={60} weight={700} color={i === 5 ? J.gold : J.blue}>{i + 1}</T><T size={38} weight={700} color={i === 5 ? '#fff' : J.navy} style={{ marginTop: 4 }}>{t}</T>
            <T size={28} color={i === 5 ? J.onNavyMuted : J.slate} style={{ marginTop: 6 }}>{s}</T></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const Strategy = () => {
  const frame = useCurrentFrame();
  const s = [['Vragen schriftelijk stellen', 'Ze stelt'], ['Er een bedrijfsrisico van maken', 'Ze maakt'], ['Bezwaar vastleggen', 'En ze legt']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V6')} kicker="Aankaarten">Strategisch, niet emotioneel</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 260, width: 860, display: 'flex', flexDirection: 'column', gap: 20 }}>
        {s.map(([t, w], i) => { const a = sp(frame, W('V6', w)); return (
          <div key={t} style={{ ...rise(a), display: 'flex', gap: 24, alignItems: 'center', background: J.card, border: `2px solid ${J.line}`, borderRadius: 18, padding: '24px 30px' }}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 56, color: J.gold, width: 44 }}>{i + 1}</div><T size={40} weight={700} color={J.navy}>{t}</T></div>); })}
      </div>
      <div style={{ position: 'absolute', left: 1040, top: 260, width: 750, opacity: sp(frame, W('V6', 'Air Canada')), background: J.navy, borderRadius: 20, padding: '30px 36px' }}>
        <Kick color={J.gold}>Echt gebeurd · Canada, 2024</Kick><T size={40} weight={700} color="#fff" style={{ marginTop: 10 }}>Air Canada moest betalen voor wat zijn chatbot beloofde.</T>
        <T size={30} color={J.onNavyMuted} style={{ marginTop: 14 }}>Een fout antwoord is geen technisch detail. Het is een bedrijfsrisico.</T></div>
    </AbsoluteFill>
  );
};

const LadderS = () => {
  const frame = useCurrentFrame();
  const L = [['Leidinggevende', 'met bewijs uit het testlogboek', J.blue, 'Ze begint'], ['Integriteit of compliance', 'meldpunt, compliance officer, vertrouwenspersoon', J.dblue, 'integriteitsmeldpunt'], ['Juridische afdeling', 'als niemand reageert', J.navy, 'Daarna'], ['Buiten de organisatie', 'toezichthouder of pers: alleen als binnen niets werkt en de schade groot is', J.red, 'Pas als']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V7')} kicker="De ladder">Stap voor stap omhoog</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 250, width: 1664, display: 'flex', flexDirection: 'column-reverse', gap: 16 }}>
        {L.map(([t, s, c, w], i) => { const a = sp(frame, W('V7', w)); return (
          <div key={t} style={{ ...rise(a), marginLeft: i * 120, display: 'flex', border: `2px solid ${J.line}`, borderRadius: 16, overflow: 'hidden', width: 1300 }}>
            <div style={{ width: 110, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 52, color: '#fff' }}>{i + 1}</div>
            <div style={{ flex: 1, background: J.card, padding: '18px 28px' }}><T size={38} weight={700} color={J.navy}>{t}</T><T size={28} color={J.slate}>{s}</T></div></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const Courage = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V8')} kicker="Klokkenluiden en morele moed">Spreken, ook als het je iets kost</JTitle>
      <Switch style={{ left: 128, top: 250, width: 1664, height: 620 }} items={[
        [at('V8'), <div style={{ display: 'flex', gap: 28 }}>
          <div style={{ flex: 1, background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${J.red}`, borderRadius: 18, padding: '28px 32px' }}><Kick>Waarom mensen zwijgen</Kick>
            {[['angst voor ontslag', 'angst'], ['hun inkomen', 'om hun inkomen'], ['loyaliteit', 'loyaliteit']].map(([t, w]) => <T key={t} size={38} color={J.navy} weight={700} style={{ marginTop: 14, opacity: sp(frame, W('V8', w)) }}>• {t}</T>)}</div>
          <div style={{ flex: 1, background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${J.green}`, borderRadius: 18, padding: '28px 32px' }}><Kick>Wie toch spreekt</Kick>
            {[['verzamelt eerst bewijs', 'verzamelt'], ['vraagt vertrouwelijk juridisch advies', 'vraagt'], ['kent zijn bescherming', 'kent zijn']].map(([t, w]) => <T key={t} size={38} color={J.navy} weight={700} style={{ marginTop: 14, opacity: sp(frame, W('V8', w)) }}>• {t}</T>)}</div></div>],
        [at('V9'), <div style={{ display: 'flex', gap: 22 }}>{[['2021', 'Frances Haugen deelt documenten van Facebook en getuigt voor de Amerikaanse Senaat', 'Frances', J.blue], ['2024', 'Medewerkers van OpenAI en Google DeepMind vragen om een recht om te waarschuwen', 'In 2024', J.blue], ['Suriname, 2025', 'Geen klokkenluiderswet, toch beschermt de rechter een klokkenluider van een Surinaamse bank', 'Suriname heeft', J.gold]].map(([y, t, w, c]) => { const a = sp(frame, W('V9', w)); return (
          <div key={y} style={{ flex: 1, ...rise(a), background: c === J.gold ? J.navy : J.card, border: `2px solid ${c === J.gold ? J.navy : J.line}`, borderTop: `10px solid ${c}`, borderRadius: 18, padding: '28px 30px', minHeight: 360 }}>
            <T size={44} weight={700} color={c === J.gold ? J.gold : J.blue}>{y}</T><T size={32} weight={700} color={c === J.gold ? '#fff' : J.navy} style={{ marginTop: 12 }}>{t}</T></div>); })}</div>],
      ]} />
    </AbsoluteFill>
  );
};

const Culture = () => {
  const frame = useCurrentFrame();
  const c = [['Voorbeeld van de leiding', 'de leiding'], ['Ook minder risico belonen', 'minder risico'], ['Fouten melden zonder straf', 'fouten melden'], ['Toezicht ingebouwd', 'toezicht']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V10')} kicker="Ethische cultuur">Waar je die moed bijna nooit nodig hebt</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 260, width: 1664, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22 }}>
        {c.map(([t, w]) => { const a = sp(frame, W('V10', w)); return (
          <div key={t} style={{ ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${J.green}`, borderRadius: 18, padding: '30px 34px' }}><T size={42} weight={700} color={J.navy}>{t}</T></div>); })}
      </div>
      <JBanner at={W('V10', 'En de incidentroute')} top={680} size={40}>En de incidentroute is vooraf afgesproken: in de beleidsregel en in H8.</JBanner>
    </AbsoluteFill>
  );
};

const NowYou = () => {
  const frame = useCurrentFrame();
  const st = [['Wie is bij jullie eigenaar van fouten?', 'Wie is'], ['Waar meldt een medewerker een probleem?', 'Waar meldt'], ['Staat die route in jullie beleidsregel, en straks in H8?', 'En staat']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('N1')} kicker="Opdracht" size={68}>Nu jij</JTitle>
      {st.map(([t, w], i) => { const a = sp(frame, W('N1', w)); return (
        <div key={i} style={{ position: 'absolute', left: 128, top: 250 + i * 170, width: 1664, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderRadius: 20, padding: '28px 38px', display: 'flex', gap: 30, alignItems: 'center' }}>
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 64, color: J.blue, width: 50 }}>{i + 1}</div><T size={42} color={J.navy} weight={700}>{t}</T></div>); })}
    </AbsoluteFill>
  );
};

export const Clip20d = () => (
  <Root scenes={[
    ['V0', <Intro />], ['V1', <Story />], ['V2', <Pressure />], ['V4', <Steps />],
    ['Q1', <QuizN n={1} q="Q1" a="Q1b" question="Shanti ziet dat de fout bij elke klant met dezelfde vraag terugkomt. Welke stap helpt haar het meest om dat te benoemen?" options={['A. De ernst: systematisch en schaalbaar', 'B. De wet: de ondergrens']} good={0} note={<>A: <span style={{ color: J.gold }}>de fout groeit mee met elk gesprek</span></>} />],
    ['V6', <Strategy />], ['V7', <LadderS />],
    ['Q2', <QuizN n={2} q="Q2" a="Q2b" question="Shanti’s manager reageert niet op haar mail. Wat is de logische volgende stap?" options={['A. Direct naar de pers', 'B. Het integriteitsmeldpunt of de compliance officer']} good={1} note={<>B: <span style={{ color: J.gold }}>stap voor stap omhoog</span></>} />],
    ['V8', <Courage />], ['V10', <Culture />], ['N1', <NowYou />],
  ]} />
);
