"""把打光底图压成硬边手绘色块：先抹平，再按明暗分色，边界带锯齿，最后补暗部勾线"""
import numpy as np, cv2, sys, os
F = np.float32
def nzz(h, w, c, s): r = np.random.RandomState(s); return cv2.resize(r.normal(0, 1, (h // c + 3, w // c + 3)).astype(F), (w, h), interpolation=cv2.INTER_CUBIC)
def blocks(im, sat=.72, lev=9, con=1.18, tone=(.0, 0, 0), dark=1., seed=1, line=.55, warm=1.):
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(F); im = cv2.bilateralFilter(im, 9, 40, 9); im = cv2.pyrMeanShiftFiltering(im, 9, 17, maxLevel=2)
    n1, n2 = nzz(h, w, 9, seed), nzz(h, w, 9, seed + 1); im = cv2.remap(im, xx + n1 * 1.1, yy + n2 * 1.1, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    L = cv2.cvtColor(im.astype(F) / 255, cv2.COLOR_BGR2LAB); l = L[..., 0]; l = np.clip((l - 46) * con + 46, 0, 100) * dark; tx = nzz(h, w, 70, seed + 2) * .55 + nzz(h, w, 20, seed + 3) * .34 + nzz(h, w, 5, seed + 4) * .16; hh = cv2.resize(nzz(h // 3, w, 5, seed + 6), (w, h)) * .22
    st = 100 / lev; q = (l + (tx + hh) * st * .33) / st; b = np.floor(q); fr = q - b; q = (b + 1 / (1 + np.exp(-(fr - .5) * 26))) * st; L[..., 0] = np.clip(q * .82 + l * .18, 0, 100)
    ab = L[..., 1:] * sat; ab = np.round(ab / 5 + (tx * .22)[..., None]) * 5 * .7 + ab * .3; L[..., 1:] = ab + F(tone[1:]); hi = np.clip((l - 80) / 14, 0, 1) * warm; L[..., 2] = np.maximum(L[..., 2], hi * 26); o = cv2.cvtColor(L, cv2.COLOR_LAB2BGR)
    g = cv2.GaussianBlur(l, (0, 0), 1.2); e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)); e = np.clip((e - 26) / 50, 0, 1) * np.clip(.75 + nzz(h, w, 22, seed + 8) * .5, 0, 1) * np.clip((62 - l) / 30, .15, 1); e = cv2.GaussianBlur(cv2.dilate(e, np.ones((2, 2))), (0, 0), .7); o = o * (1 - line * e[..., None]); o = cv2.GaussianBlur(o, (0, 0), .6)
    return (np.clip(o, 0, 1) * 255).astype(np.uint8)
CFG = dict(hall=dict(sat=.62, dark=0.99), study=dict(sat=.62, dark=0.95), dan=dict(sat=.62, dark=1.01), field=dict(warm=.15, sat=.55, dark=1.05, tone=(0, 0, 1)), wall=dict(warm=.2, sat=.62, dark=1.01), dune=dict(sat=.72, dark=1.03), car=dict(sat=.62, dark=0.97), car1n=dict(), mod=dict(warm=0, sat=.75, dark=0.95, tone=(0, -2, -3)))
if __name__ == '__main__':
    src, dst = sys.argv[1:3]; os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        n = f[:-4]
        if f.endswith('.npz'): open(f'{dst}/{f}', 'wb').write(open(f'{src}/{f}', 'rb').read())
        else:
            c = dict(CFG[n.rstrip('0123456789')])
            if n in ('car10', 'car11'): c.update(warm=0, tone=(0, 0, -7), dark=0.98)
            if n in ('study1', 'study3'): c['dark'] = .96
            cv2.imwrite(f'{dst}/{f}', blocks(cv2.imread(f'{src}/{f}'), **c), [1, 95])
