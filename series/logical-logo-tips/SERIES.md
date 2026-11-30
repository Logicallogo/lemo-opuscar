# @logical_logo_ — production defaults (Logo Design Tips series, Reels and YouTube)

Locked production defaults. Every episode uses all of them unchanged unless the account owner asks otherwise.
Machine-readable copy: [`series.json`](series.json). Episode 01 source: `films/logo-scale-reel/` (local, git-ignored).

## Voice (LOCKED for every @logical_logo_ Reel and YouTube video — never re-cast)

- **ElevenLabs · "Viraj – Confident and Natural" · voice ID `fPIfC3elMLbN9tNwMXkw`** (male, Indian English, warm, clear, confident).
- Settings: stability 50 %, similarity 75 %, speed ≈ 1.1 (brisk: a Reel must stay ≤ 45 s). Reference take: [`voice/reference_ep01_take.mp3`](voice/reference_ep01_take.mp3) — match its tone and pace.
- Applies to Instagram Reels, YouTube Shorts and YouTube long-form. Never substitute a TTS voice (the Microsoft `en-IN-PrabhatNeural` drafts are retired) without the owner's explicit OK; if no take exists, ask the owner for one.

**Workflow A — owner's take (default; works on the ElevenLabs free website):**
1. Give the owner the exact script as one block (numbers spelled out, "logical logo" in words, nothing added before or after) and the settings above.
2. Owner uploads one MP3. Transcribe with faster-whisper `small.en` (`word_timestamps=True`) to `words.json`.
3. `python series/logical-logo-tips/tools/split_take.py take.wav words.json lines.json voices_raw` — fails if the take doesn't read the script word for word: name the line and ask for a new take, never guess.
4. `tools/tighten.py voices_raw voices 0.22`, then `core/tts/asr_check.py lines.json voices` must exit 0 (if base.en mishears a word, confirm with `--model small.en`, then put base.en's hearing in the line's `asr` field).
5. In `mix.py`: `VOICE_EQ = False` (the take is already produced; compression only).
6. Check the final mix by transcribing short clips around each line; a whole-film transcription can mis-guess the first word after the pre-payoff near-silence (episode 02: "Even").
7. Never put a sound effect on the first word after the near-silence; the band returns one beat after that word.

**Workflow B — API (only if the owner's plan allows library voices via the API):** `python series/logical-logo-tips/tools/tts_eleven.py lines.json voices_raw`
(the key is injected by the session proxy for `api.elevenlabs.io`; never write it to a file), then steps 4–5.

Licence: the owner is responsible for their ElevenLabs plan covering commercial use.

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
| 02/10 | Why your logo looks cheap: letter spacing | `films/wordmark-spacing-ep02/` · voice: owner's ElevenLabs take |
| 03/10 | Your eyes lie: 3 optical corrections | `films/optical-corrections-ep03/` · voice: owner's ElevenLabs take · higher-energy motion + SFX (trial, owner's request) |
