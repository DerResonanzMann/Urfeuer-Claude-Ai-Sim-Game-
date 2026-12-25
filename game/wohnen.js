// Wohnen: Jede Familie hat ihr eigenes Haus. Nur Wohnblock und Hochhaus haben mehrere Wohnungen.
import { BD } from './data.js';
import { DAY } from './time.js';
export const WOHN = { wohnblock: 5, hochhaus: 12 };
export const wohnungen = b => WOHN[b.k] || 1;
const jeWohnung = b => Math.max(2, Math.ceil((BD[b.k].beds || 0) / wohnungen(b)));
export function extendWohnen(Sim) {
  const addVillage = Sim.prototype.addVillage; Object.assign(Sim.prototype, {
    // Haushalte: Paar mit seinen Kindern, allein Erziehende, sonst Alleinstehende, die sich zu dritt zusammentun
    haushalte(v, L) {
      const by = i => { const q = this.byId.get(i); return q && q.state === 'live' && q.v === v.id ? q : null }, seen = new Set(), G = [], solo = []; for (const p of L) {
        if (seen.has(p.id) || p.age < 16) continue; const s = by(p.partner), kids = q => q.kids.map(by).filter(c => c && !seen.has(c.id) && (c.age < 16 || c.age < 26 && !by(c.partner) && !c.kids.length && c.home && c.home === q.home)); if (!s && !p.kids.some(k => by(k)?.age < 16)) continue; const g = [p]; seen.add(p.id); if (s && !seen.has(s.id)) { g.push(s); seen.add(s.id) } for (const q of [...g]) for (const c of kids(q)) { g.push(c); seen.add(c.id) } G.push(g)
      }
      for (const p of L) if (!seen.has(p.id)) { if (p.age >= 16) solo.push(p); else { const a = G.find(g => g[0].fam === p.fam) || G[0]; seen.add(p.id); a ? a.push(p) : solo.push(p) } }
      // Wohngemeinschaften bleiben zusammen, wenn sie schon zusammen wohnen
      solo.sort((a, b) => (a.home || 1e9) - (b.home || 1e9) || a.id - b.id); let g = null, h = -1; for (const p of solo) { if (!g || g.length >= 3 || p.home !== h && (h || g.length >= 3) && p.home) { g = []; G.push(g); g.wg = 1; h = p.home } g.push(p) } return G
    },
    // Freie Wohnungen je Haus
    frei_(v) { const F = new Map(); for (const b of v.b) if (b.done && BD[b.k].beds && !(b.fire > 0)) F.set(b, wohnungen(b)); return F },
    passt(g, b) { let k = 0; for (const p of g) if (p.age < 8) k++; return g.length - Math.min(2, k) <= (wohnungen(b) > 1 ? jeWohnung(b) + 1 : BD[b.k].beds) },
    housing(v, L) {
      const G = this.haushalte(v, L), F = this.frei_(v), rank = b => BD[b.k].age, put = (g, b) => { for (const p of g) p.home = b.id; F.set(b, F.get(b) - 1); g.b = b }; G.sort((a, b) => (a.wg || 0) - (b.wg || 0) || b.length - a.length); v.hh = G.length;
      // Wer schon wohnt, bleibt, solange die Wohnung frei und groß genug ist
      for (const g of G) { const n = {}; for (const p of g) if (p.home) n[p.home] = (n[p.home] || 0) + 1; for (const [id] of Object.entries(n).sort((a, b) => b[1] - a[1])) { const b = this.byId.get(+id); if (b && F.get(b) > 0 && this.passt(g, b)) { put(g, b); break } } }
      const best = g => { let r = null, bs = -1e9; for (const [b, f] of F) if (f > 0 && this.passt(g, b)) { const s = rank(b) * 2 - Math.max(0, jeWohnung(b) - g.length) * .5; if (s > bs) { bs = s; r = b } } return r };
      for (const g of G) if (!g.b) { let b = best(g); if (!b && g.length > 2) { b = null; let m = -1; for (const [x, f] of F) if (f > 0 && jeWohnung(x) > m) { m = jeWohnung(x); b = x } } if (b) put(g, b); else for (const p of g) p.home = 0 } else if (!g.wg && this.r() < .2) { const b = best(g); if (b && rank(b) > rank(g.b)) { F.set(g.b, F.get(g.b) + 1); put(g, b) } }
      // Jeder Erwachsene bekommt sein eigenes Haus: Wohngemeinschaften lösen sich auf, sobald etwas frei ist
      v.wgZ = 0; if (v.age >= 1) for (const g of G) if (g.wg && g.b) for (const p of g.slice(1)) { const b = best([p]); if (b) { p.home = b.id; F.set(b, F.get(b) - 1) } else v.wgZ++ }
      v.hw = G.reduce((s, g) => s + (g.b ? 0 : 1), 0); v.bc = null; this.guests(v, L)
    },
    // Wirksame Betten: bewohnte Häuser zählen so viel wie ihre Bewohner, freie Wohnungen je drei Plätze
    beds(v) { if (v.bc && v.bcT === this.t) return v.bc; const O = new Map(), H = this.byId; for (const p of this.people) if (p.home && p.state === 'live' && p.v === v.id) O.set(p.home, (O.get(p.home) || 0) + 1); let n = 0; for (const b of v.b) if (b.done && BD[b.k].beds) { const o = O.get(b.id) || 0, W = wohnungen(b); n += o + Math.max(0, W - Math.ceil(o / 3)) * (W > 1 ? 3 : Math.min(3, BD[b.k].beds)) } v.bcT = this.t; return v.bc = n },
    bedsAll(v) { let n = this.beds(v); for (const b of v.b) if (!b.done && BD[b.k].beds && !b.over) n += wohnungen(b) * 3; return n },
    betten(v) { let n = 0; for (const b of v.b) if (b.done) n += BD[b.k].beds || 0; return n },
    // Fertige Startorte: so viele Häuser, dass jede Familie ein eigenes hat
    addVillage(x, z, n, age = 0) { const v = addVillage.call(this, x, z, n, age); if (!v) return v; const L = this.of(v); for (let i = 0; i < 16; i++) { this.housing(v, L); if (!(v.hw > 0)) break; const k = age >= 5 ? this.pick(['villa', 'villa', 'wohnblock']) : ['zelt', 'huette', 'haus', 'stadthaus', 'haus'][age], s = this.site(v, k); if (!s) break; const b = this.place(v, k, s.x, s.z, s.rot, true); b.e = s.e; this.road(v, b) } if (age) this.buildAll(v); for (const p of L) { const h = this.byId.get(p.home); if (h && age >= 2) { const d = this.door(h, .9, this.rnd(-1.5, 1.5)); if (this.w.walk(d.x, d.z)) { p.x = d.x; p.z = d.z } } } return v }
  });
}
