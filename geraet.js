// Sense und Rasenmäher: kleine, hier zusammengesetzte Modelle, die den Bewohnern in den Händen liegen
import * as T from 'three';
import { G, Pool, U } from './gfx.js';
import { senseW } from './poses.js';
// Teile: [Form, Farbe, Material (Texturebene), Art (0 matt, 7 Metall), Platz, Drehung]
function baue(L) {
  const P = [], N = [], V = [], C = [], E = [], I = []; const m = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), n3 = new T.Matrix3(), v = new T.Vector3(), eins = new T.Vector3(1, 1, 1);
  for (const [g, f, lay, art, o, r = [0, 0, 0]] of L) { m.compose(new T.Vector3(...o), q.setFromEuler(e.set(...r)), eins); n3.getNormalMatrix(m); const b = P.length / 3, p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv, c = new T.Color(f).convertLinearToSRGB(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m); P.push(v.x, v.y, v.z); v.fromBufferAttribute(n, i).applyMatrix3(n3).normalize(); N.push(v.x, v.y, v.z); V.push(u.getX(i) * .4, u.getY(i) * .4); C.push(c.r * 255, c.g * 255, c.b * 255, 235); E.push(lay, 0, art, 0) } for (let i = 0; i < g.index.count; i++) I.push(b + g.index.getX(i)) }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aUv', new T.Float32BufferAttribute(V, 2)); g.setAttribute('aCol', new T.BufferAttribute(new Uint8Array(C), 4, true)); g.setAttribute('aExt', new T.BufferAttribute(new Uint8Array(E), 4)); g.setIndex(new T.BufferAttribute(new Uint16Array(I), 1)); g.boundingSphere = new T.Sphere(new T.Vector3(), 1e6); return g
}
const kasten = (a, b, c) => new T.BoxGeometry(a, b, c), rohr = (r, l, n = 8) => new T.CylinderGeometry(r, r, l, n);
// Stab zwischen zwei Punkten
const stab = (a, b, r, f, lay, art) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), l = d.length(), e = new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize())), m = A.add(B).multiplyScalar(.5); return [rohr(r, l), f, lay, art, m.toArray(), [e.x, e.y, e.z]] };
function klinge() { const p = [], n = [], u = [], ix = [], S = 9; for (const s of [1, -1]) { const o = p.length / 3; for (let i = 0; i <= S; i++) { const t = i / S, a = t * 1.15, x = Math.sin(a) * .82, z = -(1 - Math.cos(a)) * .62, w = .085 * (1 - t * t * .93); for (const k of [0, 1]) { p.push(x, (k ? 0 : .012) + s * .004, z - (k ? w : 0)); n.push(0, s, 0); u.push(t, k) } } for (let i = 0; i < S; i++) { const a = o + i * 2; s > 0 ? ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3) : ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2) } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(ix); return g }
export function geraetPools(V, R) {
  if (!G.sense) {
    const holz = '#9a7446', eisen = '#aab0b4', rot = '#b3261e', gummi = '#1b1c1e';
    G.sense = baue([stab([.12, 1.22, .1], [-.18, .07, 1.2], .017, holz, 1, 0), stab([.05, 1.0, .29], [.17, 1.04, .33], .013, holz, 1, 0), stab([-.03, .72, .57], [-.2, .8, .53], .013, holz, 1, 0), [klinge(), eisen, 0, 7, [-.2, .055, 1.22], [0, 0, 0]]]);
    const rad = (x, z, r) => [rohr(r, .05, 14), gummi, 0, 0, [x, r, z], [0, 0, Math.PI / 2]], nabe = (x, z, r) => [rohr(r * .5, .056, 10), '#c9ccd0', 0, 7, [x, r, z], [0, 0, Math.PI / 2]];
    G.maeher = baue([[kasten(.5, .12, .56), rot, 0, 0, [0, .19, .95]], [kasten(.42, .05, .46), '#8d1c16', 0, 0, [0, .27, .95]], [rohr(.13, .13, 14), '#2a2c30', 0, 0, [0, .36, 1.0]], [rohr(.09, .04, 14), '#c9ccd0', 0, 7, [0, .44, 1.0]], [kasten(.08, .06, .1), '#2a2c30', 0, 0, [.15, .33, 1.08]], [kasten(.36, .24, .3), '#3a3d40', 13, 0, [0, .3, .56]], ...[-1, 1].flatMap(s => [rad(s * .27, .74, .1), rad(s * .27, 1.18, .08), nabe(s * .272, .74, .1), nabe(s * .272, 1.18, .08), stab([s * .2, .24, .76], [s * .2, .95, .3], .012, '#2a2c30', 0, 0)]), stab([-.2, .95, .3], [.2, .95, .3], .016, gummi, 0, 0)])
  }
  V.bp.sense = new Pool(R, 'sense', 24); V.bp.maeher = new Pool(R, 'maeher', 24)
}
export function geraete(V) {
  const s = V.sim, w = s.w, A = V.bp.sense, B = V.bp.maeher; V.ger = []; for (const p of s.people) if (p.vis && !p.inside && (p.tool === 'sense' || p.tool === 'maeher') && V.C.d < 95) V.ger.push(p)
}
// Wird nach dem Zurücksetzen aller Behälter aufgerufen
export function geraetZeichnen(V) {
  const w = V.sim.w; for (const p of V.ger || []) { const Q = V.bp[p.tool], mit = p.anim === p.tool, k = p.tool === 'sense' ? (mit ? senseW(p.at) : 0) : 0, y = w.hy(p.sx, p.sz), i = Q.put(p.sx, y + (p.tool === 'sense' && !mit ? .1 : 0), p.sz, p.sr + k * .95, 1, p.tool === 'maeher' ? { rx: Math.atan2(y - w.hy(p.sx + Math.sin(p.sr), p.sz + Math.cos(p.sr)), 1) } : undefined); if (i >= 0) { Q.attr(i, 'iA', 1, 1, 1, 1); Q.attr(i, 'iB', 1, 1, 1, 0); Q.attr(i, 'iC', 1, 1, 1, 0) } }
}
