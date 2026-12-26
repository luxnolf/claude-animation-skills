---
name: survival-shorts
description: Makes a 45-60 second vertical 3D "what if" survival-science short in code with three.js. A recurring hero in an orange suit and white helmet, an on-screen gauge (altitude, speed, sink depth), one life-or-death choice, checked facts and a loopable payoff. Use for "what if you fell / got trapped / got stuck" survival explainers.
---

# /survival-shorts

One impossible situation, one choice the viewer makes in the first seconds, the real science, the answer at the end.

## Setup (fresh machine)

`bash ../../kit/setup.sh --voice`, then `../../kit/.venv/bin/pip install scipy`. If the GSAP download is blocked, take `gsap@3.12.5/dist/gsap.min.js` from npm and put it in `kit/vendor/`.

## Steps

1. **Facts first.** Every number and every piece of advice needs a source you opened. Cut what you cannot confirm. Name the sources in the video description.
2. **Script.** `episodes/<slug>/script.json`, a list of 13-18 short lines, 150-180 words.
   - Line 1 is the danger, in second person, already happening. The choice comes within 8 seconds.
   - Seconds 3-16 only get worse or stranger. No history, no calm set-up.
   - A surprise near the middle, a true case or a hard number, the answer in the last 15%, a last line that sends people back to the start or asks for a one-word answer.
   - No gore. Never tell people to try it. Advice must match what experts say.
3. **Voice.** `./voice.sh <slug>` prints when each line starts. Time the shots to it.
4. **Shots.** `episodes/<slug>/shots.js`; copy the nearest episode as a start. A shot is `build({makeStage})` returning `{scene, camera, update(t, T)}`, with `t` since the cut and `T` the video time. `update` may return `hud`, `labels`, `flash`, `fade`. Change the picture every 1.5-3 seconds.
   - `engine/src/world.js` has the cast (`agent`, `flail`, poses), sky, clouds, water, trees, vehicles, `burst`, `arrow3`, `pop`. Add new props there when another episode could use them.
   - Everything must be a function of time, because frames are drawn in parallel.
   - Text zones on the 720x1280 frame: gauge at y 128-230, hook at 190-350 (it hides the gauge), captions at 905-1030. Keep faces between about y 330 and 850, and labels off faces. At a field of view of 42 degrees the frame is only about 0.43 x distance wide.
5. **Sound.** `episodes/<slug>/cues.json`: wind stretches and hits timed to the cuts.
6. **Look before rendering.** `./make.sh <slug> stills 0,1.2,...` with at least one still per shot. Look at all of them.
7. **Render.** To redraw only some quarters of an earlier render, set `ONLY="0 3"`. `./make.sh <slug>` takes about five minutes on 4 cores and writes to `$OUT/<slug>/` (default `~/reels/survival`): `<slug>.mp4` at 1080x1920 and `small-<slug>.mp4` at 720x1280 under 7 MB (set PREFIX to change the name). It prints how far the voice sits above the music on each line; lines marked LOW need quieter cues.
8. **Check** the finished file with `./check.sh <file>` and look at the contact sheet: length, h264 + aac, loudness near -14 LUFS, no black or frozen stretches.

## Episodes made (never repeat a topic)

| Slug | Question | Surprise |
|---|---|---|
| plane-fall | Lake or forest, with no parachute? | Water is the bad choice; Alkemade, 1944 |
| quicksand | Fight or stay still? | Neither: you float, and you wiggle out |
