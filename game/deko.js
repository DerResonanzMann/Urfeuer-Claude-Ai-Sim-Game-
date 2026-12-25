// Zusätzlicher Schmuck: Blumenampeln an Laternen, eingefasste Bäume mit Blumen
import { dist } from './world.js';
import { DAY } from './time.js';
export function extendDeko(Sim) {
  const beau = Sim.prototype.beautify, addV = Sim.prototype.addVillage, die = Sim.prototype.die; Object.assign(Sim.prototype, {
    lampeFrei(v, p) { let b = null, bd = 1e9; for (const l of v.b) if (l.k === 'laterne' && l.done && !l.amp && (l.id * 7) % 10 < (v.age > 3 ? 7 : 5)) { const d = dist(l, p); if (d < bd) { bd = d; b = l } } return b },
    baumFrei(v, p) { let b = null, bd = 60; const W = this.w, R = this.townR(v) + 4; W.around(v.x, v.z, R, t => { if (!t.keep || t.ring || t.st || t.g < .25) return; const d = dist(t, p); if (d < bd && !W.ln[W.idx(t.x, t.z)]) { bd = d; b = t } }); return b },
    beautify(p, v) {
      if (v.age >= 2 && !v.crisis && this.t > (v.ampT || 0) && this.r() < .45) {
        v.ampT = this.t + DAY * .05 / this.R('deko'); const S = v.store, bau = this.r() < .5 && S.stein > 6 && this.baumFrei(v, p), l = !bau && S.holz > 5 && this.lampeFrei(v, p), z = bau || l; if (z && this.reach(v, z)) {
          const k = bau ? 'stein' : 'holz', q = this.storeP(v); let da = 0; const weg = () => { if (da) { da = 0; this.add(v, k, 1) } if (p.carry?.k === 'deko') p.carry = null };
          this.go(p, q.x, q.z, 0, .5); this.act(p, 'pickup', 1, { end: () => { if (S[k] < 1) { this.abort(p); return } S[k]--; da = 1; p.carry = { k: 'deko', n: 1, site: 1 } } }); this.go(p, z.x + Math.sin(z.rot) * .7, z.z + Math.cos(z.rot) * .7, 0, .5, { free: weg, fail: weg });
          this.act(p, bau ? 'crouch' : 'hammer', bau ? 7 : 4, { face: z, free: weg, every: .9, on2: () => this.emit(bau ? 'dig' : 'rustle', z), start: () => { p.carry = null }, end: () => { da = 0; if (bau) z.ring = 1; else z.amp = 1; p.mood = Math.min(100, p.mood + 5); p.fun += 15; this.note(p, bau ? 'Hat einen Baum mit Steinen und Blumen eingefasst' : 'Hat Blumen an eine Laterne gehängt') } }); p.why = bau ? 'Fasst einen Baum mit Steinen und Blumen ein' : 'Hängt Blumen an eine Laterne'; return true
        }
      } return beau.call(this, p, v)
    },
    // Gewachsene Orte haben von Anfang an etwas Schmuck
    schmuck(v) { if (v.age < 2) return; for (const l of v.b) if (l.k === 'laterne' && (l.id * 7) % 10 < 5) l.amp = 1; this.w.around(v.x, v.z, this.townR(v) + 4, t => { if (t.keep && !t.st && (t.id * 3) % 5 < 3 && !this.w.ln[this.w.idx(t.x, t.z)]) t.ring = 1 }) },
    addVillage(...a) { const v = addV.apply(this, a); if (v) this.schmuck(v); return v },
    die(p, why) { if (why === 'Altersschwäche' && this.r() > this.R('alt')) return; die.call(this, p, why) }
  });
}
