// People that really move: a base body with bones, clothes cut from its own surface, poses given by where the hands and feet are.
import { V, M4, clamp, mix } from './gl.js';
import { Mesh } from './mesh.js';

const cache = new Map(); const sub = V.sub, add = V.add, mul = V.mul, norm = V.norm, cross = V.cross, dot = V.dot;
export async function loadBody(name) { // kadin | erkek | kadin_az | erkek_az (light versions for a crowd)
  if (cache.has(name)) return cache.get(name); const base = new URL('./assets/bin/' + name, import.meta.url).href;
  const J = await (await fetch(base + '.json')).json(), B = await (await fetch(base + '.bin')).arrayBuffer(), n = J.nv; let o = 0; const F = (c, T = Float32Array) => { const a = new T(B, o, c); o += c * T.BYTES_PER_ELEMENT; return a; };
  const b = { n, H: J.H, P: F(n * 3), N: F(n * 3), W: F(n * 4), I: F(J.nt * 3, Uint32Array), B: F(n * 4, Uint8Array), palm: J.palm, eyes: J.eyes, bones: J.bones }; b.ix = Object.fromEntries(b.bones.map((q, i) => [q.n, i])); b.bones.forEach(q => q.pi = q.p == null ? -1 : b.ix[q.p]);
  // along: where a vertex sits on its limb. arm 0 shoulder .. 1 wrist .. 2 finger tips, leg 0 hip .. 1 ankle
  const bn = (s) => b.bones[b.ix[s]], pr = (p, a, c) => { const d = sub(c, a); return clamp(dot(sub(p, a), d) / dot(d, d)); }; b.zone = new Uint8Array(n); b.along = new Float32Array(n);
  for (let i = 0; i < n; i++) { const p = [b.P[i * 3], b.P[i * 3 + 1], b.P[i * 3 + 2]]; let k = 0; for (let q = 1; q < 4; q++) if (b.W[i * 4 + q] > b.W[i * 4 + k]) k = q; const nm = b.bones[b.B[i * 4 + k]].n, s = nm.slice(-2), r = nm.slice(0, -2);
    if (/^(clav)$/.test(r)) { b.zone[i] = 1; b.along[i] = -.1; } else if (r === 'uarm') { b.zone[i] = 2; b.along[i] = .5 * pr(p, bn('uarm' + s).h, bn('farm' + s).h); } else if (r === 'farm') { b.zone[i] = 2; b.along[i] = .5 + .5 * pr(p, bn('farm' + s).h, bn('hand' + s).h); } else if (/^(hand|th\d|in\d|mi\d|ri\d|pi\d)$/.test(r)) { b.zone[i] = 3; b.along[i] = 1.2; } else if (r === 'thigh') { b.zone[i] = 4; b.along[i] = .5 * pr(p, bn('thigh' + s).h, bn('shin' + s).h); } else if (r === 'shin') { b.zone[i] = 4; b.along[i] = .5 + .5 * pr(p, bn('shin' + s).h, bn('foot' + s).h); } else if (/^(foot|toe)$/.test(r)) { b.zone[i] = 5; b.along[i] = 1.1; } else if (nm === 'head') b.zone[i] = 7; else if (nm === 'neck') b.zone[i] = 6; else b.zone[i] = 1; }
  b.adj = [...Array(n)].map(() => new Set()); for (let t = 0; t < b.I.length; t += 3) for (let k = 0; k < 3; k++) { b.adj[b.I[t + k]].add(b.I[t + (k + 1) % 3]); b.adj[b.I[t + k]].add(b.I[t + (k + 2) % 3]); } b.adj = b.adj.map(s => [...s]); cache.set(name, b); return b;
}
export const ZONE = { torso: 1, arm: 2, hand: 3, leg: 4, foot: 5, neck: 6, head: 7 };

