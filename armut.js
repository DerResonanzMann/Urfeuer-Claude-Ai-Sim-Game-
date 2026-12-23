// Arme und Obdachlose: wer alles verliert, schläft draußen, bettelt, bekommt Hilfe und findet irgendwann wieder ein Zuhause
import { clamp, dist } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
const GRUND = ['hat beim Glücksspiel alles verloren', 'kann die Miete nicht mehr bezahlen', 'hat Arbeit und Ersparnisse verloren', 'hat sich mit Schulden übernommen', 'hat einem Betrüger vertraut'];
export function extendArmut(Sim) {
  const P = Sim.prototype, housing = P.housing, zahltag = P.zahltag, think = P.think; Object.assign(P, {
    obdachlose(v) { return this.of(v).filter(p => p.obd) },
    housing(v, L) { housing.call(this, v, L.filter(p => !p.obd)); for (const p of L) if (p.obd) p.home = 0 },
    verarmen(p, v, grund) { const b = this.byId.get(p.home); p.obd = 1; p.obT = this.t; p.home = 0; p.geld = 0; p.job = null; p.jt = 0; p.gs = 0; p.mood = Math.max(5, p.mood - 30); if (p.biz) { const f = this.byId.get(p.biz); if (f) f.own = 0; p.biz = 0 } p.rat = 0; p.pl = this.schlafPlatz(v); this.abort(p); this.note(p, 'Verliert sein Zuhause'.replace('sein', p.sex === 'f' ? 'ihr' : 'sein')); this.chron(v, `${this.full(p)} ${grund || this.pick(GRUND)} und lebt jetzt auf der Straße.`, 'info', p); if (b) v.hk = 5 },
    schlafPlatz(v) { for (let i = 0; i < 40; i++) { const B = v.b.filter(b => b.done && BD[b.k].w > 4 && !['feld', 'viehhof'].includes(b.k)), b = B.length && this.pick(B); if (!b) break; const D = BD[b.k], s = this.r() < .5 ? 1 : -1, q = this.local(b, s * (D.w / 2 + 1.1), this.rnd(-D.d / 2, D.d / 4)), k = this.w.idx(q.x, q.z); if (this.w.walk(q.x, q.z) && this.reach(v, q) && !this.w.ln[k] && !this.w.soil[k] && !v.b.some(o => o !== b && dist(o, q) < Math.hypot(BD[o.k].w, BD[o.k].d) / 2 + .4)) return { x: q.x, z: q.z, r: b.rot + s * Math.PI / 2 } } return { x: v.x + 3.4, z: v.z + 3.4, r: 0 } },
    heimkehr(p, v) { p.obd = 0; p.pl = null; p.jt = 0; p.mood = Math.min(100, p.mood + 30); v.hk = 5; this.note(p, 'Hat wieder ein Zuhause'); this.chron(v, `${this.full(p)} hat Arbeit gefunden und bekommt wieder ein Zuhause.`, 'herz', p) },
    zahltag(v, A, d, K) {
      zahltag.call(this, v, A, d, K); const f = this.R('armut'), O = A.filter(p => p.obd); for (const p of O) { p.geld = Math.max(0, p.geld - .2 * d); if (p.me || p.geld > 13 || !f) this.heimkehr(p, v) } if (!f || v.age < 1 || A.length < 9 || this.zielSchutz) return; const w = v.wi, ziel = A.length * .055 * f * clamp(.4 + (this.index(v) || 1) * .7 + (v.kasse < 0 ? .4 : 0) + (v.steuer === 2 ? .3 : 0), .5, 2); if (O.length < ziel && this.r() < .4 * d * Math.min(2, f)) {
        const C = A.filter(p => !p.obd && !p.me && !p.army && p !== K && !p.rat && !p.biz && p.age < 70 && !p.kids.some(i => { const c = this.byId.get(i); return c && c.state === 'live' && c.age < 15 }) && !p.preg && p.job !== 'soldat').sort((a, b) => (a.geld || 0) + a.tr.fleiss * 14 - (b.geld || 0) - b.tr.fleiss * 14).slice(0, 3); const p = C.length && this.pick(C); if (p) { if (p.partner) { const q = this.byId.get(p.partner); if (q && q.state === 'live') { if (this.r() < .6) return } } this.verarmen(p, v) }
      }
      // Suppenküche: die Gemeinde hilft, wenn sie kann
      if (O.length && v.kasse > 12 && (!K || K.tr.gier < .7)) { this.zahl(v, 'Suppenküche', -1.2 * O.length * d); for (const p of O) { p.hunger = Math.min(p.hunger, 20); p.supp = this.day } }
    },
    betteln(p, v) {
      const M = this.has(v, 'markt') || this.has(v, 'gasthaus'), q = M ? this.door(M, 2.4, this.rnd(-3, 3)) : { x: v.x + this.rnd(-5, 5), z: v.z + this.rnd(4, 6) }; if (!this.w.walk(q.x, q.z)) return false; this.go(p, q.x, q.z, .8, .4); let t = 0; this.act(p, 'sit', this.rnd(18, 32), { tick: dt => { if ((t += dt) < 2.5) return; t = 0; const o = this.people.find(o => o !== p && o.state === 'live' && !o.inside && o.age > 9 && !o.army && dist(o, p) < 5 && !(o.almT > this.t)); if (!o) return; o.almT = this.t + DAY * .5; if (this.r() < .5) p.say = { x: this.pick(['Eine kleine Münze, bitte.', 'Habt ihr etwas zu essen?', 'Es ist so kalt draußen.', 'Danke, dass du kurz stehen bleibst.']), t: this.t + 2.6 }; if (o.geld > 2 && this.r() < .25 + o.tr.hilfe * .6 - o.tr.gier * .3) { const g = Math.min(3, .5 + o.geld * .06); o.geld -= g; p.geld = (p.geld || 0) + g; this.emit('coin', { x: p.x, z: p.z }); this.merk(p, o, 'gabe', 14); o.ruf = (o.ruf || 0) + .6; if (this.r() < .5) p.say = { x: 'Danke, das hilft mir sehr.', t: this.t + 2.6 } } } }); p.why = 'Lebt auf der Straße und bittet um Hilfe'; return true
    },
    think(p) {
      if (p.obd && !(p.cool > 0) && !p.me && p.state === 'live' && !p.army && !p.carry && !p.cart) { const v = this.V(p); if (v && !v.dead) { if (!p.pl || !this.w.walk(p.pl.x, p.pl.z)) p.pl = this.schlafPlatz(v); if (this.night || p.rest < 18) { this.go(p, p.pl.x, p.pl.z, 0, .25); this.act(p, 'sleep', this.night ? 14 : 8, { start: () => { if (p.pl) p.rot = p.pl.r } }); p.why = 'Schläft im Freien'; p.warm = Math.max(p.warm, 24); return true } if (p.hunger < 70 && p.thirst < 75 && p.warm > 22 && this.r() < (p.geld > 7 ? .3 : .55) && this.betteln(p, v)) return true } }
      return think.call(this, p)
    }
  });
}
