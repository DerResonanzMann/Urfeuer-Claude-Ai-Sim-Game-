// Gleichmäßiger Fortschritt: Wissen allein macht einen Ort nicht modern. Erst wenn die Häuser mitgewachsen sind, kommen Autos, Bagger, neue Lampen und die passende Kleidung
import { dist, clamp } from './world.js';
import { BD } from './data.js';
import { DAY } from './time.js';
// Diese modernen Bauten dürfen sofort kommen, ohne sie gibt es keinen Strom und kein Material
const FRUEH = new Set(['kraftwerk', 'windrad', 'mast']);
export function extendZeitalter(Sim) {
  const P = Sim.prototype, vt = P.villageTick, site = P.site; Object.assign(P, {
    // Anteil der Wohnhäuser, die mindestens aus dieser Zeit stammen
    anteil(v, z) { let n = 0, g = 0; for (const b of v.b) if (b.done && BD[b.k].beds && b.k !== 'zelt') { n++; if (BD[b.k].age >= z) g++ } return n < 3 ? -1 : g / n },
    // Gelebtes Zeitalter: danach richten sich Kleidung, Fahrzeuge, Maschinen, Lampen und Straßen
    ka(v) { return v.ka !== undefined && v.ka <= v.age && v.kaT > this.t && v.kaA === v.age ? v.ka : this.kaNeu(v) },
    kaNeu(v) {
      let k = v.age; const a5 = this.anteil(v, 5), a3 = this.anteil(v, 3), a2 = this.anteil(v, 2), war = v.ka || 0; if (a3 >= 0) { if (k >= 5 && a5 < (war >= 5 ? .4 : .55)) k = 4; if (k === 4 && a3 < (war >= 4 ? .35 : .5)) k = 3; if (k === 3 && a3 < (war >= 3 ? .12 : .25)) k = 2; if (k === 2 && a2 < .2) k = 1 }
      v.neu5 = Math.max(0, a5); if (a3 >= 0) { if (k >= 5 && war && war < 5 && v.kaA !== undefined) { for (const r of v.roads || []) r.p = 0; this.chron(v, `${v.name} ist in der Moderne angekommen: Die ersten Autos und elektrischen Lampen.`, 'stern', v) } if (v.ka !== undefined && v.ka !== k) for (const p of this.of(v)) p.vk = null; v.ka = k; v.kaA = v.age; v.kaT = this.t + 6 } return k
    },
    // Wie weit hinkt der Ort hinterher? Dann hat das Ausbauen der Häuser Vorrang
    rueckstand(v) { const z = v.age >= 5 ? 5 : v.age >= 3 ? 3 : v.age; if (z < 2) return 0; const a = this.anteil(v, z); return a < 0 ? 0 : 1 - a },
    zuFrueh(v, k) { return BD[k].age >= 5 && !BD[k].beds && !BD[k].deco && !FRUEH.has(k) && this.ka(v) < 5 },
    site(v, k, ...a) { if (v && !this.menschBaut && this.zuFrueh(v, k)) return null; return site.call(this, v, k, ...a) },
    // Lampen und Straßenmöbel wechseln einzeln, zuerst dort, wo schon neue Häuser stehen und Strom liegt
    lampenTausch(v) {
      const L = v.b.filter(b => b.done && (b.k === 'laterne' || BD[b.k].mod)), neu = L.filter(b => b.m), weg = this.ka(v) < 5; let b = null; if (weg) b = neu[0]; else { const H = v.b.filter(b => b.done && BD[b.k].beds && BD[b.k].age >= 5), soll = L.length * clamp((v.neu5 - .4) / .5); if (neu.length < soll && H.length) { let bd = 1e9; for (const l of L) if (!l.m && (l.k !== 'laterne' || l.am)) { let d = 1e9; for (const h of H) d = Math.min(d, dist(h, l)); if (d < bd) { bd = d; b = l } } } }
      if (b) { b.m = weg ? 0 : 1; b.vk = 0; this.emit('build', {}); if (!weg) this.emit('poof', { x: b.x, z: b.z }) }
    },
    villageTick(v, dt) {
      vt.call(this, v, dt); if (v.dead || v.age < 5 || (v.zaT = (v.zaT || 0) - dt) > 0) return; v.zaT = 5; this.lampenTausch(v);
      // Zu viele Autos für die Zeit: Sie werden nach und nach verkauft
      if (v.cars?.length && this.ka(v) < 5) { const c = v.cars.find(c => !c.by && !this.people.some(p => p.car === c.id || p.trk === c.id || p.bus === c.id)); if (c) { v.cars.splice(v.cars.indexOf(c), 1); this.add(v, 'eisen', 3) } }
    }
  });
}
