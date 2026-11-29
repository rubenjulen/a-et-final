// Kennisclip 20b · Wie maakt de regels? (blok 2). Script: clip20b/build.py; timing: src/timing_c20b.json.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';
import timing from './timing_c20b.json';
import { clamp, fade, Pop } from './wk1_kit';
import { J, FONT, JTitle, JBanner, makeJKit } from './janssen_kit';
import { sp, makeW, T, Kick, Person, Switch, Bub, PhoneFrame } from './janssen_parts';

const { cue, F, QuizN, Root } = makeJKit(timing);
const W = makeW(cue, F);
const at = (k, o = -0.2) => F(k, o);
const rise = (s) => ({ opacity: s, transform: `translateY(${(1 - s) * 30}px)` });

const Intro = () => {
  const frame = useCurrentFrame(); const s = sp(frame, 4);
  const g = interpolate(frame, [20, 70], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: `radial-gradient(1300px 900px at 78% 25%, #1A3D86 0%, ${J.navy} 62%)` }}>
      <div style={{ position: 'absolute', left: 140, top: 250, opacity: s }}><Kick color={J.gold} style={{ fontSize: 30 }}>Kennisclip 20b · AI &amp; Ethics · blok 2</Kick></div>
      <div style={{ position: 'absolute', left: 140, top: 300, fontFamily: FONT, fontWeight: 700, fontSize: 130, lineHeight: 1.02, color: '#fff', opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>Wie maakt<br />de regels?</div>
      <svg width="600" height="420" style={{ position: 'absolute', left: 1200, top: 300, opacity: fade(frame, 18, 30) }}>
        <rect x="150" y={60 + 40 * (1 - g)} width="300" height="300" rx="20" fill="none" stroke={J.gold} strokeWidth="8" />
        {[0, 1, 2, 3].map((i) => <line key={i} x1="190" x2={190 + 220 * g} y1={120 + i * 60} y2={120 + i * 60} stroke="#8FB3DE" strokeWidth="10" strokeLinecap="round" />)}
        <path d="M110 380 L300 300 L490 380" fill="none" stroke={J.gold} strokeWidth="8" opacity={g} />
      </svg>
    </AbsoluteFill>
  );
};

const Shop = () => {
  const frame = useCurrentFrame();
  const who = [['De winkel', 'Paramaribo', J.blue, 'De winkel'], ['Het bedrijf', 'Californië', J.gold, 'Het bedrijf'], ['De overheid', 'Suriname', J.green, 'Of de overheid']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V1')} kicker="Denkvoorbeeld · een webwinkel">Wie bepaalt wat de chatbot mag?</JTitle>
      <PhoneFrame title="Webwinkel · chat" sub="assistent, op een Amerikaans taalmodel" left={128} top={240} h={600}>
        <Bub at={F('V1', 0.6)} me size={24}>Kan ik betalen bij afhalen in Nickerie?</Bub>
        <Bub at={F('V1', 2.5)} size={24}>Ja hoor! Ik heb uw adres en telefoonnummer opgeslagen.</Bub>
      </PhoneFrame>
      <div style={{ position: 'absolute', left: 680, top: 280, width: 1110, display: 'flex', gap: 24 }}>
        {who.map(([t, s, c, w]) => { const a = sp(frame, W('V1', w)); return (
          <div key={t} style={{ flex: 1, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${c}`, borderRadius: 18, padding: '26px 28px' }}>
            <T size={40} weight={700} color={J.navy}>{t}</T><T size={28} color={J.slate} style={{ marginTop: 6 }}>{s}</T>
            <T size={70} weight={700} color={c} style={{ marginTop: 10 }}>?</T></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const Concentration = () => {
  const frame = useCurrentFrame();
  const cluster = (x, y, names, c, a) => (<g opacity={a}>{names.map((n, i) => { const ang = (i / names.length) * Math.PI * 2; return (
    <g key={n}><circle cx={x + 120 * Math.cos(ang)} cy={y + 90 * Math.sin(ang)} r="16" fill={c} /><text x={x + 120 * Math.cos(ang)} y={y + 90 * Math.sin(ang) - 24} textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="24" fill={J.navy}>{n}</text></g>); })}</g>);
  const steps = [['Probleem', 'Wat wordt er gebouwd?', 'Bij het probleem'], ['Ontwerp', 'Wat telt als succes?', 'Bij het ontwerp'], ['Data', 'Wie is zichtbaar, wie ontbreekt?', 'Bij de data'], ['Inzet', 'Wie krijgt de nuttige AI, wie de bewakende?', 'bij de inzet']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V2')} kicker="Machtsconcentratie">Een handvol bedrijven, in twee landen</JTitle>
      <Switch style={{ left: 128, top: 240, width: 1664, height: 620 }} items={[
        [at('V2'), <svg width="1664" height="600">
          <rect x="0" y="0" width="1664" height="600" rx="24" fill="#E3ECF7" />
          <text x="420" y="110" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="40" fill={J.navy}>Verenigde Staten</text>
          {cluster(420, 320, ['OpenAI', 'Google', 'Meta', 'Anthropic', 'Microsoft', 'Amazon'], J.blue, sp(frame, F('V2', 1)))}
          <text x="1240" y="110" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="40" fill={J.navy}>China</text>
          {cluster(1240, 320, ['Baidu', 'Alibaba', 'Tencent', 'DeepSeek'], J.red, sp(frame, F('V2', 2)))}
          <g opacity={sp(frame, W('V2', 'Dat heet'))}><rect x="560" y="500" width="544" height="70" rx="14" fill={J.navy} /><text x="832" y="546" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="32" fill={J.gold}>machtsconcentratie</text></g>
        </svg>],
        [at('V3'), <div style={{ display: 'flex', gap: 22 }}>{steps.map(([t, s, w], i) => { const a = sp(frame, W('V3', w)); return (
          <div key={t} style={{ flex: 1, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${J.gold}`, borderRadius: 18, padding: '26px 26px', minHeight: 300 }}>
            <Kick>Stap {i + 1}</Kick><T size={44} weight={700} color={J.navy} style={{ marginTop: 8 }}>{t}</T><T size={30} color={J.ink} style={{ marginTop: 10 }}>{s}</T></div>); })}</div>],
      ]} />
    </AbsoluteFill>
  );
};

