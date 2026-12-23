# -*- coding: utf-8 -*-
"""配音处理：Breeze 原声 → 去停顿、提速到搞笑节奏、统一响度。→ vo5/NN.wav + vo5.json"""
import glob, os, json, wave, numpy as np
from script5 import R, L, SAME
from voice import env, tight, SR
from voice4 import rb
from scipy.signal import resample_poly
RATE = dict(ying=7.2, jing=6.6, wei=5.2, bao=6.0, tai=5.0, chu=4.8); PIT = dict(ying=0, jing=0, wei=0, bao=.6, tai=0, chu=-3.)
# 单句的目标速度(字/秒)和句中停顿(秒)
SP = {'02': 5.6, '07': 6, '09': 4.2, '10': 6.2, '12': 7.4, '14': 3.2, '15': 3.4, '16': 3.7, '20': 5., '21': 3, '22': 4.4, '25': 4.9, '26': 1.8, '29': 5.0, '30': 5.0, '33': 6.2, '38': 5.4, '42': 5., '43': 5.4, '44': 4.6, '49': 4.2, '51': 3, '52': 5.6, '53': 4., '54': 6.4, '55': 4.2, '56': 5., '57': 5.6, '58': 5, '60': 6., '62': 4.8, '63': 3.8}
GAP = {'02': .28, '20': .34, '24': .32, '49': .30, '55': .32, '53': .24, '63': .1, '44': .22, '11': .18, '56': .18, '58': .2, '29': .2, '62': .2}
SHOUT = '09 10 12 16 17 19 25 27 30 39 40 42 43 47 48 50 52 54 60'.split()
def rd(f): w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.; return resample_poly(x, SR // 1000, w.getframerate() // 1000).astype(np.float32)
def f0(x):
    h, w = int(.02 * SR), int(.04 * SR); o = []; e = [np.sqrt((x[i:i + w] ** 2).mean()) for i in range(0, len(x) - w, h)]; m = max(e)
    for k, i in enumerate(range(0, len(x) - w, h)):
        if e[k] < m * .2: continue
        s = x[i:i + w] * np.hanning(w); S = np.fft.irfft(np.abs(np.fft.rfft(s, 2 * w)) ** 2); lo, hi = int(SR / 600), int(SR / 65); q = lo + np.argmax(S[lo:hi]); S[q] > .45 * S[0] and o.append(SR / q)
    return np.percentile(o, 80) if o else 0
if __name__ == '__main__':
    os.makedirs('vo5', exist_ok=True); J = {}; tot = 0
    for n, w, tx, spk, ins, gs, k in R:
        C = [rd(f) for f in sorted(glob.glob(f'raw5/{n}_*.wav'))]; i = int(np.argmax([f0(c) for c in C])) if len(C) > 1 else 0; g = GAP.get(n, .09); x = tight(C[i], g)
        nz = sum('\u4e00' <= c <= '\u9fff' for c in spk); d = len(x) / SR; r = nz / d; want = SP.get(n, RATE[w]); tp = float(np.clip(want / r, .92, 1.75)); y = rb(x, tp, PIT[w], 'preserved'); y = tight(y, g)
        e = env(y, SR // 100); lo = np.sqrt((np.sort(e)[len(e) // 2:] ** 2).mean()); y = y * (.21 if n in SHOUT else .155) / lo; y = np.tanh(y * 1.25) / 1.25 * .95
        with wave.open(f'vo5/{n}.wav', 'wb') as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        m = env(y, SR // 25); m = np.clip((m / np.percentile(m, 92) - .12) / .88, 0, 1.1); J[n] = dict(d=round(len(y) / SR, 3), m=[round(float(v), 2) for v in m]); tot += len(y) / SR; print(n, w, f'选{i+1} 原{r:.1f}字/秒 x{tp:.2f} → {len(y)/SR:.2f}s 音高{f0(y):.0f}')
    for a, b in SAME.items(): J[a] = J[b]
    json.dump(J, open('vo5.json', 'w')); print('合计', round(tot, 1))
