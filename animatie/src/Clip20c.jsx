// Kennisclip 20c · Zelfde techniek, ander risico (blok 2). Script: clip20c/build.py; timing: src/timing_c20c.json.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';
import timing from './timing_c20c.json';
import { clamp, fade } from './wk1_kit';
import { J, FONT, JTitle, JBanner, makeJKit } from './janssen_kit';
import { sp, makeW, T, Kick, Person, Switch } from './janssen_parts';

const { cue, F, QuizN, Root } = makeJKit(timing);
const W = makeW(cue, F);
const at = (k, o = -0.2) => F(k, o);
const rise = (s) => ({ opacity: s, transform: `translateY(${(1 - s) * 30}px)` });
const ORANGE = '#C26A1E';

const Intro = () => {
  const frame = useCurrentFrame(); const s = sp(frame, 4);
  const g = interpolate(frame, [20, 80], [0, 1], clamp);
  const cols = [J.green, J.gold, ORANGE, J.red];
  return (
    <AbsoluteFill style={{ background: `radial-gradient(1300px 900px at 78% 25%, #1A3D86 0%, ${J.navy} 62%)` }}>
      <div style={{ position: 'absolute', left: 140, top: 250, opacity: s }}><Kick color={J.gold} style={{ fontSize: 30 }}>Kennisclip 20c · AI &amp; Ethics · blok 2</Kick></div>
      <div style={{ position: 'absolute', left: 140, top: 300, fontFamily: FONT, fontWeight: 700, fontSize: 124, lineHeight: 1.02, color: '#fff', opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>Zelfde techniek,<br />ander risico</div>
      <svg width="560" height="420" style={{ position: 'absolute', left: 1240, top: 320, opacity: fade(frame, 18, 30) }}>
        {cols.map((c, i) => <rect key={i} x={i * 130} y={360 - (i + 1) * 80 * g} width="100" height={(i + 1) * 80 * g} rx="10" fill={c} />)}
      </svg>
    </AbsoluteFill>
  );
};

const Phone = () => {
  const frame = useCurrentFrame();
  const open = interpolate(frame, [F('V1', 1.5), F('V1', 2.5)], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V1')} kicker="Gezichtsherkenning">Je telefoon gaat open</JTitle>
      <svg width="1664" height="600" style={{ position: 'absolute', left: 128, top: 240 }}>
        <rect x="560" y="20" width="320" height="560" rx="44" fill={J.navy} />
        <rect x="580" y="60" width="280" height="480" rx="26" fill={open > 0.5 ? '#E3ECF7' : '#16336E'} />
        <g transform="translate(720,260)"><circle r="80" fill="none" stroke={open > 0.5 ? J.green : '#8FB3DE'} strokeWidth="8" strokeDasharray="30 18" />
          <circle cx="-26" cy="-14" r="8" fill={open > 0.5 ? J.green : '#8FB3DE'} /><circle cx="26" cy="-14" r="8" fill={open > 0.5 ? J.green : '#8FB3DE'} />
          <path d="M-30 26 Q0 50 30 26" stroke={open > 0.5 ? J.green : '#8FB3DE'} strokeWidth="8" fill="none" strokeLinecap="round" /></g>
        <text x="720" y="440" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="34" fill={J.green} opacity={open}>ontgrendeld ✓</text>
        <g opacity={sp(frame, W('V1', 'Een fout'))}><rect x="980" y="200" width="620" height="200" rx="20" fill={J.card} stroke={J.line} strokeWidth="2" />
          <text x="1010" y="270" fontFamily={FONT} fontWeight="700" fontSize="36" fill={J.navy}>Fout? Vervelend.</text>
          <text x="1010" y="330" fontFamily={FONT} fontSize="32" fill={J.slate}>Je hebt je pincode.</text>
          <rect x="1010" y="350" width="140" height="34" rx="17" fill={J.green} /><text x="1080" y="375" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="22" fill="#fff">LAAG</text></g>
      </svg>
    </AbsoluteFill>
  );
};

const Ladder = () => {
  const frame = useCurrentFrame();
  const L = [['Laag', 'Je telefoon ontgrendelen', 'Een fout is vervelend', J.green, 'V2', 'Dezelfde'],
    ['Middel', 'Camera’s in de stad · Safe City', 'Ten onrechte gevolgd', J.gold, 'V2', 'Volgens de minister'],
    ['Hoog', 'Instappen in een vliegtuig', 'Je reis kwijt, of erger', ORANGE, 'V2', 'Bij het instappen'],
    ['Extreem', 'Een doelwit kiezen bij een aanval', 'Een leven', J.red, 'V2', 'En wie']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V2')} kicker="De risicoladder">Het risico zit in de context, niet in de techniek</JTitle>
      <Switch style={{ left: 128, top: 240, width: 1664, height: 640 }} items={[
        [at('V2'), <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>{L.map(([n, t, s, c, k, w], i) => { const a = sp(frame, W(k, w)); return (
          <div key={n} style={{ display: 'flex', alignItems: 'center', gap: 24, ...rise(a) }}>
            <div style={{ width: 260 + i * 120, background: c, borderRadius: 14, padding: '20px 26px' }}><T size={36} weight={700} color={c === J.gold ? J.navy : '#fff'}>{n}</T></div>
            <div><T size={36} weight={700} color={J.navy}>{t}</T><T size={28} color={J.slate}>{s}</T></div></div>); })}
          <T size={26} color={J.slate} style={{ marginTop: 6, opacity: sp(frame, W('V2', 'Volgens')) }}>Safe City: kentekens, voertuigen en gezichten (minister Monorath, Waterkant, 5 juli 2026)</T></div>],
        [at('V3'), <div style={{ display: 'flex', gap: 28, alignItems: 'stretch' }}>
          {[['Een film voor vanavond', 'Laag risico', J.green, 'een film'], ['Een medische behandeling', 'Hoog risico', J.red, 'of een medische']].map(([t, l, c, w]) => { const a = sp(frame, W('V3', w)); return (
            <div key={t} style={{ flex: 1, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderTop: `12px solid ${c}`, borderRadius: 18, padding: '30px 34px' }}>
              <Kick color={J.slate}>AI raadt aan</Kick><T size={48} weight={700} color={J.navy} style={{ marginTop: 10 }}>{t}</T><T size={34} weight={700} color={c} style={{ marginTop: 14 }}>{l}</T></div>); })}
        </div>],
      ]} />
      <JBanner at={W('V3', 'Wat verandert')} top={760} size={40}>Dezelfde techniek. Wat verandert: de context, en wat er op het spel staat.</JBanner>
    </AbsoluteFill>
  );
};

const Factors = () => {
  const frame = useCurrentFrame();
  const f = [['Niet terug te draaien', 'De schade'], ['Raakt veel mensen', 'Het raakt'], ['Niemand ziet hoe het beslist', 'Niemand'], ['Geen mens kijkt mee', 'Geen mens'], ['Wie het raakt, heeft weinig macht', 'Wie het raakt'], ['Het systeem handelt zelf (agent)', 'En het systeem']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V4')} kicker="Wat het risico verhoogt">Zes factoren</JTitle>
      <Switch style={{ left: 128, top: 250, width: 1664, height: 620 }} items={[
        [at('V4'), <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 22 }}>{f.map(([t, w], i) => { const a = sp(frame, W('V4', w)); return (
          <div key={t} style={{ ...rise(a), background: i === 5 ? J.navy : J.card, border: `2px solid ${i === 5 ? J.navy : J.line}`, borderRadius: 18, padding: '30px 30px', minHeight: 200 }}>
            <T size={56} weight={700} color={i === 5 ? J.gold : J.blue}>{i + 1}</T><T size={36} weight={700} color={i === 5 ? '#fff' : J.navy} style={{ marginTop: 6 }}>{t}</T></div>); })}</div>],
        [at('V5'), <div style={{ background: J.navy, borderRadius: 20, padding: '34px 40px' }}>
          <Kick color={J.gold}>De AI-verordening van de EU</Kick><T size={44} weight={700} color="#fff" style={{ marginTop: 10 }}>Hoog risico hangt aan de toepassing, niet aan de techniek.</T>
          <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap', marginTop: 26 }}>{['krediet', 'werving', 'onderwijs', 'politie', 'migratie'].map((t, i) => (
            <div key={t} style={{ opacity: sp(frame, W('V5', t)), background: J.gold, color: J.navy, fontFamily: FONT, fontWeight: 700, fontSize: 36, borderRadius: 999, padding: '10px 28px' }}>{t}</div>))}</div></div>],
      ]} />
    </AbsoluteFill>
  );
};

