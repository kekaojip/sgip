# -*- coding: utf-8 -*-
"""配音 + 表演：吼的句子分段抬音高、尾字拉长上扬、加撕裂感。→ vo4/NN.wav + vo4.json"""
import glob, os, sys, json, subprocess, shutil, numpy as np, wave
from script4 import L
from voice import rd, env, tight, SR
TU = dict(ying=(1.12, -1.0), bao=(1.12, 1.2), jing=(1.16, 0))
TW = {'01': 1.0, '02': .95, '03': .92, '07': 1.0, '09': 1.12, '11': 1.0, '13': 1.2, '18': 1.22, '21': .95, '22': 1.25, '25': .85, '26': 1.12, '30': 1.1, '31': 1.0, '36': 1.18, '39': .92, '38': 1.0, '42': .98, '43': 1.05, '45': 1.15}
# 吼：每一段抬几个半音, 尾字拉长倍数, 撕裂
SH = {'04': ((4,), 1.5, 2.2), '05': ((0, 2), 1.5, 2.), '06': ((1, 2.5, 4), 1.5, 1.8), '08': ((2, 4.5), 1.7, 2.8), '10': ((1.5, 3.5), 1.7, 2.4), '12': ((4,), 1.9, 3.), '15': ((2.5, 5), 1.7, 2.8), '16': ((0, 2.5), 1.4, 2.), '17': ((1, 3), 1.4, 2.), '19': ((4, 5.5), 1.8, 3.), '23': ((4,), 1.6, 2.2), '27': ((3, 6), 2., 3.4), '32': ((1, 3), 1.6, 2.4), '33': ((3, 5), 1.8, 2.8), '34': ((3,), 1.4, 2.4), '35': ((2,), 1.4, 2.2), '44': ((5,), 2.2, 3.4), '46': ((5,), 2.2, 3.4)}
def rb(x, tp, st, fm='shifted'):
    x.astype(np.float32).tofile('/tmp/_r.f32'); r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/_r.f32', '-af', f'apad=pad_dur=0.08,rubberband=tempo={tp}:pitch={2 ** (st / 12):.5f}:formant={fm}:pitchq=quality', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; y = np.frombuffer(r, np.float32).copy(); n = int(len(x) / tp); return y[:max(n, 10)]
def valley(e, a, b): a = max(0, a); b = min(len(e), max(b, a + 1)); return a + int(np.argmin(e[a:b]))
def xf(P, n=int(.008 * SR)):
    y = P[0]
    for q in P[1:]: k = min(n, len(y), len(q)); f = np.linspace(0, 1, k); y = np.concatenate([y[:-k], y[-k:] * (1 - f) + q[:k] * f, q[k:]])
    return y
def shout(x, steps, tail, grit):
    h = SR // 200; e = np.convolve(env(x, h), np.ones(5) / 5, 'same'); N = len(e); ct = [0]
    for i in range(1, len(steps)): c = int(N * i / len(steps)); ct.append(valley(e, c - N // 6, c + N // 8))
    en = valley(e, N - 62, N - 26) if N > 90 else int(N * .6); P = []
    for i, s in enumerate(steps):
        a = ct[i]; b = ct[i + 1] if i + 1 < len(steps) else en; P.append(rb(x[a * h:b * h], 1.26, s))
    z = x[en * h:]; m = len(z) // 2; P += [rb(z[:m], 1 / tail * 1.3, steps[-1] + 1.2), rb(z[m:], 1.15 / tail, steps[-1] + 2.4)]; y = xf(P)
    y = y / max(1e-6, np.abs(y).max()); w = np.tanh(y * grit) ; w = w * .8 + .2 * np.tanh(y * grit * 3) * np.abs(y) ** .5; return w
if __name__ == '__main__':
    os.makedirs('raw4', exist_ok=True); os.makedirs('vo4', exist_ok=True)
    if len(sys.argv) > 1: F = sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'), key=lambda f: int(f.split('blob-')[1].split('-')[0]))[-46:]; [shutil.copy(f, f'raw4/{i + 1:02d}.wav') for i, f in enumerate(F)]
    J = {}; tot = 0
    for n, w, tx in L:
        x = tight(rd(f'raw4/{n}.wav'), .16 if n not in ('03', '25', '39') else .4); tp, st = TU[w]; tp = TW.get(n, tp)
        y = shout(x, *SH[n]) if n in SH else rb(x, tp, st, 'preserved' if w == 'ying' else 'shifted'); y = tight(y, .16 if n not in ('03', '25', '39') else .4)
        e = env(y, SR // 100); lo = np.sqrt((np.sort(e)[len(e) // 2:] ** 2).mean()); y = y * (.21 if n in SH else .15) / lo; y = np.tanh(y * 1.25) / 1.25 * .95
        with wave.open(f'vo4/{n}.wav', 'wb') as g: g.setnchannels(1); g.setsampwidth(2); g.setframerate(SR); g.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        m = env(y, SR // 25); m = np.clip((m / np.percentile(m, 92) - .12) / .88, 0, 1.1); J[n] = dict(d=round(len(y) / SR, 3), m=[round(float(v), 2) for v in m]); tot += len(y) / SR
    json.dump(J, open('vo4.json', 'w')); print('合计', round(tot, 1))
