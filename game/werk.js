// Neue Werkstätten mit Vorstufen (Balken, Ziegel, Glas, Möbel) und das Bauen Teil für Teil mit Leiter und Gerüst
import { clamp, lerp, dist } from './world.js';
import { BD } from './data.js';
import { partsOf, phaseOf } from './build.js';
// Welche Werkstatt stellt welchen Baustoff her? Ohne sie plant der Ort keine Gebäude, die ihn brauchen
export const QUELLE = { bretter: 'saegewerk', balken: 'zimmerei', quader: 'steinmetz', ziegel: 'ziegelei', glas: 'glashuette' };
const TEIL = { holz: 'einen Stamm', balken: 'einen Balken', bretter: 'ein Brett', stein: 'einen Stein', quader: 'einen Quader', ziegel: 'Ziegel', glas: 'eine Glasscheibe', eisen: 'ein Eisenteil', leder: 'Leder', kohle: 'Kohle' };
const HART = ['stein', 'quader', 'ziegel'];
export function extendWerk(Sim) {
  const construct = Sim.prototype.construct; Object.assign(Sim.prototype, {
    j_zimmer(p, v) { return this.shop(p, v, 'zimmerei', { holz: 3 }, { balken: 4 }, 8, 'hammer', 'Behaut Stämme zu Balken', { ev: 'hammer', tool: 'axe', every: .8, power: 1 }) || (v.store.holz < 3 && this.j_holz(p, v)) },
    j_ziegler(p, v) { return this.shop(p, v, 'ziegelei', { lehm: 4, holz: 1 }, { ziegel: 7 }, 9, 'knead', 'Formt und brennt Ziegel aus Lehm', { ev: 'rustle', every: 1 }) || (v.store.lehm < 4 ? this.j_lehm(p, v) : v.store.holz < 1 && this.j_holz(p, v)) },
    j_glaser(p, v) { return this.shop(p, v, 'glashuette', { stein: 2, kohle: 1 }, { glas: 5 }, 9, 'hoe', 'Schmilzt Quarz und zieht Glasscheiben', { ev: 'anvil', tool: 'hoe', every: 1.5, power: 1 }) || (v.store.kohle < 1 ? this.j_kohle(p, v) : v.store.stein < 2 && this.j_stein(p, v)) },
    j_tischler(p, v) { return this.shop(p, v, 'tischlerei', { bretter: 3 }, { moebel: 2 }, 9, 'saw', 'Tischlert Stühle, Tische und Schränke', { ev: 'saw', every: 1.2, power: 1 }) || (v.store.bretter < 3 && this.has(v, 'saegewerk') && this.j_saeger(p, v)) },
    // Lehm gibt es am Ufer
    j_lehm(p, v) { if (this.full_(v, 'lehm')) return false; const s = this.nearest(this.w.shore, v, o => !(o.res && this.byId.get(o.res)?.rsv === o) && !o.bad, 130); if (!s) { this.add(v, 'lehm', 0); return this.mineRock(p, v, 'stein') } if (!this.reach(v, s)) { s.bad = 1; return false } this.reserve(p, s); this.go(p, s.x, s.z, 0, .2); this.act(p, 'hoe', 6 / this.work(p, 'ziegler'), { tool: 'hoe', face: { x: s.fx, z: s.fz }, every: 1, on2: () => this.emit('dig', { x: lerp(s.x, s.fx, .4), z: lerp(s.z, s.fz, .4) }), end: () => { s.res = 0; p.rsv = null; p.carry = { k: 'lehm', n: 6 + Math.round(p.tal.kraft * 4) }; this.learn(p, 'ziegler', .008); this.deliver(p, v) } }); p.why = 'Sticht Lehm am Ufer'; return true },
    // Fehlt dem Ort eine Werkstatt für diesen Bau?
    fehlt(v, k) { for (const r in QUELLE) if ((BD[k].cost[r] || 0) > v.store[r] && !this.has(v, QUELLE[r])) return true; return false },
    // Reicht der Rohstoff nicht, wird er erst hergestellt
    vorstufe(p, v, m) { return !!(m.balken && this.j_zimmer(p, v) || m.ziegel && this.j_ziegler(p, v) || m.glas && this.j_glaser(p, v)) },
    // ---------- Teil für Teil: jedes Bauteil wird einzeln vom Stapel geholt, an seine Stelle getragen und dort befestigt
    teilZahl(b) { const P = partsOf(b), N = b.seq.length; return P ? BD[b.k].beds && BD[b.k].beds < 12 ? clamp(P.parts, Math.min(N, 26), 44) : clamp(P.parts, N, Math.max(N, Math.min(64, Math.round(N * 1.25)))) : N },
    teilBau(p, v, b) {
      const D = BD[b.k], P = partsOf(b); if (!P || D.w < 3 || p.lv || b.k === 'feld' || D.w > 40) return 0; const K = this.teilZahl(b), N = b.seq.length, tj = b.tj || (b.tj = {}), td = b.td || (b.td = {}), f0 = Math.ceil(b.prog * K - 1e-4); let j = -1, k = null;
      for (let i = f0; i < Math.min(K, f0 + 9); i++) { if (td[i] || tj[i] && this.byId.get(tj[i])?.tb === b.id) continue; const u = Math.min(N - 1, Math.floor((i + .5) / K * N)), r = b.seq[u]; if ((b.got[r] || 0) - this.used(b, r, u) <= 0) break; j = i; k = r; break }
      if (j < 0) return 0; if ((b.workers || 0) >= 2 + K / 9) return 2;
      // Genau das Bauteil, das bei diesem Fortschritt erscheint, mit seinem echten Ort im Modell
      const c = P.at((j + .7) / K), y = c[2] ?? 1, rw = Math.max(.6, D.w / 2 - .25), rd = Math.max(.6, D.d / 2 - .25), hw = rw, hd = rd, stapel = this.local(b, (D.w / 2 + 1.1) * (HART.includes(k) ? -1 : 1), this.rnd(-1, 1)), ziel = this.local(b, c[0], c[1]); // Kommt man an die Stelle nicht heran, geht es über einen anderen Rand, notfalls ohne Einzelteil weiter
      const ok = q => this.w.walk(q.x, q.z) && this.reach(v, q), nf = b.nf || (b.nf = {}); if (!ok(stapel) || (nf[j] || 0) > 1) return 0; let u = c[0], w = c[1], ax = Math.abs(u) / hw > Math.abs(w) / hd, sx = Math.sign(u || 1), sz = Math.sign(w || 1); if (y < 3.35) { const pad = y < 1.75 ? .45 : .75, t = [[ax, sx, sz], [!ax, sx, sz], [!ax, sx, -sz], [ax, -sx, sz]].find(([a, m, n]) => ok(this.local(b, a ? m * (hw + pad) : c[0], a ? c[1] : n * (hd + pad)))); if (!t) return 0;[ax, sx, sz] = t } else { const F = n => this.local(b, hw + .55, n * (hd + .75)); if (!ok(F(sz))) { if (!ok(F(-sz))) return 0; sz = -sz } }
      tj[j] = p.id; p.tb = b.id; b.workers++; let on = 1, rand = null;
      const lt = b.lt || (b.lt = {}), frei = () => { if (!on) return; on = 0; b.workers = Math.max(0, b.workers - 1); if (tj[j] === p.id) delete tj[j]; p.tb = 0; delete lt[p.id]; if (p.jy > 0) { p.jy = 0; if (rand) { p.x = rand.x; p.z = rand.z } } if (p.carry && p.carry.tb) p.carry = null };
      // Der Rand, der dem Bauteil am nächsten liegt
      const weg = () => { nf[j] = (nf[j] || 0) + 1; frei() };
      const A = (anim, dur, o = {}) => this.act(p, anim, dur, { free: frei, ...o }), G = (q, n = .25) => this.go(p, q.x, q.z, 1.25, n, { free: frei, fail: weg }); const zu = (q, jy, sp = 2.1) => { let x0, z0, t = 0; A('walk', 99, { start: () => { x0 = p.x; z0 = p.z }, tick: dt => { const L = Math.hypot(q.x - x0, q.z - z0); t = Math.min(1, t + dt * sp / Math.max(.05, L)); p.x = lerp(x0, q.x, t); p.z = lerp(z0, q.z, t); if (jy) p.jy = jy; if (L > .05) this.turn(p, Math.atan2(q.x - x0, q.z - z0), dt * 9); if (t >= 1) p.q[0].t = 99 } }) };
      const steig = (von, bis, f) => { const T = Math.max(.3, Math.abs(bis - von) / 1.9); A('climb', T, { face: f, tick: dt => { const s = p.q[0]; p.jy = Math.max(.001, lerp(von, bis, Math.min(1, s.t / T))) } }) };
      const fest = () => { A('hammer', .8 / Math.min(1.5, this.work(p, 'bauen')), { tool: 'hammer', face: ziel, every: .45, on2: () => this.emit('hammer', { x: ziel.x, z: ziel.z }), end: () => { p.carry = null; td[j] = 1; if (tj[j] === p.id) delete tj[j]; let q = Math.ceil(b.prog * K - 1e-4); while (td[q]) { delete td[q]; q++ } if (q / K > b.prog) b.prog = q / K; this.emit('part', { b, r: k }); this.learn(p, 'bauen', .006) } }) };
      const holen = () => { G(stapel, .5); A('pickup', .4, { face: b, end: () => { p.carry = { k, n: 1, site: b.id, tb: 1 } } }) }; holen(); const ende = () => this.do(p, () => { p.jy = 0; frei(); if (Math.ceil(b.prog * K - 1e-4) >= K && !b.done) { b.lt = b.tj = b.td = null; b.gl = 0; this.finish(b, v, p) } }, { free: frei });
      if (y < 1.75) { // vom Boden aus erreichbar
        if (ax) u = sx * (hw + .45); else w = sz * (hd + .45); const E = this.local(b, u, w), tief = Math.hypot(u - c[0], w - c[1]); rand = E; G(E); if (tief > .85) { const d = (tief - .6) / tief, I = this.local(b, lerp(u, c[0], d), lerp(w, c[1], d)); zu(I, 0); fest(); zu(E, 0) } else fest(); ende(); p.why = `Setzt ${TEIL[k]}: ${D.n}, ${phaseOf(b)}`
      } else if (y < 3.35) { // mit der Leiter
        if (ax) u = sx * (hw + .75); else w = sz * (hd + .75); const E = this.local(b, u, w), h = Math.max(.5, y - 1.15); rand = E; const nah = Math.hypot(u - c[0], w - c[1]) < 1.15; G(E); A('pickup', .3, { face: ziel, end: () => { const r = Math.atan2(ziel.x - E.x, ziel.z - E.z); lt[p.id] = { x: E.x, z: E.z, r: ax ? b.rot + (sx > 0 ? -1 : 1) * Math.PI / 2 : b.rot + (sz > 0 ? Math.PI : 0), h: h + 1 } } }); steig(0, h, ziel); if (nah) fest(); else { const tf = Math.hypot(u - c[0], w - c[1]), fd = Math.max(0, (tf - .55) / tf), I = this.local(b, lerp(u, c[0], fd), lerp(w, c[1], fd)); zu(I, h, 1.7); fest(); zu(E, h, 1.7) } steig(h, 0, ziel); ende(); p.why = `Setzt ${TEIL[k]} von der Leiter aus: ${D.n}, ${phaseOf(b)}`
      } else { // hoch oben: über das Gerüst, Dachteile vom Dach aus
        const st = Math.max(1, Math.floor((y - 1.0) / 2)), h = st * 2 - .02; b.gl = Math.max(b.gl || 0, st); const s = sz, F = this.local(b, hw + .55, s * (hd + .75)), P1 = this.local(b, clamp(c[0], -D.w / 2, D.w / 2), s * (hd + .75)); rand = F; const nah = hd + .75 - Math.abs(c[1]) < 1.15 && Math.sign(c[1] || 1) === s; G(F, .35); zu(F, 0); A('stand', .2, { face: b, start: () => { lt[p.id] = { x: F.x, z: F.z, r: b.rot - Math.PI / 2, h: h + .5 } } }); steig(0, h, b); zu(P1, h); if (nah) fest(); else { const jy = Math.max(h, y - .5), I = this.local(b, c[0], c[1] + s * .55); zu(I, jy, 1.6); fest(); zu(P1, h, 1.6) } zu(F, h); steig(h, 0, b); ende(); p.why = `Setzt ${TEIL[k]} ${nah ? 'vom Gerüst aus' : 'oben auf dem Dach'}: ${D.n}, ${phaseOf(b)}`
      } return 1
    }
  });
}
