# Realistic look (Blender)

The survival shorts' newer picture source: a realistic person, wet ground, a real sky and motion blur, rendered with Blender's Cycles on the CPU. So far it holds one 8.3 s test, the opening of `quicksand`.

`WORK` is a folder outside the repo. Asset files go there and are never committed. It needs:
- `v/`: a Python environment with `bpy`, `pillow`, `fonttools`, `brotli`
- `mpfb2/`: a clone of `makehumancommunity/mpfb2` (only its data files are read)
- `mha/base/`: MakeHuman's clothes, hair, skins, eyebrows, eyelashes and teeth. If the clone's pictures are Git LFS pointers, take them from the npm package `makehuman-data`
- `font/`: Montserrat ExtraBold as a `.ttf`, converted from `kit/node_modules/@fontsource/montserrat`

```bash
export WORK=~/survival-blender; PY=$WORK/v/bin/python; mkdir -p $WORK/fr
$PY baketex.py                                 # mud and shirt pictures
$PY human.py                                   # the person, saved as man.blend
$PY quicksand_test.py SKY 1 $WORK/fr           # the sky, once
$PY quicksand_test.py B 30 $WORK/fr 540 12 4   # one still: shot, frame, folder, width, samples, threads
for s in A B D C; do $PY quicksand_test.py $s all $WORK/fr 540 12 4; done
../../../kit/.venv/bin/python finish.py $WORK/font   # captions, voice, sound -> $WORK/test.mp4
```

About 7 s a frame on 4 cores. What makes it read as smooth: poses pass through curves instead of stopping, motion blur is on, and limbs lag the body. Bake ground and sky to pictures; working them out per frame doubles the time.
