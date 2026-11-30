"""Split one uploaded narration take (e.g. from the ElevenLabs website) into per-line WAVs.
python split_take.py <take.wav> <words.json> <lines.json> <out_dir>
words.json = [[word, start, end], …] from faster-whisper (word_timestamps=True) on the take.
Words are matched to lines.json in order by letter position (robust to "word mark" / "16"); each cut sits in the middle of the pause between lines.
Fails loudly if the take's length in letters is far from the script; asr_check then confirms each line word for word."""
import json, os, re, sys
import numpy as np, soundfile as sf
take, wj, lj, out = sys.argv[1:5]
x, sr = sf.read(take, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
W, L = json.load(open(wj)), json.load(open(lj))
NUM = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '16': 'sixteen'}
norm = lambda t: ''.join(NUM.get(tok, tok) for tok in re.findall(r"[a-z0-9]+", t.lower()))
# align by letters, not word counts: transcribers split or merge words ("word mark", "16")
targets, c = [], 0
for l in L: c += len(norm(l['text'])); targets.append(c)
cum, c = [], 0
for w in W: c += len(norm(w[0])); cum.append(c)
total_s, total_w = targets[-1], cum[-1]
assert abs(total_s - total_w) <= max(6, .03 * total_s), f'take reads {total_w} letters, script {total_s}: check the take against the script'
os.makedirs(out, exist_ok=True); bounds = []; start = 0
for k, tgt in enumerate(targets):
    tgt = tgt * total_w / total_s
    end = len(W) - 1 if k == len(targets) - 1 else min(range(start, len(W)), key=lambda j: abs(cum[j] - tgt))
    bounds.append((W[start][1], W[end][2])); start = end + 1
cuts = [0.0] + [(bounds[k][1] + bounds[k + 1][0]) / 2 for k in range(len(bounds) - 1)] + [len(x) / sr]
dur = {}
for k, l in enumerate(L):
    a, b = max(cuts[k], bounds[k][0] - .04), min(cuts[k + 1], bounds[k][1] + .12)
    seg = x[int(a * sr):int(b * sr)].copy(); f = int(.008 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    sf.write(f'{out}/{l["id"]}.wav', seg, sr); dur[l['id']] = round(len(seg) / sr, 3)
json.dump(dur, open(f'{out}/dur.json', 'w'), indent=1); print(round(sum(dur.values()), 2), dur)
