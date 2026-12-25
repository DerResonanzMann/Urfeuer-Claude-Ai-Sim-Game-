// Niemand steht in einem anderen: Sichtbare Menschen halten Schulterbreite Abstand und gehen aneinander vorbei.
// Der Versatz (ax, az) gilt nur für das Bild. So bleibt jede Aufgabe der Simulation unberührt
const FEST = new Set('sit eatsit bench eatbench sleep sack dead fall sturz umarmen geben dance schunkeln bahre schultern seilziehen seilhalten stemmen heben ablassen verbinden climb wall dach haengen fahrer schwimmen kraulen wasser hieb seit stich stoss block parade ausw schieben verletzt seildrehen seilhuepfen lanze galopp binden schaukeln climb'.split(' '));
export function abstand(V, dt) {
  const S = V.sim, W = S.w, C = V.C, L = V.abL || (V.abL = []), Z = V.abZ || (V.abZ = new Map()); L.length = 0; Z.clear(); if (C.d > 95) return; const R = 30 + C.d * 1.3, H = C.d < 46 ? V.hin : null, ab = Math.exp(-dt * .9), T = V.abT = (V.abT || 0) + 1;
  for (const p of S.people) {
    if (!p.vis || p.inside || p.car || p.bus || p.wagon || p.hid || p.flo || p.up || p.state === 'gone' || p.state === 'carried' || p.sx === undefined || Math.abs(p.x - C.x) > R || Math.abs(p.z - C.z) > R) { if (p.ax) p.ax = p.az = 0; continue }
    const kid = p.age < 14 ? .3 + p.age * .012 : .5, f = p.me || p.mount || p.dn && p.da || p.szn || FEST.has(p.anim) ? 0 : p.mv > 0 || p.anim === 'walk' || p.anim === 'run' ? 1 : .7; if (p.ax) { p.ax *= f ? ab : Math.exp(-dt * 4); p.az *= f ? ab : Math.exp(-dt * 4) } else { p.ax = 0; p.az = 0 }
    const q = { p, x: p.x + p.ax, z: p.z + p.az, r: p.mount ? .75 : kid * .56, f, x0: 0, z0: 0 }; q.x0 = q.x; q.z0 = q.z; L.push(q); if (p.cart) { const s = Math.sin(p.rot), c = Math.cos(p.rot); L.push({ p, x: p.x + s * 1.75, z: p.z + c * 1.75, r: .62, f: 0, k: 1 }) }
  }
  if (L.length < 2) return; for (const q of L) { const k = Math.floor(q.z / 1.5) * 8192 + Math.floor(q.x / 1.5); const A = Z.get(k); if (A) A.push(q); else Z.set(k, [q]) }
  for (let n = 0; n < 3; n++) for (const a of L) { if (!a.f) continue; const i = Math.floor(a.x / 1.5), j = Math.floor(a.z / 1.5); for (let v = -1; v <= 1; v++) for (let u = -1; u <= 1; u++) { const A = Z.get((j + v) * 8192 + i + u); if (A) for (const b of A) {
    if (b.p === a.p || b.f && b.p.id < a.p.id) continue; let dx = a.x - b.x, dz = a.z - b.z, d = Math.hypot(dx, dz); const D = a.r + b.r; if (d >= D) continue; if (d < .03) { const w = a.p.id * 2.4; dx = Math.cos(w); dz = Math.sin(w); d = 1 } else if (a.f === 1) { // Beim Gehen rechts vorbei, nicht rückwärts geschoben
      const s = Math.sin(a.p.rot), c = Math.cos(a.p.rot), vor = -(dx * s + dz * c) / d; if (vor > .5) { dx += -c * d * .9; dz += s * d * .9; d = Math.hypot(dx, dz) } }
    const e = D - Math.hypot(a.x - b.x, a.z - b.z), m = Math.min(.12, e * .6), g = b.f ? a.f / (a.f + b.f) : 1; a.x += dx / d * m * g; a.z += dz / d * m * g; if (b.f) { b.x -= dx / d * m * (1 - g); b.z -= dz / d * m * (1 - g) } } } }
  for (const q of L) { if (!q.f || q.k) continue; const p = q.p; let x = q.x - p.x, z = q.z - p.z; const l = Math.hypot(x, z), M = q.f === 1 ? 1.4 : 3.2; if (l > M) { x *= M / l; z *= M / l } if ((q.x !== q.x0 || q.z !== q.z0) && (!W.walk(p.x + x, p.z + z) || H && (p.id + T) % 3 === 0 && H.stoss(p.x + x, p.z + z, .17, p) && !H.stoss(p.x, p.z, .17, p))) { p.ax *= .8; p.az *= .8; continue } p.ax = x; p.az = z }
}
