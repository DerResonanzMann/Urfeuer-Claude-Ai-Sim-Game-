// Gelände formen: Bauland einebnen, Brückenrampen, Kanal vom See zur Stadt
import { clamp, lerp, smooth, dist, HALF, SIZE } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
const TAU = Math.PI * 2;
export function extendTerra(Sim) {
  Object.assign(Sim.prototype, {
    // Zielhöhe im Ort: um die Mitte herum fast eben, nach außen sanft ansteigend
    baseY(v) { if (v.y0 === undefined) { const W = this.w, L = []; for (let i = 0; i < 24; i++) { const a = i / 24 * TAU, R = 4 + (i % 4) * 7, h = W.h(v.x + Math.cos(a) * R, v.z + Math.sin(a) * R); if (h > .6) L.push(h) } L.sort((a, b) => a - b); v.y0 = clamp(L[L.length >> 1] ?? 1, .95, 7) } return v.y0 },
    townH(v, x, z) { const h = this.w.h(x, z), d = Math.hypot(x - v.x, z - v.z); if (h < .55 || d > 105) return h; const y = this.baseY(v), lim = .28 + d * .032, t = clamp(h, Math.max(.8, y - lim), y + lim); return lerp(t, h, smooth(78, 105, d)) },
    levelTown(v, R) { this.w.grade(v.x, v.z, R, (x, z) => this.townH(v, x, z), 1); v.eok = null; this.emit('lvl', { x: v.x, z: v.z, R: R + 4 }) },
    // Bewohner tragen Hügel im Ort ab und füllen Mulden auf
    levelWork(p, v) {
      if (v.age < 1 || this.t < (v.lvT || 0)) return false; const W = this.w, T = this.townR(v) + 5; let b = null, bd = .4; for (let i = 0; i < 26; i++) { const a = this.rnd(TAU), q = Math.sqrt(this.r()) * T, x = v.x + Math.cos(a) * q, z = v.z + Math.sin(a) * q; if (!W.walk(x, z) || W.soil[W.idx(x, z)] || W.h(x, z) < .6) continue; const e = Math.abs(W.h(x, z) - this.townH(v, x, z)); if (e > bd) { bd = e; b = { x, z } } } if (!b) { v.lvT = this.t + 45; return false }
      const up = W.h(b.x, b.z) < this.townH(v, b.x, b.z); this.go(p, b.x, b.z, 0, .6); for (let i = 0; i < 3; i++) this.act(p, up ? 'hoe' : 'pick', 3, { tool: up ? 'hoe' : 'pick', every: 1, on2: () => this.emit('dig', b), end: () => { W.grade(b.x, b.z, this.ka(v) >= 5 ? 9 : 6, (x, z) => this.townH(v, x, z), this.ka(v) >= 5 ? .75 : .5); this.emit('lvl', { x: b.x, z: b.z, R: 12 }); this.learn(p, 'bauen', .003) } }); p.why = up ? 'Füllt eine Mulde mit Erde auf' : 'Trägt einen Hügel ab, damit gebaut werden kann'; return true;
    },
    // ---------- Kanal
    planCanal(v) {
      if (v.age < 1 || v.can || this.t < (v.canT || 0)) return; v.canT = this.t + DAY; const s = this.nearest(this.w.shore, v, () => true, 260); if (!s || dist(s, v) < 36) return; const W = this.w, T = this.townR(v) + 12; let e = null, bs = 1e9; for (let i = 0; i < 28; i++) { const a = Math.atan2(s.z - v.z, s.x - v.x) + (i - 14) * .13, x = v.x + Math.cos(a) * T, z = v.z + Math.sin(a) * T; if (Math.abs(x) > HALF - 20 || Math.abs(z) > HALF - 20 || W.res[W.idx(x, z)] || W.block[W.idx(x, z)] || W.soil[W.idx(x, z)]) continue; const c = W.h(x, z) * 9 + Math.hypot(x - s.x, z - s.z) * .6; if (c < bs) { bs = c; e = { x, z } } } if (!e) return;
      const P = this.routeRoad({ x: s.fx, z: s.fz }, e, (q, h) => h < .1 ? .6 : h > 7.5 ? 0 : 1 + h * h * .22 + (W.soil[W.idx(q.x, q.z)] ? 40 : 0) + (W.block[W.idx(q.x, q.z)] ? 80 : 0) + (W.rd[W.idx(q.x, q.z)] > .4 ? 9 : 0) + (W.res[W.idx(q.x, q.z)] ? 6 : 0)); if (!P || P.length < 12 || P.length > 330) return; let i0 = 0; while (i0 < P.length - 6 && W.h(P[i0].x, P[i0].z) < -.35) i0++; v.can = { pts: P.slice(Math.max(0, i0 - 2)), n: 0 }; this.chron(v, `${v.name} hat kein Wasser in der Nähe und gräbt einen Kanal vom See, ${v.can.pts.length} Meter lang.`, 'tropfen', v);
    },
    digAt(q, end) { const W = this.w, R = end ? 4.2 : 1.5; W.grade(q.x, q.z, R, null, 1); for (const t of W.trees) if (t.st < 3 && Math.abs(t.x - q.x) < 5 && dist(t, q) < R + 2) { t.st = 4; this.emit('tree', { t }) } for (const o of W.bushes) if (!o.gone && Math.abs(o.x - q.x) < 5 && dist(o, q) < R + 2) { o.gone = true; this.emit('bush', { q: o }) } for (const o of W.rocks) if (o.n > 0 && Math.abs(o.x - q.x) < 5 && dist(o, q) < R + 2) { o.n = 0; this.emit('rock', { o }) } },
    canalWork(p, v) {
      const c = v.can; if (!c || c.n >= c.pts.length || v.crisis) return false; const i0 = Math.min(c.pts.length - 1, c.n + (c.w = ((c.w || 0) + 1) % 3) * 3), q = c.pts[i0], a = c.pts[Math.max(0, i0 - 1)], b = c.pts[Math.min(c.pts.length - 1, i0 + 1)], an = Math.atan2(b.x - a.x, b.z - a.z), W = this.w; let s = null; for (const e of [1, -1]) for (const o of [2.6, 3.8, 5.2]) { const x = q.x + Math.cos(an) * e * o, z = q.z - Math.sin(an) * e * o; if (!s && W.walk(x, z) && W.h(x, z) > .1) s = { x, z } } if (!s || !W.path(p.x, p.z, s.x, s.z, 60000)) { c.f = (c.f || 0) + 1; if (c.f > 25) { c.f = 0; this.digTo(v, c.n + 3) } return false }
      this.go(p, s.x, s.z, 0, .4); this.act(p, 'hoe', 7, { tool: 'hoe', every: 1, face: q, on2: () => this.emit('dig', q), end: () => { this.digTo(v, c.n + 1 + Math.round(this.work(p, 'bauen'))); this.learn(p, 'bauen', .006) } }); p.why = 'Gräbt am Kanal für frisches Wasser'; return true;
    },
    // Uferplätze am Kanal: dort holen die Bewohner Wasser
    canalShore() { const W = this.w; W.reshore(); for (const v of this.villages) if (v.can && v.can.done) { const P = v.can.pts; for (let i = 3; i < P.length; i += 4) { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], an = Math.atan2(b.x - a.x, b.z - a.z); for (const e of [1, -1]) for (let o = 1.5; o < 10; o += .7) { const x = P[i].x + Math.cos(an) * e * o, z = P[i].z - Math.sin(an) * e * o; if (W.h(x, z) > .08 && W.walk(x, z)) { W.shore.push({ x, z, fx: P[i].x, fz: P[i].z }); break } } } } },
    digTo(v, n) {
      const c = v.can, N = c.pts.length; for (; c.n < Math.min(n, N); c.n++) this.digAt(c.pts[c.n], c.n > N - 4); const q = c.pts[Math.min(N - 1, c.n)]; this.emit('lvl', { x: q.x, z: q.z, R: 14 }); if (c.n >= N && !c.done) { c.done = 1; this.canalShore(); for (const o of this.villages) for (const r of o.roads || []) r.dk = this.decks(r.pts); this.entflechte(); this.chron(v, `Der Kanal ist fertig. ${v.name} hat jetzt eigenes Wasser!`, 'tropfen', c.pts[N - 1]); for (const o of this.villages) for (const r of o.roads || []) { if (!r.pts.some(a => c.pts.some(b => Math.abs(a.x - b.x) < 2 && Math.abs(a.z - b.z) < 2))) continue; r.dk = this.decks(r.pts); for (const d of r.dk) for (let i = Math.max(0, d[0] - 9); i <= Math.min(r.pts.length - 1, d[1] + 9); i++) if (i < r.n) this.stampRoad(r, i); r.lvv = (r.lvv || 0) + 1; this.roadV = (this.roadV || 0) + 1 } for (const p of this.people) if (p.state === 'live' && !p.inside && !this.w.walk(p.x, p.z)) { p.x = v.x + 3; p.z = v.z + 3 } }
    }
  });
}
