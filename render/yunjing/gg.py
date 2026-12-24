# -*- coding: utf-8 -*-
"""圆头小人 × 有妖气式吐槽动画：圆头和简单五官不动，身子有肩有手有衣褶，两层阴影+轮廓光，线有粗细，背景打光"""
import sys, os, math, subprocess, numpy as np, cv2
sys.path.insert(0, '/root/w/zhen2'); K = '#16121a'; W, H = 1920, 1080
def cat(P, n=14, close=False):
    P = np.array(P, float); Q = np.vstack([P[-1], P, P[0], P[1]]) if close else np.vstack([P[0], P, P[-1]]); O = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for u in np.linspace(0, 1, n, endpoint=False): O.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    if not close: O.append(Q[-2])
    return np.array(O)
D = lambda P: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)
class G:
    def __init__(s): s.o = []; s.d = []; s.n = 0
    def a(s, q): s.o.append(q)
    def p(s, d, f='none', w=0, k=K, op=1, ex=''): s.a(f'<path d="{d}" fill="{f}" stroke="{k if w else "none"}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}" {ex}/>')
    def ln(s, P, w=8, c=K, t0=.15, t1=.15, op=1):
        """两头尖中间粗的线"""
        q = cat(P); n = len(q); t = np.gradient(q, axis=0); t /= np.maximum(np.hypot(*t.T), 1e-6)[:, None]; m = np.c_[-t[:, 1], t[:, 0]]; u = np.linspace(0, 1, n); r = w / 2 * np.minimum(1, np.minimum((u + .02) / max(t0, .01), (1.02 - u) / max(t1, .01))) ** .7; s.p(D(np.vstack([q + m * r[:, None], (q - m * r[:, None])[::-1]])) + 'Z', c, op=op)
    def clip(s, d): s.n += 1; s.d.append(f'<clipPath id="c{s.n}"><path d="{d}"/></clipPath>'); s.a(f'<g clip-path="url(#c{s.n})">')
    def end(s): s.a('</g>')
    def cel(s, d, base, shade, light=None, sh=(), hi=(), w=9):
        """底色 + 硬边阴影 + 轮廓光 + 外线"""
        s.p(d, base); s.clip(d); [s.p(q, shade) for q in sh]; [s.p(q, light or '#fff', op=.9) for q in hi]; s.end(); s.p(d, w=w)
    def svg(s, w, h, tf=''): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{"".join(s.d)}</defs><g transform="{tf}">{"".join(s.o)}</g></svg>'