// A figure under construction: a Mesh that also remembers which bones carry each vertex.
export class Fig {
  constructor(b) { this.b = b; this.m = new Mesh(); this.B = []; this.W = []; }
  // skin: the parts of the body that stay visible. keep(zone, along, p) -> true
  skin(keep, col = '#e8b48f', { ink = 1, ex = .05, mat = 'cel' } = {}) { return this.cut(keep, () => 0, col, { ink, ex, mat, smooth: 0, hem: 0 }); }
  // cut: clothes from the body's own surface. keep picks the region, off(zone, along, p) is the distance from the skin in metres
  cut(keep, off, col, { ink = 1, ex = .05, mat = 'cel', smooth = 6, hem = .006, fold = 0, foldK = 1, seed = 1, wide = null } = {}) {
    const b = this.b, m = this.m, sel = new Uint8Array(b.n), p = i => [b.P[i * 3], b.P[i * 3 + 1], b.P[i * 3 + 2]]; for (let i = 0; i < b.n; i++) sel[i] = keep(b.zone[i], b.along[i], p(i)) ? 1 : 0;
    const T = []; for (let t = 0; t < b.I.length; t += 3) if (sel[b.I[t]] && sel[b.I[t + 1]] && sel[b.I[t + 2]]) T.push(b.I[t], b.I[t + 1], b.I[t + 2]); const used = [...new Set(T)], Q = new Map(), nr = i => [b.N[i * 3], b.N[i * 3 + 1], b.N[i * 3 + 2]];
    for (const i of used) { let q = p(i); const o = off(b.zone[i], b.along[i], q); q = add(q, mul(nr(i), o)); if (wide) q = wide(q, b.zone[i], b.along[i]); Q.set(i, q); }
    for (let s = 0; s < smooth; s++) { const R = new Map(); for (const i of used) { const a = b.adj[i].filter(j => Q.has(j)); let c = [0, 0, 0]; for (const j of a) c = add(c, Q.get(j)); c = mul(c, 1 / Math.max(1, a.length)); let q = V.lerp(Q.get(i), c, .6); const o = off(b.zone[i], b.along[i], p(i)) * .55, d = dot(sub(q, p(i)), nr(i)); if (d < o) q = add(q, mul(nr(i), o - d)); R.set(i, q); } for (const [i, q] of R) Q.set(i, q); }
    // folds: pulled ridges that gather near the joints and run across the limb
    if (fold) for (const i of used) { const z = b.zone[i], a = b.along[i], q = Q.get(i), pp = p(i); let k = z === 2 ? Math.exp(-Math.pow((a - .5) / .16, 2)) + Math.exp(-Math.pow((a - .96) / .10, 2)) + .5 * Math.exp(-Math.pow(a / .12, 2)) : z === 4 ? Math.exp(-Math.pow((a - .5) / .12, 2)) + 1.1 * Math.exp(-Math.pow((a - .97) / .10, 2)) + .8 * Math.exp(-Math.pow(a / .10, 2)) : .35 + .8 * Math.exp(-Math.pow((pp[1] - b.H * .60) / .07, 2)); const x = pp[1] * 34 * foldK + Math.sin(pp[0] * 19 + pp[2] * 13 + seed) * 1.5 + pp[0] * 11; const r = Math.pow(1 - Math.abs(Math.sin(x)), 2.2); Q.set(i, add(q, mul(nr(i), fold * k * (r - .25)))); }
    m.col(col).ink(ink).ex(ex).mat(mat).part(); const map = new Map(), base = m.nv; const push = (i, q, n) => { const j = m.v(q, n); for (let k = 0; k < 4; k++) { this.B.push(b.B[i * 4 + k]); this.W.push(b.W[i * 4 + k]); } return j; };
    for (const i of used) map.set(i, push(i, Q.get(i), nr(i))); for (let t = 0; t < T.length; t += 3) m.f(map.get(T[t]), map.get(T[t + 1]), map.get(T[t + 2]));
    if (hem) { const E = new Map(); for (let t = 0; t < T.length; t += 3) for (let k = 0; k < 3; k++) { const a = T[t + k], c = T[t + (k + 1) % 3], q = c + '_' + a; if (E.has(q)) E.delete(q); else E.set(a + '_' + c, [a, c]); } const inn = new Map(); const I = i => { if (!inn.has(i)) inn.set(i, push(i, sub(Q.get(i), mul(nr(i), Math.min(hem, .004 + off(b.zone[i], b.along[i], p(i)) * .8))), mul(nr(i), -1))); return inn.get(i); }; for (const [a, c] of E.values()) { m.f(map.get(c), map.get(a), I(a)); m.f(map.get(c), I(a), I(c)); } }
    this.fixN(base); m.free(); return this;
  }
  fixN(base) { const m = this.m, A = new Float32Array((m.nv - base) * 3); for (let t = 0; t < m.I.length; t += 3) { const a = m.I[t], c = m.I[t + 1], d = m.I[t + 2]; if (a < base) continue; const g = i => [m.P[i * 3], m.P[i * 3 + 1], m.P[i * 3 + 2]], n = cross(sub(g(c), g(a)), sub(g(d), g(a))); for (const i of [a, c, d]) for (let k = 0; k < 3; k++) A[(i - base) * 3 + k] += n[k]; } for (let i = base; i < m.nv; i++) { const n = norm([A[(i - base) * 3], A[(i - base) * 3 + 1], A[(i - base) * 3 + 2]]); if (n[0] || n[1] || n[2]) for (let k = 0; k < 3; k++) m.N[i * 3 + k] = n[k]; } }
  // skirt or coat tail: rings around both legs from y0 down to y1; sides follow the thighs. r(a, t) radius factor
  skirt(y0, y1, rx, rz, col, { flare = 1.3, seg = 48, rows = 10, ink = 1, ex = .05, wave = .012, waves = 7, open = 0, cz = 0, seed = 1, mat = 'cel' } = {}) {
    const m = this.m, b = this.b, L = b.ix['thigh.L'], R = b.ix['thigh.R'], H = b.ix.hips; m.col(col).ink(ink).ex(ex).mat(mat).part(); const base = m.nv, a0 = open, a1 = Math.PI * 2 - open;
    for (const side of [0, 1]) for (let j = 0; j <= rows; j++) for (let i = 0; i <= seg; i++) { const t = j / rows, a = a0 + (a1 - a0) * i / seg, f = mix(1, flare, Math.pow(t, .8)) + wave / rx * t * Math.sin(a * waves + seed) * 1.0, y = mix(y0, y1, t) - .012 * t * Math.sin(a * 3 + seed), q = [Math.sin(a) * rx * f * (1 - side * .02), y, cz + Math.cos(a) * rz * f * (1 - side * .02)], n = norm([Math.sin(a) / rx, .2, Math.cos(a) / rz]); m.v(q, side ? mul(n, -1) : n); const s = clamp(.5 + Math.sin(a) * .75), k = clamp(t * 1.35 + .1); this.B.push(H, L, R, 0); this.W.push(1 - k, k * s, k * (1 - s), 0); }
    const id = (s, i, j) => base + s * (rows + 1) * (seg + 1) + j * (seg + 1) + i; for (let j = 0; j < rows; j++) for (let i = 0; i < seg; i++) { m.f(id(0, i, j), id(0, i, j + 1), id(0, i + 1, j)); m.f(id(0, i + 1, j), id(0, i, j + 1), id(0, i + 1, j + 1)); m.f(id(1, i, j), id(1, i + 1, j), id(1, i, j + 1)); m.f(id(1, i + 1, j), id(1, i + 1, j + 1), id(1, i, j + 1)); }
    this.fixN(base); m.free(); return this;
  }
  // rigid things: hair, glasses, hat, bag. Built in the body's own rest coordinates, carried by one bone
  on(bone, mesh, M = null) { const m = this.m, b0 = m.nv; m.add(mesh, M); const k = this.b.ix[bone]; for (let i = b0; i < m.nv; i++) { this.B.push(k, 0, 0, 0); this.W.push(1, 0, 0, 0); } return this; }
  bone(n) { return this.b.bones[this.b.ix[n]]; }
  done(R) { const m = this.m; this.nv = m.nv; this.P0 = new Float32Array(m.P); this.N0 = new Float32Array(m.N); this.Bi = new Uint8Array(this.B); this.Wi = new Float32Array(this.W); if (R) { this.R = R; this.mod = R.model(m, true); this.raw = new ArrayBuffer(this.nv * 28); const u = new Uint8Array(this.raw), s = new Uint16Array(this.raw); for (let i = 0; i < this.nv; i++) { const o = i * 28; for (let k = 0; k < 4; k++) u[o + 16 + k] = m.C[i * 4 + k]; const id = m.K[i * 3]; u[o + 20] = id & 255; u[o + 21] = id >> 8; u[o + 22] = Math.min(255, m.K[i * 3 + 1] * 127); u[o + 23] = Math.min(255, m.K[i * 3 + 2] * 255); s[i * 14 + 12] = Math.min(65535, m.U[i * 2] * 65535); s[i * 14 + 13] = Math.min(65535, m.U[i * 2 + 1] * 65535); } } this.G = null; return this; }

