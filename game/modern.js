// Moderne: Strom, Klinik, Autos
import { dist, clamp } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
export function extendModern(Sim) {
  Object.assign(Sim.prototype, {
    j_technik(p, v) { const S = v.store; if (S.kohle < 2) return this.j_kohle(p, v); if (S.energie > 60 + this.of(v).length * 2) return false; return this.indoor(p, v, 'kraftwerk', 8, b => { if (S.kohle >= 2) { S.kohle -= 2; this.add(v, 'energie', 16 + p.skill.technik * 10); this.learn(p, 'technik', .02); b.busy = this.t } }, 'Hält das Kraftwerk am Laufen') },
    j_arzt(p, v) { const k = v.age >= 5 ? 'klinik' : 'heiler', c = this.of(v).filter(q => q.ill > 0 || q.hp < 60).sort((a, b) => (b.ill > 0) - (a.ill > 0) || a.hp - b.hp)[0]; if (!c || c === p || !this.has(v, k)) return false; const b = this.byId.get(c.inside) || c, q = b.k ? this.door(b, .6) : b; this.go(p, q.x, q.z, 1.1, 1.3); this.act(p, 'gather', 5, { face: b, end: () => { if (c.state !== 'live') return; c.hp = Math.min(100, c.hp + 22 + p.skill.arzt * 30 + v.age * 3); if (c.ill > 0) c.ill = Math.max(.01, c.ill - .5 - p.skill.arzt - (v.age >= 5 ? 1 : 0)); this.learn(p, 'arzt', .03); this.remember(c, p, 18); this.emit('heart', { x: c.x, z: c.z }) } }); p.why = `Behandelt ${c.name}`; return true },
    modernTick(v, d, n) {
      const S = v.store; v.strom = v.age < 5 || S.energie > 0; if (v.age < 5) return; v.cars = v.cars || []; this.firmTick(v, d, n); if (this.has(v, 'windrad')) this.add(v, 'energie', d * 34 * this.count(v, 'windrad') * (.35 + this.weather.wind)); this.add(v, 'energie', -d * n * .75); if (S.energie < 0) S.energie = 0;
      v.cars = v.cars || []; if (this.ka(v) >= 5 && v.cars.filter(c => !c.fw).length < Math.min(18, n * .2) * clamp((v.neu5 - .3) / .6) && S.eisen > 16 && this.has(v, 'kraftwerk') && this.r() < d * 4) { S.eisen -= 6; const q = this.carSpot(v, this.pick(v.b)); if (q) v.cars.push({ id: this.uid++, x: q.x, z: q.z, r: q.r, c: this.r() * 7 | 0, by: 0, t: this.t }) }
      for (const c of v.cars) { const p = c.by && this.byId.get(c.by); if (c.by && !(p && (p.car === c.id || p.trk === c.id || p.q[0]?.k === 'go') && p.state === 'live')) c.by = 0; if (!c.by && !c.fw && (c.off && this.t - c.t > 25 || this.t - c.t > DAY * .6 && dist(c, v) > 130)) { const q = this.carSpot(v, c.off ? c : this.pick(v.b), 90); if (q) { c.x = q.x; c.z = q.z; c.r = q.r; c.off = 0 } c.t = this.t } }
      if (S.energie <= 0 && !v.dark) { v.dark = 1; this.chron(v, `Stromausfall in ${v.name}!`, 'blitz', v) } else if (S.energie > 8) v.dark = 0;
    },
    leaveCar(p, T) { const v = this.villages.find(q => q.cars?.some(c => c.id === p.car)), c = v?.cars.find(c => c.id === p.car); if (c) { if (T) { c.x = T.x; c.z = T.z; c.r = T.r; c.off = 0 } else { c.x = p.x; c.z = p.z; c.r = p.rot; c.off = 1 } c.by = T && p.trk === c.id ? p.id : 0; c.t = this.t; v.store.energie = Math.max(0, v.store.energie - .15) } p.car = 0 }
  });
}
