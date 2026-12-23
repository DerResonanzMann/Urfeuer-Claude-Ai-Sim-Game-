// Pflanzenwelt: Bäume, Büsche, Schilf und Bodenschmuck in Zellen. Gezeichnet wird nur, was die Kamera sieht; in der Ferne einfachere Modelle.
import * as T from 'three';
import { SIZE, HALF } from './world.js';
const CS = 32, M4 = new T.Matrix4(), P = new T.Vector3(), Q = new T.Quaternion(), Q2 = new T.Quaternion(), S = new T.Vector3(), Y = new T.Vector3(0, 1, 0);
export class Flora {
  constructor() { this.n = Math.ceil(SIZE / CS); this.kinds = []; this.cx = this.cz = 1e9; this.dirty = 1; this.vis = new Float32Array(this.n * this.n) }
  // near/far: Listen von Pools. dn: Entfernung für den Wechsel, dm: Sichtweite
  kind(o) { const k = { cells: Array.from({ length: this.n * this.n }, () => []), M: new Float32Array(o.cap * 16), A: new Float32Array(o.cap * 4).fill(1), F: new Float32Array(o.cap), H: new Uint8Array(o.cap), cell: new Int32Array(o.cap).fill(-1), far: null, dn: 1e9, dm: 1e9, ...o }; this.kinds.push(k); return k }
  cellOf(x, z) { const f = v => Math.max(0, Math.min(this.n - 1, (v + HALF) / CS | 0)); return f(z) * this.n + f(x) }
  set(k, i, x, y, z, ry, s, pre) { if (i >= k.cap) return; Q.setFromAxisAngle(Y, ry); if (pre) Q.premultiply(pre); M4.compose(P.set(x, y, z), Q, S.setScalar(s)); M4.toArray(k.M, i * 16); k.H[i] = s > .001 ? 1 : 0; if (k.cell[i] < 0) { const c = this.cellOf(x, z); k.cell[i] = c; k.cells[c].push(i) } this.dirty = 1 }
  attr(k, i, a, b, c, d, f = 0) { if (i >= k.cap) return; const j = i * 4; k.A[j] = a; k.A[j + 1] = b; k.A[j + 2] = c; k.A[j + 3] = d; k.F[i] = f }
  // D: Grenze zwischen scharfer Nähe und weicher Ferne. Ferne Bäume verteilen sich auf eigene Listen, damit keiner doppelt gezeichnet wird
  update(cam, frustum, occ, scale, margin, w, D = 0, sn = 9) {
    if (Math.abs(D - (this.D || 0)) > .5) { this.D = D; this.dirty = 1 } const p = cam.position, moved = Math.abs(p.x - this.cx) + Math.abs(p.z - this.cz) + Math.abs(p.y - this.cy); const e = cam.matrixWorld.elements, turn = Math.abs(e[8] - this.e8) + Math.abs(e[9] - this.e9) + Math.abs(e[10] - this.e10); if (!this.dirty && moved < 2.5 && turn < .03) return false; this.dirty = 0; this.cx = p.x; this.cy = p.y; this.cz = p.z; this.e8 = e[8]; this.e9 = e[9]; this.e10 = e[10];
    const V = this.vis, Z = this.dep || (this.dep = new Uint8Array(this.n * this.n)), sp = this.sp || (this.sp = new T.Sphere()); for (let j = 0; j < this.n; j++)for (let i = 0; i < this.n; i++) { const x = (i + .5) * CS - HALF, z = (j + .5) * CS - HALF, y = w.h(x, z); sp.center.set(x, y + 3, z); sp.radius = 26 + margin; const d = Math.hypot(x - p.x, y - p.y, z - p.z); { const t = D ? -((x - p.x) * e[8] + (y + 3 - p.y) * e[9] + (z - p.z) * e[10]) : 0; Z[j * this.n + i] = !D ? 0 : t + 32 < D ? 1 : t - 32 > D ? 2 : 0 } V[j * this.n + i] = !frustum.intersectsSphere(sp) || d > 60 && occ.behindHill(x, z, 23, 11) ? -1 : Math.max(.1, d - 16) }
    for (const k of this.kinds) {
      const N = k.near, F = k.far || k.near; for (const q of N) q.n = 0; for (const q of F) q.n = 0; if (k.f1) for (const q of [...k.f1, ...k.f2]) q.n = 0; const dn = k.dn * Math.min(scale, sn), dm = k.dm * scale; for (let c = 0; c < V.length; c++) { const d = V[c]; if (d < 0 || d > dm) continue; const L = k.cells[c], Fz = k.f1 && Z[c] ? Z[c] === 1 ? k.f1 : k.f2 : F, G = d < dn ? N : Fz; for (let a = 0; a < L.length; a++) { const i = L[a]; if (!k.H[i]) continue; const T0 = d < dn && N[0].n >= N[0].cap ? Fz : G, n = T0[0].n; if (n >= T0[0].cap) continue; for (const q of T0) { const j = q.n++, m = q.m.instanceMatrix.array, o = i * 16; for (let b = 0; b < 16; b++)m[j * 16 + b] = k.M[o + b]; const A = q.iA, r = i * 4; A[j * 4] = k.A[r]; A[j * 4 + 1] = k.A[r + 1]; A[j * 4 + 2] = k.A[r + 2]; A[j * 4 + 3] = q.leaf ? k.A[r + 3] : 1; q.C[j * 4 + 3] = q.leaf ? 0 : k.F[i] } } }
      for (const q of N) q.end(); if (k.far) for (const q of F) q.end(); if (k.f1) for (const q of [...k.f1, ...k.f2]) q.end();
    } return true;
  }
}
