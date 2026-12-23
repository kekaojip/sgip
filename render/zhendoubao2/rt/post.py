import numpy as np, cv2, sys
def load(fn):
    b = open(fn, 'rb').read(); W, H, w, h = np.frombuffer(b, np.int32, 4); o = 16; G = np.frombuffer(b, np.float32, W * H * 11, o).reshape(H, W, 11); o += G.nbytes; I = np.frombuffer(b, np.float32, w * h * 9, o).reshape(h, w, 9); o += I.nbytes; fg = np.frombuffer(b, np.float32, 5, o); return G, I, fg
def jbu(I, G):
    """光照：低分辨率去噪后按法线/深度放大"""
    H, W = G.shape[:2]; h, w = I.shape[:2]; n = cv2.resize(G[..., 6:9], (w, h), interpolation=cv2.INTER_AREA); z = cv2.resize(G[..., 9], (w, h), interpolation=cv2.INTER_AREA); lum = np.log1p(I)
    hi = np.quantile(lum, .9995, axis=(0, 1)); lum = np.minimum(lum, hi)
    for st in (1, 2, 4):   # à-trous
        a = np.zeros_like(lum); s = np.zeros((h, w, 1), np.float32)
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                M = np.float32([[1, 0, dx * st], [0, 1, dy * st]]); sh = lambda q: cv2.warpAffine(q, M, (w, h), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
                k = [.375, .25, .0625]; wt = k[abs(dx)] * k[abs(dy)] * np.maximum(0, (sh(n) * n).sum(-1)) ** 24 * np.exp(-np.abs(sh(z) - z) / (.03 * z * st + .02)); l2 = sh(lum); wt = (wt * np.exp(-np.abs(l2[..., :3].mean(-1) - lum[..., :3].mean(-1)) / (.55 / st)))[..., None].astype(np.float32); a += l2 * wt; s += wt
        lum = a / np.maximum(s, 1e-6)
    U = np.zeros((H, W, 9), np.float32); s = np.zeros((H, W, 1), np.float32); N = G[..., 6:9]; Z = G[..., 9]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fx, fy = (xx + .5) * w / W - .5, (yy + .5) * h / H - .5; x0, y0 = np.floor(fx), np.floor(fy)
    for j in (0, 1):
        for i in (0, 1):
            X, Y = (x0 + i), (y0 + j); r = lambda q: cv2.remap(q, X, Y, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); wt = ((1 - np.abs(fx - X)) * (1 - np.abs(fy - Y)) + .02) * (np.maximum(0, (r(n) * N).sum(-1)) ** 8 + 1e-4) * np.exp(-np.abs(r(z) - Z) / (.05 * Z + .02)) + 1e-7; q = np.dstack([r(lum[..., k:k + 3]) for k in (0, 3, 6)]); U += q * wt[..., None]; s += wt[..., None]
    return np.expm1(U / s)
def kuwahara(im, r=5, q=7.):
    """油画笔触：八个扇区里挑最平的几块"""
    im = im.astype(np.float32); H, W = im.shape[:2]; k = 2 * r + 1; yy, xx = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32); R = np.hypot(xx, yy); A = np.arctan2(yy, xx); num = np.zeros_like(im); den = np.zeros((H, W, 1), np.float32); g = np.exp(-(R / (r * .62)) ** 2) * (R <= r + .3)
    sq = im * im
    for i in range(8):
        d = np.abs(np.angle(np.exp(1j * (A - i * np.pi / 4)))); K = (g * np.maximum(0, 1 - d / .62)).astype(np.float32); K[r, r] = .12; K /= K.sum(); m = cv2.filter2D(im, -1, K, borderType=cv2.BORDER_REFLECT); v = np.maximum(0, cv2.filter2D(sq, -1, K, borderType=cv2.BORDER_REFLECT) - m * m).sum(-1, keepdims=True); w = 1 / (1 + (np.sqrt(v) * 255 / 3.) ** q); num += m * w; den += w
    return num / den
