"""Split one uploaded narration take (e.g. from the ElevenLabs website) into per-line WAVs.
python split_take.py <take.wav> <words.json> <lines.json> <out_dir>
words.json = [[word, start, end], …] from faster-whisper (word_timestamps=True) on the take.
Words are matched to lines.json in order by count; each cut sits in the middle of the pause between lines.
Fails loudly if the take's word count differs from the script (regenerate the take; don't guess)."""
import json, os, re, sys
import numpy as np, soundfile as sf
take, wj, lj, out = sys.argv[1:5]
x, sr = sf.read(take, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
W, L = json.load(open(wj)), json.load(open(lj))
counts = [len(re.findall(r"[\w'’]+", l['text'])) for l in L]
assert sum(counts) == len(W), f'take has {len(W)} words, script has {sum(counts)}: regenerate the take'
os.makedirs(out, exist_ok=True); i = 0; bounds = []
for n in counts: bounds.append((W[i][1], W[i + n - 1][2])); i += n
cuts = [0.0] + [(bounds[k][1] + bounds[k + 1][0]) / 2 for k in range(len(bounds) - 1)] + [len(x) / sr]
dur = {}
for k, l in enumerate(L):
    a, b = max(cuts[k], bounds[k][0] - .04), min(cuts[k + 1], bounds[k][1] + .12)
    seg = x[int(a * sr):int(b * sr)].copy(); f = int(.008 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    sf.write(f'{out}/{l["id"]}.wav', seg, sr); dur[l['id']] = round(len(seg) / sr, 3)
json.dump(dur, open(f'{out}/dur.json', 'w'), indent=1); print(round(sum(dur.values()), 2), dur)
