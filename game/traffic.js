// Verkehrsregeln: Ampeln an Kreuzungen, Fußgänger warten bei Rot, Buslinie mit Haltestellen
import { clamp, dist } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
export const LP = 24; // Umlauf einer Ampel in Sekunden
export function extendTraffic(Sim) {
  const dp = Sim.prototype.drivePath; Object.assign(Sim.prototype, {
    LT: null,
    // Kreuzungen mit mindestens drei asphaltierten Armen bekommen Ampeln, der Kreisel in der Mitte nicht
    lightsUpd() {
      if (this.ltV === this.roadV && this.LT) return; this.ltV = this.roadV; const O = []; for (const v of this.villages) { if (v.dead || this.ka(v) < 5) continue; const N = new Map(); for (const r of v.roads || []) { if (!r.e || r.e === 'ring' || r.lv < 2 || r.n < r.pts.length) continue; const [i, j, d] = r.e.split(',').map(Number), P = r.pts, L = P.length - 1, put = (k, q, s) => { const o = N.get(k) || N.set(k, { x: q.x, z: q.z, A: [] }).get(k); o.A.push({ d, dx: s.x - q.x, dz: s.z - q.z }) }; put(i + ',' + j, P[0], P[Math.min(L, 5)]); put(d ? i + ',' + (j + 1) : (i + 1) + ',' + j, P[L], P[Math.max(0, L - 5)]) } for (const [k, o] of N) { if (k === '0,0' || o.A.length < 3) continue; for (const a of o.A) { const l = Math.hypot(a.dx, a.dz) || 1; a.dx /= l; a.dz /= l } O.push({ x: o.x, z: o.z, A: o.A, o: (Math.abs(o.x * 7 + o.z * 13) % LP), v: v.id }) } } this.LT = O.length ? O : null;
    },
    // 0 grün, 1 gelb, 2 rot, 3 rot-gelb für die Straßenrichtung d
    lamp(L, d) { const t = (this.t + L.o + (d ? LP / 2 : 0)) % LP; return t < 8.5 ? 0 : t < 10.2 ? 1 : t > LP - 1.2 ? 3 : 2 },
    lightAt(x, z, R) { let b = null, bd = R; for (const L of this.LT || []) { const d = Math.hypot(L.x - x, L.z - z); if (d < bd) { bd = d; b = L } } return b },
    axis(L, dx, dz) { let b = L.A[0], bs = -2; for (const a of L.A) { const s = Math.abs(a.dx * dx + a.dz * dz); if (s > bs) { bs = s; b = a } } return b.d },
    drivePath(ax, az, bx, bz, off) {
      const P = dp.call(this, ax, az, bx, bz, off); if (!P || !this.LT) return P; for (const L of this.LT) { let k = -1; for (let i = 1; i < P.length; i++) if (Math.hypot(P[i].x - L.x, P[i].z - L.z) < 5.2) { k = i; break } if (k < 1) continue; const a = P[k - 1], b = P[k], l = Math.hypot(b.x - a.x, b.z - a.z) || 1; b.L = L; b.d = this.axis(L, (b.x - a.x) / l, (b.z - a.z) / l) } return P;
    },
    // Fußgänger: vor dem Betreten der Fahrbahn an einer Ampelkreuzung auf Grün warten
    redWalk(p, n, dt) {
      const W = this.w; if (p.army || p.wagon || p.mount || W.ln[W.idx(p.x, p.z)] === 2) { p.rw = 0; return false } const dx = n.x - p.x, dz = n.z - p.z, l = Math.hypot(dx, dz) || 1, x = p.x + dx / l * 1.0, z = p.z + dz / l * 1.0; if (W.ln[W.idx(x, z)] !== 2) return false; const L = this.lightAt(p.x, p.z, 11); if (!L) return false; const d = this.axis(L, dx / l, dz / l), c = this.lamp(L, d), left = 8.5 - (this.t + L.o + (d ? LP / 2 : 0)) % LP; if (c === 0 && left > 2.2 || (p.rw || 0) > LP) { p.rw = 0; return false } p.rw = (p.rw || 0) + dt; p.anim = 'idle'; p.mv = 0; this.turn(p, Math.atan2(dx, dz), dt * 6); return true;
    },
    // ---------- Haltestellen und Linienbus
    stopSite(v) { const S = this.streets(v).filter(r => r.lv > 1 || this.ka(v) >= 5), H = v.b.filter(b => b.k === 'haltestelle'); let b = null, bs = -1e9; for (const r of S) for (let i = 10; i < r.pts.length - 10; i += 3) { const a = r.pts[i], q = r.pts[i + 1], an = Math.atan2(q.x - a.x, q.z - a.z); for (const s of [1, -1]) { const x = a.x + Math.cos(an) * s * 4.78, z = a.z - Math.sin(an) * s * 4.78, rot = Math.atan2(a.x - x, a.z - z); let m = 90; for (const h of H) m = Math.min(m, dist(h, { x, z })); if (m < 30 || m < bs) continue; if (!this.fits(x, z, 'haltestelle', rot, .15)) continue; bs = m - dist({ x, z }, v) * .15 + this.r() * 6; b = { x, z, rot } } } return b },
    stops(v) { return v.b.filter(b => b.k === 'haltestelle' && b.done) },
    busTo(c, h) { const g = this.door(h, 1.6), K = this.nearRoad(h, 12); if (!K) return null; const f = Math.sin(h.rot), e = Math.cos(h.rot), T = { x: K.x - f * 1.05, z: K.z - e * 1.05 }; const P = this.drivePath(c.x, c.z, K.x, K.z); if (!P) return null; const q = P[P.length - 1], a = P[Math.max(0, P.length - 3)], r = Math.atan2(q.x - a.x, q.z - a.z); return { P: P.slice(0, -1), T: { x: q.x, z: q.z, r } } },
    ghost(c) { return c.g || (c.g = { id: -c.id, x: c.x, z: c.z, rot: c.r, q: [], car: c.id, anim: 'idle', state: 'live', ghost: 1 }) },
    fleetTick(dt) {
      this.lightsUpd(); if (this.serviceTick) this.serviceTick(dt); for (const v of this.villages) {
        if (this.ka(v) < 5 || v.dead || !v.cars) continue; const S = this.stops(v); let B = v.cars.filter(c => c.ty === 6); const h = this.hour, on = h > 4.8 && h < 23.6 && v.strom !== false; if (S.length >= 2 && B.length < 1 + ((v.ad || 0) > 60) && !(v.busT > this.t)) { v.busT = this.t + 12; const K = this.kerb(S[0], 12); if (K && this.graph().X.length > 8) { v.cars.push({ id: this.uid++, ty: 6, x: K.x, z: K.z, r: K.r, c: 4, by: 0, t: this.t, i: B.length * (S.length >> 1), st: 0, w: 2 }) } }
        for (const c of B) {
          const G = this.ghost(c); if (S.length < 2) { c.at = 0; continue } if (c.st === 0) { c.at = 0; c.w -= dt; if (c.w > 0) continue; if (!on) { c.w = 5; continue } const O = this.busLine(v, S); c.i = ((c.i || 0) + 1) % O.length; const R = this.busTo(c, O[c.i]); if (!R) { c.w = 3; if ((c.f = (c.f || 0) + 1) > 12) { c.f = 0; const K = this.kerb(this.pick(S), 12); if (K) { c.x = G.x = K.x; c.z = G.z = K.z; c.r = G.rot = K.r } } continue } c.f = 0; c.to = O[c.i].id; G.q = [{ k: 'drive', c, P: R.P, T: R.T, i: 0, v: 0, w: 0, max: 7.2 }]; c.st = 1 }
          if (c.st === 1) { if (G.q.length) { this.drive(G, G.q[0], dt); c.x = G.x; c.z = G.z; c.r = G.rot } if (!G.q.length) { c.st = 2; c.w = 6; c.at = c.to; c.x = G.x; c.z = G.z } } else if (c.st === 2) { c.w -= dt; if (c.w <= 0) c.st = 0 }
        }
      }
    },
    // Haltestellen als Rundkurs: nach Winkel um die Mitte sortiert
    busLine(v, S) { return [...S].sort((a, b) => Math.atan2(a.z - v.z, a.x - v.x) - Math.atan2(b.z - v.z, b.x - v.x)) },
    tryBus(p, v, s) {
      if (!v || this.ka(v) < 5 || !v.cars || p.car || p.bus || p.army || p.wagon || p.mount || p.me || p.carry || p.cart || p.age < 8 || p.lv === 2 || s.run >= 1.3) return false; if (dist(p, s) < 58) return false; const B = v.cars.some(c => c.ty === 6), h = this.hour; if (!B || h < 5 || h > 23) return false; const S = this.stops(v), a = this.nearest(S, p, () => true, 30), b = this.nearest(S, s, () => true, 34); if (!a || !b || a === b) return false; s.nd = 1; const d = this.door(a, .9, this.rnd(-1.1, 1.1)); p.q.unshift({ k: 'go', x: d.x, z: d.z, run: 0, near: .3, nd: 1 }, { k: 'bus', a: a.id, b: b.id, v: v.id }); p.wy = p.why; return true;
    },
    rideBus(p, s, dt) {
      const v = this.villages.find(q => q.id === s.v), end = b => { p.bus = 0; p.q.shift(); if (b) { const d = this.door(b, .7, this.rnd(-1.2, 1.2)); p.x = d.x; p.z = d.z } p.why = p.wy || p.why; return true }; s.t = (s.t || 0) + dt; const A = this.byId.get(s.a), B = this.byId.get(s.b); if (!v || !A || !B) return end(); if (!p.bus) { p.anim = s.t > 6 && p.id % 3 === 0 ? 'phone' : 'idle'; p.mv = 0; this.turn(p, A.rot, dt * 6); if (!s.w) { s.w = 1; p.why = 'Wartet auf den Bus' } if (s.t > 70) return end(); const c = v.cars.find(c => c.ty === 6 && c.at === s.a && c.w > .8 && (c.n || 0) < 24); if (c && s.t > .6) { p.bus = c.id; c.n = (c.n || 0) + 1; s.t = 0; p.why = 'Fährt mit dem Bus'; this.emit('step', { x: p.x, z: p.z }) } return true } const c = v.cars.find(c => c.id === p.bus); if (!c) return end(A); p.x = c.x; p.z = c.z; p.rot = c.r; if (c.at === s.b || s.t > 200) { c.n = Math.max(0, (c.n || 1) - 1); return end(B) } return true;
    },
    offBus(p) { const v = this.V(p), c = v?.cars?.find(c => c.id === p.bus); p.bus = 0; if (!c) return; c.n = Math.max(0, (c.n || 1) - 1); const h = this.nearest(this.stops(v), p, () => true); if (h) { const d = this.door(h, .7); p.x = d.x; p.z = d.z } }
  });
}