def raster(svg): r = subprocess.run(['rsvg-convert', '--unlimited', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout; return cv2.imdecode(np.frombuffer(r, np.uint8), -1)
def over(b, im, bl=0):
    if bl: im = cv2.GaussianBlur(im.astype(np.float32) * np.dstack([im[..., 3:] / 255.] * 3 + [np.ones_like(im[..., 3:], float)]).astype(np.float32), (0, 0), bl); a = im[..., 3:] / 255; b[:] = (b * (1 - a) + im[..., :3]).clip(0, 255); return
    a = im[..., 3:].astype(np.float32) / 255; b[:] = (b * (1 - a) + im[..., :3] * a).clip(0, 255)
FACE = D(cat([(-150, 0), (-140, -72), (-88, -134), (0, -154), (88, -134), (140, -72), (150, 0), (136, 72), (84, 128), (0, 146), (-84, 128), (-136, 72)], 12, True)) + 'Z'
SK, SS, SL = '#fce6d2', '#dba98d', '#fff6e8'
def head(g, who, **k): g.a('<g transform="translate(0 -6) scale(.80)">'); head_(g, who, **k); g.end()
def head_(g, who, eo=1., look=0, br=0, mouth='line', sweat=0):
    king = who == 'king'; HC = '#241f2b'; HL = '#5a5270'
    g.cel(D(cat([(-148, -8), (-172, -20), (-180, 14), (-166, 44), (-144, 40)], 10, True)) + 'Z', SK, SS, sh=['M-190 0H-150V60H-190Z'], w=8); g.cel(D(cat([(148, -8), (172, -20), (180, 14), (166, 44), (144, 40)], 10, True)) + 'Z', SK, SS, w=8); g.ln([(158, -4), (168, 10), (158, 26)], 5, '#b98168')
    g.p(FACE, SS); g.clip(FACE); g.a(f'<ellipse cx="36" cy="-14" rx="150" ry="146" fill="{SK}"/>'); g.p('M-160 -170H160V-84Q90 -58 0 -60T-160 -78Z', SS); g.a('<ellipse cx="-70" cy="52" rx="34" ry="17" fill="#f08a78" opacity=".20"/><ellipse cx="88" cy="50" rx="34" ry="17" fill="#f08a78" opacity=".20"/>'); g.p('M146 -40Q152 40 104 112Q140 60 136 -40Z', SL); g.end(); g.p(FACE, w=10)
    # 头发
    h = D(cat([(-154, 22), (-166, -50), (-128, -132), (-50, -170), (50, -170), (128, -132), (166, -50), (154, 22), (140, -18), (126, -66), (70, -98), (0, -106), (-70, -98), (-126, -66), (-140, -18)], 10, True)) + 'Z'; g.cel(h, HC, '#15111a', w=8); g.clip(h); [g.ln([(x, -168), (x * 1.18, -130), (x * 1.32, -86)], 7, HL, .3, .5) for x in (-86, -58, -26, 40, 66, 94)]; g.end()
    if king:
        c = 'M-84 -146L-74 -232H78L88 -146Q0 -116 -84 -146Z'; g.cel(c, '#38324a', '#211c2e', '#6b6288', sh=['M-90 -240H-10L-20 -120H-90Z'], hi=['M66 -232H78L88 -140H74Z']); g.p('M-84 -160Q0 -130 87 -160L84 -186Q0 -158 -81 -186Z', '#e0a63a', 6); g.p('M-10 -170L2 -196L14 -170L2 -148Z', '#c8322f', 5)
        g.cel('M-222 -262L170 -262L220 -222L-192 -222Z', '#4d4566', '#332c46', sh=['M-222 -262H-16L14 -222H-192Z']); g.cel('M-192 -222H220V-202H-192Z', '#b3292c', '#7a1a22', sh=['M-192 -212H220V-202H-192Z'], w=8)
        for i in range(9):
            x = -176 + i * 47.5; n = 7 if i in (0, 8) else 6 if i in (1, 7) else 5; g.p(f'M{x} -202V{-196 + n * 17}', w=3)
            for j in range(n): c_ = ('#fff3d8', '#d8443a', '#fff3d8', '#3f9f94')[j % 4]; y = -190 + j * 17; g.a(f'<circle cx="{x}" cy="{y}" r="7.4" fill="{c_}" stroke="{K}" stroke-width="3.4"/><circle cx="{x + 2}" cy="{y - 2.4}" r="2" fill="#fff"/>')
    else:
        c = D(cat([(-118, -112), (-104, -196), (-60, -236), (60, -236), (104, -196), (118, -112), (0, -84)], 10, True)) + 'Z'; g.cel(c, '#3b4660', '#252d42', '#7787aa', sh=['M-130 -250H-24Q-50 -160 -40 -80H-130Z'], hi=['M84 -220Q112 -180 112 -110H126V-230Z']); g.p('M-116 -120Q0 -90 116 -120L113 -146Q0 -116 -113 -146Z', '#d9a441', 6)
    # 五官：还是圆头小人的简单脸，加眼皮和神
    for n, x in ((-1, -46), (1, 64)):
        w_ = 19 if n < 0 else 18; g.a(f'<ellipse cx="{x + look}" cy="8" rx="{w_}" ry="{27 * eo:.0f}" fill="{K}"/><ellipse cx="{x + look + 6}" cy="{8 - 11 * eo:.0f}" rx="6.5" ry="{8.5 * eo:.0f}" fill="#fff"/><ellipse cx="{x + look - 6}" cy="{8 + 13 * eo:.0f}" rx="3.4" ry="{4 * eo:.0f}" fill="#8a7fb0"/>'); y = 8 - 30 * eo; g.ln([(x - 30, y + 9), (x, y - 5), (x + 30, y + 7)], 10, t0=.3, t1=.3); g.ln([(x - 17, 40), (x, 45), (x + 17, 40)], 4, '#b98168')
        g.ln([(x - 38, -46 + (br if n < 0 else -br * .3)), (x, -62), (x + 38, -44 + (-br * .3 if n < 0 else br))][::(1 if n < 0 else -1)], 19 if king else 13, t0=.2, t1=.5)
    g.ln([(18, 26), (32, 48), (14, 54)], 6, '#a8674e', .4, .3); g.p('M16 54L34 48L30 64Z', SS)
    if mouth == 'whisper': g.p('M-4 92Q14 82 36 90Q34 110 16 112Q-2 108 -4 92Z', '#6e1822', 7); g.p('M4 104Q16 98 28 103Q22 111 14 110Q8 109 4 104Z', '#ee7f78')
    elif mouth == 'wave': g.ln([(-22, 96), (-6, 88), (8, 98), (24, 88), (40, 96)], 7)
    else: g.ln([(-14, 96), (14, 92), (44, 97)], 8)
    if king:
        for n in (-1, 1): g.ln([(16 + n * 3, 72), (16 + n * 34, 74), (16 + n * 78, 98 - 4 * (n > 0))], 15, '#1d1822', .06, .7); g.ln([(16 + n * 12, 70), (16 + n * 36, 72), (16 + n * 58, 82)], 3.5, HL)
        b = D(cat([(-8, 124), (16, 118), (40, 124), (36, 168), (18, 214), (2, 168)], 10, True)) + 'Z'; g.cel(b, '#241f2b', '#15111a', w=6); g.ln([(20, 130), (24, 160), (18, 196)], 5, HL)
    if sweat: g.cel(D(cat([(-116, -70), (-96, -34), (-116, -14), (-136, -34)], 8, True)) + 'Z', '#a8e2f6', '#5fb4dc', w=6)
def kingbody(g):
    B = 'M-66 112L-120 156L-262 204Q-300 222 -304 280L-262 430L-236 520L-300 780H300L236 520L262 430L304 280Q300 222 262 204L120 156L66 112Z'
    g.cel(B, '#3f3956', '#28233a', '#7d739f', sh=['M-340 100H-90L-130 230L-96 420L-150 540L-60 790H-340Z', 'M120 420L240 470L230 540L300 790H90L150 600Z'], hi=['M200 186L262 208Q300 226 300 282L268 420L320 420V170Z'], w=11); g.cel('M-54 126L0 196L56 126L44 96H-42Z', SK, SS, sh=['M-60 90H60V140Q0 170 -60 140Z'], w=8)
    g.p('M-92 134L-20 340L10 330L-46 126Z', '#fff6e6', 7); g.cel('M96 132L-52 520L-128 500L44 118Z', '#c2322f', '#861f26', '#f0705c', sh=['M40 120L-90 520H-140L30 110Z'], w=9); g.cel('M-96 134L-8 330L-52 430L-168 168Z', '#c2322f', '#861f26', sh=['M-170 160L-100 150L-20 420H-80Z'], w=9); g.ln([(80, 150), (6, 330), (-76, 500)], 7, '#f0b84a', .02, .02); g.ln([(-120, 162), (-66, 280), (-34, 370)], 7, '#f0b84a', .02, .02)
    g.cel('M-244 508Q0 552 244 508L254 586Q0 634 -254 586Z', '#d99b35', '#9a6420', '#ffe08a', sh=['M-330 500H-90V660H-330Z', 'M-330 580Q0 636 330 580V660H-330Z'], w=9); g.cel('M-42 524H50V640H-42Z', '#4f9f8f', '#2f6a66', '#c2f0e0', sh=['M-42 524H-6V640H-42Z'], w=8); g.p('M-18 552H26V612H-18Z', w=6)
    [g.ln(P, w, '#1a1626', .3, .6) for P, w in (([(-236, 240), (-206, 340), (-214, 470)], 8), ([(-190, 230), (-168, 300), (-172, 372)], 5), ([(-200, 610), (-214, 690), (-236, 770)], 8), ([(120, 650), (112, 700), (130, 760)], 7), ([(-120, 660), (-126, 710), (-112, 760)], 6))]
    # 举手机的袖子和手
    S_ = 'M206 196Q290 214 306 282L330 420L352 560L300 640L226 560L150 420L104 372L92 300L160 268L196 300Z'; g.cel(S_, '#4a4366', '#2d2742', '#8d82b4', sh=['M86 330L170 400L246 540L300 640L200 640L60 420Z', 'M236 320L250 440L300 590L330 600L280 420L268 320Z'], hi=['M286 230Q300 250 308 290L356 560H372V220Z'], w=11); [g.ln(P, 7, '#1a1626', .2, .6) for P in ([(206, 250), (238, 340), (236, 430)], [(172, 300), (204, 390), (214, 470)])]
    g.cel(D(cat([(88, 330), (112, 290), (146, 272), (158, 310), (142, 404), (114, 398)], 10, True)) + 'Z', '#c2322f', '#861f26', sh=['M86 330L170 330V400H86Z'], w=9)
    g.a('<g transform="translate(-6 34) rotate(-14 60 260)">'); g.cel('M-6 176Q-6 160 10 160H104Q120 160 120 176V356Q120 372 104 372H10Q-6 372 -6 356Z', '#3b3d47', '#24252d', '#9aa3b8', sh=['M-6 160H40L10 372H-6Z'], hi=['M108 160H122V372H112Z'], w=9); g.p('M66 176H106V222H66Z', '#22232b', 5); [g.a(f'<circle cx="{x}" cy="{y}" r="7" fill="#5d7fa8" stroke="{K}" stroke-width="3"/>') for x, y in ((78, 190), (95, 208))]; g.end()
    for i, (x, y) in enumerate(((52, 246), (50, 276), (56, 306), (68, 332))): g.cel(D(cat([(x - 6 + a, y + 34 + b) for a, b in ((0, 0), (34, -14), (84, -12), (92, 12), (44, 16), (6, 18))], 8, True)) + 'Z', SK, SS, sh=[f'M{x - 16} {y + 39}H{x + 94}V{y + 64}H{x - 16}Z'], w=7)
def eunbody(g):
    B = 'M-58 112L-104 156L-190 190Q-216 206 -218 250L-186 480L-226 780H226L186 480L218 250Q216 206 190 190L104 156L58 112Z'
    g.cel(B, '#5f7da3', '#3d5478', '#a9c4e4', sh=['M-250 100H-70L-100 260L-60 480L-90 790H-250Z'], hi=['M176 186Q212 204 212 252L190 440H236V180Z'], w=11); g.p('M-86 138L6 300L92 138L58 120L4 214L-52 120Z', '#eef2f6', 8); g.cel('M-188 474Q0 512 188 474L194 526Q0 566 -194 526Z', '#2f3a52', '#1f2738', w=8); [g.ln(P, 7, '#24344e', .3, .6) for P in ([(-150, 250), (-130, 350), (-140, 440)], [(150, 250), (136, 350), (142, 440)], [(-90, 580), (-100, 680), (-84, 750)], [(96, 580), (104, 680), (92, 750)])]
    for n in (-1, 1): g.cel(D(cat([(n * 176, 204), (n * 226, 300), (n * 196, 420), (n * 70, 448), (n * 10, 396), (n * 106, 330)], 10, True)) + 'Z', '#6c8bb2', '#435c82', sh=[f'M{n * 10} 380H{n * 230}V450H{n * 10}Z'], w=10)
    g.cel(D(cat([(-34, 372), (0, 352), (36, 372), (34, 418), (0, 432), (-34, 418)], 8, True)) + 'Z', SK, SS, sh=['M-40 400H40V440H-40Z'], w=8); g.ln([(-26, 396), (0, 388), (28, 398)], 5, '#a8674e')
def layer(fn, x, y, z, w=W, h=H): g = G(); fn(g); return raster(g.svg(w, h, f'translate({x} {y}) scale({z})'))
def light(im, cx, cy, rx, ry, lo=.32, warm=(1.06, 1., .9), cool=(.62, .72, 1.08)):
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32); k = np.clip(1.15 - np.hypot((xx - cx) / rx, (yy - cy) / ry) * .7, 0, 1)[..., None] ** 1.3; return (im * (np.float32(cool[::-1]) * (lo + .18) * (1 - k) + np.float32(warm[::-1]) * k)).clip(0, 255)
def glow(im, x, y, r, col, a): yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32); k = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))[..., None] * a; im[:] = (255 - (255 - im) * (1 - k * np.float32(col[::-1]) / 255)).clip(0, 255)
def bg(name, cx, cy, z, bl): p = cv2.imread(f'/root/w/zhen2/plates/{name}.jpg'); M = np.float32([[z, 0, 960 - z * cx], [0, z, 540 - z * cy]]); return cv2.GaussianBlur(cv2.warpAffine(p, M, (W, H), borderMode=cv2.BORDER_REFLECT), (0, 0), bl).astype(np.float32)
def shot():
    b = light(bg('hall0', 1060, 520, 1.35, 7), 1100, 430, 900, 640, .30); [glow(b, x, y, 120, (255, 170, 70), .5) for x, y in ((470, 420), (1640, 420), (200, 330))]
    def eun(g): eunbody(g); head(g, 'eun', eo=.7, look=12, br=-10, mouth='wave', sweat=1)
    e = layer(eun, 480, 450, .92); eb = np.zeros((H, W, 3), np.float32); over(b, e); b = light(b, 1180, 520, 760, 700, .42)
    def kg(g): kingbody(g); head(g, 'king', eo=.72, look=-8, br=6, mouth='whisper')
    over(b, layer(kg, 1190, 430, 1.24)); glow(b, 1150, 640, 170, (90, 190, 255), .42); glow(b, 1840, 300, 260, (255, 150, 60), .35); return b
