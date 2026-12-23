import sys, numpy as np, cv2, math
import pup, qin, figs, people
from lit import relight
from yt import _put, over
def actor(who, st, sc, f=1, hR=None, fR='fist', L=None, hL=None, fL='open'):
    s = dict(pup.Actor(who, [(0, st)], 2., lambda t: (0., 0.)).at(1.6)); im, x0, y0 = pup.draw(s, who, hR, hL, fR, fL, sc=sc, crop=True)
    if f < 0: L = dict(L or {}); 
    im = np.ascontiguousarray(im)
    if f < 0: im2 = np.ascontiguousarray(im[:, ::-1]); im2 = relight(im2, sc, **(L or {})); return im2, im.shape[1] - (figs.FX * sc - x0), figs.FY * sc - y0
    return relight(im, sc, **(L or {})), figs.FX * sc - x0, figs.FY * sc - y0
def put(fr, a, x, y, sh=.55):
    im, fx, fy = a; e = np.zeros((40, 160, 4), np.uint8); cv2.ellipse(e, (80, 20), (56, 10), 0, 0, 360, (0, 0, 0, int(255 * sh)), -1); e = cv2.GaussianBlur(e, (0, 0), 5); r = im.shape[0] * .0032; _put(fr, e, np.float32([[r, 0, x - 80 * r], [0, r, y - 20 * r]])); _put(fr, im, np.float32([[1, 0, x - fx], [0, 1, y - fy]]))
def vig(fr, a=.6):
    H, W = fr.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx - W / 2) / W * 1.15, (yy - H * .48) / H * 1.1); return (fr * (1 - a * np.clip((r - .25) / .55, 0, 1) ** 1.5)[..., None]).astype(np.uint8)
