# -*- coding: utf-8 -*-
"""配音对时：python3 align.py 配音.mp3 旁白.txt → times.json（每句起止秒）
旁白.txt 一行一句，跟 LINES 一一对应。按停顿切句；停顿数对不上时，在停顿里挑出最合字数的切法。
打印出来核一遍：哪句每秒字数离谱(小于 2.5 或大于 9)，就听一下那里，手改 times.json。"""
import sys, json, subprocess, numpy as np
def run(voice, txt, out='times.json'):
    L = [l.strip() for l in open(txt, encoding='utf8') if l.strip()]; n = [max(1, len([c for c in l if c.isalnum()])) for l in L]; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', voice, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); h = 160
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')[::h]); th = max(np.percentile(e, 95) * .06, 1e-5); v = e > th; on = np.flatnonzero(v); a0, a1 = on[0], on[-1]; G = []; i = a0
    while i < a1:
        if not v[i]:
            j = i
            while not v[j]: j += 1
            if j - i >= 8: G.append((i, j))
            i = j
        else: i += 1
    if len(G) < len(L) - 1: raise SystemExit(f'停顿只有 {len(G)} 处，不够切 {len(L)} 句，配音里句间要停一下，或手写 times.json')
    # 动态规划：从所有停顿里挑 句数-1 个，让每句时长跟字数最配，停得越久越像句末
    B = [(a0, a0)] + G + [(a1, a1)]; sp = sum(b[0] - a[1] for a, b in zip(B[:-1], B[1:])); per = sp / sum(n); m = len(B); K = len(L); D = np.full((K + 1, m), 1e18); P = np.zeros((K + 1, m), int); D[0, 0] = 0
    for k in range(1, K + 1):
        for j in range(k, m if k < K else m):
            if k == K and j != m - 1: continue
            for q in range(k - 1, j):
                if D[k - 1, q] > 1e17: continue
                d = (B[j][0] - B[q][1]) / (per * n[k - 1]); c = D[k - 1, q] + np.log(max(d, .05)) ** 2 * 4 - .9 * np.log(max(1, B[j][1] - B[j][0])) * (k < K)
                if c < D[k, j]: D[k, j] = c; P[k, j] = q
    j = m - 1; T = []
    for k in range(K, 0, -1): q = P[k, j]; T.append((B[q][1] / 100, B[j][0] / 100)); j = q
    T = T[::-1]; json.dump(T, open(out, 'w'))
    for (a, b), l, q in zip(T, L, n): r = q / max(.1, b - a); print(f'{a:7.2f} {b:7.2f} {r:4.1f}字/秒 {"←核一下" if r < 2.5 or r > 9 else ""} {l}')
    return T
if __name__ == '__main__': run(*sys.argv[1:4])
