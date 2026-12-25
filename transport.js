// Fuhrleute, Karren und Pferdefänger: Wer abbaut, bleibt an seiner Stelle. Fuhrleute holen die Haufen mit Karren oder Pferdewagen ab.
// Dazu Arbeitskleidung für jeden Beruf und Wege, die zuerst dort entstehen, wo schon Häuser stehen
import { dist, clamp } from './world.js';
import { BD, JOBS, JOBF, RES } from './data.js';
import { DAY } from './time.js';
Object.assign(JOBS, { fuhr: ['Fuhrmann', 'kraft'] }); Object.assign(JOBF, { fuhr: 'Fuhrfrau' });
const LADUNG = 20;
export function extendTransport(Sim) {
  const P = Sim.prototype, haul = P.haul, soll = P.berufSoll, vt = P.villageTick, think = P.think, stp = P.stallPlace, wasser = P.j_wasser, rn = P.roadNext; Object.assign(P, {
    // ---------- Karren gehören dem Ort und müssen gebaut werden
    karrenZiel(v) { const n = v.ad || 0; return v.age < 1 || this.ka(v) >= 5 || n < 3 ? 0 : Math.max(1, Math.round(n * .25)) },
    karrenUnterwegs(v) { let n = 0; for (const q of this.people) if (q.v === v.id && q.cart && !q.wagon && !q.me && q.state === 'live') n++; return n },
    karrenFrei(v) { return (v.kar || 0) - this.karrenUnterwegs(v) > 0 },
    carts(v) { return v.kar || 0 },
    karreBauen(p, v) {
      const S = v.store; if ((v.kar || 0) >= this.karrenZiel(v) || S.holz < 8 || v.kbT > this.t) return false; const st = this.storeP(v); v.kbT = this.t + 40; const f = { free: () => { v.kbT = Math.min(v.kbT || 0, this.t + 5) } }; this.go(p, st.x, st.z, 0, .5, f); this.act(p, 'pickup', 1.2, { ...f, end: () => { if (S.holz < 8) { this.abort(p); return } S.holz -= 8 } }); const z = { x: st.x + 1.6, z: st.z + 1.2 }, q = this.w.walk(z.x, z.z) ? z : st; this.go(p, q.x, q.z, 0, .5); this.act(p, 'saw', 5, { tool: 'hammer', every: .8, on2: () => this.emit('saw', q) }); this.act(p, 'hammer', 7, { tool: 'hammer', every: .6, on2: () => this.emit('hammer', q), end: () => { v.kar = (v.kar || 0) + 1; v.kbT = 0; this.learn(p, 'bauen', .01); this.learn(p, 'fuhr', .02); if (v.kar === 1) this.chron(v, `${p.name} hat den ersten Karren von ${v.name} gebaut.`, 'holz', p) } }); p.why = 'Baut einen neuen Karren'; return true
    },
    // Gibt es Fuhrleute, die sich um Haufen kümmern?
    fahren(v) { if (v.fuT > this.t) return v.fuA; v.fuT = this.t + 5; return v.fuA = (v.kar || 0) > 0 && this.of(v).some(p => p.job === 'fuhr') },
    haul(p, v, pl) {
      if (pl && p.job !== 'fuhr' && !p.me && this.fahren(v) && dist(pl, v) > 16 && this.t - pl.t < DAY * .9 && v.store[pl.k] >= (pl.k === 'holz' ? 5 : 3)) { let n = 0; for (const q of this.piles) if (q.v === v.id && q.k === pl.k && q.n > 0) n++; if (n < 7) { p.why = 'Lässt den Haufen für die Fuhrleute liegen'; return false } }
      return haul.call(this, p, v, pl)
    },
    // Rundfahrt: mehrere Haufen, auch verschiedene Sorten, bis der Karren voll ist
    sammelfahrt(p, v) {
      if (!this.karrenFrei(v) || p.carry || p.cart || !this.storeB(v)) return false; const L = this.piles.filter(q => q.n > 0 && !(q.res && this.byId.get(q.res)?.rsv === q) && (q.v === v.id || dist(q, v) < 70) && dist(q, v) > 7 && dist(q, v) < 170 && v.store[q.k] < this.cap(v) - 4 && !(q.kf > this.t)); if (!L.length) return false; const st = this.storeP(v), knapp = k => clamp(1.3 - v.store[k] / 25), alt = q => (this.t - q.t) / DAY; let f = null, bs = -1e9; for (const q of L) { const s = q.n * 1.5 + knapp(q.k) * 12 + alt(q) * 8 - dist(q, st) * .15; if (s > bs) { bs = s; f = q } } if (!f) return false; if (!this.reach(v, f)) { f.kf = this.t + DAY; return false }
      const G = [f]; let n = f.n, c = f; while (n < LADUNG && G.length < 7) { let b = null, d = 34; for (const q of L) if (!G.includes(q)) { const e = dist(q, c); if (e < d) { d = e; b = q } } if (!b) break; G.push(b); n += b.n; c = b } if (n < 3 && alt(f) < .4) return false; for (const q of G) { q.res = p.id; q.kf = this.t + 90 } const free = () => { for (const q of G) if (q.res === p.id) { q.res = 0; q.kf = 0 } }, o = { free, fail: free };
      this.go(p, st.x, st.z, 0, .8, o); this.act(p, 'pickup', 1, { free, end: () => { if (!this.karrenFrei(v)) { this.abort(p); return } p.cart = { k: f.k, n: 0, x: {} } } });
      for (const q of G) { this.go(p, q.x, q.z, 0, 1.4, o); this.act(p, 'pickup', 1.6, { free, face: q, end: () => { const K = p.cart; if (!K) return; let sum = K.n; for (const k in K.x) sum += K.x[k]; const m = Math.min(q.n, Math.max(0, LADUNG - sum)); q.n -= m; if (q.k === K.k) K.n += m; else if (m) K.x[q.k] = (K.x[q.k] || 0) + m; if (q.k2 && q.n2) { K.x[q.k2] = (K.x[q.k2] || 0) + q.n2; q.n2 = 0 } q.res = 0; q.kf = 0; this.emit('drop', { x: q.x, z: q.z }) } }) }
      this.go(p, st.x, st.z, 0, .8, o); this.act(p, 'drop', 1.8, { free, end: () => { const K = p.cart; if (!K) return; this.add(v, K.k, K.n); for (const k in K.x) this.add(v, k, K.x[k]); p.did = (p.did || 0) + K.n; p.cart = null; this.learn(p, 'fuhr', .015); this.emit('store', { x: p.x, z: p.z }) } }); const S = [...new Set(G.map(q => RES[q.k]))]; p.why = `Holt mit dem Karren ${S.length > 1 ? S.slice(0, -1).join(', ') + ' und ' + S.at(-1) : S[0]} ab`; return true
    },
    wasserKarren(p, v) {
      if (!this.karrenFrei(v) || p.carry || p.cart || v.store.wasser > Math.min(this.cap(v) * .55, (v.ad || 5) * 2.2) || v.wkT > this.t) return false; const W = this.has(v, 'brunnen'), s = W ? null : this.nearest(this.w.shore, v, o => !o.bad && this.reach(v, o), 150), q = W ? this.door(W, .9) : s; if (!q) return false; v.wkT = this.t + 45; const st = this.storeP(v), fc = W || { x: s.fx, z: s.fz }; this.go(p, st.x, st.z, 0, .8); this.act(p, 'pickup', 1, { end: () => { if (!this.karrenFrei(v)) { this.abort(p); return } p.cart = { k: 'wasser', n: 0 } } }); this.go(p, q.x, q.z, 0, 1); this.act(p, 'water', 5, { tool: 'bucket', face: fc, every: 1.6, on2: () => this.emit('splash', { x: q.x + (fc.x - q.x) * .6, z: q.z + (fc.z - q.z) * .6 }), end: () => { if (p.cart) p.cart.n = LADUNG } }); this.go(p, st.x, st.z, 0, .8); this.act(p, 'drop', 1.6, { end: () => { if (p.cart) { this.add(v, 'wasser', p.cart.n); p.cart = null; this.learn(p, 'fuhr', .01) } } }); p.why = 'Holt mit dem Karren ein Fass Wasser'; return true
    },
    j_wasser(p, v) { return this.wasserKarren(p, v) || wasser.call(this, p, v) },
    j_fuhr(p, v) {
      if ((v.kar || 0) < 1 && this.karreBauen(p, v)) return true; if (this.freeHorse(v) && this.r() < .7 && (this.wagonHaul(p, v) || this.waterTrip(p, v) || this.marketTrip(p, v))) return true; if (this.sammelfahrt(p, v)) return true; if (this.wasserKarren(p, v)) return true;
      const B = v.b.filter(b => !b.done && !BD[b.k].deco && !this.allesDa(b)).sort((a, b) => dist(a, p) - dist(b, p)); if (this.karrenFrei(v)) for (const b of B.slice(0, 3)) if (this.liefern(p, v, b)) return true; if (this.karreBauen(p, v)) return true; if (haul.call(this, p, v)) return true; if (this.r() < .75) return false; const sb = this.storeB(v); let st = this.storeP(v); if (sb) for (let i = 0; i < 6; i++) { const q = this.door(sb, this.rnd(3.5, 9), this.rnd(-8, 8)); if (this.w.walk(q.x, q.z)) { st = q; break } } this.go(p, st.x, st.z, 0, .8); this.act(p, 'pet', 5, {}); p.why = 'Schmiert die Räder und räumt das Lager auf'; return true
    },
    // ---------- Pferde: auch ohne Stall können sie am Lager angebunden werden
    pferdeZiel(v) { return v.age < 1 || this.ka(v) >= 5 ? 0 : Math.min(this.has(v, 'stall') ? 6 * this.count(v, 'stall') : 3, 1 + Math.round((v.ad || 0) / 6)) },
    stallPlace(v, a) { if (this.has(v, 'stall')) return stp.call(this, v, a); if (!(v.apT > this.t) || !v.ap) { v.apT = this.t + DAY; const s = this.storeB(v) || v; v.ap = []; for (let i = 0; i < 40 && v.ap.length < 4; i++) { const w = i * 1.9, R = 4.6 + i * .18, x = s.x + Math.cos(w) * R, z = s.z + Math.sin(w) * R; if (this.w.walk(x, z) && !this.w.ln[this.w.idx(x, z)] && !v.ap.some(q => Math.hypot(q.x - x, q.z - z) < 2)) v.ap.push({ x, z, r: w }) } if (!v.ap.length) v.ap.push(this.storeP(v)) } const i = Math.max(0, this.herdOf(v).indexOf(a)); return v.ap[i % v.ap.length] },
    // ---------- Aufgaben verteilen: etwa jeder Vierte fährt, zwei fangen Pferde, bis genug da sind
    berufSoll(v) {
      const neu = !(v.sollT > this.t && v.sollX), X = soll.call(this, v); if (!neu || v.age < 1 || this.ka(v) >= 5) return X; const n = this.of(v).filter(p => p.age >= 14 && p.job !== 'soldat' && !p.obd).length; if (n < 4) return X; const F = Math.max(1, Math.round(n * .22)), H = this.herdOf(v).length, Z = this.pferdeZiel(v), G = n < 6 ? 0 : H < Z ? n >= 12 ? 2 : 1 : 1, r = Math.max(.4, (n - F - G) / n); for (const j in X) X[j] *= r; X.fuhr = F; if (G) X.stall = G; else delete X.stall; return X
    },
    // ---------- Wege zuerst dort, wo schon Häuser stehen
    wegNot(v) { if (v.wnT > this.t) return v.wn; v.wnT = this.t + 6; let b = null, bs = 0; const N = {}; for (const h of v.b) if (h.done && h.e) { const k = h.e.join(','); N[k] = (N[k] || 0) + (BD[h.k].beds ? 2 : 1) } for (const r of v.roads || []) { if (r.n >= r.pts.length) continue; const s = (r.e === 'ring' ? 3 : N[r.e] || 0) * 10 + (r.n > 0 ? 5 : 0); if (s >= 10 && s > bs) { bs = s; b = r } } return v.wn = b },
    roadNext(v) { const r = this.wegNot(v); if (r && r.n < r.pts.length && v.roads.includes(r)) { const T = r.team || (r.team = {}); for (const i in T) if (this.byId.get(T[i])?.stb !== r.id) delete T[i]; if (Object.keys(T).length < 5 && !(r.res && this.byId.get(r.res)?.rsv === r)) return [r, 0] } return rn.call(this, v) },
    // ---------- Arbeitskleidung aus der Schneiderei oder dem Lager
    einkleiden(p, v) {
      const b = this.has(v, 'schneider') || this.storeB(v); if (!b) return false; const q = b.k === 'schneider' ? this.door(b, .5) : this.storeP(v); p.dkT = this.t + DAY * .5; this.go(p, q.x, q.z, 0, .5); this.act(p, 'pickup', 1.2, { face: b }); this.act(p, 'idle', 2.6, { end: () => { p.dk = p.job; p.vk = null; if (v.store.leder >= 1) v.store.leder--; this.emit('poof', { x: p.x, z: p.z }); p.mood = Math.min(100, p.mood + 3) } }); p.why = `Zieht Arbeitskleidung an: ${p.sex === 'm' ? JOBS[p.job][0] : JOBF[p.job]}`; return true
    },
    villageTick(v, dt) { vt.call(this, v, dt); if (v.dead || (v.trT = (v.trT || 0) - dt) > 0) return; v.trT = 6; for (const p of this.of(v)) { if (!p.job && p.age >= 15 && !p.obd && !p.fix && !p.army && !p.me && p.state === 'live') this.chooseJob(p, v); for (const j of ['fuhr', 'vieh']) if (p.skill[j] === undefined) p.skill[j] = 0; if (p.dk && p.dk !== p.job && p.age >= 14) { p.dk = null; p.vk = null } } if (v.kar === undefined && v.age >= 1) v.kar = this.alt || v.b.length > 12 ? Math.ceil(this.karrenZiel(v) / 2) : 0; if (this.ka(v) >= 5 && v.kar > 1) v.kar = 1 },
    think(p) {
      if (!(p.cool > 0) && !p.me && !p.army && p.state === 'live' && p.age >= 14 && !p.inside && !p.carry && !p.cart && !p.wagon && !p.car && !p.obd && !this.night && p.hunger < 65 && p.thirst < 65 && p.rest > 20 && !(p.ill > 0) && p.trT !== this.t) {
        p.trT = this.t; const v = this.V(p); if (v && !v.dead && !(this.wars?.length && this.atWar?.(v))) {
          if (v.age >= 1 && p.job && p.job !== 'soldat' && p.dk !== p.job && this.ka(v) < 5 && !(p.dkT > this.t) && this.r() < .6 && this.einkleiden(p, v)) return true;
          const r = p.job !== 'soldat' && this.wegNot(v); if (r && !(v.crisis && v.foodDays < .7) && this.r() < (p.job === 'bauen' ? .6 : .2) && this.roadWork(p, v)) return true
        }
      }
      return think.call(this, p)
    }
  });
}
