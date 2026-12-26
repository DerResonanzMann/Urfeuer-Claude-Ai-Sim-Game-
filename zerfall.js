// Zerfall: Leere Häuser verfallen über Jahre bis zur Ruine, abgebrannte und eingestürzte bleiben als Ruine stehen. Wer einzieht, richtet sein Haus wieder her,
// Ruinen im Ort werden Stück für Stück abgetragen. Verlassene Orte holt sich die Natur zurück
import { BD } from './data.js';
import { DAY } from './time.js';
import { istNeu, zufall, epoche, zerfall } from './haustyp.js';
const dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), EPV = [1, 2, 3, 5, 7, 9], haus = b => istNeu(b) && b.k !== 'zelt';
export const ZUSTAND = ['', 'beschädigt', 'verfallen', 'Ruine'];
export function extendZerfall(Sim) {
  const P = Sim.prototype, { villageTick, destroy, place, fits, heim, ausbau, ritterzeit } = P, laden = Sim.load; Object.assign(P, {
    epNr(v) { return v.zuT ? 10 : v.anT && v.age === 2 ? 4 : this.wk && this.wkOrt?.(v) ? 8 : this.rz?.(v) ? 6 : EPV[v.age] ?? 9 },
    place(v, ...a) { const b = place.call(this, v, ...a); if (b && haus(b)) b.ep = this.epNr(v); if (b && this.villages.some(q => q.ru?.length)) for (const q of this.villages) for (const r of [...q.ru || []]) if (dist(r, b) < (BD[r.k].w + BD[b.k].w) / 2 + .5) this.ruineWeg(q, r); return b },
    ritterzeit(v) { const n = !v.rzT; ritterzeit.call(this, v); if (n && v.rzT && this.t < DAY * .3) for (const b of v.b) if (b.k === 'haus' || b.k === 'stadthaus') b.ep = 6 },
    // Ruinen gehören nicht zu den Gebäuden: Niemand wohnt darin, aber der Platz ist belegt
    ruineAus(v, b, br) { const r = { id: b.id, v: v.id, x: b.x, z: b.z, rot: b.rot, k: b.k, hs: b.hs, ep: epoche(b), sx: b.sx, vf: 1, sm: .9, mo: br ? .1 : Math.max(.5, b.mo || 0), hp: 100, done: true, br: br ? 1 : 0, ab: 0, t: this.t }; (v.ru = v.ru || []).push(r); this.block(r, true); while (v.ru.length > 14) this.ruineWeg(v, v.ru[0]); return r },
    ruineWeg(v, r) { const i = v.ru.indexOf(r); if (i < 0) return; v.ru.splice(i, 1); this.block(r, false); for (const o of v.b) if (dist(o, r) < 14 && o.done) this.block(o, true); this.w.fleck?.(r.x, r.z, BD[r.k].w * .8) },
    destroy(b) { const v = this.villages.find(q => q.id === b.v), r = v && b.done && haus(b) && b.hp <= 0, f = b.fire > 0 || b.hp <= 0 && b.brT > this.t - 60; destroy.call(this, b); if (r) this.ruineAus(v, b, f) },
    fits(x, z, k, rot, pad, skip, gott) { if (!gott) { const D = BD[k], R = Math.hypot(D.w, D.d) / 2; for (const v of this.villages) for (const r of v.ru || []) if (Math.abs(r.x - x) < 16 && Math.abs(r.z - z) < 16 && Math.hypot(r.x - x, r.z - z) < R + Math.hypot(BD[r.k].w, BD[r.k].d) / 2 + .4) return false } return fits.call(this, x, z, k, rot, pad, skip, gott) },
    villageTick(v, dt) {
      villageTick.call(this, v, dt); if ((v.vfT = (v.vfT ?? DAY * .5) - dt) < 0) { v.vfT = DAY * .5; this.verfall(v) }
      if (v.dead || !v.ru?.length || (v.ruT = (v.ruT || 0) - dt) > 0) return; v.ruT = 4; if (v.crisis || this.night || this.atWar(v)) return;
      const r = v.ru.find(r => this.t - r.t > DAY * (r.br ? .7 : 2)); if (!r || (r.w || 0) > 1) return; const p = this.frisch(v, r, 1)[0]; if (!p) return; const D = BD[r.k], s = this.r() < .5 ? -1 : 1, q = this.local(r, this.rnd(-.4, .4) * D.w, s * (D.d / 2 + .9)); if (!this.w.walk(q.x, q.z)) return;
      r.w = (r.w || 0) + 1; const los = () => { r.w = Math.max(0, (r.w || 0) - 1) }; this.go(p, q.x, q.z, 0, .4, { free: los, fail: los }); this.act(p, 'hammer', 9, { tool: 'hammer', face: r, every: .85, free: los, on2: () => this.emit('hammer', q), end: () => { los(); r.ab = Math.min(1, r.ab + .09); this.add(v, r.ep > 6 ? 'stein' : this.r() < .5 ? 'holz' : 'stein', 2); if (r.ab >= .99 && v.ru.includes(r)) { this.emit('collapse', { x: r.x, z: r.z, w: D.w * .6 }); this.ruineWeg(v, r); this.chron(v, `Die Ruine in ${v.name} ist abgetragen, der Platz ist wieder frei.`, 'haus', r) } } }); p.why = 'Trägt eine Ruine ab'
    },
    verfall(v) { // zweimal am Tag
      if (v.dead) { this.wetter(v); for (const b of v.b) if (b.done && !istNeu(b)) { b.sm = Math.min(1, (b.sm || .1) + .01); b.mo = Math.min(1, (b.mo || 0) + .009) } }
      const nass = this.weather.rain > .2 || this.weather.snow > .2 ? 1.6 : 1, tempo = this.R ? this.R('wuchs') : 1, H = new Set(this.people.filter(p => p.state === 'live' && p.home).map(p => p.home));
      for (const r of v.ru || []) r.mo = Math.min(1, r.mo + .012 * tempo); for (const b of [...v.b]) {
        if (!b.done || !haus(b) || b.over || b.fire > 0) continue; const leer = v.dead || !H.has(b.id), z = .6 + .8 * zufall(b.id + .31), a = zerfall(b);
        if (leer) { b.ll = (b.ll || 0) + 1; if (b.ll > 6) b.vf = Math.min(1, (b.vf || 0) + .017 * nass * z * tempo) } else { b.ll = 0; if (b.sm > .44 && (b.vf || 0) < .36) b.vf = (b.vf || 0) + .006 * z }
        const n = zerfall(b); if (n > a && BD[b.k].w > 3) { this.emit('part', { b }); if (n > 1 && !v.dead) this.chron(v, `${BD[b.k].n} in ${v.name} steht schon lange leer und ${n === 2 ? 'verfällt' : 'ist nur noch eine Ruine'}.`, 'haus', b) }
        if (leer && !v.dead && b.vf >= 1) { for (const p of this.people) if (p.inside === b.id) this.abort(p); destroy.call(this, b); this.ruineAus(v, b) }
      }
    },
    // Eigenes Haus zuerst wieder herrichten, dann erst Garten und Schmuck
    heim(p, v) {
      const b = this.byId.get(p.home); if (b && b.done && haus(b) && b.vf > .22 && !(b.fire > 0) && this.t > (b.rt || 0) && (v.store.bretter > 1 || v.store.holz > 2)) {
        const D = BD[b.k], q = this.local(b, this.rnd(-.35, .35) * D.w, D.d / 2 + .9); if (this.w.walk(q.x, q.z)) { b.rt = this.t + 14; this.go(p, q.x, q.z, 0, .4); this.act(p, 'hammer', 9, { tool: 'hammer', face: b, every: .8, on2: () => this.emit('hammer', q), end: () => { const S = v.store, a = zerfall(b); if (S.bretter > 1) S.bretter -= 2; else S.holz = Math.max(0, S.holz - 2); b.vf = Math.max(0, b.vf - .12); b.sm = Math.max(.1, (b.sm || 0) - .12); b.mo = Math.max(0, (b.mo || 0) - .15); p.mood = Math.min(100, p.mood + 4); if (zerfall(b) < a) { this.emit('part', { b }); this.emit('decor', { b }); this.note(p, 'Hat das Haus wieder hergerichtet') } } }); p.why = 'Richtet das eigene Haus wieder her'; return true }
      } return heim.call(this, p, v)
    },
    // Bewohnte Häuser ziehen mit der Zeit nach: Aus einem Haus der Marktzeit wird eins der Ritterzeit
    ausbau(v) { ausbau.call(this, v); const e = this.epNr(v), S = v.store; if (S.bretter + S.quader + S.stein < 24) return; for (const b of v.b) if (b.done && haus(b) && b.occ && !b.over && !(b.fire > 0) && b.hp > 90 && !(b.vf > .2) && BD[b.k].age < 5 && this.r() < .03) { const a = epoche(b), alt = b.ep; b.ep = Math.max(a, e); if (epoche(b) === a) { b.ep = alt; continue } S.bretter = Math.max(0, S.bretter - 4); S.stein = Math.max(0, S.stein - 4); b.sm = 0; b.mo = 0; b.hu = this.t; this.emit('done', { b }); return } }
  });
  Sim.load = d => { const s = laden.call(Sim, d); for (const v of s.villages) for (const r of v.ru || []) { r.w = 0; s.block(r, true) } return s }
}
