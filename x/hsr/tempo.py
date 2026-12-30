# 逐句时间表：没有录音按字数估；有录音读 som/dur.json {"行号": 秒}
import re, json, os
D = os.path.dirname(os.path.abspath(__file__)); L = open(D + '/../../v2.txt', encoding='utf8').read().split('\n')
rec = json.load(open(D + '/som/dur.json')) if os.path.exists(D + '/som/dur.json') else {}
ren = json.load(open(D + '/som/dur_en.json')) if os.path.exists(D + '/som/dur_en.json') else {}
extra = {3:.3, 6:.7, 11:.6, 12:.3, 15:.3, 18:.6, 23:.4, 24:.5, 28:.4, 31:.5, 33:.3, 34:.7, 35:2.2, 38:.3, 39:.4, 41:.5, 42:1.0, 44:.5, 46:.9, 48:.5, 50:.4, 52:1.0, 53:.8, 57:.7, 58:.4, 59:1.2, 63:.6, 64:1.8, 66:.4, 68:.6, 69:.5, 70:.9, 71:.4, 72:1.0, 75:.4, 76:.4, 77:.8, 78:.8, 79:.8, 80:1.2, 81:2.6}
pre = {1:.5, 14:.3, 20:.3, 26:.4, 37:.4, 44:.6, 48:.8, 55:.3, 61:.5, 74:1.2}
t = 0.; A = [0] * 90; B = [0] * 90; leg = []
for i, s in enumerate(L, 1):
    s = s.strip()
    if not s: A[i] = B[i] = round(t * 30); continue
    n = len(re.findall(r'[\u4e00-\u9fff]', s)); p = len(re.findall('[，。？！]', s)) - 1
    d = rec.get(str(i)) or n / 5.2 + p * .16 + .1
    if rec: d = max(d, ren.get(str(i), 0) - .25)   # 中英文共用一套画面
    a = t; t += pre.get(i, 0); leg.append((round(t, 3), round(t + d, 3), i, s)); t += d + .28 + extra.get(i, 0); A[i] = round(a * 30); B[i] = round(t * 30)
for i in range(len(L) + 1, 90): A[i] = B[i] = round(t * 30)
open(D + '/tempo.hpp', 'w').write('#pragma once\nstatic const int TLA[90]={%s};\nstatic const int TLB[90]={%s};\nconst int NQ=%d;\n' % (','.join(map(str, A)), ','.join(map(str, B)), round(t * 30)))
json.dump(leg, open(D + '/som/leg.json', 'w'), ensure_ascii=False); print('总长 %.1f 秒 %d 帧' % (t, round(t * 30)))
