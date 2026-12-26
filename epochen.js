// Antike und Zukunft: Regeln für die zwei neuen Epochen. Wie die Ritterzeit sind sie ein Abschnitt innerhalb eines Zeitalters,
// die Zählung 0 bis 5 bleibt also gleich und alte Spielstände laden wie bisher. Beide lassen sich über freigeben einzeln einschalten, sim.js schaltet sie für das Spiel ein
import { clamp, dist } from './world.js';
import { BD, RES, JOBS, JOBF } from './data.js';
import { DAY } from './time.js';
import { SZ } from './szenen.js';
import { KIT } from './war.js';
import { GP } from './wirtschaft.js';
export const FREI = { antike: 0, zukunft: 0 };
const bau = (n, age, w, d, cost, o = {}) => ({ n, age, m: [], w, d, cost, wp: [0, d / 2 - .8], ...o });
// Bauten mit Grundfläche und Material. Die Modelle dazu kommen aus der Bauapp und heißen genauso
const BAUTEN = {
  antike: {
    forum: bau('Forum', 2, 11, 9, { quader: 30, ziegel: 8, bretter: 6 }), tempel: bau('Tempel', 2, 14, 17, { quader: 34, ziegel: 8 }), therme: bau('Therme', 2, 14, 11, { quader: 26, ziegel: 16, holz: 10 }),
    weingut: bau('Weingut', 2, 9, 9, { bretter: 6, ziegel: 6, stein: 10 }, { job: 'winzer' }), oelmuehle: bau('Ölmühle', 2, 9, 9, { quader: 10, bretter: 5, ziegel: 5 }, { job: 'oeler' })
  },
  zukunft: {
    labor: bau('Forschungslabor', 5, 14, 10, { quader: 18, glas: 12, eisen: 14 }, { job: 'forscher' }), fusion: bau('Fusionskraftwerk', 5, 11, 10, { quader: 26, eisen: 22, glas: 8 }, { job: 'technik' }),
    drohnenhafen: bau('Drohnenhafen', 5, 9, 9, { quader: 14, eisen: 14, glas: 5 }, { job: 'pilot' }), gewaechsturm: bau('Gewächsturm', 5, 8, 8, { quader: 14, eisen: 12, glas: 16 }, { job: 'gruen' })
  }
};
const BERUFE = {
  antike: { winzer: ['Winzer', 'natur', 'Winzerin'], oeler: ['Ölmüller', 'handwerk', 'Ölmüllerin'] },
  zukunft: { forscher: ['Forscher', 'klug', 'Forscherin'], pilot: ['Drohnenlotse', 'klug', 'Drohnenlotsin'], gruen: ['Turmgärtner', 'natur', 'Turmgärtnerin'] }
};
const WAREN = { antike: { wein: ['Wein', .7], oel: ['Olivenöl', .6] }, zukunft: { chips: ['Bauteile', 1.6] } };
const WAFFEN = {
  antike: { legion: { n: 'Kurzschwert und Turmschild', w: 'sword', r: 1.5, d: 22, c: 1.05, a: 'slash', arm: .42, g: ['shield'] }, pilum: { n: 'Wurfspeer und Turmschild', w: 'spear', r: 2.1, d: 20, c: 1.15, a: 'stab', arm: .38, g: ['shield'] } },
  zukunft: { puls: { n: 'Pulsgewehr', w: 'rifle', r: 38, d: 26, c: 1.3, a: 'aim', s: 'ball', arm: .45, g: ['vest', 'mhelm'] } }
};
export const HEERE = { antike: ['legion', 'legion', 'pilum', 'bogen'], zukunft: ['puls', 'puls', 'puls'] };
// Erst hier werden Bauten, Berufe, Waren und Waffen im Spiel bekannt
export function freigeben(e) {
  FREI[e] = 1; Object.assign(BD, BAUTEN[e]); Object.assign(KIT, WAFFEN[e]); for (const k in WAREN[e]) { RES[k] = WAREN[e][k][0]; GP[k] = WAREN[e][k][1] } for (const j in BERUFE[e]) { const [m, t, f] = BERUFE[e][j]; JOBS[j] = [m, t]; JOBF[j] = f }
}
const EIGEN = new Set(Object.values(BAUTEN).flatMap(Object.keys)), low = (x, t) => clamp(1.15 - x / t, 0, 1.15), RUHE = DAY * 6, GEDULD = DAY * 16;
export function extendEpochen(Sim) {
  const P = Sim.prototype, { advance, epoche, kits, demand, villageTick, surplus, berufSoll, start } = P, laden = Sim.load;
  // Alte Spielstände kennen die neuen Waren und Berufe noch nicht
  Sim.load = d => { const s = laden.call(Sim, d); for (const e of ['antike', 'zukunft']) if (FREI[e]) { for (const v of s.villages) for (const k in WAREN[e]) v.store[k] = v.store[k] || 0; for (const p of s.people) if (p.skill) for (const j in BERUFE[e]) p.skill[j] = p.skill[j] || 0 } return s };
  Object.assign(P, {
    an(v) { return v.age === 2 && !!v.anT }, zu(v) { return v.age === 5 && !!v.zuT },
    epoche(v) { const e = epoche.call(this, v); return e === 'Weltkriegszeit' ? e : this.an(v) ? 'Antike' : this.zu(v) ? 'Zukunft' : e },
    kits(v, a) { return a === undefined && this.an(v) ? HEERE.antike : a === undefined && this.zu(v) ? HEERE.zukunft : kits.call(this, v, a) },
    // Neue Welt, die gleich in der Antike oder Zukunft beginnt: Die wichtigen Bauten stehen schon
    start(mode, c) {
      const r = start.call(this, mode, c), A = mode === 'antike'; if (!A && mode !== 'zukunft') return r; for (const v of this.villages) if (v.age === (A ? 2 : 5) && (A || !v.zuT)) { this.epocheStart(v, mode); v.wissen = Math.max(v.wissen, A ? 260 : 2500); for (const b of v.b) if (!A && BD[b.k].w > 3) b.sm = this.r() * .12; for (const b of v.b) if (b.k === 'haus' || b.k === 'stadthaus' || !A && ['villa', 'wohnblock', 'hochhaus'].includes(b.k)) b.ep = A ? 4 : 10; const n = this.of(v).length; for (const k of A ? ['forum', 'tempel', 'weingut', 'therme', 'oelmuehle'].slice(0, n > 20 ? 5 : 3) : ['labor', 'fusion', 'drohnenhafen', 'gewaechsturm']) { const b = this.epochenBau(v, k); if (b) this.finish(b, v) } Object.assign(v.store, A ? { wein: 12, oel: 10 } : { chips: 14, energie: Math.max(v.store.energie || 0, 80) }) } return r
    },
    // Waren und Können auch bei Orten und Menschen aus alten Spielständen anlegen
    epochenLager(v, e) { for (const k in WAREN[e]) v.store[k] = v.store[k] || 0; for (const p of this.of(v)) for (const j in BERUFE[e]) p.skill[j] = p.skill[j] || 0 },
    epocheStart(v, e) { const A = e === 'antike'; v[A ? 'anT' : 'zuT'] = this.t; v.epF = this.t + DAY * 1.5; this.epochenLager(v, e); for (const p of this.of(v)) { p.sk = null; p.vk = null; p.mood = clamp(p.mood + 8, 0, 100) } this.chron(v, A ? `Das Forum von ${v.name} steht. Die Antike beginnt!` : `${v.name} erforscht die Welt von morgen. Die Zukunft beginnt!`, 'krone', v); this.emit('age', { v }) },
    epochenBau(v, k) {
      if (!BD[k] || v.b.some(b => b.k === k)) return null; let s = this.site(v, k); if (!s) { const w = this.festwiese(v, BD[k].w + 2, BD[k].d + 2, 16, 110, 7); s = w && { x: w.x, z: w.z, rot: w.r } } if (!s) return null;
      const b = this.place(v, k, s.x, s.z, s.rot); b.prio = 6; if (s.e) { b.e = s.e; this.edgeRoad(v, ...s.e) } this.chron(v, `${v.name} beginnt mit dem Bau: ${BD[k].n}.`, 'haus', b); return b
    },
    // Aus der Handwerkszeit geht es über Forum und Antike in die Marktzeit. Wer kein Forum bauen kann, kommt nach einer Weile trotzdem weiter
    advance(v) {
      if (FREI.antike && v.age === 2 && !v.anW0) { v.anW = v.anW ?? this.t; if (!v.anT) { if (this.t - v.anW < GEDULD) return; v.anW0 = 1 } else if (this.t - v.anT < (['forum', 'therme', 'tempel', 'weingut', 'oelmuehle'].filter(k => this.has(v, k)).length > 3 ? RUHE : GEDULD)) return } advance.call(this, v)
    },
    demand(v) {
      const D = demand.call(this, v), n = this.of(v).length, S = v.store; if (FREI.antike && !v.crisis) { D.winzer = this.has(v, 'weingut') && this.season < 3 ? low(S.wein, 6 + n * .35) * .6 : 0; D.oeler = this.has(v, 'oelmuehle') ? low(S.oel, 6 + n * .3) * .55 : 0 }
      if (FREI.zukunft) { D.forscher = this.has(v, 'labor') ? low(S.chips, 10 + n * .2) * .7 : 0; D.pilot = this.has(v, 'drohnenhafen') ? .5 : 0; D.gruen = this.has(v, 'gewaechsturm') ? .5 + low(S.essen, n * 4) * .8 : 0 } return D
    },
    berufSoll(v) { const X = berufSoll.call(this, v), n = v.ad || 0; for (const j of ['winzer', 'oeler', 'forscher', 'pilot', 'gruen']) if (X[j]) X[j] = Math.min(X[j], j === 'pilot' ? 2 + n / 50 : 2 + n / 28); return X },
    // Am Betrieb ernten oder herstellen und die Ware ins Lager tragen
    erzeugen(p, v, k, was, n, dauer, anim, why, o = {}) {
      const b = this.has(v, k); if (!b || v.store[was] >= this.cap(v) - 2) return false; const D = BD[k], u = (this.r() - .5) * D.w * .6, q = this.local(b, u, D.d / 2 + 1), f = this.local(b, u, 0), j = D.job; if (!this.w.walk(q.x, q.z)) return false; this.go(p, q.x, q.z, 0, .4);
      this.act(p, anim, dauer / this.work(p, j), { face: f, tool: o.tool, every: 1.3, on2: () => this.emit(o.ev || 'rustle', q), end: () => { if (o.strom) { if (v.store.energie < o.strom) return; v.store.energie -= o.strom } p.carry = { k: was, n: Math.round(n * (.8 + p.skill[j] * .5)) }; this.learn(p, j, .02) } }); this.do(p, () => { if (p.carry?.k === was) this.deliver(p, v) }); p.why = why; return true
    },
    j_winzer(p, v) { return this.season < 3 && this.erzeugen(p, v, 'weingut', 'wein', 5, 9, 'gather', 'Erntet Trauben und keltert Wein', { tool: 'basket' }) },
    j_oeler(p, v) { return this.erzeugen(p, v, 'oelmuehle', 'oel', 5, 9, 'knead', 'Presst Oliven zu Öl') },
    j_gruen(p, v) { return this.erzeugen(p, v, 'gewaechsturm', 'essen', 14, 8, 'gather', 'Erntet im Gewächsturm, auch im Winter', { tool: 'basket', strom: 1 }) },
    j_forscher(p, v) { const S = v.store; return this.indoor(p, v, 'labor', 11, () => { v.wissen += .8; if (S.eisen > 3 && S.glas > 2 && S.energie > 2 && S.chips < this.cap(v) - 2) { S.eisen--; S.glas -= .5; S.energie--; this.add(v, 'chips', 2) } this.learn(p, 'forscher', .02) }, 'Forscht im Labor') },
    // Drohnen bringen Waren in Nachbarorte. Der Lotse belädt sie, sie fliegt allein und bringt etwas zurück
    j_pilot(p, v) {
      const b = this.has(v, 'drohnenhafen'); if (!b || (v.dr || []).length > 3 || this.weather.wind > 1.3 || v.store.energie < 4) return false; const o = this.villages.filter(q => q !== v && !q.dead && !this.atWar(q) && (v.fr?.[q.id] ?? 50) > 18).map(q => [q, this.surplus(v, q), dist(q, v)]).filter(x => x[1]).sort((a, b) => a[2] - b[2])[0]; if (!o) return false;
      const [V, k] = o, n = Math.min(12, v.store[k] | 0), s = this.storeP(v), d = this.door(b, 1.2); if (n < 2) return false; let da = 0; const weg = () => { if (da) { this.add(v, k, da, 'r'); da = 0; p.carry = null } }; this.go(p, s.x, s.z, 0, .5); this.act(p, 'pickup', 1.2, { end: () => { if (v.store[k] < n) { this.abort(p); return } v.store[k] -= n; this.aus(v, k, n); da = n; p.carry = { k, n, site: 1 } } });
      this.go(p, d.x, d.z, 0, .4, { free: weg, fail: weg }); this.act(p, 'drop', 1.2, { free: weg, face: b, end: () => { if (!da) return; da = 0; p.carry = null; v.store.energie = Math.max(0, v.store.energie - 1); (v.dr = v.dr || []).push({ id: this.uid++, x: b.x, z: b.z, y: 3, a: 0, z0: V.id, k, n, hin: 1, p: p.id }); this.emit('drohne', b); this.learn(p, 'pilot', .02) } }); p.why = `Belädt eine Drohne für ${V.name}`; return true
    },
    drohnen(v, dt) {
      const H = v.dr && v.dr.length && (this.has(v, 'drohnenhafen') || v); if (!H) return; for (const d of [...v.dr]) {
        const V = this.villages.find(o => o.id === d.z0 && !o.dead), Z = d.hin && V ? this.has(V, 'drohnenhafen') || this.storeB(V) || V : H; if (d.hin && !V) d.hin = 0; const dx = Z.x - d.x, dz = Z.z - d.z, L = Math.hypot(dx, dz), bo = this.w.h(d.x, d.z), soll = L < 14 ? bo + 2.5 + L * 1.4 : Math.max(bo, .5) + 22; d.y += clamp(soll - d.y, -5 * dt, 6 * dt); d.a = Math.atan2(dx, dz); const f = Math.min(L, (L < 14 ? 5 : 15) * dt); if (L > .2) { d.x += dx / L * f; d.z += dz / L * f }
        if (L < .6 && d.y < bo + 3.4) { const p = this.byId.get(d.p); if (d.hin && V) { this.verkauf(v, V, d.k, d.n, p); this.friend(v, V, 3); const r = this.surplus(V, v), m = r ? Math.min(12, V.store[r] | 0) : 0; if (m > 1) { V.store[r] -= m; this.aus(V, r, m); this.verkauf(V, v, r, m, p, 1); d.k = r; d.n = m } else d.n = 0; d.hin = 0; this.emit('coin', { x: d.x, z: d.z }) } else { if (d.n) this.add(v, d.k, d.n, 'im'); v.dr.splice(v.dr.indexOf(d), 1) } }
      }
    },
    // Wein und Öl gehen auch in den Handel
    surplus(v, o) { if (v.anT || v.zuT) for (const k of ['oel', 'wein', 'chips']) if ((v.store[k] || 0) > 18 && (o.store[k] || 0) < 14 && (this.an(o) || o.age > 2)) { o.store[k] = o.store[k] || 0; return k } return surplus.call(this, v, o) },
    // Ein fertiger Betrieb findet schnell jemanden: wer am besten passt und dessen Beruf gut besetzt ist, wechselt
    besetzen(v) { const C = this.zaehl(v); for (const e of ['antike', 'zukunft']) for (const k in BAUTEN[e]) { const j = BAUTEN[e][k].job; if (!BERUFE[e][j] || !FREI[e] || !this.has(v, k) || (C[j] || 0) >= 1 + (this.of(v).length > 70)) continue; const L = this.of(v).filter(p => p.age > 15 && p.age < 60 && !p.me && !p.army && !p.fix && p.id !== v.king && p.job !== 'soldat' && (!p.job || (C[p.job] || 0) > 2)).sort((a, b) => b.tal[JOBS[j][1]] - a.tal[JOBS[j][1]]); if (L[0]) { this.werde(L[0], v, j, 'weil der neue Betrieb jemanden sucht'); return } } },
    // Abends in die Therme, mit einem Becher Wein und Öl für die Haut
    thermen(v) {
      const b = this.has(v, 'therme'); if (!b || this.hour < 14 || this.hour > 20.5 || v.crisis) return; const L = this.frisch(v, b, 70).filter(p => p.age > 5 && !(p.thT > this.t)).slice(0, 2); for (const p of L) { p.thT = this.t + DAY * 1.3; this.abort(p); this.indoor(p, v, 'therme', this.rnd(16, 26), () => { const S = v.store; if (S.oel >= .3) S.oel -= .3; if (S.wein >= .3 && p.age > 15) S.wein -= .3; p.mood = Math.min(100, p.mood + 9); p.hp = Math.min(100, p.hp + 10); this.funUp(p, 30) }, 'Entspannt in der Therme') }
    },
    // Wettlauf zu Ehren der Stadt, der Sieger bekommt den Lorbeerkranz
    spiele(v) {
      if (this.szStoert(v) || (v.sz || []).length) return null; const pl = this.festwiese(v, 40, 14, 16, 130); if (!pl) return null; const K = this.frisch(v, pl, 160).filter(p => p.age > 16 && p.age < 38 && !p.preg && p.hp > 60 && p.id !== v.king).sort((a, b) => b.tal.kraft - a.tal.kraft).slice(0, 5); if (K.length < 3) return null;
      const Z = this.szene(v, 'spiele', { ...pl, max: DAY * .7 }); for (let u = -20; u <= 20; u += 2) for (const q of [-3, 0, 3]) { const c = this.aufW(pl, u, q); this.kuerzen(c.x, c.z, 2.2, 16, 1) } this.w.fleck?.(pl.x, pl.z, 22); this.szHol(Z, 'laeufer', K, 'Tritt bei den Spielen an', (p, i) => this.aufW(pl, -18, (i - (K.length - 1) / 2) * 1.5), { run: 1.3 }); const G = this.frisch(v, pl, 120, 4).filter(p => p.age > 4 && !K.includes(p)).slice(0, 18); this.szHol(Z, 'gast', G, 'Schaut bei den Spielen zu', (p, i) => this.aufW(pl, (i - G.length / 2) * 1.6, 5.6 + (i % 2) * .9), { run: 1.2 }); this.chron(v, `${v.name} feiert Spiele zu Ehren der Stadt!`, 'krone', pl); this.emit('horn', pl); return Z
    },
    // Lichtschau: Drohnen zeichnen nachts Figuren an den Himmel. Gibt den Ort der Drohne i zur Zeit t
    lichtPunkt(Z, i, t) { const n = 48, f = Math.floor(t / 9) % 3, k = clamp((t % 9) / 2.2), P = q => { const a = i / n * 6.283; return q === 0 ? [Math.sin(a) * 9, Math.cos(a) * 9] : q === 1 ? [Math.sin(a) ** 3 * 9.5, 7.6 * Math.cos(a) - 3 * Math.cos(2 * a) - 1.2 * Math.cos(3 * a) - .6 * Math.cos(4 * a)] : [Math.sin(a) * (i % 2 ? 10 : 4.4), Math.cos(a) * (i % 2 ? 10 : 4.4)] }, A = P((f + 2) % 3), B = P(f), e = k * k * (3 - 2 * k), u = A[0] + (B[0] - A[0]) * e; return { x: Z.x + Math.sin(Z.r) * u, z: Z.z + Math.cos(Z.r) * u, y: this.w.h(Z.x, Z.z) + 17 + A[1] + (B[1] - A[1]) * e } },
    lichtschau(v) { if (this.szStoert(v) || (v.sz || []).length || this.weather.wind > .9 || !this.has(v, 'drohnenhafen')) return null; const pl = this.festwiese(v, 16, 12, 14, 120); if (!pl) return null; const G = this.frisch(v, pl, 120, 4).filter(p => p.age > 4).slice(0, 24); if (G.length < 6) return null; const Z = this.szene(v, 'lichtschau', { ...pl, max: DAY * .5 }); this.szHol(Z, 'gast', G, 'Schaut sich die Lichtschau an', (p, i) => this.kreisum(pl, i, G.length, 3 + (i % 3) * 1.3, 0), { run: 1.2 }); this.chron(v, `Lichtschau über ${v.name}!`, 'stern', pl); return Z },
    villageTick(v, dt) {
      villageTick.call(this, v, dt); if (v.dead || !FREI.antike && !FREI.zukunft) return; if (v.dr) this.drohnen(v, dt); if ((v.epT = (v.epT || 0) - dt) > 0) return; v.epT = 5; for (const p of this.of(v)) if (p.kranz && p.kranz < this.t) { p.kranz = 0; p.vk = null } this.besetzen(v); const n = this.of(v).length, ruhig = !v.crisis && !v.b.some(b => !b.done && EIGEN.has(b.k));
      if (FREI.antike && v.age === 2) {
        if (!v.anT) { if (v.anW0) return; if (this.has(v, 'forum')) this.epocheStart(v, 'antike'); else if (n > 14 && ruhig && v.wissen > 200 && this.has(v, 'steinmetz') && this.has(v, 'ziegelei') && !(v.foT > this.t)) { v.foT = this.t + DAY * .5; this.epochenBau(v, 'forum') } return }
        if (ruhig && !(v.foT > this.t)) { v.foT = this.t + DAY * .4; const k = ['weingut', 'oelmuehle', 'therme', 'tempel'].find(k => !v.b.some(b => b.k === k)); if (k) this.epochenBau(v, k) } this.thermen(v); if (!this.night && this.hour > 9 && this.hour < 14 && this.season < 3 && this.t > (v.epF || 0) && this.R('feste') !== 0) v.epF = this.t + (this.spiele(v) ? DAY * this.rnd(6, 10) : DAY * .3)
      } else if (v.age > 2 && this.has(v, 'therme')) this.thermen(v)
      if (FREI.zukunft && v.age === 5) {
        if (!v.zuT) { if (this.ka(v) < 5 || n < 24 || v.wissen < 2400) return; if (this.has(v, 'labor')) this.epocheStart(v, 'zukunft'); else if (ruhig && !(v.foT > this.t)) { v.foT = this.t + DAY * .5; this.epochenBau(v, 'labor') } return }
        if (this.has(v, 'fusion')) v.store.energie = Math.min(400, v.store.energie + 3.5); if (ruhig && !(v.foT > this.t)) { v.foT = this.t + DAY * .4; const k = ['fusion', 'gewaechsturm', 'drohnenhafen'].find(k => !v.b.some(b => b.k === k)); if (k) this.epochenBau(v, k) } if ((this.hour > 20.5 || this.hour < 1) && this.t > (v.epF || 0) && this.R('feste') !== 0) v.epF = this.t + (this.lichtschau(v) ? DAY * this.rnd(6, 10) : DAY * .3)
      }
    }
  });
  SZ.spiele = function (v, Z, dt) {
    const K = this.szL(Z, 'laeufer'), G = this.szL(Z, 'gast'), zu = a => { for (const p of G) if (p.da === Z.id) this.pose(p, a ? ['jump', 'cheer', 'klatschen'][p.id % 3] : (this.t * .3 + p.id * .7) % 5 < 1 ? 'cheer' : 'watch', this.aufW(Z, Z.bl || 0), dt) }; if (K.length < 2) return this.szEnde(v, Z); const lane = i => (i - (K.length - 1) / 2) * 1.5;
    if (Z.ph === 'sammeln') { zu(); if (K.every(p => p.da === Z.id) && Z.t > 6 || Z.t > 70) this.szPh(Z, 'start'); return }
    if (Z.ph === 'start') { zu(); let ok = 1; K.forEach((p, i) => { if (!this.schreite(p, { ...this.aufW(Z, -18, lane(i)), r: Z.r }, dt, 1.6, 'idle')) ok = 0 }); if (ok && Z.t > 3 || Z.t > 25) { this.emit('horn', { x: Z.x, z: Z.z }); Z.tp = K.map(p => 4.6 + p.tal.kraft * 1.1 + p.tr.mut * .3 + this.r() * .7); this.szPh(Z, 'lauf') } return }
    if (Z.ph === 'lauf') { zu(Z.t > 4); Z.bl = -18 + Z.t * 5.2; K.forEach((p, i) => { if (this.schreite(p, { ...this.aufW(Z, 18, lane(i)), r: Z.r }, dt, Z.tp[i] * (.75 + .25 * Math.min(1, Z.t / 1.5)), 'idle', 'run') && !Z.sg) Z.sg = p.id }); if (Z.sg && Z.t > 9 || Z.t > 20) { Z.sg = Z.sg || K[0].id; this.szPh(Z, 'ehre') } return }
    zu(1); const s = this.byId.get(Z.sg); if (!s || s.dn !== Z.id) return this.szEnde(v, Z, 8); this.schreite(s, { ...this.aufW(Z, 0, 3.4), r: Z.r + Math.PI / 2 }, dt, 1.8, 'jubel'); K.forEach((p, i) => { if (p !== s) this.schreite(p, { ...this.aufW(Z, (i - 2) * 1.4, -.5), r: Z.r + Math.PI / 2 }, dt, 1.5, 'klatschen') });
    if (!Z.eh && Z.t > 11) { Z.eh = 1; s.kranz = this.t + DAY; s.vk = null; s.ruf = (s.ruf || 0) + 18; this.note(s, 'Gewinnt den Wettlauf bei den Spielen'); this.chron(v, `${this.full(s)} gewinnt den Wettlauf und trägt den Lorbeerkranz.`, 'krone', s); this.sag(s, ['Für die Stadt!', 'Was für ein Lauf!'], 3); this.emit('konfetti', { x: s.x, z: s.z }) } if (Z.t > 17) this.szEnde(v, Z, 12)
  };
  SZ.lichtschau = function (v, Z, dt) {
    const G = this.szL(Z, 'gast'), da = G.filter(p => p.da === Z.id); if (Z.ph === 'sammeln') { for (const p of da) this.pose(p, 'watch', Z, dt); if (da.length > G.length * .6 && Z.t > 8 || Z.t > 60) this.szPh(Z, 'schau'); return }
    for (const p of da) this.pose(p, (Z.t + p.id) % 9 < 2 ? 'cheer' : 'watch', Z, dt); if (Math.floor(Z.t / 9) !== Z.i && da.length) { Z.i = Math.floor(Z.t / 9); this.sag(this.pick(da), ['Seht nur!', 'Wie schön!', 'Ein Stern!', 'Das sind lauter Drohnen!'], 3) } if (Z.t > 54) this.szEnde(v, Z, 12)
  };
}
