// The modelling pen. Everything in the film is drawn with this: solids with their own ink ids, colours and decals.
// Metres, Y up, objects face +Z. box/cyl/lathe stand on y=0, centred in x and z.
import { V, M4, hex, rng } from './gl.js';
let NEXT = 1;
export const MAT = { cel: 0, paint: 1, glow: 2, water: 3, sheet: 4, glass: 5, sky: 6, cloud: 7, globe: 8, keep: 9 };

// ---- one shared picture for signs, labels, dials, papers: draw into it with a 2D canvas, get a rectangle back
export const ATLAS = {
  S: 4096, cv: null, g: null, x: 8, y: 8, row: 0,
  init() { if (this.cv) return; this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = this.S; this.g = this.cv.getContext('2d', { willReadFrequently: false }); this.g.clearRect(0, 0, this.S, this.S); },
  // draw(w,h,fn): fn(ctx,w,h) paints on a transparent patch; transparent pixels show the vertex colour. Returns uv rect [u0,v0,u1,v1]
// shelves: a picture goes to the shelf that fits it most tightly, so tall and small ones do not waste the sheet
  L: [], top: 8,
  draw(w, h, fn) { this.init(); w = Math.ceil(w); h = Math.ceil(h); let b = null; for (const s of this.L) if (s.h >= h && s.x + w + 8 <= this.S && (!b || s.h < b.h)) b = s; const room = this.top + h + 8 <= this.S; if (!b || (b.h > h * 1.45 + 24 && room)) { if (!room) { if (!b) throw new Error('atlas full ' + [this.top, w, h].join(' ')); } else { b = { y: this.top, h, x: 8 }; if (b.x + w + 8 > this.S) throw new Error('atlas: too wide ' + w); this.L.push(b); this.top += h + 8; } } const x = b.x, y = b.y; b.x += w + 8; const g = this.g; g.save(); g.translate(x, y); g.beginPath(); g.rect(0, 0, w, h); g.clip(); fn(g, w, h); g.restore(); return [x / this.S, y / this.S, (x + w) / this.S, (y + h) / this.S]; },
};

const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
export function catmull(pts, n = 8, closed = false) {
  const L = pts.length, out = [], g = i => closed ? pts[(i + L) % L] : pts[Math.max(0, Math.min(L - 1, i))];
  for (let i = 0; i < (closed ? L : L - 1); i++) for (let k = 0; k < n; k++) { const t = k / n, a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2); out.push(b.map((_, j) => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t))); }
  if (!closed) out.push(pts[L - 1].slice()); return out;
}
// ear clipping for a simple polygon (no holes), points [x,y]
export function tris2d(P) {
  const n = P.length, idx = [...Array(n).keys()], T = []; let A = 0; for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; A += a[0] * b[1] - b[0] * a[1]; } if (A < 0) idx.reverse();
  const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); let guard = 0;
  while (idx.length > 3 && guard++ < 20000) { let ok = false; for (let i = 0; i < idx.length; i++) { const a = idx[(i + idx.length - 1) % idx.length], b = idx[i], c = idx[(i + 1) % idx.length]; if (cr(P[a], P[b], P[c]) <= 1e-12) continue; let inn = false; for (const q of idx) { if (q === a || q === b || q === c) continue; if (cr(P[a], P[b], P[q]) >= 0 && cr(P[b], P[c], P[q]) >= 0 && cr(P[c], P[a], P[q]) >= 0) { inn = true; break; } } if (inn) continue; T.push([a, b, c]); idx.splice(i, 1); ok = true; break; } if (!ok) { idx.splice(0, 1); } }
  if (idx.length === 3) T.push([idx[0], idx[1], idx[2]]); return T;
}

