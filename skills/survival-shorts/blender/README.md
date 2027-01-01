# Realistic look (Blender)

The survival shorts' newer picture source: a realistic person, wet ground, a real sky and motion blur, rendered with Blender's Cycles on the CPU. It holds two full episodes, `quicksand` (wet ground) and `plane-fall` (sky, lake, forest, snow).

`WORK` is a folder outside the repo. Asset files go there and are never committed. It needs:
- `v/`: a Python environment with `bpy`, `pillow`, `fonttools`, `brotli`
- `mpfb2/`: a clone of `makehumancommunity/mpfb2` (only its data files are read)
- `mha/base/`: MakeHuman's clothes, hair, skins, eyebrows, eyelashes and teeth. If the clone's pictures are Git LFS pointers, take them from the npm package `makehuman-data`
- `font/`: Montserrat ExtraBold as a `.ttf`, converted from `kit/node_modules/@fontsource/montserrat`

- `car/toy.glb`: ToyCar from `KhronosGroup/glTF-Sample-Assets` (model CC0; its printed body is repainted here)

```bash
export WORK=~/survival-blender; PY=$WORK/v/bin/python; mkdir -p $WORK/fr2
$PY baketex.py; $PY sectiontex.py              # mud, shirt and underground pictures
$PY human.py man2.blend male_casualsuit06 shoes04 short01
RACE=african SKIN=young_darkskinned_male_diffuse.png PLAIN=0 $PY human.py friend.blend male_casualsuit05 shoes02 short04
$PY quicksand_opening.py SKY 1 $WORK/fr2       # the sky, once
$PY quicksand.py L 16 $WORK/fr2 360 7 4        # one quick still: shot, frame, folder, width, samples, threads
for s in A B D C; do $PY quicksand_opening.py $s all $WORK/fr2 540 12 4; done
for s in E F G H I J K L M N O P Q R S U V; do $PY quicksand.py $s all $WORK/fr2 540 12 4; done
../../../kit/.venv/bin/python finish.py $WORK/font     # captions, voice, sound -> $WORK/quicksand.mp4
```

`stage.py` holds what a new episode reuses: posing, faces, camera shake, wet ground, sky, thrown mud, the renderer. `quicksand.py` adds the cutaway, the tide, the friend and the car. Test two stills a shot at width 360 before any full render.

About 7 s a frame on 4 cores. What makes it read as smooth: poses pass through curves instead of stopping, motion blur is on, and limbs lag the body. Bake ground and sky to pictures; working them out per frame doubles the time.

## Sky episodes

`air.py` is the stage for anything high up; it borrows the person and the renderer from the two files above.

```bash
PLAIN=0 $PY human.py hero2.blend male_casualsuit02 shoes05 short02
PLAIN=0 $PY human.py airman.blend male_casualsuit05 shoes03 short04
RACE=asian SKIN=young_lightskinned_male_diffuse2.png PLAIN=0 $PY human.py astro.blend male_worksuit01 shoes04 short02
PLAIN=0 $PY human.py icer.blend male_casualsuit05 shoes05 short01
GEN=female SKIN=young_lightskinned_female_diffuse2.png PLAIN=0 $PY human.py skier.blend male_casualsuit05 shoes05 ponytail01
mkdir -p $WORK/pf $WORK/fr3; $PY bakeair.py       # the ground picture and four cloud pictures, once
for s in A B C D E F G H I J K L M N O P Q R S T U V; do $PY plane_fall.py $s all $WORK/fr3 540 12 4; done
../../../kit/.venv/bin/python finish_plane.py $WORK/font     # -> $WORK/plane-fall.mp4
```

What it gives a new episode: `arch()` (belly-down fall), `flutter()` (cloth whipping), `streaks()` and `rush()` (wind lines and clouds going past), `ground()` (8 km of fields, lake and forest, mirrored outward, with haze), `smallplane()`, `bomber()`, `jet()` and `smoke()` (fire), `pine()` (every needle modelled, with or without snow), `bits()` (needles, snow, spray), `dress()` (plain colours for clothes), `night()`.

- Most sky shots take 3-5 s a frame; shots inside the pines about 14 s. Split a render so that no background job passes two hours.
- A falling person only looks fast if things pass close by: clouds, streaks, branches.
- Tilt the head far back (`look=(-70,0,0)`) or a belly-down face points at the ground.
- Never hang a body, or a dummy, from a line: it reads as a hanging.

## Elevator and car episodes