def _ao(Z):
    """按深度估的角落暗影，补光时用，免得发平"""
    H, W = Z.shape; z = cv2.resize(Z, (W // 2, H // 2), interpolation=cv2.INTER_AREA); lz = np.log(z); a = np.zeros_like(lz)
    for s, k in ((W / 320, .30), (W / 110, .34), (W / 45, .30)):
        n = np.clip(lz - cv2.GaussianBlur(np.maximum(lz, lz.min()), (0, 0), s), 0, .10) / .10; a += k * cv2.GaussianBlur(n, (0, 0), s * .35)
    return cv2.resize(1 - .75 * np.clip(a, 0, 1), (W, H))[..., None]
def finish(fn, out, exp=1., tint=(1, 1, 1), edge=.75, brush=1., sat=1., lift=(0.004, .008, .012), fogk=1., W=None, fill=0., fillc=(1., .97, .92), post=1., gam=1.):
    G, I, fg = load(fn); H, W_ = G.shape[:2]; U = jbu(I, G); up = np.clip(G[..., 7:8] * .5 + .5, 0, 1); fr = np.clip(G[..., 8:9], 0, 1); ao = _ao(G[..., 9]) if fill else 1.; U[..., :3] += fill * ao * np.float32(fillc) * (.45 + .45 * up + .35 * fr); Z = G[..., 9:10]; hit = (G[..., 10:11] >= 0); c = G[..., :3] * U[..., :3] + U[..., 3:6] + np.minimum(G[..., 3:6], 14)
    t = np.exp(-(Z / fg[3]) ** 1.5 * fogk); t = np.where(Z > fg[4] * .985, 1., t).astype(np.float32); c = c * t + fg[:3] * (1 - t) + U[..., 6:9]; c = c * exp * np.float32(tint)
    gl = cv2.GaussianBlur(np.maximum(0, c - .9).clip(0, 6), (0, 0), W_ / 90) * .5 + cv2.GaussianBlur(np.maximum(0, c - .9).clip(0, 6), (0, 0), W_ / 30) * .35; c = c + gl
    c = c * (2.51 * c + .03) / (c * (2.43 * c + .59) + .14); c = np.clip(c, 0, 1) ** (1 / 2.2); g = c.mean(-1, keepdims=True); c = np.clip(g + (c - g) * sat, 0, 1).astype(np.float32); c = c + np.float32(lift) * (1 - c)
    c = np.clip(c, 0, 1); c = c * (1 - (gam - 1)) + (gam - 1) * c * c * (3 - 2 * c) if gam != 1 else c
    if brush: c = kuwahara(c, max(2, int(round(5 * brush * W_ / 1920 + .5)))); c = kuwahara(c, 3) if brush > .6 else c; L = c.mean(-1, keepdims=True); st = 13.; q = (np.floor(L * st) + 1 / (1 + np.exp(-(L * st - np.floor(L * st) - .5) * 9))) / st; c = c * (1 + .55 * post * (q / np.maximum(L, .02) - 1))
    if edge:  # 压一层细墨线
        z = np.log(Z[..., 0]); n = G[..., 6:9]; dz = np.abs(cv2.Laplacian(z, cv2.CV_32F, ksize=3)); dn = np.sqrt(sum(cv2.Sobel(n[..., i], cv2.CV_32F, 1, 0, ksize=3) ** 2 + cv2.Sobel(n[..., i], cv2.CV_32F, 0, 1, ksize=3) ** 2 for i in range(3))); gm = 1 - np.clip(cv2.dilate(G[..., 3], np.ones((5, 5))), 0, 1); e = gm * np.maximum(np.clip((dz - .12) / .3, 0, 1), np.clip((dn - 2.0) / 3., 0, 1)); e = cv2.GaussianBlur(cv2.dilate(e, np.ones((2, 2))), (0, 0), .8 * W_ / 1920); far = np.exp(-Z[..., 0] / 22); c = c * (1 - edge * (e * far)[..., None])
    im = (np.clip(c, 0, 1) * 255 + np.random.RandomState(1).normal(0, 1.2, (H, W_, 1))).clip(0, 255).astype(np.uint8)[..., ::-1]; cv2.imwrite(out, im); return im
if __name__ == '__main__': finish(sys.argv[1], sys.argv[2])
