# -*- coding: utf-8 -*-
"""原始配音 → vo/NN.wav（掐头尾、压停顿、变速变调、统一响度）+ vo.json（时长、嘴型）"""
import glob, os, sys, json, subprocess, shutil, numpy as np, wave
from script3 import L
SR = 48000
# 角色：(变速, 变调半音)
TU = dict(ying=(1.16, -1.5), bao=(1.22, 1.5), jing=(1.22, 0), fang=(1.2, 0), chen=(1.12, 0), wang=(1.05, -3.), lixin=(1.08, 1), bing=(1.12, -2.5), bing2=(1.05, -3), zhao=(1.0, 3), hai=(1.15, 4.5))
TW = {'06': 1.0, '14': 1.38, '17': 1.05, '23': 1.1, '25': 1.05, '45': 1.12, '53': 1.05, '54': 1.3, '56': 1.0, '61': .95, '63': .92, '65': 1.02, '67': .95, '72': .98, '42': 1.32, '07': 1.3, '34': 1.28, '43': 1.02, '36': 1.35, '64': 1.12, '70': 1.18}
def rd(f): 
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.int16).astype(np.float32) / 32768
def env(x, hop): n = max(1, len(x) // hop); return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
def tight(x, keep=.13):
    h = SR // 200; e = env(x, h); th = max(.006, np.percentile(e, 95) * .045); on = e > th; i = np.flatnonzero(on); a, b = max(0, i[0] - 5), min(len(on), i[-1] + 14); out = []; k = a; mk = int(keep * 200)
    while k < b:
        j = k
        while j < b and on[j] == on[k]: j += 1
        if on[k] or j - k <= mk: out.append(x[k * h:j * h])
        else: s = x[k * h:j * h]; q = mk * h // 2; f = np.linspace(1, 0, q); out.append(s[:q] * f + s[-q:] * f[::-1]); out.append(s[-q:] * 0 + s[-q:] * np.linspace(0, 1, q))
        k = j
    y = np.concatenate(out); n = int(.012 * SR); y[:n] *= np.linspace(0, 1, n); y[-n * 2:] *= np.linspace(1, 0, n * 2); return y
if __name__ == '__main__':
    if len(sys.argv) > 1:
        F = sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Speko-blob-*.wav'), key=lambda f: int(f.split('blob-')[1].split('-')[0])); print(len(F)); F = F[5:]
        O = [22, 55, 5, 47] + [1, 2, 3, 4] + list(range(6, 22)) + list(range(23, 28)) + list(range(28, 47)) + list(range(48, 55)) + list(range(56, 77)); assert len(O) == len(F) == 76, (len(O), len(F)); os.makedirs('raw', exist_ok=True); [shutil.copy(f, f'raw/{o:02d}.wav') for o, f in zip(O, F)]
    J = {}; tot = 0
    for n, w, tx in L:
        x = tight(rd(f'raw/{n}.wav')); tp, st = TU[w]; tp = TW.get(n, tp); x.astype(np.float32).tofile('/tmp/_a.f32')
        r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '/tmp/_a.f32', '-af', f'rubberband=tempo={tp}:pitch={2 ** (st / 12):.5f}:formant={"preserved" if w in ("ying", "wang") else "shifted"}', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; y = np.frombuffer(r, np.float32).copy(); y = tight(y, .15)
        e = env(y, SR // 100); lo = np.sqrt((np.sort(e)[len(e) // 2:] ** 2).mean()); y *= .16 / lo; y = np.tanh(y * 1.25) / 1.25 * .95
        with wave.open(f'vo/{n}.wav', 'wb') as g: g.setnchannels(1); g.setsampwidth(2); g.setframerate(SR); g.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        m = env(y, SR // 25); m = np.clip((m / np.percentile(m, 92) - .12) / .88, 0, 1.1); J[n] = dict(d=round(len(y) / SR, 3), m=[round(float(v), 2) for v in m]); tot += len(y) / SR; c = len([q for q in tx if q not in '，。！？、']); print(n, w, f'{len(y)/SR:.2f}s {c/(len(y)/SR):.1f}字/秒', tx)
    json.dump(J, open('vo.json', 'w')); print('合计', round(tot, 1))
