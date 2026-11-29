// Generiek Janssen-sjabloon voor de korte kennisclips (1, 11–22): scènes uit een JSON-spec (gen_lib.py).
// Een scène: { key, kicker, title, panels: [ { at, kind, ... } ], banner: { t, k, w } }.
// Paneelsoorten: cards, table, quote, compare, ladder, flow. Quiz: { kind: 'quiz', key, a, question, options, good, note }.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';
import { clamp, fade } from './wk1_kit';
import { J, FONT, JTitle, JBanner, makeJKit } from './janssen_kit';
import { sp, makeW, T, Kick, Switch } from './janssen_parts';

const ACC = { blue: J.blue, gold: J.gold, green: J.green, red: J.red, navy: J.navy, dblue: J.dblue, orange: '#C26A1E' };
const rise = (s) => ({ opacity: s, transform: `translateY(${(1 - s) * 30}px)` });

export const makeGeneric = (timing, spec) => {
  const { F, QuizN, Root } = makeJKit(timing);
  const W = makeW(timing.cues.reduce((m, c) => ({ ...m, [c.key]: c }), {}), F);
  const when = (it, at, i, step = 0.7) => (it.w ? W(it.k || at, it.w) : F(it.k || at, 0.4 + i * step));

  const Cards = ({ p }) => {
    const frame = useCurrentFrame();
    const cols = p.cols || p.items.length;
    const size = p.size || (cols >= 4 ? 38 : 46);
    return (
      <div style={{ display: 'grid', gridTemplateColumns: `repeat(${cols}, 1fr)`, gap: 22 }}>
        {p.items.map((it, i) => {
          const a = sp(frame, when(it, p.at, i)); const c = ACC[it.accent || p.accent || 'blue']; const dark = it.dark;
          return (
            <div key={i} style={{ ...rise(a), background: dark ? J.navy : J.card, border: `2px solid ${dark ? J.navy : J.line}`, borderTop: `10px solid ${dark ? J.gold : c}`, borderRadius: 18, padding: '28px 32px', minHeight: p.minH || 200 }}>
              {(it.label || p.num) && <Kick color={dark ? J.gold : J.blue}>{it.label || `${p.numLabel || ''}${i + 1}`}</Kick>}
              <T size={size} weight={700} color={dark ? '#fff' : J.navy} style={{ marginTop: 6 }}>{it.t}</T>
              {it.s && <T size={p.sub || 32} color={dark ? J.onNavyMuted : J.ink} style={{ marginTop: 8 }}>{it.s}</T>}
            </div>);
        })}
      </div>);
  };

  const Table = ({ p }) => {
    const frame = useCurrentFrame();
    const cols = p.widths || p.head.map(() => `${100 / p.head.length}%`);
    const cell = (x, j, head) => <div style={{ width: cols[j], padding: `${p.pad || 20}px 26px`, fontFamily: FONT, fontSize: p.size || 36, fontWeight: head || j === 0 ? 700 : 400, color: head ? '#fff' : J.navy, lineHeight: 1.2 }}>{x}</div>;
    return (
      <div style={{ border: `2px solid ${J.line}`, borderRadius: 16, overflow: 'hidden', background: J.card }}>
        <div style={{ display: 'flex', background: J.navy }}>{p.head.map((h, j) => cell(h, j, true))}</div>
        {p.rows.map((r, i) => { const a = sp(frame, when(r, p.at, i)); return (
          <div key={i} style={{ display: 'flex', borderTop: `1px solid ${J.line}`, background: r.hi ? '#FDF6E3' : J.card, ...rise(a) }}>{r.c.map((x, j) => cell(x, j, false))}</div>); })}
      </div>);
  };

  const Quote = ({ p }) => {
    const frame = useCurrentFrame(); const a = sp(frame, when(p, p.at, 0));
    return (
      <div style={{ ...rise(a), background: p.light ? J.card : J.navy, border: p.light ? `2px solid ${J.line}` : 'none', borderLeft: `12px solid ${J.gold}`, borderRadius: 20, padding: '34px 42px' }}>
        {p.label && <Kick color={p.light ? J.blue : J.gold}>{p.label}</Kick>}
        <T size={p.size || 52} weight={700} color={p.light ? J.navy : '#fff'} style={{ marginTop: 10 }}>{p.text}</T>
        {p.sub && <T size={34} color={p.light ? J.slate : J.onNavyMuted} style={{ marginTop: 16, opacity: sp(frame, p.subW ? W(p.subK || p.at, p.subW) : when(p, p.at, 0) + 20) }}>{p.sub}</T>}
      </div>);
  };

  const Compare = ({ p }) => {
    const frame = useCurrentFrame();
    const col = (c, side) => (
      <div style={{ flex: 1, background: c.dark ? J.navy : J.card, border: `2px solid ${c.dark ? J.navy : J.line}`, borderTop: `10px solid ${ACC[c.accent || (side ? 'gold' : 'blue')]}`, borderRadius: 18, padding: '30px 34px', minHeight: 300, opacity: sp(frame, when(c, p.at, side)) }}>
        <Kick color={c.dark ? J.gold : J.blue}>{c.label || ''}</Kick>
        <T size={46} weight={700} color={c.dark ? '#fff' : J.navy} style={{ marginTop: 8 }}>{c.t}</T>
        {(c.items || []).map((it, i) => <T key={i} size={36} color={c.dark ? '#fff' : J.ink} style={{ marginTop: 16, ...rise(sp(frame, when(it, p.at, i + side * 3))) }}>• {it.t}</T>)}
      </div>);
    return <div style={{ display: 'flex', gap: 28 }}>{col(p.left, 0)}{col(p.right, 1)}</div>;
  };

  const Ladder = ({ p }) => {
    const frame = useCurrentFrame();
    const cols = [J.blue, J.dblue, J.navy, J.red, J.gold];
    return (
      <div style={{ display: 'flex', flexDirection: 'column-reverse', gap: 14 }}>
        {p.items.map((it, i) => { const a = sp(frame, when(it, p.at, i)); return (
          <div key={i} style={{ ...rise(a), marginLeft: i * 110, width: 1300, display: 'flex', border: `2px solid ${J.line}`, borderRadius: 16, overflow: 'hidden' }}>
            <div style={{ width: 100, background: ACC[it.accent] || cols[i % 5], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 48, color: '#fff' }}>{it.n || i + 1}</div>
            <div style={{ flex: 1, background: J.card, padding: '20px 28px' }}><T size={40} weight={700} color={J.navy}>{it.t}</T>{it.s && <T size={30} color={J.slate}>{it.s}</T>}</div></div>); })}
      </div>);
  };

  const Flow = ({ p }) => {
    const frame = useCurrentFrame();
    return (
      <div style={{ display: 'flex', alignItems: 'stretch', gap: 0 }}>
        {p.items.map((it, i) => { const a = sp(frame, when(it, p.at, i)); const hi = it.hi; return (
          <React.Fragment key={i}>
            {i > 0 && <div style={{ width: 46, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 40, color: J.blue, opacity: a }}>→</div>}
            <div style={{ flex: 1, ...rise(a), background: hi ? J.navy : J.card, border: `2px solid ${hi ? J.navy : J.line}`, borderRadius: 16, padding: '30px 20px', minHeight: 200, textAlign: 'center' }}>
              <T size={p.size || 40} weight={700} color={hi ? J.gold : J.navy}>{it.t}</T>{it.s && <T size={28} color={hi ? J.onNavyMuted : J.slate} style={{ marginTop: 6 }}>{it.s}</T>}</div>
          </React.Fragment>); })}
      </div>);
  };

  const PANEL = { cards: Cards, table: Table, quote: Quote, compare: Compare, ladder: Ladder, flow: Flow };
  const panelEl = (p, sceneKey) => {
    const q = { ...p, at: p.at || sceneKey }; const C = PANEL[q.kind];
    if (q.extra) return <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}><C p={q} />{panelEl({ ...q.extra, at: q.extra.at || q.at }, sceneKey)}</div>;
    return <C p={q} />;
  };

  const Intro = () => {
    const frame = useCurrentFrame(); const s = sp(frame, 4);
    const g = interpolate(frame, [20, 80], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ background: `radial-gradient(1300px 900px at 78% 25%, #1A3D86 0%, ${J.navy} 62%)` }}>
        <div style={{ position: 'absolute', left: 140, top: 250, opacity: s }}><Kick color={J.gold} style={{ fontSize: 30 }}>{spec.clip} · AI &amp; Ethics · {spec.blok}</Kick></div>
        <div style={{ position: 'absolute', left: 140, top: 300, width: 1100, fontFamily: FONT, fontWeight: 700, fontSize: spec.titleSize || 120, lineHeight: 1.02, color: '#fff', opacity: s, transform: `translateY(${(1 - s) * 40}px)` }}>
          {spec.title.map((l, i) => <div key={i}>{l}</div>)}</div>
        {spec.sub && <div style={{ position: 'absolute', left: 140, top: 320 + spec.title.length * (spec.titleSize || 120) * 1.04, fontFamily: FONT, fontWeight: 700, fontSize: 50, color: J.gold, opacity: s }}>{spec.sub}</div>}
        <svg width="520" height="420" style={{ position: 'absolute', left: 1280, top: 320, opacity: fade(frame, 18, 30) }}>
          {[0, 1, 2, 3].map((i) => <rect key={i} x={40 + i * 110} y={360 - (i + 1) * 80 * g} width="80" height={(i + 1) * 80 * g} rx="10" fill={i === 3 ? J.gold : '#8FB3DE'} opacity={0.5 + i * 0.15} />)}
        </svg>
      </AbsoluteFill>);
  };

  const Scene = ({ s }) => {
    const panels = s.panels || [];
    return (
      <AbsoluteFill style={{ background: J.bg }}>
        <JTitle at={F(s.key, -0.2)} kicker={s.kicker} size={s.titleSize || 64}>{s.title}</JTitle>
        {panels.length === 1
          ? <div style={{ position: 'absolute', left: 128, top: s.top || 260, width: 1664 }}>{panelEl(panels[0], s.key)}</div>
          : <Switch style={{ left: 128, top: s.top || 260, width: 1664, height: 560 }} items={panels.map((p) => [F(p.at || s.key, -0.2), panelEl(p, s.key)])} />}
        {s.banner && <JBanner at={s.banner.w ? W(s.banner.k || s.key, s.banner.w) : F(s.banner.k || s.key, 0.5)} top={s.banner.top || 700} size={38}>{s.banner.t}</JBanner>}
      </AbsoluteFill>);
  };

  const NowYou = ({ s }) => {
    const frame = useCurrentFrame();
    return (
      <AbsoluteFill style={{ background: J.bg }}>
        <JTitle at={F(s.key, -0.2)} kicker="Opdracht" size={68}>Nu jij</JTitle>
        {s.items.map((it, i) => { const a = sp(frame, when(it, s.key, i, 1.5)); return (
          <div key={i} style={{ position: 'absolute', left: 128, top: 240 + i * 160, width: 1664, ...rise(a), background: J.card, border: `2px solid ${J.line}`, borderRadius: 20, padding: '26px 38px', display: 'flex', gap: 30, alignItems: 'center' }}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 60, color: J.blue, width: 50 }}>{i + 1}</div><T size={40} color={J.navy} weight={700}>{it.t}</T></div>); })}
      </AbsoluteFill>);
  };

  let qn = 0;
  const scenes = [['V0', <Intro />]].concat(spec.scenes.map((s) => {
    if (s.kind === 'quiz') { qn += 1; return [s.key, <QuizN n={qn} q={s.key} a={s.a} question={s.question} options={s.options} good={s.good} note={s.note ? <span style={{ color: J.gold }}>{s.note}</span> : null} />]; }
    if (s.kind === 'nowyou') return [s.key, <NowYou s={s} />];
    return [s.key, <Scene s={s} />];
  }));
  return () => <Root scenes={scenes} />;
};
