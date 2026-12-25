// Chunks: Die Karte ist in Zellen von 32 m geteilt. Alles Feste (Felsen, Baumstümpfe) wird nur für Zellen an die Grafikkarte geschickt,
// die nah genug und im Blick sind. Fernes bekommt einfachere Modelle und eigene Listen für den fernen Bilddurchgang
import * as T from 'three';
import { SIZE, HALF } from './world.js';
import { Pool, lodIndex, U, matFern } from './gfx.js';
const M4 = new T.Matrix4(), Q = new T.Quaternion(), E = new T.Euler(), P = new T.Vector3(), S = new T.Vector3();
export class Fest {
  // name: Modell, nah: Entfernung für das volle Modell, weit: Sichtweite, grob: Zellgröße der einfachen Form
  constructor(R, name, cap, o) { this.o = o; this.n = 0; this.L = []; this.cells = new Map(); const l = lodIndex(name, o.grob), mk = (n, idx, lay) => { const p = new Pool(R, name, n, o.mat, o.mat?.dep, !idx || o.schatten !== 0, idx); if (lay) { p.m.layers.set(lay); p.m.material = o.mat || matFern; p.m.receiveShadow = false; p.m.castShadow = false } return p }; this.a = mk(Math.min(cap, o.max || 90)); this.b = mk(cap, l); this.c = mk(cap, l, 2); this.cap = cap }
  begin() { this.L.length = 0; this.cells.clear() }
  put(flo, x, y, z, r, s) { const i = this.L.length; if (i >= this.cap) return -1; M4.compose(P.set(x, y, z), Q.setFromEuler(E.set(0, r, 0)), S.setScalar(s)); this.L.push([x, y, z, M4.toArray()]); const c = flo.cellOf(x, z); (this.cells.get(c) || this.cells.set(c, []).get(c)).push(i); return i }
  zeig(flo, cam, D, k) {
    const V = flo.vis, p = cam.position, e = cam.matrixWorld.elements, A = [this.a, this.b, this.c], nah = this.o.nah * k, weit = this.o.weit * Math.min(1.6, k); for (const q of A) q.n = 0; const add = (q, m) => { if (q.n >= q.cap) return 0; q.m.instanceMatrix.array.set(m, q.n * 16); q.n++; return 1 };
    for (const [c, L] of this.cells) { const d = V[c]; if (d < 0 || d > weit) continue; for (const i of L) { const [x, y, z, m] = this.L[i], dx = x - p.x, dy = y - p.y, dz = z - p.z, t = -(dx * e[8] + dy * e[9] + dz * e[10]), g = !D || t < D + 4; if (dx * dx + dy * dy + dz * dz < nah * nah && g && add(this.a, m)) { if (!D || t < D - 4) continue; add(this.c, m); continue } if (g) add(this.b, m); if (D && t > D - 4) add(this.c, m) } } for (const q of A) q.end()
  }
}
// Wasser in Feldern: Nur Felder, in denen überhaupt Wasser steht, werden gezeichnet, und nur im Blick
export function wasserFelder(mat, w, grob) {
  const N = Math.max(4, SIZE / 128 | 0), st = SIZE / N, seg = Math.round(st / grob), G = new T.Group(), g0 = new T.PlaneGeometry(st, st, seg, seg).rotateX(-Math.PI / 2); G.F = []; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i + .5) * st - HALF, z = (j + .5) * st - HALF, g = new T.BufferGeometry(); const a = g0.attributes.position.array.slice(); for (let k = 0; k < a.length; k += 3) { a[k] += x; a[k + 2] += z } g.setAttribute('position', new T.BufferAttribute(a, 3)); g.setIndex(g0.index); g.boundingSphere = new T.Sphere(new T.Vector3(x, 0, z), st * .72 + 3); const m = new T.Mesh(g, mat); m.renderOrder = 1; m.x0 = x - st / 2; m.z0 = z - st / 2; m.st = st; G.add(m); G.F.push(m) }
  G.pruef = lev => { for (const m of G.F) { let lo = 1e9; for (let z = 0; z <= m.st; z += 4) for (let x = 0; x <= m.st; x += 4) lo = Math.min(lo, w.h(m.x0 + x, m.z0 + z)); m.lo = lo } G.lev = 1e9; G.stand(lev) }; G.stand = lev => { if (Math.abs(lev - (G.lev ?? 1e9)) < .02) return; G.lev = lev; for (const m of G.F) m.visible = m.lo < lev + .45 }; return G
}
// Sind Wasser oder Eis gerade im Bild? Nur dann lohnt sich das Spiegelbild
export const wasserImBild = (G, fr, p) => G.F.some(m => m.visible && Math.hypot(m.geometry.boundingSphere.center.x - p.x, m.geometry.boundingSphere.center.z - p.z) < 150 + m.st && fr.intersectsSphere(m.geometry.boundingSphere));
