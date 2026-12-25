// Unter Tage: Wer im Bergwerk arbeitet, fährt eine richtige Schicht. Das Bergwerk wächst mit der Arbeit in die Tiefe und Breite.
// Selten bricht ein Stollen ein. Dann werden die Verschütteten von oben freigegraben
import { BD } from './data.js';
import { DAY } from './time.js';
import { DIS } from './nature.js';
const dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), clamp = (x, a, b) => Math.max(a, Math.min(b, x));
// Sohlen und Länge der Stollen links und rechts, in Metern ab Schacht
export const sohlen = b => clamp(1 + Math.floor((b.tf || 0) / 3), 1, 4);
export const laenge = (b, i, s) => clamp(5.5 + ((b.tf || 0) - (i - 1) * 3) * 1.7 + (s > 0 ? 1.1 : 0) + (b.id * 7 + i * 3) % 3 * .6, 5, 15);
DIS.grube = 'Grubenunglück';
export function extendGrube(Sim) {
  const P = Sim.prototype, { mineRock, villageTick, god, addVillage, destroy } = P; Object.assign(P, {
    god(k, x, z) { return k === 'grube' ? this.grubenunglueck(this.nurV || this.nearest(this.villages, { x, z }, q => !q.dead && this.has(q, 'mine')), 1) : god.call(this, k, x, z) },
    addVillage(...a) { const v = addVillage.apply(this, a); if (v) for (const b of v.b) if (b.k === 'mine' && b.tf === undefined) b.tf = clamp((v.age - 1) * 2.6 + this.rnd(0, 2), 0, 11); return v },
    destroy(b) { if (b.ung) this.grubeEnde(b, true); destroy.call(this, b) },
    // Eine Schicht: einfahren, abbauen, Loren gehen nach oben, zum Schluss kommt eine Ladung mit
    mineRock(p, v, k) {
      const M = this.has(v, 'mine'); if (!M || M.ung || this.full_(v, k) || p.cart || this.r() > (k === 'kohle' ? .92 : .72)) return mineRock.call(this, p, v, k); if (this.piles.some(q => q.k === k && q.n > 3 && !q.res && dist(q, v) < 70) && this.r() < .35) return mineRock.call(this, p, v, k);
      return this.schicht(p, v, M, k) || mineRock.call(this, p, v, k)
    },
    schicht(p, v, M, k) {
      const d = this.door(M, .3), T = this.rnd(30, 50); if (!this.reach(v, d)) return false; this.go(p, d.x, d.z, 0, .2); const w = this.work(p, k); this.act(p, 'mine', T, { tool: 'pick', start: () => { p.inside = M.id; p.gr = k }, every: 1.6, on2: () => this.emit('pick', { x: M.x, z: M.z, in: 1 }), free: () => { p.gr = p.gs = 0 }, end: () => { p.gr = p.gs = 0; this.leave(p); this.learn(p, k, .03); const n = this.carryN(p, k) + 1; this.add(v, k, n * (T / 8 * w - 1) * .3); if (v.age > 1 && this.r() < .3) this.add(v, 'stein', 1); M.tf = Math.min(12, (M.tf || 0) + .035 / (1 + (M.tf || 0) * .22)); if (!M.krist && M.tf > 7.4) { M.krist = 1; v.store.geld += 60; for (const q of this.of(v)) q.mood = Math.min(100, q.mood + 6); this.chron(v, `Tief unter ${v.name} stoßen die Bergleute auf eine Höhle voller Kristalle!`, 'stern', M) } p.carry = { k, n }; this.deliver(p, v) } }); p.why = v.age > 3 ? 'Fährt eine Schicht unter Tage' : 'Arbeitet im Bergwerk unter der Erde'; return true
    },
    unter(b) { return this.people.filter(p => p.inside === b.id && p.state === 'live') },
    grubenunglueck(v, by) {
      const M = v && this.has(v, 'mine'); if (!M || M.ung) return M ? 'Dort wird schon gerettet' : 'Dieses Dorf hat kein fertiges Bergwerk'; let L = this.unter(M); if (by && L.length < 2) { for (const p of this.frisch(v, M, 4 - L.length)) { this.abort(p); p.inside = M.id; L.push(p) } } if (!L.length) return 'Gerade arbeitet niemand im Bergwerk';
      const S = sohlen(M); M.ung = { t: 0, r: 0, i: 1 + (this.r() * S | 0), s: this.r() < .5 ? -1 : 1, L: [], h: [], n: L.length }; this.emit('quake', { x: M.x, z: M.z, q: .4 }); this.emit('collapse', { x: M.x, z: M.z, w: 4 }); this.chron(v, `Grubenunglück in ${v.name}! ${L.length === 1 ? L[0].first ? L[0].first + ' ist' : 'Ein Bergmann ist' : `${L.length} Bergleute sind`} verschüttet. Alle eilen zum Schacht.`, 'erde', M);
      for (const p of L) { this.abort(p); p.gr = 0; p.hp -= this.rnd(4, 26); p.cause = 'Grubenunglück'; if (p.hp <= 0) p.hp = this.r() < .35 ? 0 : 6; p.inside = M.id; p.dn = M.id; M.ung.L.push(p.id) } this.emit('disaster', { d: { k: 'grube' }, x: M.x, z: M.z }); return M
    },
    grubeEnde(b, weg) {
      const u = b.ung, v = this.villages.find(q => q.id === b.v); if (!u) return; b.ung = null; let leb = 0, tot = 0; const d = this.door(b, .8); for (const i of u.L) { const p = this.byId.get(i); if (!p) continue; if (p.dn === b.id) p.dn = 0; if (p.state !== 'live') { tot++; continue } leb++; this.abort(p); if (p.inside === b.id) { this.leave(p); p.x = d.x + this.rnd(-1.6, 1.6); p.z = d.z + this.rnd(-1, 1) } p.mood = Math.max(15, p.mood - 25); if (p.hp < 45 && this.leide) this.leide(p, 'bruch', .7); this.act(p, 'sit', 6) }
      for (const i of u.h) { const p = this.byId.get(i); if (p && p.dn === b.id) { p.dn = 0; this.abort(p); if (leb && p.state === 'live') this.act(p, 'jubel', 5) } } if (leb) this.emit('jubel', { x: b.x, z: b.z });
      if (v && !weg) this.chron(v, leb ? tot ? `${leb} Verschüttete in ${v.name} sind gerettet. Für ${tot === 1 ? 'einen' : tot} kam die Hilfe zu spät.` : `Alle Verschütteten in ${v.name} sind lebend gerettet!` : `Aus dem Bergwerk von ${v.name} kam niemand lebend heraus.`, leb ? 'herz' : 'tod', b)
    },
    grubeTick(v, b, dt) {
      const u = b.ung; u.t += dt; for (const i of u.L) { const p = this.byId.get(i); if (!p || p.state !== 'live') continue; if (p.inside !== b.id || !p.q[0]?.vsch) { this.abort(p); p.inside = b.id; p.dn = b.id; this.act(p, 'sit', 1e4, { imp: 1 }); if (p.q[0]) p.q[0].vsch = 1; p.why = 'Ist im Stollen verschüttet und wartet auf Hilfe' } p.hunger = Math.min(p.hunger, 80); p.thirst = Math.min(p.thirst, 80) }
      // Helfer graben im Wechsel am Schacht, Angehörige warten daneben
      u.h = u.h.filter(i => { const p = this.byId.get(i); return p && p.state === 'live' && p.dn === b.id }); const da = u.h.map(i => this.byId.get(i)); if ((u.hT = (u.hT || 0) - dt) < 0) { u.hT = 3; if (da.length < 9) for (const p of this.frisch(v, b, 9 - da.length)) { this.abort(p); p.dn = b.id; p.gw = u.h.length > 5 ? 1 : 0; u.h.push(p.id) } }
      for (const p of da) if (!p.q.length || !p.q[0].gru && !p.q.some(s => s.gru)) { const k = u.h.indexOf(p.id), q = this.local(b, p.gw ? (k - 6.5) * 1.5 : (k - 2.5) * .75, BD.mine.d / 2 + (p.gw ? 3.4 : .7 + k % 2 * .5)); if (!this.w.walk(q.x, q.z)) { p.dn = 0; continue } this.go(p, q.x, q.z, 1.4, .5); this.act(p, p.gw ? 'angry' : k % 3 === 2 ? 'eimer' : 'dig', this.rnd(4, 7), { tool: p.gw || k % 3 === 2 ? undefined : 'shovel', face: b, every: .95, on2: () => { if (!p.gw) this.emit('dig', { x: q.x, z: q.z }) }, end: () => { if (!p.gw && b.ung) b.ung.r = Math.min(1, b.ung.r + .022 * (v.age > 3 ? 1.5 : 1)) } }); if (p.q.length) p.q[p.q.length - 1].gru = 1; p.why = p.gw ? 'Bangt am Schacht um die Verschütteten' : 'Gräbt die Verschütteten frei' }
      if (u.t > DAY * .45 && (u.tT = (u.tT || 0) - dt) < 0) { u.tT = 20; for (const i of u.L) { const p = this.byId.get(i); if (p?.state === 'live' && this.r() < .12) p.hp -= 18 } }
      if (u.r >= 1 || u.t > DAY * 1.1 || !u.L.some(i => this.byId.get(i)?.state === 'live')) this.grubeEnde(b)
    },
    villageTick(v, dt) {
      villageTick.call(this, v, dt); if (v.dead) return; if ((v.gbT = (v.gbT || 0) - dt) < 0) { v.gbT = 5; v.gbM = this.has(v, 'mine')?.id || 0; const b = this.byId.get(v.gbM); if (b && b.tf === undefined) b.tf = clamp((v.age - 1) * 2.2, 0, 9); if (b && !b.ung && this.t > (this.gbN ?? (this.gbN = this.t + DAY * this.rnd(5, 12))) && this.disOn !== 0 && !v.crisis && !this.atWar(v) && this.unter(b).length > 1) { this.gbN = this.t + DAY * this.rnd(9, 22) * (v.age > 4 ? 1.8 : 1); if (this.r() < .6) this.grubenunglueck(v) } }
      const b = v.gbM && this.byId.get(v.gbM);
      // Eine kleine Mannschaft arbeitet immer unten, solange Platz im Lager ist und niemand hungert
      if (b && !b.ung && (v.gsT = (v.gsT || 0) - dt) < 0) { v.gsT = 4; const h = this.hour, n = this.of(v).length; if (h > 7 && h < 17.5 && n > 11 && !v.crisis && v.store.essen > n * .6 && !this.atWar(v)) { const da = this.people.filter(p => p.gs === b.id && p.state === 'live' && (p.inside === b.id || p.q.length)).length, soll = Math.min(6, 1 + Math.floor(n / 16) + (v.age > 3 ? 1 : 0)), k = this.full_(v, 'kohle') ? this.full_(v, 'stein') ? 0 : 'stein' : v.store.stein < v.store.kohle && !this.full_(v, 'stein') ? 'stein' : 'kohle'; if (k && da < soll) for (const p of this.frisch(v, b, soll - da, 17)) { if (['arzt', 'lehrer', 'soldat', 'baecker', 'polizist', 'feuerw'].includes(p.job)) continue; this.abort(p); if (this.schicht(p, v, b, k)) { p.gs = b.id; p.why = 'Fährt eine Schicht unter Tage' } } } }
      if (b?.ung) this.grubeTick(v, b, dt)
    }
  })
}
