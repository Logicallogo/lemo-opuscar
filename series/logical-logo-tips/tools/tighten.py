"""Shorten pauses inside a VO line (silences longer than MAXGAP become MAXGAP); speech untouched.
python tighten.py <in_dir> <out_dir> [maxgap=0.32]  → <id>.wav + dur.json"""
import sys, os, json, glob, numpy as np, soundfile as sf
src, dst = sys.argv[1], sys.argv[2]; MAXGAP = float(sys.argv[3]) if len(sys.argv) > 3 else .32
os.makedirs(dst, exist_ok=True); dur = {}
for f in sorted(glob.glob(f'{src}/*.wav')):
    x, sr = sf.read(f, dtype='float32'); x = x if x.ndim == 1 else x.mean(1)
    hop = int(.01 * sr); n = len(x) // hop
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    quiet = e < e.max() * 10 ** (-38 / 20)          # below −38 dB re. the line's peak frame = pause
    out, i = [], 0
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]: j += 1
        a, b = i * hop, (j * hop if j < n else len(x))
        if quiet[i] and i > 0 and j < n and (b - a) > MAXGAP * sr:
            k = int(MAXGAP * sr); fade = int(.012 * sr)
            seg = np.concatenate([x[a:a + k // 2], x[b - k // 2:b]])
            seg[k // 2 - fade:k // 2] *= np.linspace(1, 0, fade); seg[k // 2:k // 2 + fade] *= np.linspace(0, 1, fade)
            out.append(seg)
        else: out.append(x[a:b])
        i = j
    y = np.concatenate(out); sid = os.path.basename(f)[:-4]
    sf.write(f'{dst}/{sid}.wav', y, sr); dur[sid] = round(len(y) / sr, 3)
json.dump(dur, open(f'{dst}/dur.json', 'w'), indent=1)
print(round(sum(dur.values()), 2), dur)
