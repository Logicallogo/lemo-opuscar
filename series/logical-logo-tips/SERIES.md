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
8. Never put a UI sound (message pop, ding) on a spoken word: land it 0.25 s before the line (episode 06: a bubble pop masked "pop").
9. Keep transition sounds soft when the next line opens on a plosive (P, B, T, K): episode 04's "Pro" was masked by a wipe swoosh and a kick. Start kits one beat after a line's first word.

**Workflow B — API (only if the owner's plan allows library voices via the API):** `python series/logical-logo-tips/tools/tts_eleven.py lines.json voices_raw`
(the key is injected by the session proxy for `api.elevenlabs.io`; never write it to a file), then steps 4–5.

Licence: the owner is responsible for their ElevenLabs plan covering commercial use.

## House style (owner's standing order, 15 Dec 2026 — until the owner says otherwise)

Reference reel: "Logo badalna chahiye ya nahi? Refresh vs rebrand" (`films/logo-rebrands/`, local; GSAP 3.13 + DOM, `index.html`, `mix.py`). The owner liked its overall look and sound; make every new Reel in this style.
- **Look:** off-white #F5F4F0 base, two soft blurred colour pools that re-tint per scene (brand colours), fine animated grain (~20 %, multiply), giant faint background word per section (~6 % ink), tilted white cards with deep soft shadows for real objects (logos, phone, chat, order form), brand-colour gradient floods, tag pills (REFRESH / REBRAND / TWIST), Montserrat ExtraBold titles 78–96 px with a cobalt second line, Inter labels. Watermark + bottom fade as always.
- **Motion:** one paused GSAP timeline, `render(t)` = `seek(t)`; expo.out entrances, back.out pops on spoken key words, 3D card flips, number counters, typed words, DrawSVG lines, toggle switches, cursor that moves and taps, freeze + shake on the hook's stop word.
- **Sound:** recorded-instrument groove (~104 BPM: live kit, fingered bass, piano chords, cello spiccato) ducked ~55 % under the voice, music cut for ~0.5 s on the hook's stop word; one soft SFX per visible action (click, card slide, pop, counter, type, flip, switch, message, impact, reversed-cymbal whoosh only on scene changes), never on a spoken word. `sfx/<name>.wav` from the Sonniss GDC pack may replace the stand-ins.
- **Content:** real brand logos (official files, small trademark note), no fictional logos. Voice sped 1.05× if needed. Keep the topic, story and layout new every reel.

## Identity fixed, every episode different (owner's rule, from episode 04)

**Never changes:** palette (paper #F5F4F0 / ink #151515 / cobalt #365CF5), the three fonts, the watermark, the `LOGO DESIGN TIPS · NN/10` label,
the locked voice, the outro card, safe areas, premium-minimal tone.
**Must change every episode** (never repeat the previous episode's choice): format/story structure, layout, scene transitions,
camera grammar, music feel (tempo, instruments), SFX palette, signature move. Episodes 01–03 used "three steps + header slam + counter" —
retire that format until the owner asks for it again.

| Ep | Topic | Format | Signature move | Music |
|---|---|---|---|---|
| 04 | Reversed logos (irradiation) | Dark mode: ink ground, light/dark slider split-screen | slider wipes between positive and reverse | 100 BPM, deep pulses, airy pads |
| 05 | Construction grids | Drafting table on off-white: compass arcs and guides draw live | logo snaps out of intersecting circles | 90 BPM, felt-piano notes + soft metronome |
| 06 | Which logo is better? (colour count, typefaces, literal vs suggestive) | Pause-and-guess quiz: A vs B, 3-2-1 countdown, reveal | countdown → answer stamp, 3 rounds; seamless loop | upbeat game-show |
| 07 | Ink traps / tiny sizes | One continuous zoom, no cuts | endless zoom into one notch | single rising drone |
| 08 | The 5 logo types | Swipe cards | cards fly off left/right | bouncy, quick |
| 09 | Redesign case study | Timeline of 5 decisions | scrubber through versions | story arc to a drop |
| 10 | Finale: the checklist | Montage recap of all episodes | rapid-fire 10 ticks | big finale beat |

**Owner preferences after episode 04 (apply to every next episode):**
- **Background is always off-white paper (#F5F4F0)**, as in episodes 01–03. No more dark-mode episodes; vary format, layout, motion and sound instead.
- **SFX soft and few:** foley under the voice by ≥ 12 dB RMS (`fx` gain ≈ 0.5); no hums, buzzes or harsh high clicks; no fast click rolls; low-pass bright effects.
- **Demo logos must look professional and original:** never a single letter or shape that evokes a famous brand (episode 05's first cut used a "G" that read as Google's and looked amateur; it was replaced by an original four-petal aperture mark). Prefer abstract geometric marks or fictional wordmarks; check the silhouette against well-known logos before animating.
- **From episode 06, every episode ends with:** (1) a **savable summary card** — the episode's 3 rules on one clean frame, "SAVE THIS", held ≥ 2 s, voiced "Save these three rules."; (2) a **dopamine loop** — anticipation → reward beats inside the episode (question, short countdown, satisfying reveal) and a **seamless replay**: the last frames transition back into the exact opening frame so the Reel loops without a visible cut.
- **A clear pause before the outro voice:** gap before the last line ≥ 1.3 s (`GAP['l10']`), so the lesson lands before "Follow logical logo…".

On a dark episode (04 only) the watermark text and episode label switch to paper colour (brand.js `brandLayer(ctx, W, { theme: 'dark' })`).

### Hinglish versions (owner's Option B)
Voice in Hinglish (owner records the Devanagari+English script on ElevenLabs); on-screen captions are the same words in Roman letters, word-synced; design terms stay English.
**English-heavy Hinglish (owner, after Ep 10):** keep most content words in English (trust, premium, colour, font, customer, business, feel, style) and use Hindi only for the glue (hai, ko, se, kya, aap, karo). Never swap a common English word for a heavier Hindi one ("trust", not "bharosa").
Hinglish outro line (all Hinglish versions): *Ise save karo, aur aise aur logo tips ke liye logical logo ko follow karo.* — write each line as natural Hinglish, never a word-for-word translation of the English script. Because "save" is spoken first, the handle leads the outro card.
Hinglish versions: **off-white page like episode 03** (no dark mode) and **covers stay in English** (owner, ep 04 Hinglish review).
**No flicker rules (all episodes):** never slide a duplicate out of an object (pop the copy in at its own place); periodic effects fade in and out (no alpha reset at full strength); notes fade out, never vanish in one frame; no constant slow camera drift (thin lines and small text shimmer) — keep camera moves deliberate and eased.
Split by first-word anchors in a multilingual Whisper (`small`, language `hi`) transcript; time captions one-to-one from per-line Whisper words. Check the final mix per line **without** an `initial_prompt` (a prompt makes Whisper echo the script).

### Reel look from now on (owner, 13 Dec 2026)
**Background on every Reel = the episodes 01–10 off-white #F5F4F0** (the owner's branding). Our own titles and labels use ink #151515 with cobalt #365CF5 accents, like episodes 01–10. **Every other colour is free per reel**: demo brands, characters, props and illustrations can use whatever palette the story needs. Instagram's overlays are white, so a soft dark fade (ink, ~55% at the very bottom) covers only the bottom ~13% of the frame; keep content above y≈1660 and off the right edge. Covers/thumbnails use the same off-white page.
(History: after episode 10 reels tried a dark Ink ground, a full blue ground and a blush ground; the owner settled on the episode 01–10 off-white for branding.)

### Strong hook in 0–3 s, and every reel looks different (owner)
Every Reel opens with a hook that is **spoken and shown on screen together within the first 3 seconds**, with motion in frame 1. The owner's two model hooks and their crux:
- *"In 5 tips ke bina aap YouTuber nahi ban sakte."* → **Necessity hook:** "Without these N things, you can't get [the result you want]." Talks to *aap*, names the exact goal, adds a number, and makes skipping feel risky.
- *"Kya aap sirf 30 days mein 100k followers karna chahte hai?"* → **Desire question:** "Do you want [specific result] in [short time]?" Mirrors the viewer's own wish back to them, with a number and a timeframe, so the honest answer is "haan".
Crux for every hook (owner's clarification: understand the meaning, never copy the examples' wording): the very first moment must make the viewer feel *"this is about me"*: speak to them (*aap*), touch something they want or something they fear losing, and open a question that only the rest of the video answers. A number, a time limit or a word count is **optional**: use one only when it genuinely helps. Rotate hook styles (necessity, desire question, mistake warning, before/after, myth-buster, challenge) so no two consecutive reels sound alike.
Every Reel also changes its **format, layout, motion and music** from the previous one (series rule above), so the feed never looks repetitive.

### Originality first (owner's standing order, after the Nike-story overlap)
Every topic, hook and script must be original: never the widely posted version of a story or list (Nike's $35 swoosh, FedEx/Amazon arrows, generic colour/font/shape psychology lists, template hooks). Search existing reels and articles before proposing; if the same angle exists, change the angle and examples. Prefer the owner's client experiences, Indian context, lesser-known sourced facts and original fictional brands. Each script proposal carries a "What's original here" note. Full rule: `CLAUDE.md` → Originality rule.

### Reel scripts use the instagram-agent skills (owner, from episode 06)
Write every new Reel script with `/ig-reel` (3 hooks from `hooks.json` scored by `hookscore.py`, timed with `beats.py`, then `/ig-human`'s `humanize.py` + `detect.py`). Voice profile: [`voice.md`](voice.md) (copy it to `~/.claude/instagram/voice.md` in a new session). The scorers are English-tuned: pick the hook on its English wording, then write natural Hinglish; the VOICE check cannot read Hinglish contractions, so don't game it.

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
| 03/10 (Hinglish) | Your eyes lie — Hinglish version | `films/optical-corrections-ep03-hinglish/` · voice: owner's take, Viraj – Rich and Soft, Hinglish · Roman-script word-synced captions · seamless dopamine loop (first frame = last frame) |
| 04/10 | Why your logo looks fatter on black | `films/reverse-logo-ep04/` · voice: owner's ElevenLabs take · format: dark mode, top captions, slider wipes, 100 BPM |
| 04/10 (Hinglish) | Why your logo looks fatter on black — Hinglish version | `films/reverse-logo-ep04-hinglish/` · voice: owner's take, Viraj – Rich and Soft, Hinglish · Roman word-synced captions · seamless loop · **off-white page (owner: same background as ep 03)** · English cover |
| 05/10 | The hidden grid behind great logos | `films/construction-grid-ep05/` · voice: owner's ElevenLabs take · format: drafting table (compass, ruler, eraser, paper rotation), 90 BPM felt piano |
| 05/10 (Hinglish) | The hidden grid — Hinglish version | `films/construction-grid-ep05-hinglish/` · voice: owner's take, Viraj – Rich and Soft · Roman word-synced captions · seamless loop (opens and closes on the finished mark) · no constant paper drift · English cover |
| 06/10 | Client Feedback Decoder (Hinglish) | `films/client-decoder/` · owner's take, Viraj – Rich and Soft · hook: negative question + REVISION 01→05 counter + "PHIR BHI KHUSH NAHI?" stamp · format: chat bubbles → decoded pill → CLIENT SEES / THE FIX cards with 5 fictional brands (KOVA coffee cup, zesto juice with B/W test, Rao & Sons, Lumen Yoga, Tiny Toes) · SAVE THIS decoder card + share card · seamless loop · English cover |
| 07/10 | Which concept looks premium? Restraint (Hinglish) | `films/premium-game-ep07-hinglish/` · owner's take, Viraj – Rich and Soft · concept from an owner-supplied reference reel (quiz → principle → real-world analogy), our own content and visuals · format: play button → two logo concepts (Northline Architects, Mehra & Associates) → 3-2-1 countdown → blur + tick reveal → RESTRAINT decodes → cheap vs premium breakdown → market board vs boutique → checklist · 96 BPM calm keys, kit-free game rounds · 53 s (owner's take is long) · seamless loop · English cover |
| 08/10 | Your font speaks first: 3 brand moods (Hinglish) | `films/two-fonts-ep08-hinglish/` · owner's take, Viraj – Rich and Soft · same name "Maple" (crafted typographic logos) in a serif (Instrument Serif + Work Sans), a geometric sans (Montserrat + Inter) and a rounded font (Fredoka + DM Sans) on a jewellery tag, an app screen and a snack pack · voice says font types only, names as small on-screen labels · 🔍 search-tag pills · free sites: Google Fonts, Fontshare, Font Squirrel · closes on a tease for the next reel (font colour psychology) · 104 BPM · 56 s · seamless loop · English cover |
| 09/10 | Colour psychology: what your logo colour says (Hinglish) | `films/font-colour-ep09-hinglish/` · owner's take, Viraj – Rich and Soft · Maple mark flips colour (continues ep 08) · blue / red / yellow with **real brand logos at the owner's request** (PayPal, Samsung, Visa; Coca-Cola, YouTube, Netflix; McDonald's), official SVGs from Wikimedia Commons in `logos/`, on-screen trademark note · associations not rules · B/W first · 7-colour SAVE card with hex codes · 112 BPM · 47 s · seamless loop · English cover |
| 10/10 | Shape psychology: what your logo shape says (Hinglish) | `films/shape-psychology-ep10-hinglish/` · owner's take, Viraj – Rich and Soft · no logos (owner: no real brands, no reused marks) · 120-point ray shape engine: elastic morphs circle ↔ square ↔ triangle ↔ blob, squash and stretch, particle bursts, stacking squares, rising/flipping triangle, pillars → horizon lines, corner-radius badge, shapes fly into FRIENDLY APP / STRONG BANK / SPORTS BRAND slots · 8-row SAVE card · 100 BPM with soft boings · 56 s · seamless loop · English cover |

## Instagram captions (owner's standing order)
- Short: a hook line (what the reel is about plus one open gap), one or two lines of value, then Follow + DM "LOGO".
- At most 5 hashtags; SEO keywords written as normal phrases (logo design process, logo designer, brand identity, custom logo).
- **Don't lean on "small business" or "India" every time.** Use them only when the reel itself is about them; default to general brand/logo wording and hashtags.
