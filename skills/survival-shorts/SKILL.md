---
name: survival-shorts
description: Makes a 45-60 second vertical 3D "what if" survival-science short in code with three.js. Uses the zach-d-films look: an ordinary person, clean blue studio sky, close soft-focus camera, slow-motion impacts, red force rings and small white captions. One life-or-death choice, checked facts and a loopable payoff. Use for "what if you fell / got trapped / got stuck" survival explainers.
---

# /survival-shorts

One impossible situation, one choice the viewer makes in the first seconds, the real science, the answer at the end.

**Current look:** `blender/` renders realistic people, places and motion blur, and holds every finished episode. Start there: `blender/README.md`. The scripts below supply voice, sound mixing and checks; their cartoon renderer is the old look.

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
4. **Shots.** `episodes/<slug>/shots.js`; copy the nearest episode as a start. A shot is `build({makeStage})` returning `{scene, camera, update(t, T)}`, with `t` since the cut and `T` the video time. Export `FADES` (`[start, black, black until, end]`) with one short dip to black at the turn in the story.
   - **The look** is the one in [`../zach-d-films`](../zach-d-films/SKILL.md): get close, let each shot drift slowly, slow time down at the impact, and show force as red rings. No gauges, labels, arrows or hook text; the picture has to explain itself. Original people and scenes only, never the creator's name, branding or footage.
   - Soft focus follows the point given to `place()`. `update` may return `focus`, `aperture`, `dof`, `bloom` or `exposure` to change it.
   - `engine/src/world.js` has the cast (`agent({ top, pants, shoes, hair, long, cap })`, `flail`, poses, `setMouth`, `look`, `wind` for hair), sky, clouds, water, trees, vehicles, `burst` (splashes, sand, splinters) and the rings: `force(person, [x, y, z])` on the torso, `forceOn(mesh)` on anything, `forceDisc()` on water or ground. Add new props there when another episode could use them.
   - Everything must be a function of time, because frames are drawn in parallel.
   - Captions sit at y 968 on the 720x1280 frame. Keep faces and the action above about y 900. At a field of view of 42 degrees the frame is only about 0.43 x distance wide.
5. **Sound.** `episodes/<slug>/cues.json`: wind stretches and hits timed to the cuts.
6. **Look before rendering.** `./make.sh <slug> stills 0,1.2,...` with at least one still per shot. Look at all of them.
7. **Render.** To redraw only some quarters of an earlier render, set `ONLY="0 3"`. `./make.sh <slug>` takes about 15 minutes on 4 cores and writes to `$OUT/<slug>/` (default `~/reels/survival`): `<slug>.mp4` at 1080x1920 and `small-<slug>.mp4` at 720x1280 under 7 MB (set PREFIX to change the name). It prints how far the voice sits above the music on each line; lines marked LOW need quieter cues.
8. **Check** the finished file with `./check.sh <file>` and look at the contact sheet: length, h264 + aac, loudness near -14 LUFS, no black or frozen stretches.

## Episodes made (never repeat a topic)

| Slug | Question | Surprise |
|---|---|---|
| plane-fall | Lake or forest, with no parachute? | Water is the bad choice; Alkemade, 1944 |
| quicksand | Fight or stay still? | Neither: you float, and you wiggle out |
| elevator | Jump at the last second? | No: lie flat; Betty Lou Oliver, 1945; one cable holds the car |
| sinking-car | Door or window? | Window, in the first minute; 1 in 3 newer cars has side glass a tool can't break |
| no-spacesuit | Hold your breath in space, or let it out? | Let it out; trapped air swells and tears the lungs. About 10 s awake |
| thin-ice | Through the ice: which way do you climb out? | Turn back; that ice held you. Kick flat, then roll, don't stand |
| power-line | A live power line falls on your car: get out, or stay in? | Stay in; the metal carries it. Only fire makes you jump, feet together, and hop 35 feet |
| tornado | A tornado is behind you: bridge, or ditch? | Not the bridge. Solid building, then belted and low, or flat in a ditch |
| train-crossing | Car dead on the tracks, train coming: run away from it, or toward it? | Toward it, but off the tracks at about 45 degrees; the wreck is thrown the other way |
| tsunami | The sea just vanished: drive, or run? | On foot, uphill: 100 feet up, 2 miles in, or third floor. Then stay; the next wave can be bigger |
| avalanche | An avalanche is behind you: run down, or sideways? | Sideways off the slab. Caught: swim, then an air pocket before it sets. Friends find you, not helicopters |
| house-fire | Fire behind your bedroom door: open it, or not? | Back of the hand first. Hot: leave it shut, seal the gap, window. And sleep with the door closed |
| rip-current | A rip current drags you out: swim harder, or turn sideways? | Float, swim along the beach, then in with the waves. And the calm dark gap is the danger, not the safe spot |
| lightning | Hair standing up in a storm: crouch, or run? | Run, to a real building or a hard-topped car. The crouch was dropped in 2008. Better: go in at the first thunder |
| brakes | Brakes dead on a mountain road: yank the handbrake, or shift down? | Shift down one gear at a time, then the handbrake slowly with the button held. And shift down before the hill |
| earthquake | The whole house is shaking: run to the doorway, or get under the table? | The table: drop, cover, hold on. The doorway advice is from an old photo of a mud brick house, and it stops nothing that flies |

## Long videos made (about 8 minutes, widescreen)

Built from finished Shorts with second cameras and a few new scenes. Tools and steps: `blender/README.md`.

| Slug | Question | Parts |
|---|---|---|
| four-instincts | Your first instinct is wrong in all four. How many do you get? | elevator, quicksand, sinking-car, plane-fall |
| which-way | Four disasters: which way do you run? | train-crossing, avalanche, thin-ice, tsunami, one rule at the end: get off its line, don't race it |