const Care = () => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [W('V6', 'Zonder'), W('V6', 'Zonder') + 60], [0, 1], clamp);
  const v = 17.7 + (46.5 - 17.7) * p;
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V6')} kicker="Domein 1 · zorg">Als een fout je gezondheid kost</JTitle>
      <Switch style={{ left: 128, top: 240, width: 1664, height: 640 }} items={[
        [at('V6'), <div style={{ display: 'flex', gap: 30 }}>
          <div style={{ flex: 1, background: J.card, border: `2px solid ${J.line}`, borderRadius: 18, padding: '28px 32px' }}>
            <Kick color={J.slate}>VS · Science, 2019</Kick>
            <div style={{ display: 'flex', gap: 20, alignItems: 'center', marginTop: 20, opacity: sp(frame, W('V6', 'aan de hand')) }}>
              <div style={{ background: J.ice, border: `3px dashed ${J.gold}`, borderRadius: 14, padding: '14px 22px' }}><T size={34} weight={700} color={J.navy}>zorgbehoefte</T></div><T size={30} color={J.slate}>gemeten aan</T>
              <div style={{ background: J.blue, borderRadius: 14, padding: '14px 22px' }}><T size={34} weight={700} color="#fff">zorgkosten</T></div></div>
            <T size={32} color={J.ink} style={{ marginTop: 26, opacity: sp(frame, W('V6', 'Aan zwarte')) }}>Aan zwarte patiënten werd minder uitgegeven, dus leken ze gezonder dan ze waren.</T></div>
          <div style={{ flex: 0.8, background: J.navy, borderRadius: 18, padding: '28px 32px', opacity: sp(frame, W('V6', 'Zonder')) }}>
            <Kick color={J.gold}>Aandeel zwarte patiënten in extra zorg</Kick>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 130, color: '#fff', marginTop: 10 }}>{v.toFixed(1).replace('.', ',')}%</div>
            <div style={{ height: 30, background: '#16336E', borderRadius: 15, marginTop: 10 }}><div style={{ width: `${v * 1.6}%`, height: 30, background: J.gold, borderRadius: 15 }} /></div>
            <T size={26} color={J.onNavyMuted} style={{ marginTop: 14 }}>zonder de vertekening: van 17,7% naar 46,5%</T></div></div>],
        [at('V7'), <div style={{ display: 'flex', gap: 30 }}>
          <div style={{ flex: 1, background: J.card, border: `2px solid ${J.line}`, borderTop: `12px solid ${J.red}`, borderRadius: 18, padding: '28px 32px' }}>
            <Kick color={J.slate}>Sepsismodel · VS, 2021</Kick>
            <svg width="400" height="300" style={{ marginTop: 10 }}>{Array.from({ length: 12 }).map((_, i) => <circle key={i} cx={50 + (i % 4) * 100} cy={50 + Math.floor(i / 4) * 100} r="34" fill={i < 8 && frame > W('V7', 'miste') + i * 3 ? J.red : J.blue} />)}</svg>
            <T size={34} weight={700} color={J.red}>Twee derde van de gevallen gemist</T></div>
          <div style={{ flex: 1, opacity: sp(frame, W('V7', 'In Suriname')), background: J.navy, borderRadius: 18, padding: '30px 34px' }}>
            <Kick color={J.gold}>Suriname · 2026</Kick><T size={40} weight={700} color="#fff" style={{ marginTop: 10 }}>AZP en RGD stappen over op het digitale patiëntdossier.</T>
            <T size={36} weight={700} color={J.gold} style={{ marginTop: 22, opacity: sp(frame, W('V7', 'Mag dat')) }}>Mag dat later een model trainen?</T>
            <T size={30} color={J.onNavyMuted} style={{ marginTop: 10, opacity: sp(frame, W('V7', 'Er is nog')) }}>Er is nog geen privacywet.</T></div></div>],
      ]} />
    </AbsoluteFill>
  );
};