def close():
    """关键一刻：同一颗圆头，眼神突然变精细"""
    b = light(bg('hall0', 960, 420, 2.2, 26), 1000, 500, 900, 600, .2)
    def f(g):
        g.p('M-420 -90C-420 -420 -230 -560 0 -560S420 -420 420 -90C420 220 240 430 0 440S-420 220 -420 -90Z', '#c98f74'); FC = 'M-420 -90C-420 -420 -230 -560 0 -560S420 -420 420 -90C420 220 240 430 0 440S-420 220 -420 -90Z'; g.clip(FC); g.a(f'<ellipse cx="110" cy="-60" rx="400" ry="440" fill="{SK}"/>'); g.p('M-450 -600H450V-200Q200 -140 0 -150T-450 -190Z', '#a86f5c'); g.p('M-14 -60Q30 60 60 90Q20 110 -20 96Q0 40 -14 -60Z', '#e0ad92'); [g.p(q, '#e3b59b') for q in ('M-300 40Q-200 90 -90 40Q-180 130 -300 40Z', 'M120 40Q230 90 330 30Q250 130 120 40Z')]; g.p('M400 -260Q430 0 300 260Q380 60 352 -260Z', '#fff3dc'); g.end(); g.p(FC, w=20)
        for n, x in ((-1, -190), (1, 214)):
            e = D(cat([(x - 118, -20), (x - 60, -78), (x + 20, -84), (x + 112, -34), (x + 60, 24), (x - 30, 34)], 12, True)) + 'Z'; g.p(e, '#fffaf2'); g.clip(e); g.p(f'M{x - 130} -100H{x + 130}V-40Q{x} -66 {x - 130} -30Z', '#c9c1d6'); ix = x + 8; g.a(f'<circle cx="{ix}" cy="-26" r="56" fill="#3a2418"/><circle cx="{ix}" cy="-22" r="46" fill="#8a4f26"/>'); [g.p(f'M{ix + 24 * math.cos(q):.0f} {-22 + 24 * math.sin(q):.0f}L{ix + 45 * math.cos(q):.0f} {-22 + 45 * math.sin(q):.0f}', w=4, k='#d58a3c') for q in np.linspace(.2, 2.9, 11)]; g.a(f'<circle cx="{ix}" cy="-26" r="22" fill="#0d0a10"/><ellipse cx="{ix + 22}" cy="-50" rx="15" ry="19" fill="#fff"/><circle cx="{ix - 20}" cy="2" r="7" fill="#bfe8ff"/>'); g.end()
            q = -1 if n < 0 else 1; g.ln([(x - 128, -14), (x - 62, -82), (x + 20, -90), (x + 124, -30)], 26, t0=.4, t1=.4); g.ln([(x - 80, 26), (x - 20, 42), (x + 64, 24)], 9, '#7d4636'); g.ln([(x - 90, -112), (x, -132), (x + 92, -104)], 8, '#7d4636')
            g.ln([(x - q * 112, -140 + 34), (x, -190), (x + q * 150, -222)], 62, '#1d1822', .35, .8); [g.ln([(x + q * u, -150 - u * .22), (x + q * (u + 40), -196 - u * .24)], 7, '#5a5270') for u in (-60, -20, 20, 60)]
        g.ln([(-26, -150), (-14, -110), (-24, -66)], 9, '#7d4636'); g.ln([(40, -150), (30, -112), (38, -70)], 9, '#7d4636'); g.ln([(8, 60), (56, 94), (6, 110)], 13, '#7d4636')
        for n in (-1, 1): g.ln([(26 + n * 8, 170), (26 + n * 100, 172), (26 + n * 220, 240)], 40, '#1d1822', .06, .7); g.ln([(26 + n * 30, 164), (26 + n * 100, 166), (26 + n * 170, 196)], 7, '#5a5270')
        g.ln([(-60, 250), (26, 236), (120, 254)], 17); g.p('M-424 -236Q0 -166 424 -236C436 -420 410 -560 350 -660H-350C-410 -560 -436 -420 -424 -236Z', '#241f2b', 18); [g.ln([(x, -520), (x * 1.05, -400), (x * 1.1, -290)], 14, '#5a5270', .3, .5) for x in (-280, -190, -70, 110, 220, 320)]
        for i in range(9):
            x = -380 + i * 95; g.p(f'M{x} -620V{-250 if i in (0, 8) else -330}', w=6)
            for j in range(9 if i in (0, 8) else 7): c_ = ('#fff3d8', '#d8443a', '#fff3d8', '#3f9f94')[j % 4]; g.a(f'<circle cx="{x}" cy="{-600 + j * 41}" r="18" fill="{c_}" stroke="{K}" stroke-width="7"/><circle cx="{x + 5}" cy="{-606 + j * 41}" r="5" fill="#fff"/>')
        g.cel(D(cat([(-34, 380), (26, 360), (86, 380), (70, 520), (26, 640), (-14, 520)], 10, True)) + 'Z', '#241f2b', '#15111a', w=14)
    over(b, layer(f, 930, 600, 1.12)); b = light(b, 1080, 520, 900, 560, .30); glow(b, 1040, 1120, 300, (90, 190, 255), .30); glow(b, 1900, 260, 330, (255, 150, 60), .45); return b
if __name__ == '__main__':
    a = shot(); c = close(); cv2.imwrite('a.png', a); cv2.imwrite('c.png', c)
    from PIL import Image, ImageDraw; sys.path.insert(0, '/root/w/zhen2'); import yt
    subprocess.run('ffmpeg -v error -y -ss 47.6 -i /tmp/zhen6.mp4 -frames:v 1 old.png', shell=True); o = cv2.imread('old.png'); O = []
    for im, t in ((o, '现在的画法'), (a, '融合版 · 平时'), (c, '融合版 · 关键一刻')):
        q = Image.fromarray(cv2.cvtColor(cv2.resize(im.astype(np.uint8), (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)); ImageDraw.Draw(q).text((28, 20), t, font=yt._font('sans', 44), fill='white', stroke_width=5, stroke_fill='black'); O += [np.array(q), np.full((14, 1280, 3), 255, np.uint8)]
    Image.fromarray(np.vstack(O[:-1])).save('/tmp/画风对比.jpg', quality=93); Image.fromarray(np.vstack(O[:-1])).save('/tmp/rh.jpg', quality=90)