const Race = () => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [W('V4', 'Alphabet'), W('V4', 'Alphabet') + 45], [0, 1], clamp);
  const pts = [[0, 120], [120, 110], [240, 118], [360, 100], [480, 105], [600, 100 + 160 * p]];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V4')} kicker="De race">Wie langer test, verliest de markt</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 250, width: 760, display: 'flex', flexDirection: 'column', gap: 18 }}>
        {[['November 2022', 'ChatGPT verschijnt. Concurrenten versnellen.', 'Toen ChatGPT'], ['Februari 2023', 'Google toont Bard, met een fout in de reclame.', 'Google liet']].map(([d, t, w]) => { const a = sp(frame, W('V4', w)); return (
          <div key={d} style={{ ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderLeft: `10px solid ${J.blue}`, borderRadius: 16, padding: '20px 26px' }}><Kick color={J.slate}>{d}</Kick><T size={34} weight={700} color={J.navy} style={{ marginTop: 6 }}>{t}</T></div>); })}
      </div>
      <div style={{ position: 'absolute', left: 960, top: 250, width: 830, background: J.navy, borderRadius: 20, padding: '26px 32px', opacity: sp(frame, W('V4', 'Alphabet')) }}>
        <Kick color={J.gold}>Beurswaarde Alphabet · 8 februari 2023</Kick>
        <svg width="760" height="300"><polyline points={pts.map(([x, y]) => `${40 + x},${y + 20}`).join(' ')} fill="none" stroke={p > 0.5 ? '#E8857C' : '#8FB3DE'} strokeWidth="8" strokeLinejoin="round" />
          <text x="40" y={290} fontFamily={FONT} fontWeight="700" fontSize="40" fill="#E8857C" opacity={p}>−100 mld $ op één dag</text></svg>
      </div>
      <JBanner at={W('V4', 'De les')} top={700} size={40}>Veiligheid wordt een concurrentienadeel: een race naar beneden.</JBanner>
    </AbsoluteFill>
  );
};

