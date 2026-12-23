# -*- coding: utf-8 -*-
"""音效：现成的真声(sounds/，全部 CC0) + 合成的风、扫帚、闷响、弦音。
M=Mix(总秒数)；M.put('step_dirt_1',秒,音量,速度)；M.add(波形,秒,音量)；M.auto(shots) 自动补脚步、片名、震动；M.save(文件, voice=配音)"""
import subprocess, os, math, numpy as np
from scipy.signal import butter, sosfilt
import scipy.io.wavfile as WV
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); _r = np.random.default_rng(7); _c = {}
T = lambda d: np.arange(int(d * SR)) / SR
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
nz = lambda d: _r.normal(0, 1, int(d * SR))
def load(f):
    if f not in _c: p = f if os.path.isfile(f) else f'{HERE}/sounds/{f}.ogg'; _c[f] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
    return _c[f]
def nm(x): return x / max(1e-6, np.abs(x).max())
def verb(x, k=.3): y = np.concatenate([x, np.zeros(int(.5 * SR))]); z = y.copy(); [z.__setitem__(slice(int(d * SR), None), z[int(d * SR):] + y[:-int(d * SR)] * g * k) for d, g in ((.031, .6), (.053, .5), (.089, .4), (.137, .3), (.211, .2), (.33, .12))]; return z
def sweep(d=.42): t = T(d); return nm(bp(nz(d), 900, 5200) * np.sin(np.pi * t / d) ** 1.6 * (1 + .5 * np.sin(t * 190)))          # 扫帚
def whoosh(d=.35, a=300, b=3200): t = T(d); x = nz(d); return nm((bp(x, a, b * .5) * (1 - t / d) + bp(x, a * 2, b) * (t / d)) * np.sin(np.pi * t / d) ** 2)
def boom(d=1.4, f=52): t = T(d); return nm(np.sin(2 * np.pi * (f * t + 18 * (1 - np.exp(-t * 22)))) * np.exp(-t * 3.6) + lp(nz(d), 260) * np.exp(-t * 14) * 1.2)       # 片名砸下来
def ring(f=2100, d=1.6): t = T(d); return nm(sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 2.6), (1.51, .6, 3.4), (2.37, .5, 5), (3.12, .3, 8))) * np.minimum(1, t * 900))       # 剑鸣
def pluck(f=220, d=1.8):  # 弦音
    n = int(SR / f); b = _r.uniform(-1, 1, n); y = np.zeros(int(d * SR)); y[:n] = b
    for i in range(n, len(y), n): m = min(n, len(y) - i); p = y[i - n:i]; q = (.5 * p + .5 * np.roll(p, 1)) * .994; y[i:i + m] = q[:m]
    return nm(y)
def heart(): t = T(.5); return nm(np.sin(2 * np.pi * 58 * t) * np.exp(-t * 16) + .7 * np.roll(np.sin(2 * np.pi * 52 * t) * np.exp(-t * 18), int(.20 * SR)) * (t > .20))
def riser(d=1.2): t = T(d); return nm(bp(nz(d), 300, 2400) * (t / d) ** 3 + .4 * np.sin(2 * np.pi * np.cumsum(180 + 500 * (t / d) ** 2) / SR) * (t / d) ** 3)
def ding(f=1320, d=1.): t = T(d); return nm(np.sin(2 * np.pi * f * t) * np.exp(-t * 5) + .4 * np.sin(4 * np.pi * f * t) * np.exp(-t * 8))
def wind(d, lo=160, hi=1100, sp=5.1): t = T(d); return nm(bp(nz(d), lo, hi)) * (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * t / sp - 1)) ** 2)
class Mix:
    def __init__(s, d): s.d = d; s.x = np.zeros(int((d + .1) * SR)); s.b = np.zeros_like(s.x)
    def add(s, y, t, g=1., bed=False): i = int(t * SR); y = y[max(0, -i):]; i = max(0, i); e = min(len(s.x), i + len(y)); (s.b if bed else s.x)[i:e] += y[:e - i] * g if e > i else 0
    def put(s, n, t, g=.5, sp=1.): y = load(n); y = np.interp(np.arange(0, len(y), sp), np.arange(len(y)), y); s.add(nm(y), t, g)
    def bed(s, y, a, b, g=.15, f=.35): n = int((b - a) * SR); y = np.resize(y, n) * g; k = min(n // 2, int(f * SR)); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); s.add(y, a, 1., True)
    def auto(s, shots, step='step_dirt', g=.20):
        """小人走路自动配脚步；片名配闷响；shake 配一下重音"""
        t0 = 0.
        for sh in shots:
            for m in sh.men:
                if not m.go: continue
                m.build(sh.dur + .1); k = m.h / 1.62; last = 0; d = 0.; px = m.X(0)
                for q in np.arange(0, sh.dur, .02):
                    x = m.X(q); d += abs(x - px) / k; px = x
                    if int(d / .60) > last: last = int(d / .60); s.put(f'{step}_{last % 5 + 1}', t0 + q, g * (1 - .45 * m.gray), _r.uniform(.92, 1.08))
            if sh.title: s.add(verb(boom(), .4), t0 + sh.title[0] + .10, .85); s.add(whoosh(.22), t0 + sh.title[0] - .08, .30)
            for q, p in sh.shake: sh.title or s.add(boom(.5, 70), t0 + q, min(.6, p / 32))
            t0 += sh.dur
    def save(s, fn, voice=None, vg=1.):
        x = s.x.copy(); b = s.b
        if voice:
            v = load(voice); v = np.resize(np.concatenate([v, np.zeros(len(x))]), len(x)); e = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same'); e = np.convolve(np.minimum(1, e / .02), np.ones(9600) / 9600, 'same'); x = x * (1 - .45 * e) + b * (1 - .55 * e) + nm(v) * .9 * vg
        else: x = x + b
        x = np.tanh(x * 1.05); x = x / max(1., np.abs(x).max() / .95); WV.write(fn, SR, (np.stack([x, x], 1) * 32000).astype(np.int16))
