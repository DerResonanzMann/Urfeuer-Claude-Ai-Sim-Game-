// Hausbau Stück für Stück, Bauplätze am Wegenetz, neue Wege aus Trampelpfaden, Dorfgestaltung
import { clamp, lerp, dist } from './world.js';
import { BD } from './data.js';
import { PARTS } from './parts.js';
import { DAY } from './time.js';
const TAU = Math.PI * 2, STONE = ['stein', 'quader'];
const NAMES = { holz: 'einen Stamm', stein: 'einen Stein', quader: 'einen Quader', bretter: 'ein Brett', balken: 'einen Balken', ziegel: 'Ziegel', glas: 'eine Scheibe', leder: 'Leder', eisen: 'ein Eisenteil', kohle: 'Kohle' };
const BRING = { balken: 'Balken', ziegel: 'Ziegel', glas: 'Glas', holz: 'Holz', stein: 'Steine', leder: 'Leder', kohle: 'Kohle', bretter: 'Bretter', quader: 'Quader', eisen: 'Eisen' };
export const PHASES = ['Fundament', 'Rohbau', 'Dach', 'Ausbau'];
export const partsOf = b => { const M = BD[b.k].m; return PARTS[M[b.m % Math.max(1, M.length)]] };
export const allesDa = b => { for (const k in b.cost) if ((b.got[k] || 0) < b.cost[k]) return false; return true };
export const phaseOf = b => { if (!b.done && b.prog === 0 && !allesDa(b)) return 'Material sammeln'; const P = partsOf(b); if (!P) return b.prog < .5 ? 'Boden' : 'Zaun'; let i = 0; for (const q of P.ph) if (b.prog >= q - 1e-6 && q < 1) i++; return PHASES[Math.min(3, i)] };

