// Essen und Wasser kommen nicht mehr von selbst ins Haus: Obststände am Straßenrand werden vom Lager beliefert, Familien holen Vorrat nach Hause,
// und wo mehrere etwas wollen, stellen sie sich in eine Schlange
import { BD } from './data.js';
import { DAY } from './time.js';
import { dist, clamp } from './world.js';
Object.assign(BD.obststand, { age: 1, cost: { holz: 6 }, stand: 1, m: ['obststand'] });
const VOLL = 24, HAUS = 9;
export function extendVersorgung(Sim) {
  const P = Sim.prototype, { drink, villageTick, addVillage } = P, laden = Sim.load; Object.assign(P, {
    staende(v) { return v.b.filter(b => b.k === 'obststand' && b.done && !(b.fire > 0)) },
    // ---------- Schlange: Jeder bekommt einen Platz hinter dem Vordermann und rückt auf. dran() läuft, wenn man vorn bedient ist
    schlange(p, key, pos, dran, o = {}) {
      const M = this.wsl || (this.wsl = new Map()); let st = 0, ok = 0; const raus = () => { const L = M.get(key), i = L ? L.indexOf(p.id) : -1; if (i >= 0) L.splice(i, 1); if (p.slK === key) p.slK = 0 };
      this.act(p, 'idle', o.max || 90, {
        free: () => { raus(); o.free?.() }, start: () => { p.slK = key; let L = M.get(key); if (!L) M.set(key, L = []); if (!L.includes(p.id)) L.push(p.id) },
        tick: dt => { const L = M.get(key); for (let i = L.length - 1; i >= 0; i--) { const q = this.byId.get(L[i]); if (!q || q.state !== 'live' || q.slK !== key || !q.q[0]?.slk) L.splice(i, 1) } let i = L.indexOf(p.id); if (i < 0) { L.push(p.id); i = L.length - 1 } const da = this.schreite(p, pos(i), dt, 1.3, i === 0 && st > 0 ? 'pickup' : 'idle'); if (i === 0 && da) { st += dt; if (st > (o.dauer || .45)) { ok = 1; p.q[0].t = p.q[0].dur } } else if (i > 0 && da && !(p.say?.t > this.t) && this.r() < dt * .012) p.say = { x: this.pick(['Geht es vorn bald weiter?', 'Ganz schön was los heute.', 'Ich warte schon eine Weile.', 'Immer mit der Ruhe.']), t: this.t + 3 } },
        end: () => { raus(); if (ok) dran(); else { o.free?.(); this.abort(p) } }
      }); p.q[p.q.length - 1].slk = 1
    },
    reihe(b, out, quer) { const d = this.door(b, out), S = Math.sin(b.rot), C = Math.cos(b.rot), r = b.rot + Math.PI; return quer ? i => ({ x: d.x + C * i * .8, z: d.z - S * i * .8, r }) : i => ({ x: d.x + S * (i % 12) * .8 + C * (i / 12 | 0) * .9, z: d.z + C * (i % 12) * .8 - S * (i / 12 | 0) * .9, r }) },
    lagerReihe(v, j = 0) { const s = this.storeB(v), u = (j - 1) * 1.7; if (s) { const d = this.door(s, 1.1, u), S = Math.sin(s.rot), C = Math.cos(s.rot), r = s.rot + Math.PI; return i => ({ x: d.x + S * i * .78 + C * (j - 1) * i * .2, z: d.z + C * i * .78 - S * (j - 1) * i * .2, r }) } const q = this.lagerPlatz(v), a = j * 2.1; return i => ({ x: q.x + Math.cos(a) * (1.2 + i * .78), z: q.z + Math.sin(a) * (1.2 + i * .78), r: a + Math.PI * 1.5 - Math.PI }) },
    lagerKey(v) { let b = 0, bn = 1e9; for (let j = 0; j < 3; j++) { const n = this.wsl?.get('L' + v.id + '_' + j)?.length || 0; if (n < bn) { bn = n; b = j } } return b },
    // ---------- Obststand
    standFuer(p, v, n = 1) { let b = null, bd = 95; for (const s of this.staende(v)) { const d = dist(s, p); if (d < bd && (s.wa?.essen || 0) - (s.rs || 0) >= n) { bd = d; b = s } } return b },
    kaufen(p, v, b, n) { const m = Math.min(n, Math.floor(b.wa?.essen || 0)); if (m < 1) return 0; b.wa.essen -= m; const x = Math.min(p.geld || 0, (this.preisv ? this.preisv(v, 'essen') : .4) * m); if (x > 0) { p.geld -= x; v.store.geld = (v.store.geld || 0) + x; this.emit('coin', { x: p.x, z: p.z }) } return m },
    amStand(p, v, b, n, dann, why) { b.rs = (b.rs || 0) + n; let frei = 1; const los = () => { if (frei) { frei = 0; b.rs = Math.max(0, (b.rs || 0) - n) } }, h = this.door(b, 1.5, this.rnd(.5, 2.5)); this.go(p, h.x, h.z, 0, .8, { free: los, fail: los }); this.schlange(p, 's' + b.id, this.reihe(b, 1, 1), () => { los(); const m = this.kaufen(p, v, b, n); if (!m) { this.abort(p); return } dann(m) }, { free: los }); p.why = why },
    standEssen(p, v) { const b = this.standFuer(p, v); if (!b) return false; this.amStand(p, v, b, 1, () => { const a = this.door(b, this.rnd(2.2, 3.8), this.rnd(-3.5, 3.5)); if (this.w.walk(a.x, a.z)) this.go(p, a.x, a.z, 0, .3); this.act(p, 'eat', 2.8, { end: () => this.fed(p, v) }) }, 'Kauft sich etwas am Obststand'); return true },
    // Jemand trägt Essen vom Lager zum Stand
    standLiefern(p, v, b) { const q = this.storeP(v), n0 = Math.min(VOLL - Math.floor(b.wa?.essen || 0), this.carryN(p, 'essen') * 2 + 6) | 0, ab = () => { b.unt = 0 }; this.abort(p); this.go(p, q.x, q.z, 0, .5, { free: ab, fail: ab }); this.act(p, 'pickup', 1.2, { free: ab, end: () => { let m = 0; while (m < n0 && this.essenFrei(v) >= 1 && this.bite1(p, v)) m++; if (!m) { ab(); this.abort(p); return } p.carry = { k: 'essen', n: m, site: 1 } } }); const d = this.door(b, .8, this.rnd(-.8, .8)); this.go(p, d.x, d.z, 0, .5, { free: ab, fail: ab }); this.act(p, 'drop', 1.3, { face: b, free: ab, end: () => { const W = b.wa || (b.wa = {}); if (p.carry?.k === 'essen') { W.essen = (W.essen || 0) + p.carry.n; p.carry = null } b.unt = 0; this.emit('drop', d) } }); p.why = 'Bringt Essen vom Lager zum Obststand' },
    standPlatz(v) { const L = v.b.filter(b => b.k === 'obststand'), s = this.storeB(v); let best = null, bs = -1; for (let i = 0; i < 10; i++) { const q = this.roadSide(v, BD.obststand.d / 2 + 1.25, 0, 'obststand'); if (!q) continue; let m = s ? dist(s, q) * .8 : 60; for (const b of L) m = Math.min(m, dist(b, q)); m = Math.min(m, 70) - dist(q, v) * .08; if (m > bs) { bs = m; best = q } } return bs > 9 || !L.length ? best : null },
    standZiel(v, n) { return v.age >= 1 && n >= 14 ? clamp(Math.ceil(n / 28), 1, 18) : 0 },
    // ---------- Vorrat im Haus
    hausEssen(p, v, b) { const d = this.door(b, .4); this.go(p, d.x, d.z); this.act(p, 'idle', this.rnd(9, 15), { start: () => { p.inside = b.id; if (p.carry?.haus) { if (p.carry.k === 'essen') b.vr = Math.min(HAUS + 4, (b.vr || 0) + p.carry.n); p.carry = null } }, end: () => { if ((b.vr || 0) >= 1) { b.vr--; this.fed(p, v); if (p.hunger > 34 && b.vr >= 1) { b.vr--; this.fed(p, v) } } if ((b.vw || 0) >= 1 && p.thirst > 30) { b.vw--; p.thirst = 0 } this.leave(p) } }) },
    // Vorrat fürs Haus holen: am Stand kaufen oder im Lager abholen, nach Hause tragen
    einkauf(p, v, b) {
      const n = Math.min(HAUS - Math.floor(b.vr || 0), this.carryN(p, 'essen') + 1, 6) | 0, s = this.standFuer(p, v, Math.min(3, n)); if (n < 2) return false; const heim = m => { p.carry = { k: 'essen', n: m, haus: 1 }; b.hoT = this.t + 20; this.hausEssen(p, v, b); p.why = 'Trägt Essen nach Hause' };
      if (s) { b.hoT = this.t + 120; this.amStand(p, v, s, Math.min(n, Math.floor(s.wa.essen - (s.rs || 0))), heim, 'Kauft am Obststand fürs Haus ein'); return true }
      if (this.essenFrei(v) < 3) return false; b.hoT = this.t + 120; this.essenMerken(p, v); const j = this.lagerKey(v), R = this.lagerReihe(v, j), q = R(2 + (this.r() * 3 | 0)); this.go(p, q.x, q.z, 0, .8, { free: () => { p.esZ = 0 } }); this.schlange(p, 'L' + v.id + '_' + j, R, () => { let m = 0; while (m < n && (m < 1 || this.essenFrei(v) >= 1) && this.bite1(p, v)) m++; if (!m) { this.abort(p); return } heim(m) }, { free: () => { p.esZ = 0 } }); p.why = 'Holt Essen aus dem Lager fürs Haus'; return true
    },
    eatHome(p, v) {
      if (!p.obd && (p.geld || 0) > 7 && this.r() < .3 && this.z_laden?.(p, v, 'kraemer')) return true; const b = this.homeB(p);
      if (b && (b.vr || 0) >= 1) { this.hausEssen(p, v, b); p.why = 'Isst zu Hause'; return true } if (b && p.age >= 14 && !(b.hoT > this.t) && !p.me && this.einkauf(p, v, b)) return true; if (this.standEssen(p, v)) return true;
      if (this.essenFrei(v) < 1) return false; this.essenMerken(p, v); const j = this.lagerKey(v), R = this.lagerReihe(v, j), q = R(2 + (this.r() * 3 | 0)), ab = () => { p.esZ = 0 }; this.go(p, q.x, q.z, 0, .8, { free: ab }); this.schlange(p, 'L' + v.id + '_' + j, R, () => { if (!this.bite1(p, v)) { this.abort(p); return } let s = null; const z = R(0); if (this.weather.rain < .4 && dist(p, v) < 40) s = this.fireSeat(p, v) || this.free1(p, this.benches(v).filter(o => dist(o, p) < 30)); if (s) this.go(p, s.x, s.z, 0, .12); else { const a = this.rnd(6.28), r = this.rnd(3, 6), x = z.x + Math.cos(a) * r, y = z.z + Math.sin(a) * r; if (this.w.walk(x, y)) this.go(p, x, y, 0, .3) } this.act(p, s ? s.bn ? 'eatbench' : 'eatsit' : 'eat', 2.8, { face: s ? this.faceOf(s, v) : null, end: () => this.fed(p, v) }) }, { free: ab }); p.why = 'Hat Hunger und holt sich Essen im Lager'; return true
    },
    wasserHolen(p, v, b) { const W = this.has(v, 'brunnen'), q = W ? this.door(W, .6, this.rnd(-1, 1)) : this.storeP(v), S = v.store; b.hwT = this.t + 120; this.go(p, q.x, q.z, 0, .5); this.act(p, 'water', 3.2, { tool: 'bucket', face: W || q, every: 1.6, on2: () => this.emit('splash', q), end: () => { const m = Math.min(5, Math.floor(S.wasser)); if (m < 1) { this.abort(p); return } S.wasser -= m; p.thirst = 0; p.carry = { k: 'wasser', n: m, haus: 1 } } }); const d = this.door(b, .4); this.go(p, d.x, d.z, 0, .3); this.act(p, 'idle', 3, { start: () => { if (p.carry?.haus) { b.vw = Math.min(9, (b.vw || 0) + p.carry.n); p.carry = null } b.hwT = this.t + 15; p.inside = b.id }, end: () => this.leave(p) }); p.why = 'Holt Wasser fürs Haus' },
    drink(p, v) {
      const b = this.homeB(p), S = v.store; if (b && this.hatWasser?.(v, b)) return drink.call(this, p, v);
      if (b && (b.vw || 0) >= 1 && this.r() < .75) { const d = this.door(b, .4); this.go(p, d.x, d.z); this.act(p, 'idle', this.rnd(6, 10), { start: () => { p.inside = b.id }, end: () => { if (b.vw >= 1) { b.vw--; p.thirst = 0 } if (p.hunger > 28 && b.vr >= 1) { b.vr--; this.fed(p, v) } this.leave(p) } }); p.why = 'Trinkt zu Hause etwas'; return }
      if (b && p.age >= 14 && !p.me && (b.vw || 0) < 1 && !(b.hwT > this.t) && S.wasser >= 6 && this.r() < .6) { this.wasserHolen(p, v, b); return }
      const W = this.has(v, 'brunnen'), q = W && this.r() < .75 ? this.door(W, .6, this.rnd(-1.4, 1.4)) : this.storeP(v); this.go(p, q.x, q.z, 0, .5); this.act(p, 'drink', 1.6, { end: () => { if (S.wasser > 0) { S.wasser = Math.max(0, S.wasser - 1); p.thirst = 0 } } }); p.why = W ? 'Trinkt am Brunnen' : 'Trinkt aus dem Vorrat'
    },
    villageTick(v, dt) {
      villageTick.call(this, v, dt); if (v.dead || (v.vsT = (v.vsT ?? this.rnd(1, 5)) - dt) > 0) return; v.vsT = 5; const n = this.of(v).length;
      if (!v.vsI) { v.vsI = 1; for (const b of v.b) if (BD[b.k].beds && b.done && b.vr === undefined) { b.vr = 2 + (this.r() * 4 | 0); b.vw = 2 + (this.r() * 4 | 0) } }
      const L = this.staende(v), frei = this.essenFrei(v); for (const b of L) { if (b.rs > 0 && !this.people.some(p => p.slK === 's' + b.id || p.q.some(s => s.slk))) b.rs = 0; if (Math.floor(b.wa?.essen || 0) < 12 && !(b.unt > this.t) && frei > 5 + n * .12 && !this.night) { const p = this.frisch(v, b, 4).sort((a, c) => (c.job === 'fuhr') - (a.job === 'fuhr'))[0]; if (p) { b.unt = this.t + 150; this.standLiefern(p, v, b) } } }
      // Fehlt ein Stand, zimmert jemand einen und stellt ihn an eine Straße
      if (!(v.osT > this.t) && v.b.filter(b => b.k === 'obststand').length < this.standZiel(v, n) && v.store.holz >= 9 && !this.night) { v.osT = this.t + 30; const s = this.standPlatz(v), p = s && this.frisch(v, s, 1)[0]; if (p) { this.abort(p); if (this.make(p, v, 'obststand', s)) { v.osT = this.t + 70; p.why = 'Zimmert einen Obststand' } } }
    },
    addVillage(...a) { const v = addVillage.apply(this, a); if (v) { const n = this.of(v).length; for (let i = 0; i < this.standZiel(v, n); i++) { const s = this.standPlatz(v); if (!s) break; const b = this.place(v, 'obststand', s.x, s.z, s.rot, true); b.wa = { essen: 8 } } for (const b of v.b) if (BD[b.k].beds && b.done) { b.vr = 3 + (this.r() * 4 | 0); b.vw = 3 + (this.r() * 4 | 0) } v.vsI = 1 } return v }
  });
  Sim.load = d => { const s = laden(d); for (const v of s.villages) for (const b of v.b) { if (b.rs) b.rs = 0; if (b.unt) b.unt = 0; if (b.hoT) b.hoT = 0; if (b.hwT) b.hwT = 0 } return s }
}
