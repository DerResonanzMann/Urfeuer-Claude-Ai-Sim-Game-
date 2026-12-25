// Festbaum und Maibaum kommen als Ganzes: ein Trupp trägt den Stamm her, legt ihn ab, bindet Seile fest und zieht ihn gemeinsam hoch
import { clamp, dist, smooth } from './world.js';
export const HOCH = o => (o.m === 'maibaum' ? 5.4 : 5.2) * (o.gr || 1);
export const RUCK = 2.2, ZUEGE = 8, ZIEH = RUCK * ZUEGE;
// Fortschritt beim Ziehen: jeder Ruck bringt ein Stück, dazwischen wird nachgefasst
export const zug = t => { const u = clamp(t / ZIEH, 0, 1) * ZUEGE, n = Math.floor(u), f = u - n; return Math.min(1, (n + smooth(.12, .62, f)) / ZUEGE) };
export function extendAufrichten(Sim) {
  const P = Sim.prototype, tick = P.tick, laden = Sim.load;
  Object.assign(P, {
    // o: { x, z, g, m? }; ab = 1 legt ihn wieder um und trägt ihn weg
    richtStart(p, v, o, was, ab) {
      if (o.a) return false; const L = this.people.filter(q => q !== p && this.freiFuer(q, v, 1) && dist(q, o) < 75).sort((a, b) => dist(a, o) - dist(b, o)).slice(0, 5), K = [p, ...L]; if (K.length < 3) return false;
      // Freie Bahn für den liegenden Stamm und auf der Gegenseite für die Seilmannschaft
      const W = this.w, H = HOCH(o); let r = 0, bs = -1e9; for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, S = Math.sin(a), C = Math.cos(a); let s = 0; for (let d = 1; d <= H + 8; d += .8) if (W.walk(o.x + S * d, o.z + C * d)) s += d < H + 1 ? 3 : 1; else if (d < H) s -= 6; for (let d = 1; d < H + 2.4; d += .8) if (W.walk(o.x - S * d, o.z - C * d)) s += 2; else s -= 3; if (s > bs) { bs = s; r = a } }
      let weg = 0; for (let d = .5; d <= 13; d += .5) { if (!W.walk(o.x + Math.sin(r) * (d + H * .5), o.z + Math.cos(r) * (d + H * .5)) || Math.abs(W.h(o.x + Math.sin(r) * d, o.z + Math.cos(r) * d) - W.h(o.x, o.z)) > 2) break; weg = d }
      const A = o.a = { ph: 'sammeln', t: 0, r, d: ab ? 0 : weg, D: weg, w: ab ? 1 : 0, y: ab ? 0 : .85, ab: ab ? 1 : 0, cr: K.map(q => q.id), da: 0, lt: this.t, H }; o.g = 1;
      K.forEach((q, i) => { this.abort(q); if (q.carry) { this.add(v, q.carry.k, q.carry.n || 1); q.carry = null } q.wnA = this.t + 150; const frei = () => { q.wnA = 0; const k = A.cr.indexOf(q.id); if (k >= 0) A.cr[k] = 0 }, s = ab ? this.richtPlatz(o, A, i, 'ziehen') : this.richtPlatz(o, A, i, 'tragen'); this.go(q, s.x, s.z, 1.15, .35, { free: frei, fail: frei, nd: 1 }); let ln = 0;
        this.act(q, 'idle', 400, { free: frei, start: () => { A.da++; ln = 0 }, tick: dt => { if (o.a !== A || this.t - A.lt > 4) { if (q.q[0]) q.q[0].dur = 0; return } this.richtMann(o, A, i, q, dt) }, end: () => { frei(); q.fun = Math.min(100, q.fun + 12); q.mood = Math.min(100, q.mood + 4) } }); q.why = ab ? `Legt ${was} um` : `Stellt ${was} auf` }); A.n = K.length; return true
    },
    // Wo der i-te Helfer in welcher Phase steht
    richtPlatz(o, A, i, ph) {
      const S = Math.sin(A.r), C = Math.cos(A.r), at = (l, q, rot) => ({ x: o.x + S * l + C * q, z: o.z + C * l - S * q, r: rot }), G = A.r + Math.PI, H = A.H;
      if (ph === 'tragen') return at(A.d + .55 + i * (H - 1.6) / Math.max(1, A.cr.length - 1), i % 2 ? .3 : -.3, G);
      // 0 hält den Fuß, 1 und 2 (und 5) ziehen am Seil, 3 und 4 drücken den Stamm von unten hoch und halten ihn dann mit Seitenseilen
      const zurueck = A.w * .9; if (i === 0) return at(-.62, 0, A.r); if (i === 1 || i === 2 || i === 5) return at(-(i === 5 ? 6.1 : 5) - zurueck, i === 1 ? .55 : i === 2 ? -.55 : 0, A.r);
      const q = i === 3 ? 1 : -1, win = A.w * Math.PI / 2, l = Math.min(H * .72, 1.75 / Math.max(.12, Math.tan(win))), u = smooth(.55, .75, A.w); return at(Math.max(.9, l) * (1 - u) + .4 * u, q * (.32 + 3.6 * u), u > .5 ? A.r + q * -Math.PI / 2 : G + 0)
    },
    richtMann(o, A, i, p, dt) {
      const ph = A.ph === 'sammeln' ? A.ab ? 'ziehen' : 'tragen' : A.ph === 'tragen' || A.ph === 'ablegen' ? 'tragen' : 'ziehen', z = this.richtPlatz(o, A, i, ph), dx = z.x - p.x, dz = z.z - p.z, d = Math.hypot(dx, dz), v = A.ph === 'tragen' ? 1.5 : 1.25, m = Math.min(d, v * dt); if (d > .001) { p.x += dx / d * m; p.z += dz / d * m } const lauf = d > .25 || A.ph === 'tragen'; p.sei = 0;
      if (d > .3 && A.ph !== 'tragen') { this.turn(p, Math.atan2(dx, dz), dt * 8); p.anim = 'walk'; p.mv = v; return } this.turn(p, z.r, dt * 8); p.at = A.t;
      if (A.ph === 'tragen') { p.anim = 'schultern'; p.mv = .8 } else if (A.ph === 'ablegen') p.anim = 'gather'; else if (A.ph === 'binden') p.anim = i < 3 || i === 5 ? 'pave' : 'idle'; else if (A.ph === 'ziehen') { p.anim = i === 0 ? 'stemmen' : i === 3 || i === 4 ? A.w < .62 ? 'hochdruecken' : 'seilziehen' : 'seilziehen' } else if (A.ph === 'fest') p.anim = i === 0 || i === 3 ? 'pave' : 'seilhalten'; else p.anim = 'idle';
      if (lauf && this.t % 1 < dt) this.w.tread(p.x, p.z, .012)
    },
    richtTakt(v, o, dt) {
      const A = o.a, S = { t: this.t }; A.lt = this.t; A.t += dt; const da = A.cr.filter(i => i).length, neu = p => { A.ph = p; A.t = 0 };
      if (A.ph === 'sammeln') { if (A.da >= Math.min(3, A.n) && (A.da >= da || A.t > 22) || A.t > 60) neu(A.ab ? 'ziehen' : 'tragen'); return }
      if (!da) { this.richtFertig(v, o); return }
      if (A.ph === 'tragen') { A.d += (A.ab ? 1 : -1) * .8 * dt; A.y = .85 + Math.sin(this.t * 5) * .02; if (A.ab ? A.d >= A.D : A.d <= 0) { A.d = clamp(A.d, 0, A.D); if (A.ab) this.richtFertig(v, o); else neu('ablegen') } }
      else if (A.ph === 'ablegen') { A.y = .85 * (A.ab ? smooth(0, 1.6, A.t) : 1 - smooth(0, 1.6, A.t)); if (A.t > 1.8) { neu(A.ab ? 'tragen' : 'binden') } }
      else if (A.ph === 'binden') { if (A.t > 8) { neu('ziehen'); this.emit('rufe', o) } }
      else if (A.ph === 'ziehen') { const w = zug(A.t); A.w = A.ab ? 1 - w : w; const n = Math.floor(A.t / RUCK); if (n !== A.k) { A.k = n; this.emit('rustle', o) } if (A.t >= ZIEH) { A.w = A.ab ? 0 : 1; neu(A.ab ? 'ablegen' : 'fest') } }
      else if (A.ph === 'fest') { const n = Math.floor(A.t / .8); if (n !== A.k) { A.k = n; this.emit('tamp', o) } if (A.t > 4.8) this.richtFertig(v, o) }
    },
    richtFertig(v, o) {
      const A = o.a; if (!A) return; delete o.a; if (A.ab) { o.g = 0; return } o.g = 1; for (const i of A.cr) { const p = i && this.byId.get(i); if (p && p.state === 'live' && p.q[0]?.dur === 400) { p.q[0].dur = 0; this.act(p, 'cheer', 2.2, { face: o }) } }
      if (o === v.fb) { this.chron(v, `Der Festbaum in ${v.name} steht und leuchtet.`, 'stern', o); this.emit('lamp', o) } else this.chron(v, `Der Maibaum in ${v.name} steht.`, 'stern', o)
    },
    tick(dt) { tick.call(this, dt); for (const v of this.villages) { if (v.dead) continue; if (v.fb?.a) this.richtTakt(v, v.fb, dt); if (v.fm?.d?.a) this.richtTakt(v, v.fm.d, dt) } }
  });
  // Ein gespeicherter halber Aufbau steht nach dem Laden fertig da
  Sim.load = d => { const s = laden.call(Sim, d); for (const v of s.villages) for (const o of [v.fb, v.fm?.d]) if (o) { if (o.a) { o.g = o.a.ab ? 0 : 1; delete o.a } else if (o === v.fb && o.g > 0 && o.g < 1) o.g = 0 } return s }
}