```bash
PLAIN=0 RACE=african SKIN=middleage_darkskinned_male_diffuse.png $PY human.py office.blend male_elegantsuit01 shoes06 short04
export GEN=female PLAIN=0
SKIN=young_lightskinned_female_diffuse2.png $PY human.py betty.blend female_elegantsuit01 shoes06 ponytail01
SKIN=young_lightskinned_female_diffuse3.png $PY human.py driver.blend female_casualsuit01 shoes01 long01
AGE=child SKIN=young_lightskinned_female_diffuse.png $PY human.py girl.blend female_casualsuit01 shoes01 braid01
GEN=male AGE=child SKIN=young_lightskinned_male_diffuse3.png $PY human.py boy.blend male_casualsuit04 shoes01 short01
GEN=male SKIN=old_lightskinned_male_diffuse.png $PY human.py prof.blend male_casualsuit01 shoes05 short04
SKIN=young_lightskinned_male_diffuse3.png PLAIN=0 $PY human.py leo.blend male_casualsuit05 shoes05 short04
GEN=female RACE=african SKIN=young_darkskinned_female_diffuse.png PLAIN=0 $PY human.py ava.blend male_casualsuit05 shoes05 short02
GEN=female RACE=asian SKIN=young_lightskinned_female_diffuse.png PLAIN=0 $PY human.py lily.blend female_casualsuit01 shoes01 ponytail01
GEN=female RACE=caucasian SKIN=young_lightskinned_female_diffuse3.png PLAIN=0 $PY human.py tess.blend male_casualsuit04 shoes05 ponytail01
GEN=male RACE=african SKIN=young_darkskinned_male_diffuse.png PLAIN=0 $PY human.py theo.blend male_casualsuit04 shoes01 short04
GEN=male RACE=asian SKIN=young_lightskinned_male_diffuse2.png PLAIN=0 $PY human.py bro1.blend male_casualsuit04 shoes05 short01
GEN=male RACE=asian SKIN=young_lightskinned_male_diffuse2.png PLAIN=0 $PY human.py bro2.blend male_casualsuit05 shoes02 short04
GEN=male RACE=caucasian SKIN=middleage_lightskinned_male_diffuse.png PLAIN=0 $PY human.py omar.blend male_casualsuit03 shoes06 short04
$PY elevator.py A all $WORK/fr_el 540 12 4       # shots A..Z
$PY sinking_car.py A all $WORK/fr_car 540 12 4   # shots A..Z, a, b
$PY no_spacesuit.py A all $WORK/fr_space 540 8 4   # shots A..Z, a, b
$PY thin_ice.py A all $WORK/fr_ice 540 8 4   # shots A..Z, a, b, c
$PY power_line.py A all $WORK/fr_pl 540 8 4   # shots A..Z, a..g
$PY tornado.py A all $WORK/fr_to 540 8 4   # shots A..Z, a..d
../../../kit/.venv/bin/python finish_ep.py elevator $WORK/font fr_el
```

