# -*- coding: utf-8 -*-
"""把平涂小人打上场景里的光：按轮廓鼓起来算法线，亮面、暗面、硬边光"""
import numpy as np, cv2
F = np.float32
_N = {}
def _noise(h, w):
    if (h, w) not in _N:
        r = np.random.RandomState(3); _N[(h, w)] = cv2.resize(r.rand(h // 7 + 2, w // 7 + 2).astype(F), (w, h), interpolation=cv2.INTER_CUBIC) - .5
    return _N[(h, w)]
def relight(im, sc, key=(-.7, -.5), kc=(1.12, .95, .78), sh=(.42, .46, .60), rim=(255, 190, 110), rs=1, ra=1., amb=.0, bulge=1., soft=.10):
    """im 预乘 BGRA uint8；key 光从哪来(x右 y下)；kc 亮面乘色(rgb)；sh 暗面乘色；rim 边光颜色；rs 边光在哪边"""
    a = im[..., 3].astype(F) / 255; H, W = a.shape; k = max(1, int(8 * sc)); s = 4 if min(H, W) > 200 else 2; q = cv2.resize(a, (max(1, W // s), max(1, H // s)), interpolation=cv2.INTER_AREA)
    d = cv2.GaussianBlur(q, (0, 0), max(1., 15 * sc / s)) * .65 + cv2.GaussianBlur(q, (0, 0), max(1., 6 * sc / s)) * .35; gx = cv2.Sobel(d, cv2.CV_32F, 1, 0, ksize=3) * sc / s * 30; gy = cv2.Sobel(d, cv2.CV_32F, 0, 1, ksize=3) * sc / s * 30
    nl = np.hypot(*key) + 1e-6; e = (gx * -key[0] + gy * -key[1]) / nl * -1 * bulge; e = cv2.resize(cv2.GaussianBlur(e, (0, 0), max(1., 3 * sc / s)), (W, H)) ; e = -e
    t = e * 1.0 + .16 + _noise(H, W) * .10; m = np.clip((t + soft) / (2 * soft), 0, 1); m = m * m * (3 - 2 * m)
    mul = np.float32(sh)[None, None, ::-1] * (1 - m[..., None]) + np.float32(kc)[None, None, ::-1] * m[..., None]; o = im.astype(F); o[..., :3] = np.minimum(o[..., :3] * mul, o[..., 3:])
    if ra:
        w1 = max(2, int(round(3.6 * sc))); w2 = 3.4 * sc; er = cv2.erode(im[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w1 + 1, 2 * w1 + 1))); T = F([[1, 0, -rs * w2], [0, 1, w2 * .35]]); r = cv2.subtract(er, cv2.warpAffine(er, T, (W, H))); r = cv2.GaussianBlur(r, (0, 0), max(.6, .5 * sc)).astype(F)[..., None] / 255 * ra; lum = o[..., :3].max(-1, keepdims=True); r = r * np.clip(lum / 26., .0, 1)   # 黑线不发光
        o[..., :3] = o[..., :3] * (1 - r) + np.float32(rim)[None, None, ::-1] * r * a[..., None]
    return np.clip(o, 0, 255).astype(np.uint8)