const Police = () => {
  const frame = useCurrentFrame();
  const t = Math.max(0, frame - F('V8', 3)) / 30;
  const node = (x, y, lab, a) => (<g opacity={a}><circle cx={x} cy={y} r="90" fill={J.card} stroke={J.blue} strokeWidth="5" /><text x={x} y={y + 10} textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="28" fill={J.navy}>{lab}</text></g>);
  const a1 = sp(frame, W('V8', 'stuurt')), a2 = sp(frame, W('V8', 'Dat geeft')), a3 = sp(frame, W('V8', 'en dus'));
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V8')} kicker="Domein 2 · politie">Als een fout je vrijheid kost</JTitle>
      <svg width="900" height="600" style={{ position: 'absolute', left: 128, top: 240 }}>
        <g transform={`rotate(${(t * 30) % 360} 450 300)`} opacity={a3}><circle cx="450" cy="300" r="200" fill="none" stroke={J.gold} strokeWidth="6" strokeDasharray="24 18" /></g>
        {node(450, 110, 'oude cijfers', a1)}{node(640, 420, 'patrouilles', a1)}{node(260, 420, 'registraties', a2)}
        <text x="450" y="310" textAnchor="middle" fontFamily={FONT} fontWeight="700" fontSize="34" fill={J.red} opacity={a3}>feedbacklus</text>
      </svg>
      <div style={{ position: 'absolute', left: 1080, top: 260, width: 710, display: 'flex', flexDirection: 'column', gap: 22 }}>
        <div style={{ ...rise(sp(frame, W('V8', 'In een Amerikaanse'))), background: J.card, border: `2px solid ${J.line}`, borderLeft: `10px solid ${J.red}`, borderRadius: 16, padding: '22px 28px' }}>
          <Kick color={J.slate}>VS · The Markup, 2023</Kick><T size={34} weight={700} color={J.navy} style={{ marginTop: 6 }}>Minder dan 0,5% van de voorspellingen klopte</T></div>
        <div style={{ ...rise(sp(frame, W('V8', 'In de Europese'))), background: J.navy, borderRadius: 16, padding: '22px 28px' }}>
          <Kick color={J.gold}>EU · sinds februari 2025</Kick><T size={32} weight={700} color="#fff" style={{ marginTop: 6 }}>Verboden: voorspellen of iemand een strafbaar feit pleegt, alleen op basis van een profiel</T></div>
      </div>
    </AbsoluteFill>
  );
};

