import numpy as np, soundfile as sf, json
from scipy import signal
SR = 44100
import json as _j, os as _os
WARP = _j.load(open('audio/warp.json')) if _os.path.exists('audio/warp.json') else None
def toNew(x):
    if not WARP: return x
    A = WARP['anchors']
    if x <= A[0][0]: return x - A[0][0] + A[0][1]
    for i in range(len(A) - 1):
        if x <= A[i + 1][0]: k = (x - A[i][0]) / (A[i + 1][0] - A[i][0]); return A[i][1] + k * (A[i + 1][1] - A[i][1])
    return x - A[-1][0] + A[-1][1]
DUR = (WARP['new_end'] + 0.6 if WARP else 41.18) + 0.6
N = int(DUR * SR)
rng = np.random.default_rng(3)
def T(n): return np.arange(n) / SR
def env(n, a=.005, d=.2, curve=4):
    t = T(n); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4)); return e
def place(buf, x, at, g=1.0):
    i = int(toNew(at) * SR); j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf): return
    buf[i:j] += x[:j - i] * g
def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), .99)], 'band'); return signal.lfilter(b, a, x)
def lp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)

# ---------------- SFX ----------------
def whoosh(dur=.35, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = T(n)
    lo, hi = bp(x, 250, 1200), bp(x, 1500, 6000); k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.6
def thud(f0=70, dur=.35, g=1):
    n = int(dur * SR); t = T(n); f = f0 * (1 + 1.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)
    x += lp(rng.standard_normal(n), 900) * np.exp(-t * 40) * .6
    return x * g
def clang(f0=520, dur=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for k, (r, a, d) in enumerate([(1, 1, 5), (2.76, .6, 7), (5.4, .4, 10), (8.9, .25, 14), (1.5, .5, 6)]):
        x += a * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t * d)
    x += hp(rng.standard_normal(n), 2000) * np.exp(-t * 60) * .8
    return x * .5 + thud(90, dur, .7)[:n]
def pluck(f, dur=.5, bright=.5):
    n = int(dur * SR); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .995
    return out
def chime(f=1760, dur=.8):
    n = int(dur * SR); t = T(n)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.01 * t) + .3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t * 6) * np.minimum(1, t / .003) * .5
def sparkle_sfx():
    out = np.zeros(int(.7 * SR))
    for i, f in enumerate([2093, 2637, 3136, 4186]): place(out, chime(f, .5) * .5, i * .05)
    return out
def tick(): n = int(.04 * SR); t = T(n); return hp(rng.standard_normal(n), 3000) * np.exp(-t * 200) * .8 + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 150) * .4
def pop(f=600):
    n = int(.12 * SR); t = T(n); fr = f * (1 + 2 * t * 10); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 40)
def boing(f=220, dur=.5):
    n = int(dur * SR); t = T(n); fr = f * (1 + .35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)) * (1 + t)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 5) * .6
def riser(dur=2.8, top=2.5):
    n = int(dur * SR); t = T(n); f = 160 * (2 ** (t / dur * top))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + bp(rng.standard_normal(n), 800, 5000) * .3 * (t / dur)
    return x * (t / dur) ** 2
def wind(dur, g=.5):
    n = int(dur * SR); t = T(n); x = bp(rng.standard_normal(n), 120, 900, 2)
    return x * (0.5 + .5 * np.sin(2 * np.pi * t / 5.2) ** 2) * g
def heartbeat(f=55):
    out = np.zeros(int(.8 * SR)); place(out, thud(f, .3, .8), 0); place(out, thud(f - 5, .3, .6), .22); return out
def crackle(dur=.6):
    n = int(dur * SR); t = T(n); x = bp(rng.standard_normal(n), 1800, 7000) * np.exp(-t * 4)
    for k in range(8):
        i = int(rng.random() * n * .85); j = min(n, i + int(.01 * SR)); x[i:j] += (rng.random() - .5) * 1.4
    return x
def zap(dur=.5):
    n = int(dur * SR); t = T(n); f = 2200 * np.exp(-t * 9) + 80
    x = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)
    return lp(x, 4000) * .8
def beep(f=1400, dur=.1):
    n = int(dur * SR); t = T(n); return np.sin(2 * np.pi * f * t) * np.minimum(1, t / .005) * np.exp(-t * 18) * .6
