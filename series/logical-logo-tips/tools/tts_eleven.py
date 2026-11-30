"""ElevenLabs narration for the series (locked voice from series.json).
python tts_eleven.py <lines.json> <out_dir>   → <id>.wav (44.1 kHz mono, edges trimmed) + dur.json
The API key is injected by the session's network proxy (host api.elevenlabs.io); never put it in files.
Settings come from series.json → voice; a line may override "text_tts" (what is spoken) only."""
import json, os, sys, subprocess, urllib.request, io
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open(f'{HERE}/series.json'))['voice']
lines, out = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(out, exist_ok=True); cache = f'{out}/.cache'; os.makedirs(cache, exist_ok=True)
FF = os.environ.get('FFMPEG', 'ffmpeg')
dur = {}
for i, L in enumerate(lines):
    text = L.get('text_tts', L['text'])
    body = {'text': text, 'model_id': V['model_id'], 'seed': V['seed'], 'voice_settings': V['voice_settings'],
            'previous_text': lines[i - 1].get('text_tts', lines[i - 1]['text']) if i else None,
            'next_text': lines[i + 1].get('text_tts', lines[i + 1]['text']) if i + 1 < len(lines) else None}
    key = json.dumps([V['voice_id'], body], sort_keys=True)
    import hashlib; h = hashlib.sha1(key.encode()).hexdigest()[:16]; mp3 = f'{cache}/{L["id"]}_{h}.mp3'
    if not os.path.exists(mp3):
        req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V["voice_id"]}?output_format=mp3_44100_128',
              data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'xi-api-key': 'proxy-injected', 'Accept': 'audio/mpeg'})
        with urllib.request.urlopen(req, timeout=120) as r: data = r.read()
        open(mp3 + '.part', 'wb').write(data); os.replace(mp3 + '.part', mp3)
    wav = subprocess.run([FF, '-v', 'error', '-i', mp3, '-ac', '1', '-ar', '44100', '-f', 'wav', '-'], capture_output=True, check=True).stdout
    x, sr = sf.read(io.BytesIO(wav), dtype='float32')
    e = np.abs(x) > 10 ** (-45 / 20); idx = np.nonzero(e)[0]
    a, b = max(0, idx[0] - int(.02 * sr)), min(len(x), idx[-1] + int(.06 * sr))
    x = x[a:b]; sf.write(f'{out}/{L["id"]}.wav', x, sr); dur[L['id']] = round(len(x) / sr, 3)
    print(L['id'], dur[L['id']], text)
json.dump(dur, open(f'{out}/dur.json', 'w'), indent=1)