const Social = () => {
  const frame = useCurrentFrame();
  const posts = [['😡 Schandalig!! Deel dit!', 92], ['Fijne dag op de markt', 12], ['😡 Zij zijn de schuld!', 88], ['Nieuwe bibliotheek open', 9]];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V9')} kicker="Domein 3 · sociale media">Als een fout een samenleving raakt</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 250, width: 760 }}>
        <Kick color={J.slate}>Tijdlijn · gesorteerd op reacties</Kick>
        {[...posts].sort((a, b) => (frame > W('V9', 'laat boze') ? b[1] - a[1] : 0)).map(([t, n]) => (
          <div key={t} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: J.card, border: `2px solid ${n > 50 ? J.red : J.line}`, borderRadius: 14, padding: '16px 22px', marginTop: 12, opacity: sp(frame, F('V9', 1)) }}>
            <T size={30} weight={700} color={J.navy}>{t}</T><T size={28} weight={700} color={n > 50 ? J.red : J.slate}>{n * 37} reacties</T></div>))}
      </div>
      <div style={{ position: 'absolute', left: 960, top: 260, width: 830, display: 'flex', flexDirection: 'column', gap: 22 }}>
        <div style={{ ...rise(sp(frame, W('V9', 'In Myanmar'))), background: J.card, border: `2px solid ${J.line}`, borderLeft: `10px solid ${J.red}`, borderRadius: 16, padding: '22px 28px' }}>
          <Kick color={J.slate}>Myanmar · Amnesty International, 2022</Kick><T size={32} weight={700} color={J.navy} style={{ marginTop: 6 }}>De algoritmes van Facebook versterkten de haat tegen de Rohingya</T></div>
        <div style={{ ...rise(sp(frame, W('V9', 'En in Suriname'))), background: J.navy, borderRadius: 16, padding: '22px 28px' }}>
          <Kick color={J.gold}>Suriname · april 2025</Kick><T size={32} weight={700} color="#fff" style={{ marginTop: 6 }}>Aangifte om een AI-video met een nagemaakte stem, zes weken voor de verkiezingen</T></div>
      </div>
    </AbsoluteFill>
  );
};