export function extendBuild(Sim) {
  Object.assign(Sim.prototype, {
    // Stückliste: Welches Material braucht welcher Bauschritt? Folgt der echten Bauteil-Reihenfolge des Modells.
    bill(b, keep) {
      const D = BD[b.k], P = partsOf(b), T = Object.entries(D.cost), n = T.reduce((s, e) => s + e[1], 0), left = { s: [], w: [] };
      for (const [k, c] of T) left[STONE.includes(k) ? 's' : 'w'].push([k, c]);
      const ns = left.s.reduce((a, e) => a + e[1], 0), cls = [];
      for (let i = 0; i < n; i++) cls.push(!ns ? 'w' : ns === n ? 's' : P ? P.cls[Math.min(63, (i + .5) / n * 64 | 0)] : 'w');
      const cs = cls.filter(c => c === 's').length, pick = (L, i, N) => { const t = (i + .5) / N * L.reduce((a, e) => a + e[1], 0); let a = 0; for (const [k, c] of L) { a += c; if (t < a) return k } return L[L.length - 1][0] };
      let is = 0, iw = 0; b.seq = cls.map(c => c === 's' ? pick(left.s, is++, cs) : pick(left.w, iw++, n - cs)); b.cost = {}; for (const k of b.seq) b.cost[k] = (b.cost[k] || 0) + 1;
      if (keep) for (const k in b.cost) b.got[k] = b.done ? b.cost[k] : Math.max(Math.min(b.got[k] || 0, b.cost[k]), this.used(b, k, Math.ceil(b.prog * b.seq.length - 1e-6)));
    },
    used(b, k, n) { let c = 0; for (let i = 0; i < n && i < b.seq.length; i++) if (b.seq[i] === k) c++; return c },
    unit(b) { return Math.min(b.seq.length - 1, Math.floor(b.prog * b.seq.length + 1e-6)) },
    // Standplatz am Rand der Baustelle, möglichst nah am nächsten Bauteil
    spotAt(b) {
      const D = BD[b.k], P = partsOf(b), c = P ? P.ctr[Math.min(63, this.unit(b) / b.seq.length * 64 | 0)] : [this.rnd(-D.w / 2, D.w / 2), this.rnd(-D.d / 2, D.d / 2)], hw = D.w / 2 + .45, hd = D.d / 2 + .45;
      let u = c[0] + this.rnd(-.7, .7), w = c[1] + this.rnd(-.7, .7);
      if (Math.abs(u) / hw > Math.abs(w) / hd) { u = Math.sign(u || 1) * hw; w = clamp(w, -hd, hd) } else { w = Math.sign(w || 1) * hd; u = clamp(u, -hw, hw) }
      return { ...this.local(b, u, w), f: this.local(b, c[0], c[1]) };
    },
    construct(p, v, nur) {
      const nw = !((v.free || 0) >= 1), hat = b => { let g = 0, c = 0; for (const k in b.cost) { c += b.cost[k]; g += Math.min(b.cost[k], b.got[k] || 0) } return g / Math.max(1, c) }, pr = b => (b.prio || 0) + (nw && BD[b.k].beds && !b.over ? 4.5 : 0) + (b.prog > 0 ? 2.5 : hat(b) * 2), L = nur ? [nur] : v.b.filter(b => !b.done && b.k !== 'mast' && this.darfBauen(p, v, b)).sort((a, b) => pr(b) - pr(a) || a.workers - b.workers);
      for (const b of L) {
        const D = BD[b.k], N = b.seq.length, ct = b.clear.map(i => this.w.trees[i]).find(t => { if (t.st === 0 && t.res && this.byId.get(t.res)?.rsv !== t) t.res = 0; return t.st === 0 && !t.res });
        if (ct) { if (this.reach(v, ct)) { this.chop(p, v, ct, null, 0); p.why = `Macht Platz für: ${D.n}`; return true } ct.st = 4; this.emit('tree', { t: ct }) }
        if (b.clear.some(i => this.w.trees[i].st < 3)) continue;
        if (!b.dug && D.w > 3 && !b.over && b.prog === 0) {
          if (b.dig && b.dig !== p.id && this.byId.get(b.dig)?.digs === b.id) continue; b.dig = p.id; p.digs = b.id;
          for (let i = 0; i < 3; i++) { const q = this.local(b, (D.w / 2 + .4) * [-1, 1, 0][i], i === 2 ? D.d / 2 + .5 : this.rnd(-1, 1)); this.go(p, q.x, q.z, 0, .5); this.act(p, 'hoe', 3, { tool: 'hoe', face: b, every: 1, on2: () => this.emit('dig', { x: q.x, z: q.z }), free: () => { p.digs = 0 } }) }
          this.do(p, () => { b.dug = 1; p.digs = 0 }); p.why = `Ebnet den Boden für: ${D.n}`; return true;
        }
        // Erst wenn wirklich alles Material an der Baustelle liegt, wird gebaut
        if (!this.allesDa(b)) { if (this.liefern(p, v, b)) return true; continue }
        const i = this.unit(b), r = b.seq[i];
        if (this.teile && !p.me) { const t = this.teilBau(p, v, b); if (t === 1) return true; if (t === 2) continue }
        // Material liegt bereit: genau dieses Teil verbauen
        if ((b.got[r] || 0) - this.used(b, r, i) > 0 && b.workers < 1 + N / 9) {
          const q = this.spotAt(b); let on = 1; const rel = () => { if (on) { on = 0; b.workers-- } }; b.workers++;
          this.go(p, q.x, q.z, 0, .4, { free: rel, fail: rel });
          this.act(p, 'hammer', 9, { tool: 'hammer', face: q.f, every: .75, free: rel, on2: () => this.emit('hammer', { x: q.x, z: q.z }), tick: d => {
            let left = d * this.work(p, 'bauen') / (2.2 * N); while (left > 0 && !b.done) { const j = this.unit(b), k = b.seq[j]; if ((b.got[k] || 0) - this.used(b, k, j) <= 0) return; const e = (j + 1) / N, m = Math.min(left, e - b.prog); b.prog += m; left -= m; if (b.prog >= e - 1e-6) { b.prog = e; this.emit('part', { b, r: k }); if (j + 1 >= N) { this.finish(b, v, p); return } } else return }
          }, end: () => { rel(); this.learn(p, 'bauen', .012) } }); p.why = `Verbaut ${NAMES[r]}: ${D.n}, ${phaseOf(b)}`; return true;
        }
        // Sonst das Material holen, das als Nächstes gebraucht wird
        const have = {}; for (let j = i; j < N; j++) {
          const k = b.seq[j]; if (have[k] === undefined) have[k] = (b.got[k] || 0) - this.used(b, k, i) + (b.inc?.[k] || 0); if (have[k]-- > 0) continue; if (v.store[k] < 1) { if (j > i + 6) break; continue }
          let miss = 1; for (let q = j + 1; q < N; q++) if (b.seq[q] === k) miss++; const q = this.storeP(v), n = Math.min(this.carryN(p, k) + 2, miss, Math.floor(v.store[k])); b.inc = b.inc || {}; b.inc[k] = (b.inc[k] || 0) + n; let held = 1; const rel = () => { if (held) { held = 0; b.inc[k] -= n } };
          this.go(p, q.x, q.z, 0, .5, { free: rel, fail: rel }); this.act(p, 'pickup', .9, { free: rel, end: () => { const m = Math.min(n, Math.floor(v.store[k])); v.store[k] -= m; if (m > 0) p.carry = { k, n: m, site: b.id } } });
          const s = this.local(b, (D.w / 2 + 1.1) * (STONE.includes(k) ? -1 : 1), this.rnd(-1, 1)); this.go(p, s.x, s.z, 0, .5, { free: rel, fail: rel });
          this.act(p, 'drop', .7, { face: b, free: rel, end: () => { rel(); if (p.carry) { b.got[k] = Math.min(b.cost[k], (b.got[k] || 0) + p.carry.n); p.carry = null; this.emit('drop', { x: s.x, z: s.z }) } } }); p.why = `Bringt ${BRING[k]} zur Baustelle: ${D.n}`; return true;
        }
      }
      if (L.length) {
        const m = {}; for (const b of L) for (const k in b.cost) if ((b.got[k] || 0) < b.cost[k] && v.store[k] < 1) m[k] = 1;
        const fuer = nur && BD[nur.k].beds ? 'Das eigene Haus' : 'Baustelle'; if (m.holz && this.j_holz(p, v)) { p.why = fuer + ' braucht Holz, fällt einen Baum'; return true } if (m.stein && this.j_stein(p, v)) { p.why = fuer + ' braucht Steine'; return true }
        if (this.vorstufe(p, v, m)) return true; if (m.leder && this.j_jagen(p, v) || m.bretter && this.j_saeger(p, v) || m.quader && this.j_metz(p, v) || m.eisen && this.j_schmelzer(p, v)) return true;
      }
      if (nur) return false; return !!(this.railWork(p, v) || this.roadWork(p, v));
    },
    // ---------- Bauplatz: bevorzugt an einem bestehenden Weg, Tür zum Weg. Ohne Anbindung kein Bauplatz.
    site(v, k) {
      if (k === 'laterne') return this.lampSpot(v); const D = BD[k], W = this.w;
      if (k === 'mine') { const c = this.nearest(W.rocks, v, o => o.k === 'coal' && o.n > 0 && this.reach(v, o), 120) || this.nearest(W.rocks, v, o => o.n > 0 && this.reach(v, o), 120); if (!c) return null; for (let i = 0; i < 40; i++) { const a = this.rnd(TAU), q = this.rnd(4, 11), x = c.x + Math.cos(a) * q, z = c.z + Math.sin(a) * q, rot = Math.atan2(v.x - x, v.z - z); if (this.fits(x, z, k, rot, 1)) return { x, z, rot } } return null }
      const R = (v.roads || []).filter(r => r.n >= r.pts.length * .5 && !(r.trade && r.pts.length > 60 && this.r() < .7)), max = 30 + v.b.length * 1.1; let best = null, bs = 1e9;
      const score = (x, z, s) => { s += W.slope(x, z) * 14 + W.wear[W.idx(x, z)] * 5; W.around(x, z, D.w * .75, t => { if (t.st < 3 && Math.hypot(t.x - x, t.z - z) < D.w * .75) s += t.keep ? 9 : 1.8 }); for (const u of this.villages) if (u !== v && !u.dead) s += Math.max(0, 60 - Math.hypot(u.x - x, u.z - z)); return s };
      if (R.length && !D.deco && k !== 'feld') for (let i = 0; i < 90; i++) {
        const r = this.pick(R), j = 1 + this.r() * (r.pts.length - 2) | 0, a = r.pts[j], b = r.pts[j + 1]; if (!a || !b) continue; const da = dist(a, v); if (da > max) continue;
        const q = Math.atan2(b.x - a.x, b.z - a.z) + (this.r() < .5 ? 1 : -1) * Math.PI / 2, o = D.d / 2 + this.rnd(1.7, 3), x = a.x + Math.sin(q) * o, z = a.z + Math.cos(q) * o, rot = q + Math.PI; if (!this.fits(x, z, k, rot, 1.25)) continue; const s = score(x, z, da + (D.w > 7 ? 4 : 0)); if (s < bs) { bs = s; best = { x, z, rot } }
      }
      if (!best) { let r0 = 5 + Math.max(D.w, D.d) / 2, r1 = 26 + v.b.length * 1.3; if (k === 'feld') { r0 += 9; r1 += 16 } const st = v.age >= 2 ? Math.PI / 8 : Math.PI / 14; for (let i = 0; i < 130; i++) { const a = this.rnd(TAU), q = lerp(r0, r1, Math.pow(this.r(), 1.35)), x = v.x + Math.cos(a) * q, z = v.z + Math.sin(a) * q, rot = Math.round(Math.atan2(v.x - x, v.z - z) / st) * st; if (!this.fits(x, z, k, rot, 1.7)) continue; const s = score(x, z, q); if (s < bs) { bs = s; best = { x, z, rot } } } }
      if (!best) return null; const d = { x: best.x + Math.sin(best.rot) * (D.d / 2 + 1), z: best.z + Math.cos(best.rot) * (D.d / 2 + 1) }; return W.path(v.x + 1.5, v.z + 1.5, d.x, d.z, 40000) ? best : null;
    },
    // ---------- Aus viel genutzten Strecken werden Wege
    useRoute(v, P) {
      if (!v || !P || !P.length || v.age < 1) return; const a = P[P.length - 1], d = dist(a, v); if (d < 14 || d > 75) return; const q = Math.round(a.x / 7) + ',' + Math.round(a.z / 7); v.use = v.use || {}; const n = v.use[q] = (v.use[q] || 0) + 1; if (n < 16 || (v.roads || []).length > 70) return; v.use[q] = 0;
      for (const r of v.roads || []) for (const t of r.pts) if (Math.hypot(t.x - a.x, t.z - a.z) < 6) return; if (this.w.block[this.w.idx(a.x, a.z)] || this.w.h(a.x, a.z) < .2) return; const c = (v.roads || []).length; this.road(v, { k: 'pfad', at: { x: a.x, z: a.z } });
      if (v.roads.length > c) this.chron(v, `${v.name}: Ein Trampelpfad wird viel genutzt und jetzt zum Weg ausgebaut.`, 'info', a);
    },
    // ---------- Bewohner gestalten ihr Dorf, jedes Dorf hat eine eigene Vorliebe
    taste(v) { return ['blumen', 'baeume', 'stein', 'fahnen'][(v.id * 7 + this.seed) % 4] },
    beautify(p, v) {
      if (v.age < 1 || v.crisis || this.t < (v.decT || 0) || p.mood < 50) return false; const n = this.of(v).length; if (v.b.some(b => !b.done && !BD[b.k].deco && b.prog === 0) && this.r() < .8) return false; const D = v.b.filter(b => BD[b.k].deco), pl = v.planted || 0; if (D.some(b => !b.done) || D.length + pl > (n * 1.15 + 3) * this.R('deko')) return false; const T = this.taste(v), c = k => D.filter(b => b.k === k).length;
      if (T === 'baeume' ? this.r() < .55 : this.r() < .2) { const s = this.roadSide(v, 2.4, .8); if (s) { v.decT = this.t + DAY * .12; this.go(p, s.x + .8, s.z, 0, .4); this.act(p, 'hoe', 4, { tool: 'hoe', face: s, every: 1, on2: () => this.emit('dig', s), end: () => { const t = this.w.mkTree(s.x, s.z, this.pick(['maple', 'birch', 'oak']), .75, .08); t.keep = 1; v.planted = (v.planted || 0) + 1; this.emit('newtree', { t }); p.mood = Math.min(100, p.mood + 6); this.note(p, 'Hat einen Baum im Dorf gepflanzt') } }); p.why = 'Pflanzt einen Baum am Weg'; return true } }
      const W = { blumenkuebel: 1.3, beet: .8, hecke: .6, parkbank: .8, fahne: .3, blumenbogen: .2, baumkuebel: 1, rundbeet: .6, ampelpfosten: .7, wegweiser: .8, vogelbad: .35 }; if (c('wegweiser') > n / 14) W.wegweiser = 0; if (c('vogelbad') > n / 16) W.vogelbad = 0; if (T === 'blumen') { W.blumenkuebel = 2.4; W.beet = 2.4; W.blumenbogen = .7 } if (T === 'stein') { W.springbrunnen = .9; W.hecke = 1.2; W.parkbank = 1.4 } if (T === 'fahnen') W.fahne = 2;
      if (v.age >= 2 && !c('springbrunnen')) W.springbrunnen = 1.1; if (v.age >= 3 && !c('pavillon')) W.pavillon = .8; if (c('springbrunnen')) W.springbrunnen = 0; if (c('fahne') > n / 8) W.fahne = 0;
      const L = Object.entries(W).filter(([k, w]) => w > 0 && BD[k].age <= v.age && Object.entries(BD[k].cost).every(([r, m]) => v.store[r] >= m + 6)); if (!L.length) return false; let x = this.r() * L.reduce((s, e) => s + e[1], 0), k = L[0][0]; for (const [q, w] of L) if ((x -= w) < 0) { k = q; break }
      const big = BD[k].w > 3, s = big ? this.plaza(v, k) : this.roadSide(v, BD[k].d / 2 + 1.25, 0, k); if (!s) { v.decT = this.t + DAY * .05; return false } v.decT = this.t + DAY * (big ? .5 : .16) / Math.max(.5, this.R('deko'));
      if (!big && this.make(p, v, k, s)) return true; const b = this.place(v, k, s.x, s.z, s.rot); b.by = p.id; this.note(p, `Verschönert ${v.name}: ${BD[k].n}`); this.act(p, 'point', 1.6, { face: b }); p.why = `Hat eine Idee: ${BD[k].n} fürs Dorf`; this.do(p, () => this.construct(p, v)); return true;
    },
    plaza(v, k) { let best = null, bs = 1e9; for (let i = 0; i < 60; i++) { const a = this.rnd(TAU), q = this.rnd(5, 24), x = v.x + Math.cos(a) * q, z = v.z + Math.sin(a) * q, rot = Math.atan2(v.x - x, v.z - z); if (q < bs && this.fits(x, z, k, rot, 1)) { bs = q; best = { x, z, rot } } } return best },
    roadSide(v, off, pad, k) {
      const R = (v.roads || []).filter(r => r.n >= r.pts.length && !r.trade && r.pts.length > 3), W = this.w; for (let i = 0; i < 26 && R.length; i++) {
        const q = this.pick(R), j = 1 + this.r() * (q.pts.length - 2) | 0, a = q.pts[j], b = q.pts[j + 1]; if (!b) continue; const an = Math.atan2(b.x - a.x, b.z - a.z), s = this.r() < .5 ? 1 : -1, x = a.x + Math.cos(an) * s * off, z = a.z - Math.sin(an) * s * off, id = W.idx(x, z);
        if (W.block[id] || W.rd[id] > .35 || W.soil[id] || W.h(x, z) < .7 || W.around(x, z, 2.2, t => t.st < 3 && Math.hypot(t.x - x, t.z - z) < 2.2)) continue; const rot = Math.atan2(a.x - x, a.z - z); if (!this.fits(x, z, k || 'laterne', rot, k ? .25 : pad)) continue; return { x, z, rot };
      } return null;
    }
  });
}
