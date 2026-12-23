# -*- coding: utf-8 -*-
"""冷着演：不提速、不抬音高，只切掉头尾，留住自然停顿。两遍里挑音高更平的"""
import glob, os, json, wave, numpy as np
from script6 import R
from voice import env, tight, SR
from voice5 import rd, f0
os.makedirs('vo6', exist_ok=True); J = {}
for n, w, tx, *_ in R:
    C = [tight(rd(f), .34) for f in sorted(glob.glob(f'raw6/{n}_*.wav'))]; i = int(np.argmin([f0(c) for c in C])); y = C[i]; e = env(y, SR // 100); lo = np.sqrt((np.sort(e)[len(e) // 2:] ** 2).mean()); y = y * .15 / lo; y = np.tanh(y * 1.1) / 1.1 * .95
    with wave.open(f'vo6/{n}.wav', 'wb') as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    m = env(y, SR // 25); m = np.clip((m / np.percentile(m, 92) - .12) / .88, 0, 1.1); J[n] = dict(d=round(len(y) / SR, 3), m=[round(float(v), 2) for v in m]); print(n, w, [f'{len(c)/SR:.1f}s/{f0(c):.0f}' for c in C], '选', i + 1, end=' | ')
json.dump(J, open('vo6.json', 'w'))
