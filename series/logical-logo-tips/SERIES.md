# Logo Design Tips — @logical_logo_ (10-part Reel series)

Locked production defaults. Every episode uses all of them unchanged unless the account owner asks otherwise.
Machine-readable copy: [`series.json`](series.json). Episode 01 source: `films/logo-scale-reel/` (local, git-ignored).

## Voice (LOCKED — never re-cast, never pick another voice)

- Engine: Microsoft neural TTS via edge-tts (online). Voice ID **`en-IN-PrabhatNeural`** — male, Indian English, ~35, rich, confident, natural.
- Per line: `"voice": "en-IN-PrabhatNeural", "rate": "+22%", "pitch": "-2Hz"`. (Raised from +12% after review: the client wants a brisk, energetic read.)
- Synthesis: `python series/logical-logo-tips/tools/edge_tts_ca.py lines.json voices_raw` (adds the sandbox proxy CA; TLS verification stays on),
  then `python series/logical-logo-tips/tools/tighten.py voices_raw voices 0.20` (pauses longer than 0.20 s shortened; speech untouched).
- Check: `core/tts/asr_check.py lines.json voices` must exit 0. If base.en mishears an accented word, confirm with `--model small.en`
  and only then put base.en's hearing in the line's `asr` field (episode 01: "Fail" → "Fill").
- Voice chain in the mix: hp 90 Hz · +0.2×bp(150–350 Hz) warmth · +0.35×bp(2.5–5 kHz) presence · compress thr .2 ratio 3.5.

### Alternative: the owner's own take (used for episode 01's final cut)

When the owner uploads one narration take (e.g. from the ElevenLabs website), it must read the episode script word for word.
Transcribe it with faster-whisper `small.en` (`word_timestamps=True`) to `words.json`, then
`python series/logical-logo-tips/tools/split_take.py take.wav words.json lines.json voices_raw` (fails if the word count differs: ask for a new take),
`tools/tighten.py voices_raw voices 0.22`, and `asr_check.py`. In `mix.py` set `VOICE_EQ = False` (the take is already produced; compression only).

## Branding

- **Watermark**, whole film, frame 0 to the last frame: Instagram multicolour glyph + `@logical_logo_`, top centre at y = 318
  (between the topic label and the step counter, inside the Reels safe area), 75 % opacity, no animation.
  Drawn by `brandLayer(ctx, W)` from [`brand.js`](brand.js); call it last in `render(t)`.
- **Episode label**: `LOGO DESIGN TIPS · NN/10` in the bottom-left chrome slot (DM Sans 600, 26 px, tracking 4.5), from the film's `episode.json`.
  Get the number with `python series/logical-logo-tips/tools/episode.py claim <film_dir> "<title>"` (auto-increments; `show` lists them).
- Step counter top-right (`01/03` …) is per-episode content and separate from the episode number.
- End card: `@logical_logo_`, `Follow & Save`, a DM Sans line, `MINIMAL · CREATIVE · INTELLIGENT · PROFESSIONAL`.

## Visual system

- 1080×1920, 30 fps, 30–45 s. Paper `#F5F4F0`, ink `#151515`, one accent `#365CF5`. Montserrat ExtraBold (headings and VO-locked type), Inter (body/chrome), DM Sans (labels, spaced caps).
- Grammar from the reference Reels: fixed chrome (2-line topic TL, big counter TR, series BL, dot BR); VO-locked words rise grey → ink
  (accent word cobalt); giant key word between dashed guides; spaced caps typing on; knife-cut deletions; demos drawn in code (no stock);
  clean outro on blank paper. Grain 2 in mux, faint static vignette.

## Audio mix

- 120 BPM numpy score (FM e-piano stabs, glass pluck arp, sub bass; kick/hats from the turn; one-beat near-silence before the payoff word).
- Voice RMS ≈ −18 dBFS, music ≈ 15 dB below and ducked 60 % under speech, foley gain 0.55. Master −14 LUFS, true peak −1 dB (`core/render/mux.sh`).
- SFX only on transitions and emphasis (whoosh, slide, knife + snick, thump, block, pop, check, glitch). **No per-word ticks, typing or counter clicks.**

## Episode log

| # | Title | Film folder |
|---|---|---|
| 01/10 | Does your logo survive 16 pixels? | `films/logo-scale-reel/` · voice: owner's ElevenLabs take |
