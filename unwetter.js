// Extremwetter: klirrende Kälte, Gluthitze, Orkan, schweres Unwetter und Schneesturm. Kündigt sich an, trifft Ort und Menschen, und die handeln danach
import { BD } from './data.js';
import { DAY } from './time.js';
import { DIS } from './nature.js';
import { LEIDEN } from './alltag.js';
import { clamp, dist, HALF } from './world.js';
const TAU = Math.PI * 2;
// n Name, i Symbol, vor Vorwarnung in Sekunden, d Dauer in Tagen, k Wetterlage, T Verschiebung der Temperatur, w Wind, a Alarmtext, x Chronik, e Ende
export const EXT = {
  frost: { n: 'Extreme Kälte', i: 'schnee', vor: 16, d: [1, 1.9], k: 'klar', T: -17, w: .55, a: 'Wer draußen bleibt, erfriert.', x: 'Eisige Luft strömt ins Land. Holt Brennholz ins Haus!', e: 'Die klirrende Kälte lässt nach.' },
  glut: { n: 'Gluthitze', i: 'sonne', vor: 10, d: [1.2, 2.2], k: 'hitze', T: 7, w: .1, a: 'Mittags gehört jeder in den Schatten.', x: 'Eine Gluthitze legt sich über das Land. Bringt Wasser auf die Felder!', e: 'Endlich wird es kühler, die Gluthitze ist vorbei.' },
  orkan: { n: 'Orkan', i: 'wind', vor: 20, d: [.2, .3], k: 'regen', T: -2, w: 1.7, a: 'Sichert die Häuser und bleibt drinnen.', x: 'Der Himmel wird schwarz, ein Orkan zieht auf. Sichert Fenster und Türen!', e: 'Der Orkan ist vorbei. Alle kommen heraus und sehen sich die Schäden an.' },
  unwetter: { n: 'Schweres Unwetter', i: 'blitz', vor: 14, d: [.2, .32], k: 'gewitter', T: -3, w: 1.25, a: 'Blitze schlagen rund um die Orte ein.', x: 'Eine schwere Gewitterfront rollt heran. Alle ins Haus!', e: 'Das Unwetter ist abgezogen.' },
  schneesturm: { n: 'Schneesturm', i: 'schnee', vor: 16, d: [.35, .6], k: 'schnee', T: -7, w: 1.45, a: 'Man sieht die Hand vor Augen nicht.', x: 'Ein Schneesturm zieht auf. Niemand sollte jetzt noch weit hinausgehen!', e: 'Der Schneesturm hat sich gelegt.' }
};
for (const k in EXT) DIS[k] = EXT[k].n;
Object.assign(LEIDEN, { frost: 'Erfrierungen', hitz: 'Hitzschlag', brand: 'Brandwunde' });
const DRAUSSEN = new Set(['holz', 'stein', 'kohle', 'jagen', 'fischen', 'farm', 'bauen', 'forst', 'bruch', 'agrar', 'vieh', 'sammeln', 'metz', 'saeger', 'zimmer']), MUEH = /chop|pick|hoe|hammer|mine|saw|harvest|sense|schippen|schaufel|pave|csaw|chainsaw/;
const DIENST = new Set(['soldat', 'polizist', 'feuerw', 'arzt']), STURM = { orkan: 1, unwetter: 1, schneesturm: 1 };
export function extendUnwetter(Sim) {
  const P = Sim.prototype, { disaster, natureTick, weatherTick, temp_, think, body, work, spd, lightning, ignite, burnTree } = P;
  Object.assign(P, {
    disaster(k, x, z, by) {
      const E = EXT[k]; if (!E) return disaster.call(this, k, x, z, by); if (this.dis.some(d => EXT[d.k])) return null; const V = this.villages.filter(v => !v.dead), v = V.length ? this.nearest(V, x === undefined ? this.pick(V) : { x, z }, () => true) : { x: 0, z: 0 };
      const d = { id: this.uid++, k, x: v.x, z: v.z, t: 0, warn: by ? Math.min(8, E.vor) : E.vor, dur: DAY * this.rnd(...E.d), a: this.rnd(TAU), n0: this.stat.dead }; this.dis.push(d); this.chron(null, E.x, E.i, d); this.emit('disaster', { d, x: d.x, z: d.z }); this.xwL = this.people.filter(p => p.state === 'live' && !p.inside).map(p => p.id); return d
    },
    extrem() { if (this.xqT !== this.t) { this.xqT = this.t; this.xq = this.dis.find(d => EXT[d.k]) || null } return this.xq },
    temp_() { const d = this.extrem(); return temp_.call(this) + (d && !(d.warn > 0) ? EXT[d.k].T * clamp(Math.min(d.t / 8, (d.dur - d.t) / 8)) : 0) },
    weatherTick(dt) {
      const d = this.extrem(), w = this.weather; if (d) { const E = EXT[d.k]; if (!(d.warn > 0)) { w.k = E.k; w.t = Math.max(w.t, 3) } else if (STURM[d.k]) { if (w.k !== 'wolkig') w.k = 'wolkig'; w.t = Math.max(w.t, 3) } } weatherTick.call(this, dt);
      if (d && !(d.warn > 0)) { const E = EXT[d.k], f = Math.min(1, dt / 5); w.wind += (E.w - w.wind) * f; if (d.k === 'schneesturm') { w.fog += (.75 - w.fog) * f; w.snow += (1 - w.snow) * f } if (d.k === 'orkan') w.cloud += (1 - w.cloud) * f; if (d.k === 'glut') w.dry = Math.min(1, w.dry + dt / DAY * .6) }
    },
    natureTick(dt) {
      natureTick.call(this, dt); const d = this.extrem(); if (d) this.extremTick(d, dt); this.hausbrand(dt);
      if (this.xwL?.length) for (let i = 0; i < 3 && this.xwL.length; i++) { const p = this.byId.get(this.xwL.pop()); if (p && p.state === 'live' && !p.me && !p.army && !p.inside && !p.car && !p.bus && !p.wagon && !p.lieg && !/Lösch|Haus|Sturm/.test(p.why) && !DIENST.has(p.job) && !p.q.some(s => s.imp || s.free) && d && (STURM[d.k] || d.k === 'frost')) this.abort(p) }
      // Extreme kommen von selbst, passend zur Jahreszeit
      const f = this.disOn * (this.R ? this.R('zufall') : 1); if (!f || this.alive < 6) return; this.xwT = this.xwT ?? this.t + DAY * this.rnd(2, 4); if (this.t < this.xwT) return; this.xwT = this.t + DAY * this.rnd(2.6, 5.2) / f; if (this.dis.length || this.wars.length) { this.xwT = this.t + DAY * .5; return }
      const s = this.season | 0; this.disaster(this.pick([['unwetter', 'orkan', 'unwetter'], ['glut', 'unwetter', 'glut', 'unwetter'], ['orkan', 'unwetter', 'orkan'], ['frost', 'schneesturm', 'frost', 'schneesturm', 'orkan']][s] || ['unwetter']))
    },
    extremTick(d, dt) {
      if (d.over) { if (!d.endE) { d.endE = 1; const E = EXT[d.k], n = this.stat.dead - (d.n0 || 0); this.chron(null, E.e, E.i, d); this.weather.t = Math.min(this.weather.t, 1); this.nachSturm(d) } return } if (d.warn > 0) return; if (!d.los) { d.los = 1; this.xwL = this.people.filter(p => p.state === 'live' && !p.inside).map(p => p.id) }
      if (STURM[d.k] && !this.xwL?.length && (d.ru = (d.ru || 0) + dt) > 7) { d.ru = 0; this.xwL = this.people.filter(p => p.state === 'live' && !p.inside && !p.why.includes('Sturm') && !p.why.includes('Haus')).map(p => p.id) } if ((d.sx = (d.sx || 0) + dt) < 1) return; const sl = d.sx; d.sx = 0; const V = this.villages.filter(v => !v.dead);
      if (d.k === 'orkan' || d.k === 'schneesturm') { const o = d.k === 'orkan'; for (const v of V) { if (this.r() < (o ? .5 : .12) * sl) { const b = this.pick(v.b); if (b && b.k !== 'feuer' && b.k !== 'feld' && BD[b.k].w > 1.2) { const m = this.rnd(4, 15) * (b.si > this.t ? .3 : 1) * (BD[b.k].age > 3 ? .55 : b.k === 'zelt' ? 1.6 : 1); this.hitB(b, m); this.emit('collapse', { x: b.x, z: b.z, w: BD[b.k].w * .35 }) } } if (o && this.r() < .45 * sl) this.baumUm(d, v) } if (o && !d.aus) { d.aus = 1; for (const v of V) if (this.ka(v) >= 5 && v.strom && this.r() < .7) { v.aus = this.t + DAY * this.rnd(.12, .35); this.chron(v, `Der Orkan hat Leitungen in ${v.name} abgerissen. Der Strom fällt aus.`, 'blitz', v) } } }
      if (d.k === 'unwetter' && this.weather.rain > .3) { if (this.r() < .24 * sl && V.length) { const v = this.focus ? this.nearest(V, this.focus, () => true) : this.pick(V), q = this.r() < .6 ? v : this.pick(V); this.einschlag(q) } if (this.r() < .02 * sl) this.hagel = this.t + 9; for (const v of V) for (const b of v.b) if (b.rows && this.r() < .015) for (const r of b.rows) if (this.r() < .3) r.g *= .8 }
      if (d.k === 'frost') for (const v of V) { const n = v.ad || 1, e = sl / DAY, S = v.store, a = this.ka(v), k = a >= 5 ? 'energie' : a >= 4 && S.kohle > 2 ? 'kohle' : 'holz'; v.heiz = S[k] > 1 ? 1 : 0; S[k] = Math.max(0, (S[k] || 0) - n * e * (k === 'energie' ? .9 : .45)); if (!v.heiz && !d['h' + v.id]) { d['h' + v.id] = 1; this.chron(v, `In ${v.name} ist das Brennmaterial aufgebraucht, die Häuser kühlen aus.`, 'schnee', v) } }
      if (d.k === 'glut') for (const v of V) { const e = sl / DAY; v.store.wasser = Math.max(0, v.store.wasser - (v.ad || 1) * e * .5); for (const b of v.b) if (b.rows && !(b.nass > this.t)) for (const r of b.rows) if (r.s === 2) r.g = Math.max(.05, r.g - e * .3) }
    },
    // Der Wind drückt einen Baum um. Er kann ein Dach treffen oder jemanden, der noch draußen ist
    baumUm(d, v) {
      const o = { x: v.x + this.rnd(-60, 60), z: v.z + this.rnd(-60, 60) }, t = this.nearest(this.w.trees, o, t => t.st === 0 && t.g > .55 && !t.res, 22); if (!t) return; t.st = 1; t.ft = 0; t.fd = d.a + this.rnd(-.5, .5); this.actT.add(t); const L = 4.6 * t.s, x = t.x + Math.sin(t.fd) * L * .6, z = t.z + Math.cos(t.fd) * L * .6;
      for (const u of this.villages) for (const b of [...u.b]) if (BD[b.k].w > 2 && b.k !== 'feld' && Math.hypot(b.x - x, b.z - z) < BD[b.k].w / 2 + 1.6) { this.hitB(b, this.rnd(12, 26)); if (b.hp > 0) this.chron(u, `Ein Baum ist auf ein Dach gestürzt: ${BD[b.k].n} in ${u.name}.`, 'baum', b) }
      for (const p of this.people) if (p.state === 'live' && !p.inside && !p.me && Math.hypot(p.x - x, p.z - z) < 1.7) { p.hp = Math.max(9, p.hp - this.rnd(20, 45)); p.cause = 'Umgestürzter Baum'; this.verletzt(p, 'bruch', this.rnd(.7, 1), 'Wurde von einem umstürzenden Baum getroffen') }
    },
    // Blitze suchen sich hohe Ziele. Ab der Dampfzeit helfen Blitzableiter
    einschlag(v) {
      const B = v.b.filter(b => b.done && b.k !== 'feuer' && b.k !== 'feld' && BD[b.k].w > 2.4 && !(b.fire > 0)); if (B.length && this.r() < .3) { const b = this.pick(B), a = this.ka(v); if (a >= 4 && this.r() < (a >= 5 ? .82 : .6)) { this.emit('lightning', { x: b.x, z: b.z }); if (this.r() < .3) this.chron(v, `Der Blitzableiter hat gehalten: ${BD[b.k].n} in ${v.name}.`, 'blitz', b) } else { this.chron(v, `Der Blitz schlägt in ${v.name} ein: ${BD[b.k].n}!`, 'blitz', b); this.lightning(b.x, b.z) } return }
      const a = this.rnd(TAU), r = this.rnd(14, 70); this.lightning(clamp(v.x + Math.cos(a) * r, -HALF + 4, HALF - 4), clamp(v.z + Math.sin(a) * r, -HALF + 4, HALF - 4))
    },
    // Ein Blitz im trockenen Wald reicht für einen Waldbrand
    lightning(x, z, god) { lightning.call(this, x, z, god); const w = this.weather; if (!this.dis.some(d => d.k === 'brand') && this.r() < (god ? .8 : .12 + w.dry * .7) * (1 - w.rain * .55)) { const t = this.nearest(this.w.trees, { x, z }, t => t.st === 0 && t.burn > 0, 6); if (t) { t.fb = 1; const d = this.disaster('brand', x, z, 1); if (!d) t.fb = 0 } } },
    ignite(b) {
      if (b.fire > 0) return; const v = this.villages.find(q => q.id === b.v), L = v ? this.of(v) : [], drin = L.filter(p => p.inside === b.id && !p.me); ignite.call(this, b); if (!(b.fire > 0)) return; if (v) v.brT = this.t; b.lk = this.t + 3;
      for (const p of drin) { if (p.state !== 'live') continue; if (this.r() < .22) { p.hp = Math.max(12, p.hp - this.rnd(8, 26)); p.cause = 'Brand'; this.verletzt(p, 'brand', this.rnd(.4, .9), 'Hat sich beim Feuer verbrannt') } p.say = { x: this.pick(['Feuer! Alle raus!', 'Es brennt! Hilfe!', 'Raus hier, schnell!', 'Das Dach brennt!']), t: this.t + 4 }; if (p.age < 14) this.evade(p, b.x, b.z, 14, 'Rennt aus dem brennenden Haus') }
      let n = 0; for (const p of L) if (n < 3 && p.state === 'live' && !p.inside && dist(p, b) < 30 && p.age > 8 && this.r() < .4) { n++; p.say = { x: this.pick([`Es brennt! ${BD[b.k].n}!`, 'Holt Wasser!', 'Feuer! Feuer!', 'Bildet eine Kette zum Wasser!']), t: this.t + 4 } }
    },
    // Feuer springt auf Nachbarhäuser über, vor allem bei Holz und Wind
    hausbrand(dt) {
      if ((this.hbT = (this.hbT || 0) + dt) < 1) return; this.hbT = 0; const w = this.weather; for (const v of this.villages) { if (v.dead) continue; for (const b of v.b) { if (!(b.fire > 0)) { if (v.kette?.b === b.id) this.ketteEnde(v); continue } const a = this.ka(v); if (b.fire > .45) for (const c of v.b) { if (c === b || c.fire > 0 || !c.done || c.k === 'feuer' || c.k === 'feld' || BD[c.k].w < 2 || c.br > this.t) continue; const l = dist(b, c) - (BD[b.k].w + BD[b.k].d + BD[c.k].w + BD[c.k].d) / 4; if (l < 4 + w.wind * 2.5 && this.r() < .014 * b.fire * (a < 2 ? 1.8 : a < 4 ? 1.2 : .35) * (1 + w.wind * .8) * (1 - w.rain * .85) * (1 - Math.max(0, l) / 9)) { this.ignite(c); break } } if (b.lk && this.t > b.lk && !v.kette && a < 5) { b.lk = 0; this.ketteStart(v, b) } } }
    },
    // ---------- Löschkette: Eimer wandern von Hand zu Hand vom Wasser zum Feuer
    ketteStart(v, b) {
      const W = this.has(v, 'brunnen'), q = W ? this.door(W, .7) : this.nearest(this.w.shore, b, o => this.reach(v, o), 42); if (!q || dist(q, b) > 46) return; const R = Math.max(BD[b.k].w, BD[b.k].d) / 2 + 1.7, a = Math.atan2(q.x - b.x, q.z - b.z), e = { x: b.x + Math.sin(a) * R, z: b.z + Math.cos(a) * R }, L = dist(q, e), n = Math.max(2, Math.min(14, Math.round(L / 1.7) + 1)), H = this.of(v).filter(p => p.state === 'live' && p.age > 11 && p.age < 72 && !p.me && !p.army && !p.inside && !p.car && !p.bus && !p.lieg && !(p.ill > 0) && !p.q.some(s => s.imp) && dist(p, b) < 70).sort((x, y) => dist(x, b) - dist(y, b)).slice(0, n); if (H.length < 4) return;
      const K = v.kette = { b: b.id, cr: H.map(p => p.id), t: this.t, n: H.length }; H.forEach((p, i) => { const f = i / (H.length - 1), x = q.x + (e.x - q.x) * f, z = q.z + (e.z - q.z) * f, letzt = i === H.length - 1; this.abort(p); this.go(p, x, z, 1.45, .25, { imp: 1 }); this.act(p, letzt ? 'throwwater' : i ? 'eimer' : 'water', 75, { imp: 1, tool: 'bucket', face: letzt ? b : i ? { x: x + (e.z - q.z) * (i % 2 ? 1 : -1), z: z - (e.x - q.x) * (i % 2 ? 1 : -1) } : q, every: 1.7, on2: () => { if (!(b.fire > 0) || v.kette !== K) { if (p.q[0]) p.q[0].dur = 0; return } if (letzt) { p.at = 0; b.fire = Math.max(1e-6, b.fire - .055 - .014 * K.n); this.emit('splash', { x: b.x, z: b.z }) } if (this.r() < .05) p.say = { x: this.pick(['Weiter, weiter!', 'Nächster Eimer!', 'Nicht nachlassen!', 'Mehr Wasser!']), t: this.t + 2.2 } } }); p.why = 'Steht in der Löschkette' })
    },
    ketteEnde(v) { const K = v.kette; v.kette = null; for (const i of K.cr) { const p = this.byId.get(i); if (p && p.state === 'live' && p.why === 'Steht in der Löschkette') { this.abort(p); this.act(p, 'cheer', 2); p.mood = Math.min(100, p.mood + 6); p.ruf = (p.ruf || 0) + 1 } } },
    burnTree(t) { const n = t.burn; burnTree.call(this, t); if (t.burn > 0 && !(n > 0)) t.burn = this.rnd(20, 34) },
    // Wer einen Waldbrand am Ortsrand sieht, löscht mit oder bringt sich in Sicherheit
    waldbrandHilfe(p, v) {
      const D = this.dis.find(d => d.k === 'brand'); if (!D || p.age < 15 || p.age > 68 || p.tr.mut < .3) return false; const t = this.nearest(this.w.trees, p, t => t.burn > 3 && t.fb && dist(t, v) < this.townR(v) + 26 && (t.lo || 0) < 2, 60); if (!t) return false; const W = this.has(v, 'brunnen'), s = W ? this.door(W, .5) : this.nearest(this.w.shore, p, o => this.reach(v, o), 70); if (!s) return false; t.lo = (t.lo || 0) + 1; let on = 1; const f = () => { if (on) { on = 0; t.lo-- } };
      this.go(p, s.x, s.z, 1.4, .6, { free: f, fail: f }); this.act(p, 'water', 1, { tool: 'bucket', keep: 1, free: f }); const a = Math.atan2(p.x - t.x, p.z - t.z) + this.rnd(-.5, .5); this.go(p, t.x + Math.sin(a) * 2.6, t.z + Math.cos(a) * 2.6, 1.4, .5, { free: f, fail: f }); this.act(p, 'throwwater', 1, { tool: 'bucket', face: t, free: f, end: () => { f(); if (t.burn > 0) { t.burn = 0; t.fb = 0; this.emit('splash', { x: t.x, z: t.z }); this.emit('tree', { t }) } } }); p.why = 'Löscht den Waldbrand vor dem Ort'; return true
    },
    // ---------- Verhalten
    insHaus(p, v, dur, why, solange = () => true) {
      const gut = b => b && b.done && !(b.fire > 0) && b.hp > 22 && !b.over, eig = [p.home, p.nb].map(i => this.byId.get(i)).find(b => gut(b) && dist(b, p) < 130), b = eig || this.nearest(v.b, p, b => gut(b) && (BD[b.k].beds || ['halle', 'scheune', 'lager1', 'rathaus', 'gasthaus', 'schule', 'supermarkt', 'bahnhof'].includes(b.k)), 90); if (!b) return false; const d = this.door(b, .4); if (!this.reach(v, d)) return false; this.go(p, d.x, d.z, 1.4, .4);
      this.act(p, 'idle', dur, { start: () => { p.inside = b.id }, tick: () => { if ((b.fire > 0 || !solange()) && p.q[0]) p.q[0].dur = 0 }, end: () => { if (p.inside) this.leave(p) } }); p.why = why; return true
    },
    think(p) {
      const st = STURM[this.extrem()?.k]; if (!p.me && !p.army && !p.car && !p.bus && (st || !p.carry) && p.state === 'live' && !p.cart && !p.wagon && !p.inside && !p.lieg && !(p.cool > 0) && p.age > 3 && p.hunger < 80 && p.thirst < 84 && (this.dis.length || this.weather.k === 'gewitter')) { const v = this.V(p); if (v && !v.dead && !v.b.some(b => b.fire > 0)) { const d = this.extrem(); if (d ? this.wetterHandeln(p, v, d) : this.weather.k === 'gewitter' && this.weather.rain > .5 && !DIENST.has(p.job) && this.r() < .45 && this.insHaus(p, v, this.rnd(12, 24), 'Wartet drinnen, bis das Gewitter vorbei ist', () => this.weather.k === 'gewitter')) return; if (this.waldbrandHilfe(p, v)) return } } think.call(this, p)
    },
    wetterHandeln(p, v, d) {
      const vor = d.warn > 0, h = this.byId.get(p.home), an = () => this.dis.includes(d) && !d.over; if (STURM[d.k]) {
        if (vor) {
          if (h?.done && p.age > 14 && !(h.si > this.t) && !(h.siA > this.t) && dist(h, p) < 90) { h.siA = this.t + 25; const D = BD[h.k], s = this.r() < .5 ? -1 : 1, q = this.local(h, s * (D.w / 2 + .5), this.rnd(-.8, .8)); this.go(p, q.x, q.z, 1.4, .4); this.act(p, 'hammer', 5, { tool: 'hammer', face: h, every: .75, on2: () => this.emit('hammer', q), end: () => { h.si = this.t + DAY * .8 } }); p.why = h.k === 'zelt' ? 'Spannt das Zelt fest, bevor der Sturm kommt' : 'Vernagelt die Fensterläden vor dem Sturm'; return true }
          if (p.age > 14 && this.r() < .35) return false; return this.insHaus(p, v, d.warn + 12, p.age < 14 ? 'Muss vor dem Sturm ins Haus' : 'Bringt sich vor dem Sturm in Sicherheit', an)
        } if (DIENST.has(p.job)) return false; if (this.insHaus(p, v, this.rnd(22, 38), { orkan: 'Wartet im Haus, bis der Orkan vorbei ist', unwetter: 'Bleibt wegen des Unwetters im Haus', schneesturm: 'Bleibt im Haus, draußen tobt der Schneesturm' }[d.k], an)) return true; this.act(p, 'crouch', this.rnd(6, 11)); p.why = 'Duckt sich vor dem Sturm'; return true
      }
      if (d.k === 'frost') {
        if (vor || p.warm > 40) { if (h?.done && p.age > 14 && p.age < 66 && !(h.hz > this.t) && !(h.hzA > this.t) && v.store.holz > 4 && this.ka(v) < 5) { h.hzA = this.t + 60; const q = this.storeP(v), t = this.door(h, .9, .7); this.go(p, q.x, q.z, 1.1, .5); this.act(p, 'pickup', .9, { end: () => { if (v.store.holz >= 2) { v.store.holz -= 2; p.carry = { k: 'holz', n: 2, haus: h.id } } } }); this.go(p, t.x, t.z, 0, .4, { nd: 1 }); this.act(p, 'drop', .8, { face: h, end: () => { if (p.carry?.haus) { p.carry = null; h.hz = this.t + DAY * .7; this.emit('drop', t) } } }); p.why = 'Holt Brennholz ins Haus'; return true } }
        if (vor) return false; if (p.warm < 46) { this.warmUp(p, v); return true } if ((p.age < 14 || p.age > 62 || this.r() < .5) && this.insHaus(p, v, this.rnd(20, 34), 'Wärmt sich drinnen, draußen ist es bitterkalt', () => an() && p.hunger < 85)) return true; return false
      }
      if (d.k === 'glut' && !vor) {
        const H = this.hour; if (H < 10.5 || H > 17.5) return false; const x = this.r();
        if (p.age > 15 && p.age < 62 && x < .3) { const f = this.pick(v.b.filter(b => b.rows && !(b.nass > this.t))), W = this.has(v, 'brunnen'), s = f && (W ? this.door(W, .6) : this.nearest(this.w.shore, f, o => this.reach(v, o), 60)); if (s) { f.nass = this.t + 30; this.go(p, s.x, s.z, 0, .5); this.act(p, 'water', 1.4, { tool: 'bucket', keep: 1 }); for (let i = 0; i < 2; i++) { const q = this.local(f, this.rnd(-3, 3), this.rnd(-2, 2)); this.go(p, q.x, q.z, 0, .5); this.act(p, 'throwwater', 1.2, { tool: 'bucket', keep: !i, end: () => { f.nass = this.t + DAY * .5; for (const r of f.rows) if (r.s === 2) r.g = Math.min(1, r.g + .03); this.emit('splash', q) } }) } p.why = 'Gießt das Feld gegen die Dürre'; return true } }
        if (p.age > 13 && x < .42) { const a = this.of(v).find(q => q !== p && (q.age > 60 || q.age < 8) && q.thirst > 35 && !q.inside && !q.carry && dist(q, p) < 45 && !(q.wsB > this.t)); if (a && v.store.wasser > 1) { a.wsB = this.t + 60; const s = this.storeP(v); this.go(p, s.x, s.z, 0, .5); this.act(p, 'water', 1, { tool: 'bucket', keep: 1 }); this.go(p, a.x, a.z, 0, 1); this.act(p, 'chat', 2.2, { tool: 'bucket', face: a, end: () => { if (dist(p, a) < 4 && a.state === 'live') { a.thirst = 0; a.hitz = 0; v.store.wasser = Math.max(0, v.store.wasser - 1); this.remember(a, p, 12); a.say = { x: this.pick(['Das tut gut, danke dir.', 'Du bist ein Schatz.']), t: this.t + 3 } } } }); p.why = `Bringt ${a.name} Wasser gegen die Hitze`; return true } }
        if (x < .8) { let t = null, bd = 1e9; this.w.around(p.x, p.z, 34, q => { if (q.st === 0 && q.g > .7) { const e = dist(q, p); if (e < bd) { bd = e; t = q } } }); if (t) for (let i = 0; i < 6; i++) { const a = this.rnd(TAU), X = t.x + Math.cos(a) * 1.3, Z = t.z + Math.sin(a) * 1.3; if (this.w.walk(X, Z)) { this.go(p, X, Z, 0, .3); this.act(p, 'sit', this.rnd(14, 26), { tick: dt => { p.hitz = Math.max(0, (p.hitz || 0) - dt * .05) } }); p.why = 'Ruht sich im Schatten aus'; if (this.r() < .25) p.say = { x: this.pick(['Puh, keine Luft zum Atmen.', 'Heute arbeitet mittags keiner.', 'Hier lässt es sich aushalten.']), t: this.t + 3 }; return true } } }
        return this.insHaus(p, v, this.rnd(16, 28), 'Flieht vor der Mittagshitze ins Haus', an)
      } return false
    },
    body(p, dt) {
      body.call(this, p, dt); if (p.state !== 'live' || p.me) return; const x = this.extrem(); if (!x || x.warn > 0) { if (p.hitz) p.hitz = Math.max(0, p.hitz - dt * .03); return } const d = dt / DAY;
      if (x.k === 'frost' || x.k === 'schneesturm') { if (p.inside) { const h = this.byId.get(p.inside), v = this.V(p); if (h?.hz > this.t || v?.heiz) p.warm = Math.min(100, p.warm + d * 120) } else if (p.warm < 14 && !p.lei && this.r() < d * 6) { this.verletzt(p, 'frost', this.rnd(.4, .9), 'Hat sich Finger und Zehen erfroren') } }
      if (x.k === 'glut') { const h = this.hour, b = p.inside; if (!b && h > 10.5 && h < 18 && MUEH.test(p.anim)) p.hitz = (p.hitz || 0) + d * (3.2 + (p.age > 58 ? 2 : 0) + p.thirst / 60); else p.hitz = Math.max(0, (p.hitz || 0) - d * (b ? 9 : 4)); if (p.hitz > 1) { p.hitz = 0; p.hp = Math.max(14, p.hp - 34); p.cause = 'Hitzschlag'; this.verletzt(p, 'hitz', this.rnd(.7, 1), 'Ist mit einem Hitzschlag zusammengebrochen') } }
    },
    // Auch gewöhnliches Wetter bremst oder hilft bei der Arbeit draußen
    work(p, j) { const r = work.call(this, p, j); if (!DRAUSSEN.has(j)) return r; const w = this.weather, d = this.extrem(); let f = 1; if (w.rain > .4) f *= .84; if (w.snow > .5) f *= .8; if (w.wind > .9) f *= .85; if (d && !(d.warn > 0)) f *= d.k === 'frost' ? .68 : d.k === 'glut' && this.hour > 10.5 && this.hour < 18 ? .6 : 1; return r * f },
    spd(p) { const s = spd.call(this, p); if (p.car || p.inside || p.bus) return s; const w = this.weather; return s * (w.wind > 1.05 ? .84 : 1) * (this.extrem()?.k === 'schneesturm' && w.snow > .6 ? .82 : 1) },
    // Danach: hinausgehen, umsehen, aufräumen, über Schäden reden
    nachSturm(d) {
      if (!STURM[d.k]) return; for (const v of this.villages) { if (v.dead) continue; const K = this.king(v), S = v.b.filter(b => b.rep && b.hp < 75); if (S.length > 1) this.chron(v, `${v.name}: ${S.length} Gebäude sind beschädigt, alle packen beim Aufräumen an.`, 'haus', S[0]); let n = 0; for (const p of this.of(v)) { p.wetG = { k: d.k, t: this.t }; if (p.me || p.army || p.car || p.q.some(s => s.imp) || p.anim === 'sleep' || n > 12 || p.age < 8 || this.night) continue; n++; const o = S.length ? this.pick(S) : v; this.abort(p); if (o.k) { const q = this.door(o, 2.4, this.rnd(-2, 2)); this.go(p, q.x, q.z, 0, 1) } this.act(p, 'look', this.rnd(3, 6), { face: o }); if (o.k && this.r() < .6) this.act(p, 'gather', this.rnd(5, 9), { face: o, every: 1, on2: () => this.emit('dig', { x: p.x, z: p.z }) }); p.why = o.k ? 'Räumt nach dem Sturm auf' : 'Sieht nach, ob noch alles steht'; if (this.r() < .4) p.say = { x: this.pick(o.k ? ['Das wird viel Arbeit.', 'Zum Glück ist niemand drin gewesen.', 'Das bekommen wir wieder hin.'] : ['Ist es vorbei?', 'Noch mal Glück gehabt.', 'So etwas habe ich noch nie erlebt.']), t: this.t + 3.5 } } if (K && !K.me && S.length > 2) K.why = 'Verschafft sich einen Überblick über die Schäden' }
    }
  })
}