- `shaft.py`: `cabin()` (modern or 1940s), `shaft()`, `Cable` (any curve, twisted steel; `set()` changes the bare mesh and is not keyed, so every shot that moves one must redraw it in `per`, or the last shape shows from frame 1), `stand()`, `floaty()`, `lying()`, `twin()`, `tower()`, `city()`, fog.
- `carstage.py`: `car(colour)` with a working window and full interior, `sit()`, `tank()` (river outside a dry cabin), `inner()` (water rising inside), `deep()` (underwater world), `shatter()`, `hold()` (tool in the fist), `guest()` and `who()` (more people in one shot), `swim()`.
- `orbit.py`: `space()` light, `stars()`, `earth()` with weather and a blue edge, `station()` with an airlock, `suit()` (turns a posed person into an astronaut), `stick()` (a prop follows one bone), `chamber()` (1960s vacuum chamber), `puffs()`, `halo()`.
- `icestage.py`: `lake()` with a broken hole, `pool()`, `slabs()`, `cracks()` that run, `shoreline()`, `steps()`, `under()` (beneath the ice), `winterwear()`, `breath()`, `frost()`, `cold()`.
- `wirestage.py`: wet night `street()`, `pole()`, `house()`, `downed()` line, `Bolts` of light, `Current` that runs along a path with arrows, `volts()` rings in the ground, `fire()`, `opendoor()` that hangs the car's real door on a hinge.
- `stormstage.py`: `twister()` (spinning shells with a dust skirt and orbiting boards), `storm()` sky, `land()` with a ditch, `overpass()`, `grass()` blades that shake, `blow()` boards and straw, `run()`, `crouch()`, `prone()`, `tumble()`, `trailer()` in loose parts.
- `trainstage.py`: desert at `dusk()`, `road_()`, `mesa()`, `saguaro()`, `signal()` with lamps, `gate()`, `bluesign()` (made-up number), `train()` and `rail()` that moves it, `crumple()`, `fan()` of debris, `sparks()`.
- `seastage.py`: `tropic()` sky, `beach()` with wet rippled sand, `tsunami()` (a moving wave front; keep the lumps long and round or it looks like ice), `sea()`, `flood()`, `palms()`, `hill_()` and `trail()`, `hotel()`, `boat()`, `fish()`, `carinst()` for many cars, `folk()` for a crowd.
- `snowstage.py`: `alps()` light, `slope()`, `peaks()`, `forest()`, `wall()` (a powder front: opaque cauliflower puffs plus a little soft mist; keep the mist behind the person), `rubble()` broken snow, `cutface()` layers, `Mould` (a body-shaped cavity), `shovel()`, `beacon()`, `heli()`. Render snow at 5 samples; keep the exposure low.
- `firestage.py`: `blaze()` flames, `rollover()` along a ceiling, `flicker()` light, `embers()`, `smokelayer()`, `smokejet()`, `house()` (two rooms cut open, door between them), `bed()`, `fronthouse()` from the street, `towel()`, `phone()`. Overlapping boxes of the same depth leave black dots: vary the depth a little.
- `boltstage.py`: `thunder()` sky, `skybolt()` and `Leader` (a strike that grows down in steps), `zig()`, `pulse()` flash, `hairup()`, `dome()` (bare granite), `oak()`, `turf()`, `rainfall()`.
- `mountstage.py`: `Path` (a road along a cliff), `drive()` moves the car on it, `drv()` seated driver, `Controls` (handbrake, gear stick, pedals), `Hydra` (a see-through brake line with bubbles), `wsmoke()` from hot wheels, `lorry()`, `rampland()` with the gravel ramp, `ghost()` (see-through car).
- `quakestage.py`: `room()` that jolts (`shake()`), `fall()` for things that drop and bounce, `bookcase()` with `tip()`, `table()`, `pendant()`, `tv()`, `vase()`, `shards()`, `grit()`, `puff()`, `stagger()`, `duck()`, `front()` (brick house) with `bricks()`, `adobe()` that collapses and leaves its door frame, `waist()` (call after `dress()` when trousers take the shirt's colour). Two surfaces in the same place turn black when the room is perfectly still: keep a tiny shake. Hide thrown things until they are let go. Shot K needs `$WORK/adobe_photo.jpg`: run shot M frame 40 with `PHOTO=1`.
- Arrows: point them across the frame. One that points at the camera, or straight away from it, looks like a blob.
- Children: always pick everyday clothes that cover them, and check the first still.
- `human.py` takes `GEN=female` and `AGE=child`.
- Look out: to turn a seated person toward the left window, the torso and head angles are both positive.

## Long widescreen videos

`episodes/four-instincts/shots.json` lists every cut (scene, start, length). A `*` after a scene name means "same scene, second camera".

1. `python plan.py` writes `plan.json`: which script renders each scene, how much to slow it so it fills its cut, and the frames needed. Second cameras are the `CAM` table there (turn in degrees, lift, zoom).
2. `WORK=... PY=<python with bpy> bash render_long.sh <frames folder> [seconds] [width] [samples]` renders the missing frames, 24 a second. Run it again to continue after a stop.
3. `WORK=... python finish_long.py <font folder> <frames folder> plan.json` adds captions, chapter titles, voice, music and effects. `--draft` fills gaps with the nearest frame.

### A new long video from any set of Shorts

`episodes/which-way/` is the example. Write these, then run the steps:

- `script.json` (voice: `voice.sh <episode>`), `shots.txt` (one row of scene codes per spoken line), `cams.json` (which letter means which Short's script), `long.json` (chapter names, numbers on screen, sounds of new scenes).
- `python shotlist.py <episode>` -> `shots.json`; `python plan.py <episode>` -> `plan.json`.
- `stills_long.sh <folder>` takes one test picture of every scene and camera. Look at all of them before the full render.
- `render_long.sh` as above, then `WORK=... python finish_wide.py <episode> <font folder> <frames folder>`. Each cut brings the sounds its Short had at that moment.

New scenes: `n_way.py` (compass, can, overhang, ice thickness). For four-instincts: `n_score.py`, `n_elev.py`, `n_car.py`, `n_sand.py`, `n_fall.py` (shared start in `n_pre.py`).
Before a full render, look at the first, middle and last frame of every scene. That check found a car that sank out of frame, lamps mirrored in the water and trees hanging in the air.