const Why = () => {
  const frame = useCurrentFrame();
  const r = [['Schade', 'Bedrijven dragen niet de volle kosten.', 'Bedrijven dragen'], ['Kennis', 'Gebruikers weten minder dan de maker.', 'Gebruikers weten'], ['Macht', 'Je kunt niet onderhandelen met een platform.', 'Een gebruiker'], ['Race', 'Concurrentie drukt de veiligheid omlaag.', 'concurrentie drukt']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V5')} kicker="Waarom reguleren?">Vier redenen</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 260, width: 1664, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
        {r.map(([t, s, w], i) => { const a = sp(frame, W('V5', w)); return (
          <div key={t} style={{ ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `10px solid ${i === 3 ? J.red : J.blue}`, borderRadius: 18, padding: '26px 32px' }}>
            <T size={42} weight={700} color={J.navy}>{t}</T><T size={32} color={J.ink} style={{ marginTop: 6 }}>{s}</T></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const Models = () => {
  const frame = useCurrentFrame();
  const M = [['V6', 'Zelfregulering', 'De sector maakt eigen normen', 'snel, flexibel', 'de slager keurt zijn eigen vlees', 'Google, 2019: ethische raad na negen dagen opgeheven', J.red],
    ['V7', 'Per sector', 'Bestaande toezichthouders', 'kennis van het domein', 'versnipperd, gaten', 'Medicijnen, banken: elk hun eigen toezicht', J.gold],
    ['V8', 'Horizontaal', 'Eén AI-wet, regels naar risico', 'volledig, duidelijk', 'kan remmen, loopt achter', 'EU: de AI-verordening', J.blue],
    ['V9', 'Adaptief', 'Proeftuin onder toezicht', 'leert van de praktijk', 'duur; groten profiteren', 'Sandbox: testen en bijsturen', J.green]];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V6')} kicker="Vier manieren om AI te reguleren">Wie houdt toezicht, en hoe?</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 250, width: 1664, display: 'flex', gap: 20 }}>
        {M.map(([k, t, s, plus, min, vb, c], i) => { const a = sp(frame, F(k, 0)); const on = frame >= F(k, 0) && (i === 3 || frame < F(M[i + 1][0], 0)); return (
          <div key={t} style={{ flex: 1, ...rise(a), background: J.card, border: `3px solid ${on ? c : J.line}`, borderTop: `12px solid ${c}`, borderRadius: 18, padding: '22px 24px', minHeight: 520, boxShadow: on ? '0 16px 40px rgba(0,32,96,.15)' : 'none' }}>
            <Kick>Model {i + 1}</Kick><T size={40} weight={700} color={J.navy} style={{ marginTop: 6 }}>{t}</T><T size={27} color={J.ink} style={{ marginTop: 8 }}>{s}</T>
            <T size={27} weight={700} color={J.green} style={{ marginTop: 14 }}>+ {plus}</T><T size={27} weight={700} color={J.red} style={{ marginTop: 6 }}>− {min}</T>
            <div style={{ background: J.ice, borderRadius: 12, padding: '12px 16px', marginTop: 16 }}><T size={24} color={J.navy}>{vb}</T></div></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const Blocs = () => {
  const frame = useCurrentFrame();
  const B = [['VS', 'Innovatie eerst', 'Geen federale AI-wet', 'Verenigde Staten', J.blue], ['EU', 'Voorzorg', 'Eén wet: de AI-verordening', 'Europese Unie', J.gold], ['China', 'Controle door de staat', 'Regels voor generatieve AI; labelplicht', 'En China', J.red]];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V10')} kicker="Drie wegen, en Suriname">Innovatie, voorzorg of controle?</JTitle>
      <Switch style={{ left: 128, top: 250, width: 1664, height: 620 }} items={[
        [at('V10'), <div style={{ display: 'flex', gap: 22 }}>{B.map(([t, l, s, w, c]) => { const a = sp(frame, W('V10', w)); return (
          <div key={t} style={{ flex: 1, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `12px solid ${c}`, borderRadius: 18, padding: '28px 30px', minHeight: 380 }}>
            <T size={60} weight={700} color={J.navy}>{t}</T><T size={34} weight={700} color={J.dblue} style={{ marginTop: 8 }}>{l}</T><T size={30} color={J.ink} style={{ marginTop: 14 }}>{s}</T></div>); })}</div>],
        [at('V11'), <div style={{ background: J.navy, borderRadius: 20, padding: '34px 40px' }}>
          <Kick color={J.gold}>Suriname</Kick>
          {[['Geen AI-wet', 'Er is nog geen AI-wet'], ['Privacywet: al jaren een ontwerp bij De Nationale Assemblée', 'de privacywet'], ['Augustus 2026: met UNESCO in kaart hoe klaar het land is voor AI', 'Sinds augustus'], ['Basis voor een nationale AI-strategie', 'Dat moet']].map(([t, w], i) => (
            <T key={t} size={38} weight={i === 3 ? 700 : 400} color={i === 3 ? J.gold : '#fff'} style={{ marginTop: 18, opacity: sp(frame, W('V11', w)) }}>• {t}</T>))}</div>],
        [at('V12'), <div style={{ display: 'flex', gap: 26, alignItems: 'center' }}>
          <div style={{ flex: 1, background: J.card, border: `2px solid ${J.line}`, borderRadius: 18, padding: '28px 32px' }}><Kick color={J.slate}>Zonder wet gelden vooral</Kick>
            <T size={38} weight={700} color={J.navy} style={{ marginTop: 10, opacity: sp(frame, W('V12', 'de voorwaarden')) }}>1 · de voorwaarden van de leverancier</T>
            <T size={38} weight={700} color={J.navy} style={{ marginTop: 10, opacity: sp(frame, W('V12', 'wat de winkel')) }}>2 · wat de winkel zelf afspreekt</T></div>
          <div style={{ flex: 1, opacity: sp(frame, W('V12', 'Daarom')), background: J.navy, borderRadius: 18, padding: '30px 36px' }}><Kick color={J.gold}>Jullie beleidsregel (H7)</Kick><T size={44} weight={700} color="#fff" style={{ marginTop: 10 }}>Zolang er geen wet is, is dat de regel.</T></div></div>],
      ]} />
    </AbsoluteFill>
  );
};

const Deficit = () => {
  const frame = useCurrentFrame();
  const inside = sp(frame, W('V13', 'Zo kan'));
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V13')} kicker="Het democratisch tekort">Wie het raakt, zit zelden aan tafel</JTitle>
      <svg width="1664" height="560" style={{ position: 'absolute', left: 128, top: 250 }}>
        <ellipse cx="520" cy="300" rx="360" ry="130" fill={J.navy} />
        <text x="520" y="310" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="32" fill={J.gold}>ingenieurs · bestuurders · toezichthouders</text>
        {[0, 1, 2, 3, 4].map((i) => <Person key={i} x={220 + i * 150} y={150} s={1.6} col={J.dblue} />)}
        {[0, 1, 2, 3].map((i) => <Person key={`b${i}`} x={1080 + i * 130 - 300 * inside} y={330 - 120 * inside} s={1.6} col={J.gold} />)}
        <text x="1260" y="470" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="30" fill={J.slate} opacity={1 - inside}>wie het raakt</text>
        <g opacity={inside}><rect x="1000" y="430" width="620" height="90" rx="16" fill={J.card} stroke={J.green} strokeWidth="4" /><text x="1310" y="486" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="30" fill={J.green}>België, 2024: 60 gelote burgers geven advies</text></g>
      </svg>
    </AbsoluteFill>
  );
};

const NowYou = () => {
  const frame = useCurrentFrame();
  const st = [['Van welke leverancier hangt jullie oplossing af?', 'Van welke'], ['Welke regels gelden er nu, ook zonder wet?', 'Welke regels'], ['Wat zet je daarom zelf in jullie beleidsregel?', 'En wat']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('N1')} kicker="Opdracht" size={68}>Nu jij</JTitle>
      {st.map(([t, w], i) => { const a = sp(frame, W('N1', w)); return (
        <div key={i} style={{ position: 'absolute', left: 128, top: 250 + i * 170, width: 1664, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderRadius: 20, padding: '28px 38px', display: 'flex', gap: 30, alignItems: 'center' }}>
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 64, color: J.blue, width: 50 }}>{i + 1}</div><T size={42} color={J.navy} weight={700}>{t}</T></div>); })}
    </AbsoluteFill>
  );
};

export const Clip20b = () => (
  <Root scenes={[
    ['V0', <Intro />], ['V1', <Shop />], ['V2', <Concentration />], ['V4', <Race />], ['V5', <Why />], ['V6', <Models />],
    ['Q1', <QuizN n={1} q="Q1" a="Q1b" question="Stel: de Centrale Bank gaat ook de AI-kredietmodellen van banken controleren. Welk model is dat?" options={['A. Zelfregulering', 'B. Regulering per sector']} good={1} note={<>B: <span style={{ color: J.gold }}>een bestaande toezichthouder neemt AI mee in zijn domein</span></>} />],
    ['V10', <Blocs />], ['V13', <Deficit />],
    ['Q2', <QuizN n={2} q="Q2" a="Q2b" question="Welke manier van reguleren leert het meest van de praktijk, maar kost ook het meest?" options={['A. Horizontale regulering', 'B. Adaptieve regulering in een proeftuin']} good={1} note={<>B: <span style={{ color: J.gold }}>testen onder toezicht, en bijsturen</span></>} />],
    ['N1', <NowYou />],
  ]} />
);
