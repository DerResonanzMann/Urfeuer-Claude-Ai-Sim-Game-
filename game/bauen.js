// Bauherren und Material: Ein eigenes Haus baut die Familie selbst, alles Gemeinsame der ganze Ort. Gebaut wird erst, wenn alles Material da ist
import { dist, clamp } from './world.js';
import { BD, RES } from './data.js';
import { DAY } from './time.js';
import { WOHN } from './wohnen.js';
import { allesDa } from './build.js';
const STONE = ['stein', 'quader', 'ziegel', 'glas'], SCHWER = { holz: 2, stein: 1.4, quader: 1.4, balken: 1.6 };
export const privat = b => BD[b.k].beds && !WOHN[b.k];
export function extendBauen(Sim) {
  const think = Sim.prototype.think, finish = Sim.prototype.finish, vt = Sim.prototype.villageTick; Object.assign(Sim.prototype, {
    allesDa,
    // Wem gehört das Haus, das gerade gebaut wird? null: der Ort baut gemeinsam
    bauherren(v, b) {
      if (!privat(b) || b.done) return null; if (b.over) { const L = this.of(v).filter(p => p.home === b.over); return L.length ? L : null } const h = b.fuer && this.byId.get(b.fuer); if (!h || h.state !== 'live' || h.v !== v.id) { b.fuer = 0; return null } const L = [h], s = h.partner && this.byId.get(h.partner); if (s && s.state === 'live' && s.v === v.id) L.push(s); for (const q of [...L]) for (const i of q.kids) { const c = this.byId.get(i); if (c && c.state === 'live' && c.v === v.id && !L.includes(c) && c.age < 26 && !c.partner) L.push(c) } if (b.wg) for (const i of b.wg) { const c = this.byId.get(i); if (c && c.state === 'live' && !L.includes(c)) L.push(c) } return L
    },
    // Familien ohne Zuhause übernehmen eine Baustelle. Dauert es zu lange, helfen die Nachbarn mit
    hausFuer(v) {
      const S = v.b.filter(b => !b.done && privat(b) && !b.over); if (!S.length) return; const nimm = new Set(S.map(b => b.fuer).filter(Boolean)); let G = null; for (const b of S) if (!b.fuer) { G = G || this.haushalte(v, this.of(v)).filter(g => !g.some(p => p.home && BD[this.byId.get(p.home)?.k]?.age > 0) && !g.some(p => nimm.has(p.id)) && g.some(p => p.age >= 16)).sort((a, b) => b.length - a.length); const g = G.shift(); if (!g) break; b.fuer = g[0].id; b.fuT = this.t; if (g.wg) b.wg = g.map(p => p.id); nimm.add(g[0].id) }
    },
    darfBauen(p, v, b) { const L = this.bauherren(v, b); return !L || L.includes(p) || !L.some(q => q.age >= 15 && !q.army && q.state === 'live') || this.t - (b.fuT || (b.fuT = this.t)) > DAY * (L.some(q => q.age >= 15 && !q.army && q.job !== 'soldat' && !(q.ill > 0)) ? 1.2 : 0) },
    eigenBau(p, v) { for (const b of v.b) if (!b.done && privat(b)) { const L = this.bauherren(v, b); if (L && L.includes(p)) return b } return null },
    // Alles, was an der Baustelle noch fehlt, möglichst in einer Fuhre: mit der Schubkarre gleich mehrere Sorten
    liefern(p, v, b) {
      const D = BD[b.k], S = v.store, inc = b.inc || (b.inc = {}), T = p.age < 15 ? 4 : v.age >= 1 && p.age >= 15 ? 17 : 6 + p.tal.kraft * 2, Z = {}; let pl = T, n = 0; for (const k in b.cost) { const f = b.cost[k] - (b.got[k] || 0) - (inc[k] || 0), w = SCHWER[k] || 1, m = Math.min(f, Math.floor(S[k] || 0), Math.max(n ? 0 : 1, Math.floor(pl / w))); if (m >= 1) { Z[k] = m; pl -= m * w; n += m } } if (!n) return false; const K = Object.keys(Z), karre = v.age >= 1 && p.age >= 15 && (n > 4 || K.length > 1) && this.karrenFrei(v); if (!karre && K.length > 1) for (const k of K.slice(1)) delete Z[k];
      for (const k in Z) inc[k] = (inc[k] || 0) + Z[k]; let held = 1; const rel = () => { if (!held) return; held = 0; for (const k in Z) inc[k] = Math.max(0, inc[k] - Z[k]) }, q = this.storeP(v), hart = STONE.includes(Object.keys(Z)[0]);
      this.go(p, q.x, q.z, 0, .5, { free: rel, fail: rel }); this.act(p, 'pickup', karre ? 1.8 : .9, { free: rel, end: () => { const X = {}; let m = 0; for (const k in Z) { const a = Math.min(Z[k], Math.floor(S[k])); if (a > 0) { S[k] -= a; X[k] = a; m += a } } if (!m) { this.abort(p); return } const [k, ...r] = Object.keys(X); if (karre) p.cart = { k, n: X[k], x: Object.fromEntries(r.map(o => [o, X[o]])), kr: 1 }; else p.carry = { k, n: X[k], site: b.id } } });
      const s = this.local(b, (D.w / 2 + 1.1) * (hart ? -1 : 1), this.rnd(-1, 1)); this.go(p, s.x, s.z, 0, .6, { free: rel, fail: rel });
      this.act(p, 'drop', karre ? 1.8 : .7, { face: b, free: rel, end: () => { rel(); const X = p.cart ? { [p.cart.k]: p.cart.n, ...p.cart.x } : p.carry ? { [p.carry.k]: p.carry.n } : {}; p.cart = null; p.carry = null; if (b.done || !v.b.includes(b)) { for (const k in X) this.add(v, k, X[k], 'r'); return } let w = 0; for (const k in X) { const g = Math.min(X[k], b.cost[k] - (b.got[k] || 0)); b.got[k] = (b.got[k] || 0) + g; if (X[k] > g) this.add(v, k, X[k] - g, 'r'); w += g * this.preisv(v, k) } if (privat(b) && b.fuer && p.geld > 2) { const z = Math.min(p.geld * .4, w * .3); p.geld -= z; this.zahl(v, 'Baustoffe verkauft', z) } this.emit('drop', { x: s.x, z: s.z }); if (allesDa(b)) { b.vollT = this.t; p.say = { x: this.pick(['Alles da, jetzt bauen wir!', 'Das Material ist komplett.', 'So, es kann losgehen!']), t: this.t + 3 } } } });
      const N = K.filter(k => Z[k]).map(k => RES[k]); p.why = `Bringt ${N.length > 1 ? N.slice(0, -1).join(', ') + ' und ' + N[N.length - 1] : N[0]} zur Baustelle: ${D.n}`; return true
    },
    villageTick(v, dt) { vt.call(this, v, dt); if (!v.dead && (v.bhT = (v.bhT || 0) - dt) < 0) { v.bhT = 4; this.hausFuer(v) } },
    finish(b, v, p) { const L = !b.over && this.bauherren(v, b); finish.call(this, b, v, p); b.inc = null; if (L && b.done) { for (const q of L) q.home = b.id; b.fam = L[0].fam; const n = L[0]; if (L.length > 1) this.chron(v, `Familie ${n.fam} zieht in ihr neues Haus: ${BD[b.k].n}.`, 'haus', b) } },
    // Wer ein eigenes Haus baut, arbeitet daran, sobald das Nötigste erledigt ist
    think(p) {
      if (!(p.cool > 0) && !p.me && !p.army && p.state === 'live' && p.age >= 15 && !p.inside && !p.carry && !p.cart && !p.car && !this.night && p.hunger < 65 && p.thirst < 65 && p.rest > 22 && !p.fix && p.job !== 'soldat' && p.cr !== this.t) { const v = this.V(p); if (v && !(v.crisis && v.foodDays < .7) && !v.dead && v.b.some(b => !b.done && b.fuer !== undefined || !b.done && b.over)) { const b = this.eigenBau(p, v); if (b && this.r() < .85) { p.cr = this.t; if (this.construct(p, v, b)) { if (!p.why.includes('eigene')) p.why = p.why.replace(BD[b.k].n, `das eigene ${BD[b.k].n === 'Hütte' || BD[b.k].n === 'Villa' ? 'Zuhause' : BD[b.k].n === 'Zelt' ? 'Zelt' : 'Haus'}`); return true } } } }
      return think.call(this, p)
    }
  });
}
