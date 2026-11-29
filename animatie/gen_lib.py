"""Bouwt een korte kennisclip in het generieke Janssen-sjabloon (src/janssen_generic.jsx).

build(cid, meta, R, scenes, bronnen) schrijft:
  clip<cid>/zinnen.json, clip<cid>/script.md, src/spec_c<cid>.json, src/entry_c<cid>.jsx
en controleert dat elk triggerwoord (w) in de gesproken tekst van de bijbehorende sleutel staat.
R: lijst van (sleutel, gesproken tekst, pauze na). V0 is de titel. Q1/Q1b en Q2/Q2b zijn tussenvragen.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def _check(scenes, text):
    errs = []
    def chk(obj, at):
        if isinstance(obj, dict):
            at2 = obj.get('at', at)
            if 'w' in obj:
                k = obj.get('k', at2)
                if k not in text or obj['w'] not in text[k]:
                    errs.append((k, obj['w']))
            if 'subW' in obj:
                k = obj.get('subK', at2)
                if obj['subW'] not in text.get(k, ''):
                    errs.append((k, obj['subW']))
            for v in obj.values():
                chk(v, at2)
        elif isinstance(obj, list):
            for v in obj:
                chk(v, at)
    for s in scenes:
        if s['key'] not in text:
            errs.append((s['key'], '<sleutel ontbreekt>'))
        chk(s, s['key'])
    return errs


def build(cid, meta, R, scenes, bronnen=''):
    text = {k: t for k, t, _ in R}
    errs = _check(scenes, text)
    if errs:
        raise SystemExit(f'clip {cid}: triggerwoorden niet gevonden: {errs}')
    d = os.path.join(HERE, f'clip{cid}')
    os.makedirs(d, exist_ok=True)
    json.dump([[k, t, p] for k, t, p in R], open(os.path.join(d, 'zinnen.json'), 'w'), ensure_ascii=False, indent=0)
    spec = dict(meta, scenes=scenes)
    json.dump(spec, open(os.path.join(HERE, 'src', f'spec_c{cid}.json'), 'w'), ensure_ascii=False, indent=1)
    comp = f'Clip{cid}'
    open(os.path.join(HERE, 'src', f'entry_c{cid}.jsx'), 'w').write(
        "import { registerRoot, Composition } from 'remotion';\nimport React from 'react';\n"
        "import { makeGeneric } from './janssen_generic';\n"
        f"import t from './timing_c{cid}.json';\nimport s from './spec_c{cid}.json';\n\n"
        "const FPS = 30;\nconst C = makeGeneric(t, s);\n"
        f"const Root = () => (<>\n  <Composition id=\"{comp}\" component={{C}} durationInFrames={{Math.ceil(t.total * FPS)}} fps={{FPS}} width={{1920}} height={{1080}} />\n</>);\n"
        "registerRoot(Root);\n")
    n = sum(len(t) for _, t, _ in R)
    md = [f"## {meta['clip']} · {' '.join(meta['title'])} ({meta['blok']})", '', f'Bronnen: {bronnen}', '', '| Sleutel | Gesproken tekst |', '| --- | --- |']
    md += [f'| {k} | {t} |' for k, t, _ in R] + ['', f'Gesproken tekst: {n} tekens']
    open(os.path.join(d, 'script.md'), 'w').write('\n'.join(md) + '\n')
    print(cid, n, 'tekens', len(R), 'zinnen')
    return n
