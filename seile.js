// Anzeige beim Aufrichten: Lage des Stamms und die Seile
import * as T from 'three';
import { smooth } from './world.js';
import { U } from './gfx.js';
import { RUCK } from './aufrichten.js';
export const LAGE = (o, y) => { const A = o.a; if (!A) return null; const S = Math.sin(A.r), C = Math.cos(A.r); return { x: o.x + S * A.d, y: y + A.y + (1 - A.w) * .16, z: o.z + C * A.d, r: A.r, rx: (1 - A.w) * Math.PI / 2 } };
const N = 96, E = new T.Euler(), Qn = new T.Quaternion(), V1 = new T.Vector3(), V2 = new T.Vector3(), M = new T.Matrix4(), UP = new T.Vector3(0, 1, 0);
export class Seile {
  constructor(R) { const g = new T.CylinderGeometry(1, 1, 1, 5, 1, true), m = new T.MeshStandardMaterial({ color: 0xb39a6c, roughness: .95 }); m.onBeforeCompile = s => Object.assign(s.uniforms, U); this.m = new T.InstancedMesh(g, m, N); this.m.frustumCulled = false; this.m.castShadow = true; this.m.count = 0; this.m.layers.set(1); this.n = 0; R.add(this.m) }
  strecke(a, b, r) { if (this.n >= N) return; V1.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]); const l = V1.length(); if (l < .01) return; Qn.setFromUnitVectors(UP, V1.divideScalar(l)); M.compose(V2.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2), Qn, V1.set(r, l * 1.02, r)); this.m.setMatrixAt(this.n++, M) }
  seil(a, b, tief, r = .021) { let p = a; for (let i = 1; i <= 6; i++) { const f = i / 6, q = [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - tief * 4 * f * (1 - f), a[2] + (b[2] - a[2]) * f]; this.strecke(p, q, r); p = q } }
  ende() { this.m.count = this.n; this.m.visible = this.n > 0; if (this.n) this.m.instanceMatrix.needsUpdate = true; this.n = 0 }
}
export function seilBild(V) {
  const s = V.sim, w = s.w, S = V.seile; if (V.C.d < 110) for (const v of s.villages) for (const o of [v.fb, v.fm?.d]) {
    const A = o?.a; if (!A || A.ph !== 'ziehen' && A.ph !== 'fest' && A.ph !== 'binden') continue; const y = w.h(o.x, o.z); if (!V.seenB(o.x, y + 2, o.z)) continue; const win = (1 - A.w) * Math.PI / 2, h = A.H * .74, L = LAGE(o, y), an = [L.x + Math.sin(A.r) * Math.sin(win) * h, L.y + Math.cos(win) * h, L.z + Math.cos(A.r) * Math.sin(win) * h], f = A.t / RUCK % 1, straff = A.ph === 'ziehen' ? smooth(.1, .3, f) * (1 - smooth(.62, .9, f)) : A.ph === 'fest' ? .8 : 0;
    A.cr.forEach((id, i) => { const p = id && s.byId.get(id); if (!p || !p.vis || i === 0 || (i === 3 || i === 4) && p.anim !== 'seilziehen' && p.anim !== 'seilhalten') return; const px = p.sx ?? p.x, pz = p.sz ?? p.z, r = p.sr ?? p.rot, gy = w.h(px, pz), fest = p.anim === 'seilziehen' || p.anim === 'seilhalten', hand = [px + Math.sin(r) * .42, gy + (fest ? 1.02 : .3), pz + Math.cos(r) * .42]; S.seil(an, hand, .12 + (1 - straff) * .55); const hi = [px - Math.sin(r) * .55 + Math.cos(r) * .25, gy + .03, pz - Math.cos(r) * .55 - Math.sin(r) * .25]; if (fest) { S.strecke(hand, [px + Math.cos(r) * .22, gy + .8, pz - Math.sin(r) * .22], .021); S.strecke([px + Math.cos(r) * .22, gy + .8, pz - Math.sin(r) * .22], hi, .021) } })
  } S.ende()
}