  // ---- pose. o: { hips:{p,r}, spine, chest, neck, head: [rx,ry,rz] in radians, L/R arms and legs either as angles or as targets }
  //  arm: { to:[x,y,z], pole:[x,y,z], f:[finger direction], n:[palm normal] } or { sh:[rx,ry,rz], el:angle, w:[..] } · leg: { to, pole, foot:[pitch,yaw] }
  //  hands: { L:{ curl:[thumb, index, middle, ring, little] | number, spread }, R:... } 0 = straight, 1 = fist
  pose(o) {
    const b = this.b, G = this.G = [], E = (r) => M4.chain(M4.ry(r[1] || 0), M4.rx(r[0] || 0), M4.rz(r[2] || 0)), place = (i, R) => { const q = b.bones[i], P = q.pi < 0 ? M4.id() : G[q.pi]; G[i] = M4.chain(P, M4.t(q.h[0], q.h[1], q.h[2]), R, M4.t(-q.h[0], -q.h[1], -q.h[2])); }; const id = M4.id(), h = o.hips || {}, hp = h.p || [0, 0, 0];
    b.bones.forEach((q, i) => { const r = q.n.slice(0, -2), s = q.n.slice(-1);
      if (q.n === 'hips') { G[i] = M4.chain(M4.t(hp[0], hp[1], hp[2]), M4.t(q.h[0], q.h[1], q.h[2]), E(h.r || [0, 0, 0]), M4.t(-q.h[0], -q.h[1], -q.h[2])); return; }
      if (/^(spine|chest|neck|head)$/.test(q.n)) { place(i, E(o[q.n] || [0, 0, 0])); return; }
      if (r === 'clav') { place(i, E((o.clav || {})[s] || [0, 0, 0])); return; }
      const A = (o.arm || {})[s] || {}, L = (o.leg || {})[s] || {}, X = (o.hand || {})[s] || {};
      if (r === 'uarm') { if (A.to) { const [U, F] = this.ik(i, b.ix['farm.' + s], b.ix['hand.' + s], A.to, A.pole || [0, -1, -.3]); G[i] = U; G[b.ix['farm.' + s]] = F; } else place(i, E(A.sh || [0, 0, 0])); return; }
      if (r === 'farm') { if (!A.to) place(i, E([-(A.el || 0), A.tw || 0, 0])); return; }
      if (r === 'hand') { if (A.f) { const P = G[q.pi], w = M4.p(P, q.h), rest = this.handBasis(s), tar = this.basis(A.f, A.n || [0, -1, 0]), R = M4.mul(tar, M4.inv(rest)); G[i] = M4.chain(M4.t(w[0], w[1], w[2]), R, M4.t(-q.h[0], -q.h[1], -q.h[2])); } else place(i, E(A.w || [0, 0, 0])); return; }
      if (/^(th|in|mi|ri|pi)\d$/.test(r)) { const k = ['th', 'in', 'mi', 'ri', 'pi'].indexOf(r.slice(0, 2)), j = +r[2], c = Array.isArray(X.curl) ? X.curl[k] : (X.curl ?? .25), d = norm(sub(q.t, q.h)), pn = [s === 'L' ? b.palm[0] : -b.palm[0], b.palm[1], b.palm[2]]; let ax = norm(cross(d, pn)), a; if (k === 0) { const ac = norm(cross(d, norm(add(pn, mul(this.across(s), .9))))); ax = ac; a = c * [.55, .5, .75][j - 1]; } else a = c * [1.35, 1.65, 1.1][j - 1]; let R = M4.axis(ax, a); if (j === 1 && k && X.spread) R = M4.mul(M4.axis(pn, (s === 'L' ? 1 : -1) * X.spread * (2.4 - k) * .10), R); place(i, R); return; }
      if (r === 'thigh') { if (L.to) { const [U, F] = this.ik(i, b.ix['shin.' + s], b.ix['foot.' + s], L.to, L.pole || [0, 0, 1]); G[i] = U; G[b.ix['shin.' + s]] = F; } else place(i, E(L.hip || [0, 0, 0])); return; }
      if (r === 'shin') { if (!L.to) place(i, E([L.knee || 0, 0, 0])); return; }
      if (r === 'foot') { if (L.to) { const w = M4.p(G[q.pi], q.h), f = L.foot || [0, 0], R = M4.chain(M4.ry(f[1] || 0), M4.rx(f[0] || 0)); G[i] = M4.chain(M4.t(w[0], w[1], w[2]), R, M4.t(-q.h[0], -q.h[1], -q.h[2])); } else place(i, E([L.ankle || 0, 0, 0])); return; }
      if (r === 'toe') { place(i, E([-(L.toe || 0), 0, 0])); return; } place(i, id); });
    this.W2 = G; return this;
  }
  // columns: x = across, y = palm normal, z = along the fingers
  basis(f, n) { const z = norm(f), x = norm(cross(n, z)), y = cross(z, x); return new Float32Array([...x, 0, ...y, 0, ...z, 0, 0, 0, 0, 1]); }
  handBasis(s) { const b = this.b, q = b.bones[b.ix['hand.' + s]], m = b.bones[b.ix['mi1.' + s]]; return this.basis(sub(m.h, q.h), [s === 'L' ? b.palm[0] : -b.palm[0], b.palm[1], b.palm[2]]); }
  across(s) { const b = this.b; return norm(sub(b.bones[b.ix['pi1.' + s]].h, b.bones[b.ix['in1.' + s]].h)); }
  ik(iu, il, ie, to, pole) { const b = this.b, G = this.G, U = b.bones[iu], F = b.bones[il], T = b.bones[ie], S = M4.p(G[U.pi], U.h), a = V.dist(U.h, F.h), c = V.dist(F.h, T.h); let d = sub(to, S), L = V.len(d); const Lm = Math.min(L, (a + c) * .999); d = mul(d, 1 / (L || 1)); const p = norm(sub(pole, mul(d, dot(pole, d)))), x = (a * a - c * c + Lm * Lm) / (2 * Lm), y = Math.sqrt(Math.max(0, a * a - x * x)), El = add(S, add(mul(d, x), mul(p, y))), En = add(S, mul(d, Lm));
    // frames: along the bone, and the bending plane
    const fr = (z, up) => { z = norm(z); const X = norm(cross(up, z)); return new Float32Array([...X, 0, ...cross(z, X), 0, ...z, 0, 0, 0, 0, 1]); }; const rest0 = sub(F.h, U.h), rest1 = sub(T.h, F.h); let bend = cross(rest0, rest1); if (V.len(bend) < 1e-5) bend = [1, 0, 0]; const isLeg = /thigh/.test(U.n); const rn = isLeg ? [1, 0, 0] : norm(cross(rest0, [0, 0, 1])), tn = norm(cross(sub(El, S), sub(En, El))); const tg = V.len(cross(sub(El, S), sub(En, El))) < 1e-6 ? norm(cross(d, p)) : tn; const k = isLeg ? mul(tg, 1) : mul(tg, 1);
    const R0 = M4.mul(fr(sub(El, S), k), M4.inv(fr(rest0, rn))), R1 = M4.mul(fr(sub(En, El), k), M4.inv(fr(rest1, rn))); return [M4.chain(M4.t(S[0], S[1], S[2]), R0, M4.t(-U.h[0], -U.h[1], -U.h[2])), M4.chain(M4.t(El[0], El[1], El[2]), R1, M4.t(-F.h[0], -F.h[1], -F.h[2]))]; }
  at(bone, p) { return M4.p(this.G[this.b.ix[bone]], p); }
  // skin the vertices for the current pose; into a Mesh copy (still pictures) or straight to the graphics chip
  bake(out = null) { const n = this.nv, G = this.G, P = this.P0, N = this.N0, B = this.Bi, W = this.Wi; let f, b8; if (out) { f = out.P; } else { f = new Float32Array(this.raw); b8 = new Int8Array(this.raw); }
    for (let i = 0; i < n; i++) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2], u = N[i * 3], v = N[i * 3 + 1], w = N[i * 3 + 2]; let a = 0, b = 0, c = 0, d = 0, e = 0, g = 0; for (let k = 0; k < 4; k++) { const q = W[i * 4 + k]; if (q <= 0) continue; const m = G[B[i * 4 + k]]; a += q * (m[0] * x + m[4] * y + m[8] * z + m[12]); b += q * (m[1] * x + m[5] * y + m[9] * z + m[13]); c += q * (m[2] * x + m[6] * y + m[10] * z + m[14]); d += q * (m[0] * u + m[4] * v + m[8] * w); e += q * (m[1] * u + m[5] * v + m[9] * w); g += q * (m[2] * u + m[6] * v + m[10] * w); } const l = 1 / (Math.hypot(d, e, g) || 1); if (out) { out.P[i * 3] = a; out.P[i * 3 + 1] = b; out.P[i * 3 + 2] = c; out.N[i * 3] = d * l; out.N[i * 3 + 1] = e * l; out.N[i * 3 + 2] = g * l; } else { f[i * 7] = a; f[i * 7 + 1] = b; f[i * 7 + 2] = c; b8[i * 28 + 12] = d * l * 127; b8[i * 28 + 13] = e * l * 127; b8[i * 28 + 14] = g * l * 127; } }
    if (!out) { const gl = this.R.gl; gl.bindBuffer(gl.ARRAY_BUFFER, this.mod.vb); gl.bufferData(gl.ARRAY_BUFFER, this.raw, gl.DYNAMIC_DRAW); } return this; }
  // a still copy for the drawing table
  still(o) { if (!this.nv) this.done(); this.pose(o); const c = new Mesh(); for (const k of ['P', 'N', 'C', 'K', 'U', 'I']) c[k] = this.m[k].slice(); this.bake(c); return c; }
}
