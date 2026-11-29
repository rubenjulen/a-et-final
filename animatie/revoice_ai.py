"""Spreekt alleen de zinnen met 'AI' (of 'OpenAI') opnieuw in en past de timing aan, met dezelfde pauzes.
Gebruik: python3 revoice_ai.py src/timing_X.json [...]"""
import json, os, re, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tts_elevenlabs as T
PAT = re.compile(r'\bAI\b|OpenAI')
lex = T.lexicon(); key = os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected'); tot = 0
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
for tf in sys.argv[1:]:
    t = json.load(open(tf)); cues = t['cues']; ad = t['audioDir']
    gaps = [cues[i + 1]['start'] - (cues[i]['start'] + cues[i]['dur']) for i in range(len(cues) - 1)]
    tail = t['total'] - (cues[-1]['start'] + cues[-1]['dur'])
    n = 0
    for c in cues:
        if not PAT.search(c['text']): continue
        out = f"public/{ad}/{c['key']}.mp3"; txt = T.spoken(c['text'], lex)
        body = json.dumps({"text": txt, "model_id": T.MODEL, "language_code": "nl", "voice_settings": {"stability": 0.5}}).encode()
        req = urllib.request.Request(T.URL, data=body, method='POST', headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
        with urllib.request.urlopen(req, timeout=120) as r: data = r.read()
        open(out, 'wb').write(data); c['dur'] = round(dur(out), 3); c['audio'] = True; n += 1; tot += len(txt)
    s = cues[0]['start']
    for i, c in enumerate(cues):
        c['start'] = round(s, 3); s += c['dur'] + (gaps[i] if i < len(gaps) else 0)
    t['total'] = round(cues[-1]['start'] + cues[-1]['dur'] + tail, 2)
    json.dump(t, open(tf, 'w'), ensure_ascii=False, indent=1)
    print(tf, 'opnieuw:', n, 'totaal', t['total'], flush=True)
print('tekens', tot)