const Four = () => {
  const frame = useCurrentFrame();
  const q = [['Wie profiteert?', 'Wie profiteert'], ['Wie kan schade lijden?', 'Wie kan'], ['Wat als het misgaat?', 'Wat gebeurt'], ['Wie draagt dan het risico?', 'En wie draagt']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('V10')} kicker="Bij elke toepassing">Vier vragen</JTitle>
      <div style={{ position: 'absolute', left: 128, top: 260, width: 1664, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
        {q.map(([t, w], i) => { const a = sp(frame, W('V10', w)); return (
          <div key={t} style={{ ...rise(a), background: i === 3 ? J.navy : J.card, border: `2px solid ${i === 3 ? J.navy : J.line}`, borderRadius: 18, padding: '34px 36px' }}>
            <T size={48} weight={700} color={i === 3 ? J.gold : J.navy}>{t}</T></div>); })}
      </div>
    </AbsoluteFill>
  );
};

const NowYou = () => {
  const frame = useCurrentFrame();
  const st = [['Hoe hoog staat jullie oplossing op de ladder?', 'Hoe hoog'], ['Welke van de zes factoren gelden?', 'Welke van'], ['Welke maatregel past daarbij?', 'En welke']];
  return (
    <AbsoluteFill style={{ background: J.bg }}>
      <JTitle at={at('N1')} kicker="Opdracht" size={68}>Nu jij</JTitle>
      {st.map(([t, w], i) => { const a = sp(frame, W('N1', w)); return (
        <div key={i} style={{ position: 'absolute', left: 128, top: 250 + i * 170, width: 1664, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderRadius: 20, padding: '28px 38px', display: 'flex', gap: 30, alignItems: 'center' }}>
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 64, color: J.blue, width: 50 }}>{i + 1}</div><T size={42} color={J.navy} weight={700}>{t}</T></div>); })}
    </AbsoluteFill>
  );
};

export const Clip20c = () => (
  <Root scenes={[
    ['V0', <Intro />], ['V1', <Phone />], ['V2', <Ladder />], ['V4', <Factors />],
    ['Q1', <QuizN n={1} q="Q1" a="Q1b" question="Welke toepassing heeft het hoogste risico?" options={['A. Een chatbot die films aanraadt', 'B. Een systeem dat bepaalt welke patiënt als eerste een specialist ziet']} good={1} note={<>B: <span style={{ color: J.gold }}>onomkeerbare schade, weinig macht</span></>} />],
    ['V6', <Care />], ['V8', <Police />], ['V9', <Social />],
    ['Q2', <QuizN n={2} q="Q2" a="Q2b" question="Een politiesysteem stuurt patrouilles naar wijken waar vroeger veel is geregistreerd. Daar wordt nog meer geregistreerd. Hoe heet dit?" options={['A. Een feedbacklus', 'B. Een adversarial aanval']} good={0} note={<>A: <span style={{ color: J.gold }}>het systeem bevestigt zijn eigen verleden</span></>} />],
    ['V10', <Four />], ['N1', <NowYou />],
  ]} />
);
