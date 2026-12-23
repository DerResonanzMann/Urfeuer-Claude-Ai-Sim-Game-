// Spielmodi: Welten mit einem Ziel. Der Stand liegt in sim.ziel und wird mitgespeichert.
import { dist, clamp } from './world.js';
import { DAY } from './time.js';
import { STAND } from './stand.js';
// k, Symbol, Name, Text, Startwelt, Einstellungen
export const ZIELE = [
  ['', 'auge', 'Freies Spiel', 'Ohne Ziel, alles in deinem Tempo'],
  ['aufstieg', 'krone', 'Vom Fremden zum König', 'Du kommst mit nichts an und willst auf den Thron', 'welt', { orte: 2 }],
  ['familie', 'herz', 'Drei Generationen', 'Gründe eine Familie und spiel als dein Enkelkind weiter', 'welt', { orte: 2 }],
  ['winter', 'schnee', 'Drei Winter', 'Ein armes Dorf im Herbst, die Lager sind fast leer. Bring mindestens die Hälfte durch', 'welt', { orte: 1, season: 2 }],
  ['pest', 'segen', 'Die Seuche', 'Eine Krankheit breitet sich aus. Vier von fünf Menschen müssen überleben', 'stadt', { orte: 2 }],
  ['einheit', 'menschen', 'Ein Bund für alle', 'Mach alle Orte zu Verbündeten, oder besiege sie', 'welt', { orte: 3 }],
  ['zeit', 'blitz', 'Wettlauf der Zeit', 'Führ dein Dorf als erstes in die Moderne', 'welt', { orte: 3 }]];
export const FIGUR = new Set(['aufstieg', 'familie']);
export function extendZiel(Sim) {
  const tick = Sim.prototype.tick; Object.assign(Sim.prototype, {
    setZiel(k) {
      const V = this.villages.filter(v => !v.dead), v = V[0], z = this.ziel = { k, t0: this.t, v: v ? v.id : 0, n0: this.people.filter(p => p.state === 'live').length, w: 0, s: this.season };
      if (k === 'winter' && v) { for (const r of ['essen', 'fleisch', 'holz']) v.store[r] *= .12; v.zuzug = 0 } if (k === 'pest') { let n = 0; for (const o of V) o.zuzug = 0; for (const p of this.of(v)) if (p.age > 10 && n < Math.max(4, z.n0 * .14)) { p.ill = 1.6; n++ } this.chron(v, `In ${v.name} werden mehrere Menschen krank.`, 'tod', v) } if (k === 'einheit') { z.o = V.slice(1).map(o => o.id); for (const a of V) for (const b of V) if (a !== b) { a.fr = a.fr || {}; a.fr[b.id] = Math.min(50, a.fr[b.id] ?? 50) } }
    },
    zielStand() {
      const z = this.ziel; if (!z || !z.k) return null; const v = this.villages.find(v => v.id === z.v), live = this.people.filter(p => p.state === 'live').length, m = this.me && this.byId.get(this.me);
      if (z.k === 'aufstieg') { const s = m ? this.stand(m) : 0; return { x: m ? `${STAND[s][m.sex === 'f' ? 1 : 0]}, Stufe ${s + 1} von 5` : 'Tippe auf Laufen', p: s / 4, ok: s === 4 } }
      if (z.k === 'familie') { const g = m ? m.gen || 1 : 1, e = m && m.kids.some(i => this.byId.get(i)?.state === 'live'); return { x: `Generation ${g} von 3${!m ? '' : !m.partner && !e ? ', such dir jemanden' : !e ? ', noch kein Kind' : `, ${Math.floor(m.age)} Jahre alt`}`, p: (g - 1) / 2 + (e ? .2 : 0), ok: g >= 3 } }
      if (z.k === 'winter') return { x: `${z.w} von 3 Wintern, ${live} leben`, p: z.w / 3, ok: z.w >= 3, no: live < Math.max(2, z.n0 * .5) };
      if (z.k === 'pest') { const d = (this.t - z.t0) / DAY, kr = this.people.filter(p => p.state === 'live' && p.ill > 0).length; return { x: `${kr} krank, ${live} von ${z.n0} leben, noch ${Math.max(0, Math.ceil(12 - d))} Tage`, p: clamp(d / 12, 0, 1), ok: d >= 12, no: live < z.n0 * .8 } }
      if (z.k === 'einheit') { const O = (z.o || []).map(i => this.villages.find(o => o.id === i) || { dead: 1 }), n = O.filter(o => o.dead || (v?.fr?.[o.id] ?? 50) >= 80).length; return { x: `${n} von ${O.length} Orten verbündet`, p: O.length ? n / O.length : 0, ok: O.length > 0 && n === O.length, no: !v || v.dead } }
      if (z.k === 'zeit') { const o = this.villages.find(o => o !== v && !o.dead && o.age >= 5); return { x: `Zeitalter ${v ? v.age + 1 : 0} von 6`, p: v ? v.age / 5 : 0, ok: v && v.age >= 5, no: !v || v.dead || !!o } } return null
    },
    tick(dt) {
      tick.call(this, dt); const z = this.ziel; if (!z || !z.k || (this.zT = (this.zT || 0) - dt) > 0) return; this.zT = 2; if (z.k === 'winter') { if (z.s >= 3 && this.season < 1) { z.w++; if (z.w < 3) this.chron(null, `Winter ${z.w} ist überstanden.`, 'schnee') } z.s = this.season }
      if (z.k === 'pest' && !z.done) { const w = (this.t - z.t0) / DAY / 4 | 0; if (w > z.w && w < 3) { z.w = w; const v = this.villages.find(o => o.id === z.v); let n = 0; for (const p of this.of(v || {})) if (p.age > 10 && !(p.ill > 0) && !p.me && n < 4 && this.r() < .4) { p.ill = 1.6; p.imm = 0; n++ } this.chron(v, 'Eine neue Welle der Krankheit!', 'tod', v) } const L = this.people.filter(p => p.state === 'live'); for (const p of L) if (p.ill > .15) { if (!p.me) p.hp -= .13; for (const q of L) if (!(q.ill > 0) && !(q.imm > this.t) && !q.me && (p.inside && p.inside === q.inside || !p.inside && !q.inside && dist(p, q) < 3.2) && this.r() < .07) { q.ill = 1.5 + this.r() * .5; q.imm = this.t + DAY * 5 } } }
      if (z.done) return; const s = this.zielStand(); if (s && (s.ok || s.no)) { z.done = s.ok ? 1 : 2; this.emit('ziel', { ok: s.ok, z: z.k }); this.chron(null, s.ok ? 'Du hast das Ziel erreicht!' : 'Das Ziel ist verloren.', s.ok ? 'stern' : 'tod') }
    }
  })
}
