---
name: mystery-reel
description: Makes a code-animated "creepy discovery" mystery reel (9:16, 38 to 42 s) from a true-story-style hook — buried artifacts, signals, anomalies, cover-ups. Dark icy/lab/control-room palette, hooded stick figures, a glowing object of mystery, a tense synthesized underscore (drone, alarm, heartbeat) instead of a playful jig, and an unresolved final beat. Reuses the stick-figure engine (voice, alignment, rendering, mux) with a new prop library (ice.js) for this genre. Use when the user asks for a mystery, creepypasta, "they found something" or "scientists discovered" style stick-figure video.
---

# /mystery-reel

```
┌──────────────────────┐
│  ❄  ❄     ▲          │  dark icy/lab world, hooded stick figures
│    ◯   ◯  / \         │  a glowing sphere/object, alarm beacons
│   /|\ /|\ ▓▓▓         │  a holographic map that floods
│  rig  borehole        │  tense drone underscore, unresolved ending
└──────────────────────┘
```

A worked example comes with it: `template` is a finished 42 s reel, "In 2041, scientists drilling beneath Antarctica discovered a perfectly smooth metal sphere..." ending on "A city that doesn't exist yet."

This skill is a genre skin on top of the **stick-figure** skill's engine — same voice/align/render/mux pipeline, same stick-figure rig and lib, but a different prop library (`web/ice.js`) and a tense underscore in place of the playful one. If `stick-figure`'s `engine/` folder is missing, run that skill's first-use setup first.

## First use
```bash
SKILL_DIR="<base directory of this skill>"
STICK_ENGINE="$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","stick-figure","engine")))' "$SKILL_DIR")"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -x "$KIT/.venv/bin/python" ] && [ -d "$KIT/models" ] || bash "$KIT/setup.sh" --voice   # ~1 GB of voice models, once
PY="$KIT/.venv/bin/python"; export NODE_PATH="$KIT/node_modules"
```
Needs ffmpeg, Node and Python 3.9+ (same requirements as stick-figure). To see the example: `cp -r "$SKILL_DIR/template" ~/reels/sphere && bash "$STICK_ENGINE/make.sh" ~/reels/sphere`.

## How it fits together
A reel is one folder, same shape as a stick-figure reel:
- `script.json`: the voiceover, one sentence per entry. Spell out numbers as words for TTS reliability (e.g. "twenty forty one", "twelve thousand") and use `captions.json` to swap them back to digits for display (`{"twenty forty one": "2041"}`).
- `web/shots.js`: the shot list, same `SHOTS.push({start, end, tr, draw})` API as stick-figure. A mystery reel runs about 10 to 12 shots: an establishing wide, a build/discovery beat, a reveal, a mechanism/explainer beat, an escalation, and an unresolved final image (no neat answer — end on the hook, not a punchline).
- `web/ice.js`: this genre's prop library — `iceSky`/`iceGround`/`windStreak`, `drawRig`/`drawBorehole`, `drawHood` (parka hood drawn behind a stick figure's head — call via a custom `sci(ctx,o,col)` wrapper, see `template/web/shots.js`), `drawSphere`/`signalRings`, `caveWalls`/`headlampBeam`, `drawGlobe` (cutaway world with pole marker), `controlRoomBG`/`drawMonitor`/`waveform`/`drawDesk`/`bigRedButton`/`alarmBeacon`, `worldMapHolo`/`CONTINENTS`/`CITY_MARKERS` (a holographic map whose cities can be marked `dead` except one `revealIdx` survivor), `digitCounter` (glitchy year readout), `citySilhouette` (ambiguous final skyline with fog and lit windows). Swap the "object of mystery" (sphere → obelisk, signal → sound, map → photograph) and reuse the rest, or add new props the same way — generic helpers (`applyCam`, `drawSky`, `mix`, `hex2rgb`) live in stick-figure's `web/env.js`, which `index.html` also loads.
- `web/lib.js`, `web/chars.js`, `web/main.js`, `web/index.html`, `audio.py` are the shared engine files — copy them from stick-figure's `engine/template`, don't duplicate them in this skill (the `template/` here already has its own copies pointed at `ice.js` instead of `env2.js`).
- `audio.py`: a *tense* score, not a playful one — use `drone`, `alarmTone`, `heartbeat`, `crackle`, `zap`, `beep`, `wind`, `drill` synths (see `template/audio.py`) over a slow minor-key pad progression, no cadence/resolution at the end.

`"$STICK_ENGINE/make.sh" <reel>` makes the voice, aligns every word, mixes the sound, renders the shots in parallel and writes `<folder>/<folder name>.mp4`. It is the exact same script stick-figure uses — only the reel's own `web/` and `audio.py` differ.

**Timing:** same as stick-figire — `audio/words_ref.json` is the reference take; the engine warps shots onto a new recording of the same words. Delete it and re-time `shots.js` if the script changes.

## Steps
1. **Script.** About 110 to 125 words for 38 to 42 seconds: a factual-sounding hook ("In [year]..."), a discovery, a detail that raises the stakes, a "but here's where it got [terrifying/stranger]" turn, the reveal, and an unresolved final line that echoes the hook without answering it. Show it to the user before animating. Keep real/plausible-sounding specifics (dates, depths, distances) even for a fictional premise — the genre's voice is deadpan, not winking.
2. **Folder.** `cp -r "$SKILL_DIR/template" <reel>`, then empty its `audio/` and replace `script.json`/`captions.json`.
3. **Voice.** In the folder: `"$PY" "$STICK_ENGINE/tools/tts_kokoro.py"` (try `am_michael` at speed ~1.15-1.2 for this genre's measured pacing), or the user's own recording, or ElevenLabs. Put the take at `audio/vo.wav`, then `"$PY" "$STICK_ENGINE/tools/align.py" audio/vo.wav` and read `audio/words_new.json`.
4. **Shots.** Rewrite `web/shots.js` against the real word times: 10 to 12 setups, most 2 to 4 s. Keep faces and key props out of the caption band (y about 1250 to 1420) and inside the safe area (x 100 to 980, y 220 to 1500) — this genre's wider hoods and bigger "reveal" props need extra care here; check with stills before trusting a position.
5. **Stills.** `node "$STICK_ENGINE/tools/render.js" stills 1.5,8.0,20.0,...` writes `stills/`. Check the busiest shots (object reveal, control-room, final map) before a full render.
6. **Sound.** Edit `audio.py`'s cues against the word times — whips/stingers at transitions, a drone or held pad under the reveal, no happy resolution at the end.
7. **Build.** `bash "$STICK_ENGINE/make.sh" <reel>` (`WORKERS=8` on more cores; `AUDIO_ONLY=1` to remix sound only).
8. **Hand over** `<reel>/<name>.mp4`.

## Style
- Same caption rules as stick-figure (Poppins Bold, 1-2 words, lowercase, no em dashes) but on a darker palette.
- Cold icy blues/teals or control-room ambers and reds, heavy vignette, handheld drift, whip transitions with motion blur.
- Score sits low under the voice — a drone or sparse pulse, not a melody — and never resolves to a clean final chord; the last beat should feel like a held breath.