export class Mesh {
  constructor() { if (Mesh.SAY) this.ad = Mesh.SAY(new Error().stack); this.P = []; this.N = []; this.C = []; this.K = []; this.U = []; this.I = []; this.m = M4.id(); this.st = []; this.c = [255, 255, 255]; this.mt = 0; this.w = 1; this.e = 0; this.k = 0; this.fix = false; }
  get nv() { return this.P.length / 3; }
  // ---- pen: every primitive gets its own ink outline; part() keeps one outline around everything until free()
  col(h) { this.c = Array.isArray(h) ? h : hex(h); return this; }
  mat(n) { this.mt = MAT[n]; return this; }
  ink(w) { this.w = w; return this; }                 // 0 no line, 1 normal, 2 heavy
  ex(v) { this.e = v; return this; }                  // 0..1: gloss (cel), sway (plants, cloth), strength (glow)
  part() { this.k = NEXT = NEXT % 65000 + 1; this.fix = true; return this; }
  free() { this.fix = false; return this; }
  id() { if (!this.fix) this.k = NEXT = NEXT % 65000 + 1; return this.k; }
  // ---- transforms
  push() { this.st.push(this.m); return this; }
  pop() { this.m = this.st.pop(); return this; }
  t(x, y = 0, z = 0) { this.m = M4.mul(this.m, M4.t(x, y, z)); return this; }
  rx(a) { this.m = M4.mul(this.m, M4.rx(a)); return this; } ry(a) { this.m = M4.mul(this.m, M4.ry(a)); return this; } rz(a) { this.m = M4.mul(this.m, M4.rz(a)); return this; }
  s(x, y = x, z = x) { this.m = M4.mul(this.m, M4.s(x, y, z)); return this; }
  mul(M) { this.m = M4.mul(this.m, M); return this; }
  at(x, y, z, fn) { this.push().t(x, y, z); fn(this); return this.pop(); }
  // ---- raw
  v(p, n, u = 0, w = 0) { const m = this.m, q = M4.p(m, p); this.P.push(q[0], q[1], q[2]); // normals through the cofactor matrix, so uneven scale stays right
    const a = m[0], b = m[4], c = m[8], d = m[1], e = m[5], f = m[9], g = m[2], h = m[6], i = m[10]; const x = (e * i - f * h) * n[0] + (f * g - d * i) * n[1] + (d * h - e * g) * n[2], y = (c * h - b * i) * n[0] + (a * i - c * g) * n[1] + (b * g - a * h) * n[2], z = (b * f - c * e) * n[0] + (c * d - a * f) * n[1] + (a * e - b * d) * n[2], l = Math.hypot(x, y, z) || 1, det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g), s = det < 0 ? -1 : 1;
    this.N.push(s * x / l, s * y / l, s * z / l); this.C.push(this.c[0], this.c[1], this.c[2], this.mt); this.K.push(this.k, this.w, this.e); this.U.push(u, w); this.flip = s < 0; return this.nv - 1; }
  f(a, b, c) { this.flip ? this.I.push(a, c, b) : this.I.push(a, b, c); return this; }
  tri(a, b, c, n) { this.id(); n = n || V.norm(V.cross(sub(b, a), sub(c, a))); const i = this.v(a, n), j = this.v(b, n), k = this.v(c, n); return this.f(i, j, k); }
  // quad a,b,c,d counter clockwise seen from the front; uv = rectangle from ATLAS.draw (a is its lower left corner)
  quad(a, b, c, d, uv) { this.id(); const n = V.norm(V.cross(sub(b, a), sub(d, a))), r = uv || [0, 0, 0, 0]; const i = this.v(a, n, r[0], r[3]); this.v(b, n, r[2], r[3]); this.v(c, n, r[2], r[1]); this.v(d, n, r[0], r[1]); return this.f(i, i + 1, i + 2).f(i, i + 2, i + 3); }
  // a flat picture, w by h, standing on y=0 and facing +Z
  card(w, h, uv) { return this.quad([-w / 2, 0, 0], [w / 2, 0, 0], [w / 2, h, 0], [-w / 2, h, 0], uv); }
  // ---- solids. r = rounded edge (chamfer that catches the light)
  box(w, h, d, r = 0) {
    this.id(); const x = w / 2, z = d / 2; r = Math.min(r, w / 2.01, h / 2.01, d / 2.01);
    const F = (n, u, v, c, hu, hv) => { const q = (a, b) => V.add(V.add(c, V.mul(u, a)), V.mul(v, b)); const i = this.v(q(-hu, -hv), n); this.v(q(hu, -hv), n); this.v(q(hu, hv), n); this.v(q(-hu, hv), n); this.f(i, i + 1, i + 2).f(i, i + 2, i + 3); };
    const S = [[[0, 0, 1], [1, 0, 0], [0, 1, 0], z, x, h / 2], [[0, 0, -1], [-1, 0, 0], [0, 1, 0], z, x, h / 2], [[1, 0, 0], [0, 0, -1], [0, 1, 0], x, z, h / 2], [[-1, 0, 0], [0, 0, 1], [0, 1, 0], x, z, h / 2], [[0, 1, 0], [1, 0, 0], [0, 0, -1], h / 2, x, z], [[0, -1, 0], [1, 0, 0], [0, 0, 1], h / 2, x, z]];
    for (const [n, u, v, o, hu, hv] of S) F(n, u, v, V.add(V.mul(n, o), [0, h / 2, 0]), hu - r, hv - r);
    if (r > 0) { const H = [x, h / 2, z], ax = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
      for (let a = 0; a < 3; a++) { const b = (a + 1) % 3, c = (a + 2) % 3; for (const sb of [-1, 1]) for (const sc of [-1, 1]) { const nb = V.mul(ax[b], sb), nc = V.mul(ax[c], sc), L = H[a] - r, P = (s, n1) => { const o = V.mul(ax[a], s * L); const pb = V.mul(ax[b], sb * (n1 ? H[b] : H[b] - r)), pc = V.mul(ax[c], sc * (n1 ? H[c] - r : H[c])); return V.add(V.add(V.add(o, pb), pc), [0, h / 2, 0]); }; const i = this.v(P(-1, 1), nb); this.v(P(1, 1), nb); this.v(P(1, 0), nc); this.v(P(-1, 0), nc); sb * sc < 0 ? this.f(i, i + 1, i + 2).f(i, i + 2, i + 3) : this.f(i, i + 2, i + 1).f(i, i + 3, i + 2); } }
      for (const a of [-1, 1]) for (const b of [-1, 1]) for (const c of [-1, 1]) { const o = [0, h / 2, 0], i = this.v(V.add(o, [a * H[0], b * (H[1] - r), c * (H[2] - r)]), [a, 0, 0]); this.v(V.add(o, [a * (H[0] - r), b * H[1], c * (H[2] - r)]), [0, b, 0]); this.v(V.add(o, [a * (H[0] - r), b * (H[1] - r), c * H[2]]), [0, 0, c]); a * b * c > 0 ? this.f(i, i + 1, i + 2) : this.f(i, i + 2, i + 1); } }
    return this;
  }
  // profile [[radius,y],...] from bottom to top, turned around Y. Corners sharper than `sharp` degrees stay sharp. a0,a1: part of a turn
  lathe(pr, seg = 24, { sharp = 38, a0 = 0, a1 = Math.PI * 2, same = false } = {}) {
    if (!same) this.id(); const L = pr.length, nr = []; for (let i = 0; i < L - 1; i++) { const dx = pr[i + 1][0] - pr[i][0], dy = pr[i + 1][1] - pr[i][1], l = Math.hypot(dx, dy) || 1; nr.push([dy / l, -dx / l]); }
    const cs = Math.cos(sharp * Math.PI / 180), nn = (i, j) => { const a = nr[i], b = nr[j]; if (!a) return b; if (!b) return a; if (a[0] * b[0] + a[1] * b[1] < cs) return null; const x = a[0] + b[0], y = a[1] + b[1], l = Math.hypot(x, y) || 1; return [x / l, y / l]; };
    for (let i = 0; i < L - 1; i++) { const n0 = nn(i - 1, i) || nr[i], n1 = nn(i, i + 1) || nr[i]; let base = this.nv; for (let s = 0; s <= seg; s++) { const a = a0 + (a1 - a0) * s / seg, c = Math.cos(a), d = Math.sin(a); this.v([pr[i][0] * c, pr[i][1], -pr[i][0] * d], [n0[0] * c, n0[1], -n0[0] * d]); this.v([pr[i + 1][0] * c, pr[i + 1][1], -pr[i + 1][0] * d], [n1[0] * c, n1[1], -n1[0] * d]); }
      for (let s = 0; s < seg; s++) { const q = base + s * 2; if (pr[i][0] > 1e-9) this.f(q, q + 2, q + 1); if (pr[i + 1][0] > 1e-9) this.f(q + 2, q + 3, q + 1); } }
    return this;
  }
  cyl(r0, r1, h, seg = 20, r = 0) { const b = Math.min(r, r0 * .9, r1 * .9 || r0, h * .45); return this.lathe(b > 0 ? [[0, 0], [r0 - b, 0], [r0, b], [r1, h - b], [Math.max(0, r1 - b), h], [0, h]] : [[0, 0], [r0, 0], [r1, h], [0, h]], seg, { sharp: b > 0 ? 50 : 38 }); }
  disc(r, seg = 24, y = 0) { return this.lathe([[r, y], [0, y]], seg); }
  ell(rx, ry, rz, su = 20, sv = 12) { this.id(); const b = this.nv; for (let j = 0; j <= sv; j++) for (let i = 0; i <= su; i++) { const a = i / su * 6.28318, t = j / sv * Math.PI, n = [Math.sin(t) * Math.cos(a), -Math.cos(t), -Math.sin(t) * Math.sin(a)]; this.v([n[0] * rx, n[1] * ry, n[2] * rz], V.norm([n[0] / rx, n[1] / ry, n[2] / rz])); } for (let j = 0; j < sv; j++) for (let i = 0; i < su; i++) { const q = b + j * (su + 1) + i; if (j > 0) this.f(q, q + 1, q + su + 2); if (j < sv - 1) this.f(q, q + su + 2, q + su + 1); } return this; }
  ball(r, su = 20, sv = 12) { return this.ell(r, r, r, su, sv); }
  torus(R, r, su = 32, sv = 10, a1 = Math.PI * 2) { const P = []; const full = a1 > 6.28; for (let i = 0; i <= su - (full ? 1 : 0); i++) { const a = a1 * i / su; P.push([R * Math.cos(a), 0, -R * Math.sin(a)]); } return this.tube(P, r, sv, { closed: full }); }
  // a pipe, cable, rail, stem, strap along points. r: number or t=>radius; flat [a,b] squashes the section; smooth: points per span (Catmull)
  tube(pts, r, seg = 8, { closed = false, caps = true, smooth = 0, flat = null, up = null } = {}) {
    this.id(); const Q = smooth ? catmull(pts, smooth, closed) : pts, L = Q.length, T = Q.map((p, i) => V.norm(sub(closed ? Q[(i + 1) % L] : Q[Math.min(L - 1, i + 1)], closed ? Q[(i + L - 1) % L] : Q[Math.max(0, i - 1)])));
    let n = up ? V.norm(V.sub(up, V.mul(T[0], V.dot(up, T[0])))) : V.norm(V.cross(T[0], Math.abs(T[0][1]) < .9 ? [0, 1, 0] : [1, 0, 0])); const N = [n]; for (let i = 1; i < L; i++) { n = up ? V.sub(up, V.mul(T[i], V.dot(up, T[i]))) : V.sub(n, V.mul(T[i], V.dot(n, T[i]))); n = V.norm(n); N.push(n); }
    const R = typeof r === 'function' ? r : () => r, b = this.nv, [fa, fb] = flat || [1, 1], cnt = closed ? L + 1 : L;
    for (let q = 0; q < cnt; q++) { const i = q % L, B = V.cross(T[i], N[i]), rr = R(q / (cnt - 1)); for (let s = 0; s <= seg; s++) { const a = s / seg * 6.28318, c = Math.cos(a), d = Math.sin(a), o = V.add(V.mul(N[i], c * fa), V.mul(B, d * fb)), nn = V.norm(V.add(V.mul(N[i], c / fa), V.mul(B, d / fb))); this.v(V.add(Q[i], V.mul(o, rr)), nn); } }
    for (let i = 0; i < cnt - 1; i++) for (let s = 0; s < seg; s++) { const q = b + i * (seg + 1) + s; this.f(q, q + 1, q + seg + 2).f(q, q + seg + 2, q + seg + 1); }
    if (caps && !closed) for (const e of [0, L - 1]) { const nn = V.mul(T[e], e ? 1 : -1), c = this.v(Q[e], nn), B = V.cross(T[e], N[e]), rr = R(e ? 1 : 0); for (let s = 0; s <= seg; s++) { const a = s / seg * 6.28318; this.v(V.add(Q[e], V.add(V.mul(N[e], Math.cos(a) * fa * rr), V.mul(B, Math.sin(a) * fb * rr))), nn); } for (let s = 0; s < seg; s++) e ? this.f(c, c + 1 + s, c + 2 + s) : this.f(c, c + 2 + s, c + 1 + s); }
    return this;
  }
  // a flat outline [[x,y],...] pushed to depth d along Z (centred), edges softened by r. smooth: sides shaded round
  extrude(P, d, { r = 0, smooth = false } = {}) {
    this.id(); let A = 0; const n = P.length; for (let i = 0; i < n; i++) { const a = P[i], b = P[(i + 1) % n]; A += a[0] * b[1] - b[0] * a[1]; } if (A < 0) P = P.slice().reverse();
    const en = P.map((a, i) => { const b = P[(i + 1) % n], x = b[1] - a[1], y = a[0] - b[0], l = Math.hypot(x, y) || 1; return [x / l, y / l]; }), vn = P.map((_, i) => { const a = en[(i + n - 1) % n], b = en[i], x = a[0] + b[0], y = a[1] + b[1], l = Math.hypot(x, y) || 1, k = Math.max(.5, (x * b[0] + y * b[1]) / l); return [x / l, y / l, 1 / k]; });
    const inn = r > 0 ? P.map((p, i) => [p[0] - vn[i][0] * r * vn[i][2], p[1] - vn[i][1] * r * vn[i][2]]) : P, T = tris2d(P), z = d / 2;
    for (const s of [1, -1]) { const b = this.nv; for (const p of inn) this.v([p[0], p[1], s * z], [0, 0, s]); for (const [a, c, e] of T) s > 0 ? this.f(b + a, b + c, b + e) : this.f(b + a, b + e, b + c); }
    for (let i = 0; i < n; i++) { const j = (i + 1) % n, n0 = smooth ? vn[i] : en[i], n1 = smooth ? vn[j] : en[i], zz = z - r; let b = this.v([P[i][0], P[i][1], -zz], [n0[0], n0[1], 0]); this.v([P[j][0], P[j][1], -zz], [n1[0], n1[1], 0]); this.v([P[j][0], P[j][1], zz], [n1[0], n1[1], 0]); this.v([P[i][0], P[i][1], zz], [n0[0], n0[1], 0]); this.f(b, b + 1, b + 2).f(b, b + 2, b + 3); if (r > 0) for (const s of [1, -1]) { b = this.v([P[i][0], P[i][1], s * zz], [n0[0], n0[1], 0]); this.v([P[j][0], P[j][1], s * zz], [n1[0], n1[1], 0]); this.v([inn[j][0], inn[j][1], s * z], [0, 0, s]); this.v([inn[i][0], inn[i][1], s * z], [0, 0, s]); s > 0 ? this.f(b, b + 1, b + 2).f(b, b + 2, b + 3) : this.f(b, b + 2, b + 1).f(b, b + 3, b + 2); } }
    return this;
  }
  // any surface: fn(u,v)->[x,y,z], u and v from 0 to 1; normals follow the surface. two: draw both sides
  grid(nu, nv, fn, { two = false, uv = null } = {}) {
    this.id(); const e = 1e-3; for (const sd of two ? [1, -1] : [1]) { const b = this.nv; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = i / nu, w = j / nv, p = fn(u, w), a = sub(fn(Math.min(1, u + e), w), fn(Math.max(0, u - e), w)), c = sub(fn(u, Math.min(1, w + e)), fn(u, Math.max(0, w - e))); this.v(p, V.mul(V.norm(V.cross(a, c)), sd), uv ? uv[0] + (uv[2] - uv[0]) * u : 0, uv ? uv[3] + (uv[1] - uv[3]) * w : 0); } for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const q = b + j * (nu + 1) + i; sd > 0 ? this.f(q, q + 1, q + nu + 2).f(q, q + nu + 2, q + nu + 1) : this.f(q, q + nu + 2, q + 1).f(q, q + nu + 1, q + nu + 2); } }
    return this;
  }
  // ---- whole mesh
  // copies another mesh in; every copy keeps its parts apart (new ink ids)
  add(o, M = null, tint = null) { const b = this.nv, map = {}; if (M) this.push().mul(M); const c = this.c, k = this.k, w = this.w, e = this.e, mt = this.mt; for (let i = 0; i < o.nv; i++) { const q = o.K[i * 3]; this.k = map[q] = map[q] || (NEXT = NEXT % 65000 + 1); this.w = o.K[i * 3 + 1]; this.e = o.K[i * 3 + 2]; this.mt = o.C[i * 4 + 3]; this.c = [o.C[i * 4], o.C[i * 4 + 1], o.C[i * 4 + 2]]; if (tint) this.c = this.c.map((x, j) => x * tint[j]); this.v([o.P[i * 3], o.P[i * 3 + 1], o.P[i * 3 + 2]], [o.N[i * 3], o.N[i * 3 + 1], o.N[i * 3 + 2]], o.U[i * 2], o.U[i * 2 + 1]); } for (let i = 0; i < o.I.length; i += 3) this.f(b + o.I[i], b + o.I[i + 1], b + o.I[i + 2]); this.c = c; this.k = k; this.w = w; this.e = e; this.mt = mt; if (M) this.pop(); return this; }
  // hand-made: bends straight things a little. amp in metres, freq in 1/metre
  wob(amp, freq = 1.5, seed = 1, from = 0) { const h = (x, y, z, s) => Math.sin(x * freq * 1.7 + s * 1.3 + 1.9 * Math.sin(y * freq * 1.1 + s)) * .5 + Math.sin(z * freq * 1.3 + s * 2.1 + 1.3 * Math.sin(x * freq * .7 + s * 3)) * .5; for (let i = from * 3; i < this.P.length; i += 3) { const [x, y, z] = [this.P[i], this.P[i + 1], this.P[i + 2]]; this.P[i] += amp * h(x, y, z, seed); this.P[i + 1] += amp * .6 * h(y, z, x, seed + 7); this.P[i + 2] += amp * h(z, x, y, seed + 13); } return this; }
  warp(fn, from = 0) { for (let i = from * 3; i < this.P.length; i += 3) { const q = fn(this.P[i], this.P[i + 1], this.P[i + 2]); this.P[i] = q[0]; this.P[i + 1] = q[1]; this.P[i + 2] = q[2]; } return this.renorm(from); }
  // normals again after a warp: vertices that shared a normal keep sharing it
  renorm(from = 0) { const A = new Map(), key = i => [this.P[i * 3], this.P[i * 3 + 1], this.P[i * 3 + 2], this.N[i * 3], this.N[i * 3 + 1], this.N[i * 3 + 2]].map((x, j) => Math.round(x * (j < 3 ? 1e5 : 40))).join(); const K = []; for (let i = from; i < this.nv; i++) K[i] = key(i); for (let t = 0; t < this.I.length; t += 3) { const [a, b, c] = [this.I[t], this.I[t + 1], this.I[t + 2]]; if (a < from) continue; const g = i => [this.P[i * 3], this.P[i * 3 + 1], this.P[i * 3 + 2]], n = V.cross(sub(g(b), g(a)), sub(g(c), g(a))); for (const i of [a, b, c]) { const o = A.get(K[i]); if (o) { o[0] += n[0]; o[1] += n[1]; o[2] += n[2]; } else A.set(K[i], n.slice()); } } for (let i = from; i < this.nv; i++) { const n = A.get(K[i]); if (n) { const q = V.norm(n); this.N[i * 3] = q[0]; this.N[i * 3 + 1] = q[1]; this.N[i * 3 + 2] = q[2]; } } return this; }
  bounds() { const a = [1e9, 1e9, 1e9], b = [-1e9, -1e9, -1e9]; for (let i = 0; i < this.P.length; i++) { const k = i % 3; if (this.P[i] < a[k]) a[k] = this.P[i]; if (this.P[i] > b[k]) b[k] = this.P[i]; } return [a, b]; }
}
// a figure or body exported from Blender: name.json {parts:[{name,start,count}], verts, tris} + name.bin (float32 positions, float32 normals, uint32 triangles)
export { V, M4, rng, hex };
