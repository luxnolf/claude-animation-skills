#!/usr/bin/env python3
"""Voice + synthesised music and effects. sound.py <episode dir> <seconds> <out.wav>
<episode>/cues.json: {"wind": [[t0, t1, level], ...], "hits": [[t, kind, level], ...]}  kinds: boom whoosh pop splash thud tick riser"""
import json, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
ep, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
SR = 48000; N = int(dur * SR); rs = np.random.default_rng(7)
v, sr = sf.read(f'{ep}/audio/vo.wav'); v = resample_poly(v, SR, sr); vo = np.zeros(N); vo[:min(N, len(v))] = v[:N]
vo *= 10 ** (-17 / 20) / (np.sqrt(np.mean(vo[np.abs(vo) > .01] ** 2)))
flt = lambda x, f, kind: sosfilt(butter(2, f, kind, fs=SR, output='sos'), x)
t = np.arange(N) / SR
cues = json.load(open(f'{ep}/cues.json')); fx = np.zeros(N)
def add(at, x, g):
    i = int(at * SR); n = min(len(x), N - i)
    if n > 0 and i >= 0: fx[i:i + n] += x[:n] * g
def T(d): return np.arange(int(d * SR)) / SR
def sound(k):
    if k == 'boom': q = T(1.1); return np.sin(2 * np.pi * (38 * q + 14 * (1 - np.exp(-q * 9)))) * np.exp(-q * 4) * .9 + flt(rs.normal(size=len(q)), 500, 'low') * np.exp(-q * 14) * .6
    if k == 'thud': q = T(.4); return np.sin(2 * np.pi * (60 * q + 5 * (1 - np.exp(-q * 20)))) * np.exp(-q * 11) + flt(rs.normal(size=len(q)), 900, 'low') * np.exp(-q * 30) * .7
    if k == 'whoosh': q = T(.45); return flt(rs.normal(size=len(q)), [350, 2600], 'band') * np.sin(np.pi * q / .45) ** 2 * 1.1
    if k == 'splash': q = T(1.2); return flt(rs.normal(size=len(q)), [500, 6000], 'band') * np.exp(-q * 4) * np.minimum(1, q * 80)
    if k == 'crack': q = T(.18); return flt(rs.normal(size=len(q)), [900, 5200], 'band') * np.exp(-q * 32) * 1.8
    if k == 'pop': q = T(.12); return np.sin(2 * np.pi * (420 * q + 1800 * q * q)) * np.exp(-q * 30) * .7
    if k == 'tick': q = T(.05); return np.sin(2 * np.pi * 1500 * q) * np.exp(-q * 110) * .6
    if k == 'riser': q = T(1.6); return flt(rs.normal(size=len(q)), [300, 3000], 'band') * (q / 1.6) ** 3
for at, k, g in cues['hits']: add(at, sound(k), g * .3)
env = np.zeros(N)
for a, b, g in cues.get('wind', []): env = np.maximum(env, g * np.clip(np.minimum((t - a) / .25, (b - t) / .25), 0, 1))
fx += flt(rs.normal(size=N), [180, 1100], 'band') * env * (.8 + .2 * np.sin(t * 2.1)) * .16
# music: a low pulse and a minor pad that changes every four bars
bpm = 104; beat = 60 / bpm; mus = np.zeros(N); roots = [43.65, 51.91, 38.89, 46.25]
for i in range(int(dur / (beat / 2))):
    at = i * beat / 2; f = roots[int(at / (beat * 8)) % 4]; q = T(beat / 2 * .92); n = int(at * SR); s = np.tanh(2 * np.sin(2 * np.pi * f * 2 * q)) * np.exp(-q * 9) * (1 if i % 4 == 0 else .55)
    m = min(len(s), N - n); mus[n:n + m] += s[:m] * .5
for i in range(int(dur / (beat * 8)) + 1):
    f = roots[i % 4] * 4; n = int(i * beat * 8 * SR); q = T(beat * 8); s = sum(np.sin(2 * np.pi * f * r * q + r) for r in (1, 1.189, 1.498)) * np.sin(np.pi * q / q[-1]) ** .5 * .12; m = min(len(s), N - n)
    if m > 0: mus[n:n + m] += s[:m]
duck = 1 - .55 * np.clip(flt(np.abs(vo), 4, 'low') * 14, 0, 1)
bed = (mus * .055 + fx) * duck; bed[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))
x = vo + bed; sf.write(out, x / max(1, np.abs(x).max() / .95), SR)
# how far the voice sits above everything else, line by line
for l in json.load(open(f'{ep}/audio/lines.json')):
    a, b = int(l['start'] * SR), int((l['start'] + l['dur']) * SR); d = 20 * np.log10(np.sqrt(np.mean(vo[a:b] ** 2)) / (np.sqrt(np.mean(bed[a:b] ** 2)) + 1e-9))
    print(f"{'LOW ' if d < 8 else ''}voice +{d:.1f} dB  {l['text'][:50]}")