def drill(dur, g=.35):
    n = int(dur * SR); t = T(n); f = 46 + 3 * np.sin(2 * np.pi * 7 * t)
    x = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * .6 + bp(rng.standard_normal(n), 200, 1200) * .3
    return lp(x, 900) * g
def alarmTone(dur, g=.3):
    n = int(dur * SR); t = T(n); f = 740 + 220 * (signal.square(2 * np.pi * 1.4 * t) * .5 + .5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (.5 + .5 * np.sin(2 * np.pi * 2.8 * t)) * g
def strings(ms, dur, g=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for m in ms:
        for d in (-.004, 0, .005):
            ph = np.cumsum(midi(m) * (1 + d) * (1 + .003 * np.sin(2 * np.pi * 5 * t))) / SR; x += 2 * (ph % 1) - 1
    x = lp(x / (len(ms) * 3), 1100); e = np.minimum(1, t / .5) * np.minimum(1, (dur - t) / .5)
    return x * e * g
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def glock(m, dur=1.2, g=1.0):
    n = int(dur * SR); t = T(n); f = midi(m)
    x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return x * np.exp(-t * 3.5) * np.minimum(1, t / .002) * .5 * g
plk_cache = {}
def pizz(m, dur=.5, g=1.0):
    k = ('pz', m, round(dur, 2))
    if k not in plk_cache:
        x = pluck(midi(m), dur); n = len(x); t = T(n)
        x = bp(x, 150, 3200) * np.exp(-t * 6) + bp(rng.standard_normal(n), 1200, 4500) * np.exp(-t * 260) * .15
        plk_cache[k] = x / (np.max(np.abs(x)) + 1e-9)
    return plk_cache[k] * g
def drone(f0, dur, g=1.0):
    n = int(dur * SR); t = T(n)
    x = (np.sin(2 * np.pi * f0 * t) + .5 * np.sin(2 * np.pi * f0 * 1.5 * t + 1) + .3 * np.sin(2 * np.pi * f0 * 2.01 * t * 1.003)) * (0.7 + .25 * np.sin(2 * np.pi * .22 * t))
    x *= np.minimum(1, t / .6) * np.minimum(1, (dur - t) / .6)
    return x * g

# ===================== SFX placement (times are OLD/reference seconds) =====================
sfx = np.zeros(N)
whips = [3.6, 12.32, 20.4, 24.16, 31.84, 39.68]
for w in whips: place(sfx, whoosh(.34), w - .2, .4)

# 1 — rig establishing: wind + drill motor + boot crunches
place(sfx, wind(7.6, .45), 0)
place(sfx, drill(3.6, .3), 0)
for i in range(4): place(sfx, thud(140, .1, .15), .3 + i * .5)

# 2 — discovery: meter ticks, borehole starts to glow (low hum swell)
for i in range(10): place(sfx, tick(), 4.6 + i * .11, .3)
place(sfx, drone(55, 2.6, .25), 5.0)

# 3 — the sphere revealed
place(sfx, riser(1.8, 1.6), 8.6, .35); place(sfx, chime(1760, 1.4), 10.8, .4); place(sfx, sparkle_sfx(), 10.9, .3)

# 4 — globe cutaway: whoosh wedge + pole ping
place(sfx, whoosh(.5), 12.6, .3); place(sfx, beep(1800, .12), 14.9, .5); place(sfx, chime(1318, .9), 14.9, .3)

# 5 — power connected: crackle building to activation boom
place(sfx, crackle(1.0), 17.2, .3); place(sfx, crackle(.8), 18.3, .35)
place(sfx, zap(.5), 18.8, .45); place(sfx, thud(45, .8, .9), 18.86); place(sfx, clang(380, 1.2), 18.86, .4)

# 6 — terrifying: heartbeat + stinger
place(sfx, heartbeat(60), 20.5); place(sfx, heartbeat(55), 21.3)
place(sfx, strings((38, 44, 50), 2.0, .4), 20.4)

# 7 — transmitting: signal beeps on the ring phase
for i in range(5): place(sfx, beep(900 + i * 60, .09), 22.4 + i * .25, .4)

# 8 — decoding: fast ticks then reveal chime
for i in range(20): place(sfx, tick(), 24.3 + i * .09, .28)
place(sfx, chime(1046, 1.4), 27.76, .45); place(sfx, sparkle_sfx(), 27.8, .3)

# 9 — not modern earth: glitchy stinger at the future reveal
place(sfx, whoosh(.4, False), 29.5, .3); place(sfx, crackle(.5), 29.6, .4); place(sfx, beep(2200, .06), 29.7, .35); place(sfx, beep(1600, .06), 29.8, .3)

# 10 — shutdown: alarm loop + button clunk
place(sfx, alarmTone(4.4, .22), 31.9)
place(sfx, thud(70, .4, 1.0), 35.14); place(sfx, clang(220, .6), 35.14, .3)

# 11 — flood / except one
place(sfx, wind(3.4, .3), 36.3)
for i, dt in enumerate([.9, 1.2, 1.5, 1.8]): place(sfx, pop(500 - i * 40), 36.3 + dt, .22)
place(sfx, chime(1568, 1.1), 38.72, .4)

# 12 — a city that doesn't exist yet
place(sfx, drone(220, 1.6, .18), 39.7); place(sfx, sparkle_sfx(), 40.3, .25)

# ===================== music: slow suspenseful underscore (D minor-ish) =====================
music = np.zeros(N)
BEAT = 60 / 66
PADS = [(38, (50, 57, 62)), (41, (53, 60, 65)), (36, (48, 55, 60)), (43, (55, 62, 67))]
def section(t0, t1, prog, pad_g=.3, pulse=True, pulse_g=.5):
    t = t0; bar = 0
    while t < t1 - .05:
        root, ch = prog[bar % len(prog)]
        place(music, drone(midi(root - 12), min(4 * BEAT, t1 - t) + .6, pad_g), t)
        if pulse:
            for bt in range(4): place(music, pizz(root, .4, pulse_g), t + bt * BEAT, 1)
        t += 4 * BEAT; bar += 1
# 0-16.56 outdoors: sparse, cold, unresolved
section(0, 16.56, PADS, .22, pulse=True, pulse_g=.3)
# 16.56-22.4 activation + terror: pad swells, no pulse (held breath)
place(music, drone(midi(26), 5.9, .4), 16.5)
place(music, strings((50, 53, 60), 2.0, .45), 20.3)
# 22.4-28.4 signal + decode: pulse returns, a bit faster, glock accents
section(22.4, 28.4, PADS, .26, pulse=True, pulse_g=.4)
for k, m in enumerate([74, 77, 72, 69]): place(music, glock(m, .9, .3), 27.9 + k * .22)
# 28.4-31.84 future reveal: dissonant pad
place(music, drone(midi(37), 3.5, .4), 28.3); place(music, drone(midi(43) * 1.0, 3.2, .22), 28.6)
# 31.84-36.32 shutdown: driving low pulse, rising tension
t = 31.9
while t < 36.2:
    place(music, pizz(29, .35, .55), t); place(music, pizz(29, .35, .3), t + BEAT / 2)
    t += BEAT
place(music, strings((41, 48, 53), 4.2, .4), 32.0)
# 36.32-39.68 flood: wide sorrowful pad
place(music, drone(midi(33), 3.4, .5), 36.3); place(music, strings((45, 50, 57), 3.2, .3), 37.6)
# 39.68-41.8 finale: single unresolved held tone, no cadence
place(music, drone(midi(45), 2.2, .35), 39.7); place(music, strings((45, 52, 57), 2.0, .3), 39.9)
music = lp(music, 5200)

# ---------------- VO + mix ----------------
vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1: vo = vo.mean(1)
vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 90)
envv = np.abs(signal.hilbert(vo)); envv = lp(envv, 20)
gain = np.where(envv > .15, (.15 / np.maximum(envv, 1e-6)) ** .4, 1.0); vo = vo * gain
vo = vo / np.max(np.abs(vo)) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
venv = lp(np.abs(VO), 6); vtrack = np.clip(venv / .05, 0, 1)
duck = 1 - .6 * vtrack
mixL = VO * 1.0 + music * .5 * duck + sfx * .75
mixR = mixL.copy()
out = np.stack([mixL, mixR], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pk = np.max(np.abs(out)); out = out / pk * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape, 'rms dB', 20 * np.log10(np.sqrt(np.mean(out ** 2))))
