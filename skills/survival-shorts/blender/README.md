# Realistic look (Blender)

The survival shorts' newer picture source: a realistic person, wet ground, a real sky and motion blur, rendered with Blender's Cycles on the CPU. It holds one full episode, `quicksand`.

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
