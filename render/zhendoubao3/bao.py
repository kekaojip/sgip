# -*- coding: utf-8 -*-
"""会说话的豆包：手机屏幕上一张原创的圆脸，嘴跟着配音开合；gag=道具镜头（乌鸦、省略号、黑线、标签、彩纸）"""
import math, numpy as np, cv2
import yt
from yt import clamp, W, H, _put, premul, _font
from phone import Chat, ras
from ink import mix
from PIL import Image, ImageDraw
F = np.float32; K = '#14202a'
EX = ('smile', 'happy', 'blank', 'star', 'scared', 'firm', 'think', 'sorry')


def face_svg(g, ex, mo, bl):
    """400×400，脸心 (200,215)"""
    A = lambda s: g.add(s); sw = 9
    A(f'<path d="M200 62Q196 34 168 26M200 62Q208 30 238 30" fill="none" stroke="{K}" stroke-width="{sw + 5}" stroke-linecap="round"/><path d="M200 60Q196 36 170 28M200 60Q208 32 236 32" fill="none" stroke="#5fd06a" stroke-width="8" stroke-linecap="round"/>')
    A(f'<ellipse cx="200" cy="215" rx="172" ry="158" fill="#3cc3b4" stroke="{K}" stroke-width="{sw}"/><ellipse cx="200" cy="228" rx="136" ry="116" fill="#fff7e6" stroke="{K}" stroke-width="{sw - 3}"/><path d="M84 128Q120 84 176 78" stroke="#a9f0e6" stroke-width="13" fill="none" stroke-linecap="round"/>')
    if ex == 'scared': A('<ellipse cx="200" cy="228" rx="132" ry="112" fill="#a8d8f0" opacity=".75"/>')
    if ex in ('smile', 'happy', 'star'): A('<ellipse cx="108" cy="252" rx="22" ry="13" fill="#ff9f94"/><ellipse cx="292" cy="252" rx="22" ry="13" fill="#ff9f94"/>')
    L = lambda d, w=11: A(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    for n, x in ((-1, 142), (1, 258)):
        if bl and ex not in ('happy', 'scared'): L(f'M{x - 20} 212h40'); continue
        if ex == 'happy': L(f'M{x - 25} 220Q{x} 178 {x + 25} 220', 12)
        elif ex == 'scared': L(f'M{x + n * 22} 186L{x - n * 18} 208L{x + n * 22} 230', 12)
        elif ex == 'star':
            P = ' '.join(f'{x + r * math.cos(a):.1f},{205 + r * math.sin(a):.1f}' for i in range(10) for r, a in (((34 if i % 2 == 0 else 15), -math.pi / 2 + i * math.pi / 5),)); A(f'<polygon points="{P}" fill="#ffcf3a" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
        else:
            dx = 12 if ex == 'sorry' else 0; dy = -12 if ex == 'think' else 6 if ex == 'sorry' else 0
            A(f'<ellipse cx="{x + dx}" cy="{206 + dy}" rx="17" ry="25" fill="{K}"/><ellipse cx="{x + dx - 6}" cy="{196 + dy}" rx="6" ry="8" fill="#fff"/>')
            if ex == 'firm': L(f'M{x - n * 28} 176L{x + n * 28} 158'); 
            if ex == 'sorry': L(f'M{x - n * 26} 162L{x + n * 24} 174', 9)
    m = mo * 11
    if mo == 0:
        L({'smile': 'M168 272Q200 300 232 272', 'happy': 'M160 268Q200 308 240 268', 'star': 'M160 268Q200 308 240 268', 'blank': 'M178 280h44', 'scared': 'M158 284q11 -16 21 0t21 0t21 0t21 0', 'firm': 'M172 284Q200 270 228 284', 'think': 'M184 284q18 -10 34 2', 'sorry': 'M174 286Q200 274 226 286'}[ex], 11)
    else:
        w = 26 + 3.0 * mo + (12 if ex in ('happy', 'star') else 0); y = 264; h = 10 + m
        A(f'<path d="M{200 - w} {y}Q200 {y - 8} {200 + w} {y}Q{200 + w * .8:.0f} {y + h} 200 {y + h + 3}Q{200 - w * .8:.0f} {y + h} {200 - w} {y}Z" fill="#7a1c2c" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>')
        if h > 24: A(f'<ellipse cx="200" cy="{y + h - 5}" rx="{w * .5:.0f}" ry="{h * .22:.0f}" fill="#ff7b78"/>')
    if ex in ('sorry', 'scared', 'think'): A(f'<path d="M334 96q26 36 0 46q-26 -10 0 -46Z" fill="#8edcf8" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
_FC = {}
def face(ex, mo, bl, q):
    k = (ex, mo, bl, q)
    if k not in _FC: _FC[k] = ras(lambda g: (g.add('<g transform="scale(%f)">' % (q / 400)), face_svg(g, ex, mo, bl), g.add('</g>')), q, q)
    return _FC[k]


class Bao(Chat):
    """ex='happy' 或 [(秒,'think'),(…)]；vo=[(秒,句号)] 说话；tags=[(秒,字)] 屏幕上方的字条（{}标红）"""
    def __init__(s, ex='smile', tags=(), vo=(), size=600, **k): Chat.__init__(s, [(t, 'ai', x) for t, x in tags], dots=0, **k); s.exk = [(0, ex)] if isinstance(ex, str) else ex; s.vo = vo; s.size = size
    def extra(s, put, t):
        tq = math.floor(t * 12.5 + 1e-4) / 12.5; ex = [e for a, e in s.exk if a <= tq + 1e-6][-1]; v = mouth(s.vo, tq); mo = 0 if v < .09 else int(clamp(v / .95) * 5) + 1; bl = (tq + .7) % 2.6 < .1; q = s.size; im = face(ex, mo, bl, q); a = 7 * abs(math.sin(t * 9)) if mo else 0; sq = 1 + .02 * mo * (1 if mo else 0); a += 6 * math.sin(t * 60) if ex == 'scared' else 0
        put(im, s.PW / 2, (330 if s.msgs else 250) + q / 2 - a, sq, q / 2, q / 2)
VO = {}
def mouth(vo, t):
    r = 0.
    for t0, n in vo:
        m = VO[n]['m']; i = int((t - t0) * 25)
        if 0 <= i < len(m): r = max(r, max(m[i:i + 2]))
    return r


# ---------------------------------------------------------------- 冷场道具
def dots3(t0, x, y, gap=.28, r=24, d=9.):
    """……  一颗一颗蹦"""
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        for i in range(3):
            u = (t - t0 - i * gap) / .12
            if u <= 0: break
            q = r * (min(1, u) + .35 * math.sin(math.pi * min(1, u))); p = (int((x + i * r * 3.4) * 8), int(y * 8)); cv2.circle(fr, p, int((q + 6) * 8), (34, 24, 28), -1, cv2.LINE_AA, 3); cv2.circle(fr, p, int(q * 8), (255, 255, 255), -1, cv2.LINE_AA, 3)
    f.dots = (t0, gap); return f
def gloom(t0, x=0, y=0, w=0, h=0, n=26, d=9.):
    """冷场：人不动，背后整个变成蓝灰，竖线往下刷。放在人后面"""
    R = np.random.RandomState(3); Ls = [(i * W / (n - 1) + R.uniform(-14, 14), R.uniform(330, 760), R.uniform(4, 9)) for i in range(n)]; yy = np.linspace(0, 1, H, dtype=F)[:, None, None]; G_ = np.broadcast_to(F((150, 112, 92)) * (1 - yy) + F((214, 196, 182)) * yy, (H, W, 3)).astype(np.uint8)
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        u = clamp((t - t0) / .22); fr[:] = cv2.addWeighted(fr, 1 - .86 * u, G_, .86 * u, 0)
        for a, b, q in Ls: e = b * u; cv2.fillPoly(fr, [np.int32([[a - q, 0], [a + q, 0], [a + 1, e], [a - 1, e]])], (96, 58, 44), cv2.LINE_AA)
    f.gloom = t0; return f
def crow(t0, y=230, d=1.7):
    """一只鸟飞过去，屁股后面拖着省略号"""
    def f(fr, t, sh):
        u = (t - t0) / d
        if not 0 <= u <= 1: return
        x = W + 160 - (W + 760) * u; yy = y + 18 * math.sin(t * 7); w = math.sin(t * 17); q = 8; c = (30, 22, 26)
        pt = lambda P: np.int32(np.array(P) * q)
        body = cv2.ellipse2Poly((int(x), int(yy)), (62, 34), 0, 0, 360, 10); cv2.fillPoly(fr, [body], c, cv2.LINE_AA); cv2.circle(fr, (int((x - 58) * q), int((yy - 18) * q)), 30 * q, c, -1, cv2.LINE_AA, 3); cv2.fillPoly(fr, [pt([[x - 82, yy - 26], [x - 122, yy - 10], [x - 80, yy - 4]])], (40, 170, 245), cv2.LINE_AA, 3); cv2.fillPoly(fr, [pt([[x + 50, yy - 10], [x + 108, yy - 24], [x + 100, yy + 16]])], c, cv2.LINE_AA, 3)
        cv2.fillPoly(fr, [pt([[x - 22, yy - 12], [x + 34, yy - 12], [x + 30, yy - 12 - 82 * w]])], (62, 50, 56), cv2.LINE_AA, 3); cv2.circle(fr, (int((x - 64) * q), int((yy - 24) * q)), 9 * q, (255, 255, 255), -1, cv2.LINE_AA, 3); cv2.circle(fr, (int((x - 66) * q), int((yy - 23) * q)), 4 * q, (20, 14, 18), -1, cv2.LINE_AA, 3)
        for i in range(6): cv2.circle(fr, (int((x + 170 + i * 58) * q), int((yy + 4) * q)), 11 * q, (30, 22, 26), -1, cv2.LINE_AA, 3)
    f.crow = t0; return f
_TG = {}
def tag(txt, t0=.0, d=2.2):
    """左上角小字条：年份地点"""
    def f(fr, t, sh):
        if not t0 <= t < t0 + d: return
        if txt not in _TG:
            ft = _font('sans', 44); w = int(ft.getlength(txt)) + 64; im = Image.new('RGBA', (w, 86), (0, 0, 0, 0)); g = ImageDraw.Draw(im); g.rounded_rectangle((3, 3, w - 4, 82), 14, fill=(255, 246, 220, 255), outline=(34, 24, 28, 255), width=6); g.text((32, 10), txt, font=ft, fill=(34, 24, 28, 255)); _TG[txt] = premul(np.array(im)[..., [2, 1, 0, 3]].copy())
        u = 1 - (1 - clamp((t - t0) / .2)) ** 3; _put(fr, _TG[txt], F([[1, 0, 60 - 700 * (1 - u)], [0, 1, 56]]))
    return f
def confetti(t0, n=70, seed=2):
    R = np.random.RandomState(seed); A = [(R.uniform(0, W), R.uniform(-500, 0), R.uniform(420, 800), R.uniform(0, 6), R.randint(5)) for _ in range(n)]; C = [(80, 90, 255), (60, 210, 255), (120, 210, 90), (240, 170, 70), (220, 120, 230)]
    def f(fr, t, sh):
        if t < t0: return
        for x, y, v, p, c in A: a = t * 6 + p; X = x + 40 * math.sin(t * 3 + p); Y = y + v * (t - t0) * 1.5; cv2.fillPoly(fr, [np.int32(cv2.boxPoints(((X, Y), (26, 6 + 12 * abs(math.sin(a))), math.degrees(a))))], C[c], cv2.LINE_AA)
    return f
