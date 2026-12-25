// Märkte zu den Festen: Die Bewohner holen Holz aus dem Lager, bauen Buden rund ums Feuer auf, verkaufen, feiern und bauen wieder ab
import { clamp, dist } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
import { FESTE, jahrTag } from './feste.js';
const TAU = Math.PI * 2, tm = d => (d - 1) * 24 / 31;
// Ein Spieltag ist ein Monat, das Datum folgt also der Uhr: Der 6. Dezember beginnt um 3.52 Uhr, der 14. endet um 10.50 Uhr
export const ADVENT = [9, tm(6), tm(15)];
// Fest, Name, Beginn des Aufbaus, Eröffnung, Schluss (Stunden seit dem 1. März)
export const MAERKTE = [['advent', 'Weihnachtsmarkt', 8 * 24 + 15.5, 9 * 24 + ADVENT[1], 9 * 24 + ADVENT[2]], ['fruehling', 'Frühlingsmarkt', 2 * 24 + 7.5, 2 * 24 + 12.5, 2 * 24 + 19.5], ['sonnwend', 'Mittsommermarkt', 3 * 24 + 10, 3 * 24 + 15.5, 3 * 24 + 22.5], ['ernte', 'Erntemarkt', 7 * 24 + 7.5, 7 * 24 + 12.5, 7 * 24 + 19.5], ['silvester', 'Silvestermarkt', 9 * 24 + 14.2, 9 * 24 + 20.5, 10 * 24 + .7]];
const ABBAU = 5, WI = k => k === 'advent' || k === 'silvester';
export const STAENDE = { bude_punsch: ['Punsch', 1, .3], bude_lebkuchen: ['Lebkuchen', 1, 1], bude_spiel: ['Spielzeug und Kerzen', 0, 0], stand_obst: ['Obst', 1, 1], stand_blumen: ['Blumen', 0, 0], stand_speisen: ['Brot, Käse und Most', 1, 1], festtisch: ['Festtisch', 0, 0] };
const RUF = { bude_punsch: ['Heißer Punsch!', 'Wärmt euch auf!', 'Ein Becher gefällig?'], bude_lebkuchen: ['Frische Lebkuchen!', 'Gebrannte Mandeln!', 'Süßes für die Kleinen!'], bude_spiel: ['Kerzen und Holzspielzeug!', 'Alles von Hand geschnitzt!', 'Schaut, ein Schaukelpferd!'], stand_obst: ['Frisches Obst!', 'Süße Äpfel!', 'Heute gepflückt!'], stand_blumen: ['Blumen für die Liebste!', 'Bunte Sträuße!'], stand_speisen: ['Brot und Käse!', 'Kühler Most!', 'Würste, frisch vom Rauch!'] };
const SAG = { bude_punsch: ['Einen Punsch, bitte.', 'Der wärmt schön durch.', 'Zum Wohl!'], bude_lebkuchen: ['Mmh, das duftet!', 'Ein Lebkuchenherz für dich.', 'Noch eine Tüte, bitte.'], bude_spiel: ['Das Pferdchen ist hübsch.', 'Zwei Kerzen, bitte.', 'Das wird ein Geschenk.'], stand_obst: ['Ein Korb Äpfel, bitte.', 'Die sehen gut aus!'], stand_blumen: ['Wie schön die riechen!', 'Diesen Strauß, bitte.'], stand_speisen: ['Ein Stück Käse, bitte.', 'Der Most ist gut!', 'Noch ein Brot, bitte.'] };
export function extendMarkt(Sim) {
  const P = Sim.prototype, vt = P.villageTick, think = P.think, adv = P.adventszeit, spr = P.springe, zf = P.zumFest; Object.assign(P, {
    marktZeit() { const T = jahrTag(this) * 24 + this.hour; for (const M of MAERKTE) { if (T >= M[2] && T < M[4] + ABBAU) return { k: M[0], n: M[1], ph: T < M[3] ? 0 : T < M[4] ? 1 : 2, rest: (T < M[3] ? M[3] : M[4]) - T } } return null },
    // Zur Marktzeit gehört der Baum schon Ende November dazu
    adventszeit() { return adv.call(this) || jahrTag(this) === 8 && this.hour >= 15.5 },
    // Freie Plätze rund ums Feuer, Blick zur Mitte. Straßen, Türen, Laternen und Bäume bleiben frei
    // Buden stehen wie die Obststände am Straßenrand nahe der Dorfmitte, mit dem Tresen zur Straße. Auf dem Pflaster selbst steht nichts
    marktRand(v, S) {
      const W = this.w, o = 4.7; let best = null, bd = 1e9;
      for (const r of v.roads || []) for (let j = 1; j < r.pts.length - 1; j += 2) { const a = r.pts[j], b = r.pts[j + 1]; if (dist(a, v) > 36 || dist(a, v) < 5.5) continue; const an = Math.atan2(b.x - a.x, b.z - a.z); for (const sd of [1, -1]) {
        const x = a.x + Math.cos(an) * sd * o, z = a.z - Math.sin(an) * sd * o, q = { x, z }, d = dist(q, v); if (d >= bd || d < 6.4) continue; const rot = Math.atan2(a.x - x, a.z - z), s = Math.sin(rot), c = Math.cos(rot); if (S.some(k => dist(k, q) < 3.3) || v.fb && dist(v.fb, q) < 3 || v.fm?.d && dist(v.fm.d, q) < 2.9) continue;
        let ok = true, h0 = W.h(x, z); for (const [u, w] of [[-1.3, -.9], [1.3, -.9], [-1.3, .9], [1.3, .9], [0, 0], [0, -.9], [-1.3, 0], [1.3, 0]]) { const X = x + u * c + w * s, Z = z - u * s + w * c, id = W.idx(X, Z); if (!W.walk(X, Z) || W.rd[id] > .25 || W.soil[id] || Math.abs(W.h(X, Z) - h0) > .55) { ok = false; break } } if (!ok || !W.walk(x + s * 1.5, z + c * 1.5)) continue;
        if (v.b.some(k => k.k !== 'feuer' && dist(k, q) < (BD[k.k].w < 1.6 ? 1.7 : Math.max(BD[k.k].w, BD[k.k].d) / 2 + 1.6)) || this.nearest(W.trees, q, t => t.st < 2, 1.9) || W.rocks.some(k => k.n > 0 && dist(k, q) < k.s + 1.8) || (v.pk || []).some(k => dist(k, q) < 4)) continue; bd = d; best = { x, z, rot }
      } } return best
    },
    marktPlatz(v, S, tisch) {
      if (!tisch) { const q = this.marktRand(v, S); if (q) return q }
      const W = this.w, auto = this.ka(v) >= 4, RR = tisch ? auto ? [8.9, 9.6, 10.6, 11.6] : [5.6, 6.4, 8.8, 9.8, 10.8] : auto ? [9.6, 10.2, 11, 12] : [6.7, 7.2, 8.8, 9.6, 10.4, 11.4], arme = (v.roads || []).filter(r => r.e !== 'ring' && r.pts.some(q => dist(q, v) < 14)), a0 = Math.PI / 4;
      for (const R of RR) for (let i = 0; i < 24; i++) {
        const a = a0 + (i % 4) * Math.PI / 2 + ((i >> 2) % 2 ? 1 : -1) * ((i >> 2) + 1 >> 1) * .26, x = v.x + Math.sin(a) * R, z = v.z + Math.cos(a) * R, rot = a + Math.PI, s = Math.sin(rot), c = Math.cos(rot); if (S.some(o => dist(o, { x, z }) < 3.1) || v.fb && dist(v.fb, { x, z }) < 3 || v.fm?.d && dist(v.fm.d, { x, z }) < 2.9) continue;
        if (arme.some(r => r.pts.some(q => dist(q, { x, z }) < 2.5))) continue; let ok = true, h0 = W.h(x, z); for (const [u, w] of [[-1.2, -.8], [1.2, -.8], [-1.2, .8], [1.2, .8], [0, 0], [0, 1.6], [-.8, 1.6], [.8, 1.6], [0, -1.4]]) { const X = x + u * c + w * s, Z = z - u * s + w * c; if (!W.walk(X, Z) || W.rd[W.idx(X, Z)] > .25 || W.soil[W.idx(X, Z)] || Math.abs(W.h(X, Z) - h0) > .55) { ok = false; break } } if (!ok) continue;
        if (v.b.some(b => b.k !== 'feuer' && dist(b, { x, z }) < (BD[b.k].w < 1.6 ? 1.7 : Math.max(BD[b.k].w, BD[b.k].d) / 2 + 1.5))) continue; if (this.nearest(W.trees, { x, z }, t => t.st < 2, 1.9) || W.rocks.some(r => r.n > 0 && dist(r, { x, z }) < r.s + 1.8)) continue; return { x, z, rot }
      } return null
    },
    marktPlan(v, M) {
      const n = this.of(v).length, wi = WI(M.k), A = wi ? ['bude_punsch', 'bude_lebkuchen', 'bude_spiel'] : M.k === 'ernte' ? ['stand_obst', 'stand_speisen', 'stand_obst', 'stand_blumen'] : ['stand_blumen', 'stand_speisen', 'stand_obst'], N = clamp(Math.round(n / 3.6), 3, 8), S = []; v.fm = { k: M.k, S, j: this.year };
      if (!wi) v.fm.d = { ...this.baumPlatz(v), m: M.k === 'ernte' ? 'erntegaben' : 'maibaum', g: 0, l: [], mat: [] };
      for (let i = 0; i < N; i++) { const q = this.marktPlatz(v, S); if (!q) break; S.push({ ...q, a: A[i % A.length], f: i % 4, g: 0, l: [], mat: [] }) } for (let i = 0; i < Math.min(3, N >> 1); i++) { const q = this.marktPlatz(v, S, 1); if (q) S.push({ ...q, a: 'festtisch', g: 0, l: [], mat: [] }) }
      if (!S.length) v.fm.leer = 1; else this.chron(v, `${v.name} baut den ${M.n} auf.`, 'hammer', v)
    },
    vorStand(s, u, w) { const S = Math.sin(s.rot), C = Math.cos(s.rot); return { x: s.x + u * C + w * S, z: s.z - u * S + w * C } },
    marktDinge(v) { const F = v.fm; return F ? F.d ? [F.d, ...F.S] : F.S : [] },
    // Ein Teil holen und anbauen, oder ein Teil abbauen und zurück ins Lager tragen
    marktBau(p, v, ab) {
      const frei = s => { s.l = s.l.filter(t => t > this.t); return s.l.length < 2 }, mb = v.fm.d?.m === 'maibaum' ? v.fm.d : null, L = this.marktDinge(v).filter(s => s !== mb && (ab ? s.g > 0 : s.g < 1) && frei(s)); if (mb && !mb.a && (ab ? mb.g > 0 : mb.g < 1) && this.hour > 7 && this.hour < 19.5 && this.richtStart(p, v, mb, 'den Maibaum', ab)) return true; if (!L.length) return false; const s = L.sort((a, b) => (ab ? 0 : b.g - a.g) || dist(a, p) - dist(b, p))[0], sperr = this.t + 45, aus = () => { const i = s.l.indexOf(sperr); if (i >= 0) s.l.splice(i, 1) }, o = { free: aus, fail: aus }; s.l.push(sperr);
      const w = this.rnd(-.8, .8), q = this.vorStand({ rot: 0, ...s }, w, s.m ? 1.5 : 1.35), WAS = s.m === 'erntegaben' ? 'die Erntegaben' : s.m ? 'den Maibaum' : s.a === 'festtisch' ? 'einen Festtisch' : s.a.startsWith('bude') ? 'eine Bude' : 'einen Marktstand', n = this.marktZeit()?.n || 'Markt';
      if (!ab) { const st = this.storeB(v), k = ['bretter', 'holz'].find(k => v.store[k] >= 3); if (st) { const d = this.door(st, .7); this.go(p, d.x, d.z, 0, .8, o); this.act(p, 'pickup', .8, { ...o, face: st, end: () => { if (k && v.store[k] >= 1) { this.add(v, k, -1); p.carry = { k, n: 1 } } } }) } this.go(p, q.x, q.z, 0, .35, o); this.act(p, 'hammer', 3.4, { ...o, tool: 'hammer', face: s, every: .8, on2: () => this.emit('rustle', s), end: () => { if (p.carry) { s.mat.push(p.carry.k); p.carry = null } aus(); s.g = Math.min(1, s.g + .21); if (s.g >= 1) this.emit('store', s); this.learn(p, 'bauen', .01) } }); p.why = `Baut ${WAS} für den ${n} auf`; return true }
      this.go(p, q.x, q.z, 0, .35, o); this.act(p, 'hammer', 2.8, { ...o, tool: 'hammer', face: s, every: .8, on2: () => this.emit('rustle', s), end: () => { aus(); s.g = Math.max(0, s.g - .34); const k = s.mat.pop(); if (k && !p.carry) { p.carry = { k, n: 1 }; this.deliver(p, v) } } }); p.why = `Baut ${WAS} wieder ab`; return true
    },
    marktVerkauf(p, v) {
      for (const s of v.fm.S) { if (s.g < 1 || s.a === 'festtisch' || s.vk && s.vk.t > this.t && s.vk.p !== p.id) continue; const h = this.vorStand(s, 0, -1.5); if (!this.w.walk(h.x, h.z)) continue; const T = this.t + 40; s.vk = { p: p.id, t: T }; const raus = () => { if (s.vk?.p === p.id) { s.vk = null; if (dist(p, s) < 1.1) { p.x = h.x; p.z = h.z } } }, o = { free: raus, fail: raus }; this.go(p, h.x, h.z, 1, .3, o);
        this.act(p, 'idle', 90, { ...o, face: this.vorStand(s, 0, 4), start: () => { const i = this.vorStand(s, .15, -.1); p.x = i.x; p.z = i.z; p.why = `Verkauft ${STAENDE[s.a][0]}` }, tick: () => { const q = p.q[0], M = this.marktZeit(); if (s.vk) s.vk.t = this.t + 10; if (!M || M.ph !== 1 || s.g < 1 || p.hunger > 82 || p.thirst > 86) q.t = 1e4; else if (this.r() < .003) p.say = { x: this.pick(RUF[s.a]), t: this.t + 3 } }, end: () => { raus(); p.fun = Math.min(100, p.fun + 20) } }); p.why = `Geht zum Stand: ${STAENDE[s.a][0]}`; return true } return false
    },
    marktBesuch(p, v) {
      const L = v.fm.S.filter(s => s.g >= 1); if (!L.length) return false; const s = this.pick(L), K = []; if (s.a === 'festtisch') for (let i = 0; i < 6; i++) K.push({ ...this.vorStand(s, -.6 + (i % 3) * .6, i > 2 ? 1.05 : -1.05), key: 'fm' + s.x.toFixed(1) + i }); else for (let i = 0; i < 6; i++) K.push({ ...this.vorStand(s, -.75 + (i % 3) * .75, 1.35 + (i / 3 | 0) * .8), key: 'fm' + s.x.toFixed(1) + i }); const q = this.free1(p, K); if (!q || !this.w.walk(q.x, q.z)) return false; p.fmn = (p.fmn || 0) + 1; this.go(p, q.x, q.z, p.age < 13 ? 1.1 : 0, .25); const D = STAENDE[s.a];
      if (s.a === 'festtisch') this.act(p, this.r() < .5 ? 'eat' : 'chat', this.rnd(5, 9), { face: s, end: () => this.funUp(p, 18) }); else { this.act(p, 'browse', this.rnd(4, 7), { face: s, start: () => { if (this.r() < .35) p.say = { x: this.pick(SAG[s.a]), t: this.t + 3 } }, end: () => { if (p.age > 12) { this.add(v, 'geld', .4); this.emit('coin', { x: p.x, z: p.z }) } this.funUp(p, 26); p.mood = Math.min(100, p.mood + 4) } }); if (D[1]) this.act(p, 'eat', 3, { face: v, end: () => { if (v.store.essen > 6) { v.store.essen -= D[2] * .5; p.hunger = Math.max(0, p.hunger - 22 * D[2]) } p.thirst = Math.max(0, p.thirst - 12) } }) }
      p.why = `Besucht den ${this.marktZeit()?.n || 'Markt'}`; return true
    },
    think(p) {
      if (!(p.cool > 0) && !p.me && !p.army && p.state === 'live' && p.age >= 4 && !p.inside && !p.carry && !p.cart && !p.car && !p.wagon && p.hunger < 78 && p.thirst < 82 && p.rest > 16 && !(p.ill > .8)) {
        const v = this.V(p), F = v && !v.dead && v.fm; if (F && !F.leer && !v.crisis && !this.atWar(v) && dist(p, v) < 130) {
          const M = this.marktZeit(), er = this.adult(p) && p.job !== 'soldat', da = M && M.k === F.k, wetter = this.weather.rain < .55;
          if (er && da && M.ph === 0 && wetter && !(M.k === 'advent' && this.R('feste') !== 0 && v.age >= 1 && this.hour < 13 && !(v.fb?.g >= 1 && !v.fb.a) && !v.fm.S.some(s => s.g > 0))) { if (M.k === 'advent' && this.r() < .3 && this.schmueckt(p, v)) return true; if (this.r() < .8 && this.marktBau(p, v)) return true }
          if (da && M.ph === 1) { if (er && p.age < 70 && p.rest > 24 && M.rest > .8 && this.marktVerkauf(p, v)) return true; if (er && this.r() < .6 && this.marktBau(p, v)) return true; if (wetter && (p.fmn || 0) < 7 && this.r() < (this.festJetzt(v) ? .45 : this.night ? .8 : .35) && this.marktBesuch(p, v)) return true }
          if (er && (!da || M.ph === 2) && this.r() < .7 && this.marktBau(p, v, 1)) return true
        }
      } return think.call(this, p)
    },
    villageTick(v, dt) {
      vt.call(this, v, dt); if (v.dead || (v.fmT = (v.fmT || 0) - dt) > 0) return; v.fmT = 1.1; const M = this.R('feste') === 0 ? null : this.marktZeit(), W = this.w; let F = v.fm;
      if (F && (!M || M.k !== F.k)) { F.alt = (F.alt || 0) + 1; if (F.alt > 40 || M) for (const s of this.marktDinge(v)) s.g = Math.max(0, s.g - .12) }
      if (!F && M && M.ph < 2 && v.age >= 1 && !v.crisis && !this.atWar(v) && this.of(v).length >= 5) { this.marktPlan(v, M); F = v.fm; for (const p of this.of(v)) p.fmn = 0 } if (!F) return;
      for (const s of F.S) { const auf = s.g > .15, k = W.idx(s.x, s.z), B = this.marktFeld(s); if (auf && !W.block[k]) { W.setBlock(B, B.w, B.d, 1); for (const p of this.people) if (p.state === 'live' && !p.inside && dist(p, s) < 1.6 && !W.walk(p.x, p.z) && s.vk?.p !== p.id) { const q = this.vorStand(s, 0, 1.4); this.abort(p); p.x = q.x; p.z = q.z } } else if (!auf && W.block[k]) W.setBlock(B, B.w, B.d, 0) }
      if (M && M.k === F.k && M.ph === 1 && !F.auf && F.S.some(s => s.g >= 1)) { F.auf = 1; this.chron(v, `Der ${M.n} in ${v.name} ist eröffnet.`, M.k === 'advent' ? 'geschenk' : 'stern', v); for (const p of this.of(v)) if (!p.me && p.age >= 4 && !p.army && !p.car && !p.wagon && !p.carry && !p.cart && p.rest > 28 && !p.q.some(s => s.imp) && this.r() < .8) { this.abort(p); p.cool = this.rnd(0, 5) } }
      if (F.auf === 1 && (!M || M.k !== F.k || M.ph === 2)) { F.auf = 2; this.chron(v, `Der Markt in ${v.name} ist vorbei und wird abgebaut.`, 'info', v) }
      if (F.auf === 2 || F.alt) { for (const s of F.S) if (s.g <= 0 && W.block[W.idx(s.x, s.z)]) { const B = this.marktFeld(s); W.setBlock(B, B.w, B.d, 0) } if (this.marktDinge(v).every(s => s.g <= 0)) { for (const s of this.marktDinge(v)) for (const k of s.mat || []) this.add(v, k, 1); v.fm = null } }
    },
    marktFeld(s) { return s.a === 'festtisch' ? { x: s.x, z: s.z, rot: s.rot, w: 1.3, d: .9 } : { x: s.x, z: s.z, rot: s.rot, w: 2, d: 1.2 } },
    // Sprung im Kalender: alter Markt verschwindet, der passende steht gleich fertig da
    springe(d, h) { spr.call(this, d, h); const M = this.R('feste') === 0 ? null : this.marktZeit(); for (const v of this.villages) { if (v.dead || v.fm && M && v.fm.k === M.k) continue; if (v.fm) { for (const s of this.marktDinge(v)) { s.g = 0; for (const k of s.mat || []) this.add(v, k, 1) } for (const s of v.fm.S) { const B = this.marktFeld(s); this.w.setBlock(B, B.w, B.d, 0) } v.fm = null } if (M && M.ph === 1 && v.age >= 1 && this.of(v).length >= 5) { this.marktPlan(v, M); for (const s of this.marktDinge(v)) s.g = 1; for (const p of this.of(v)) p.fmn = 0 } v.fmT = 0 } },
    zumFest(k) { if (k !== 'advent') return zf.call(this, k); if (this.R('feste') === 0) this.reg = { ...this.reg, feste: 1 }; this.springe(ADVENT[0], ADVENT[1] + .05); this.weather.k = 'klar'; this.weather.snow = 0; for (const v of this.villages) if (!v.dead) this.festSchmuck(v); return ['advent', 'Weihnachtsmarkt'] }
  });
}
