// Welches Haus aus der Bauapp gehört zu welchem Gebäude? Rechnet ohne Grafik, damit Türen und Wege in Simulation und Bild übereinstimmen
import { BD } from './data.js';
import { DAY } from './time.js';
import { DOORS } from './doors.js';
import { HT } from './haustab.js';
const h1 = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x) };
const ART = { zelt: 0, huette: 0, haus: 1, stadthaus: 2, villa: 3, wohnblock: 3, hochhaus: 4 }, SY = .9, TY = new Map();
export const istNeu = b => ART[b.k] !== undefined;
// Ausbaustufe 1 bis 3: gebaut wird klein, mit den Jahren kommt etwas dazu
export const stufe = b => b.k === 'zelt' ? 1 : b.k === 'huette' ? Math.max(2, b.hs || (h1(b.id) < .5 ? 2 : 3)) : b.hs || (h1(b.id + .3) < .5 ? 1 : h1(b.id + .6) < .6 ? 2 : 3);
export function typ(b) {
  const z0 = ART[b.k]; if (z0 === undefined) return null; const s = stufe(b), q = TY.get(b); if (q && q.s === s && q.k === b.k) return q.T; const r = h1(b.id + .1), gross = b.k === 'wohnblock' || b.k === 'hochhaus' || (b.k === 'haus' || b.k === 'stadthaus') && h1(b.id + .8) < .28, z = b.k === 'villa' && h1(b.id + .5) < .35 ? 4 : z0;
  let n = (gross ? 'mfh_' : 'efh_') + 'abc'[r * 3 | 0] + '_z' + z + '_s' + s, H = HT[n]; if (!H) { n = Object.keys(HT).find(k => k.includes('_z' + z + '_s') && k[0] === n[0]); H = HT[n] } let T = null;
  if (H) { const D = BD[b.k], B = H.b, m = Math.min(1.06, (D.w + (b.k === 'huette' ? 1.3 : .7)) / (B[3] - B[0]), (D.d + 1) / (B[5] - B[2])), y = m * (b.k === 'zelt' || b.k === 'huette' ? 1 : SY), key = 'nb:' + n + b.k; T = { n, H, m, y, key, hoch: B[4] * y, trauf: (H.e * 3 + .4) * y, tuer: H.tu ? [H.tu[0] * m, H.tu[1] * y, H.tu[2] * m] : null, rauch: H.ra ? [H.ra[0] * m, H.ra[1] * y, H.ra[2] * m] : null }; if (!DOORS[key] && T.tuer) DOORS[key] = [[T.tuer[0], T.tuer[1], T.tuer[2] + .02, 0, 1.02 * m, 2.1 * y, 0]] }
  TY.set(b, { s, k: b.k, T }); if (TY.size > 4000) TY.clear(); return T
}
export const AN = { an: 1 };
// Name des Modells, mit dem Türen, Rauch und Schmuck nachgeschlagen werden
export const modell = b => { const D = BD[b.k], t = AN.an && istNeu(b) && typ(b); return t && t.tuer ? t.key : D.m[b.m % Math.max(1, D.m.length)] };
// Häuser werden mit der Zeit ausgebaut, altern und werden dabei wieder aufgefrischt
export function extendAusbau(Sim) {
  const F = Sim.prototype.finish, P = Sim.prototype.plan; Object.assign(Sim.prototype, {
    finish(b, v, p) { const neu = !b.done; F.call(this, b, v, p); if (neu && b.done && istNeu(b)) { b.hs = b.k === 'huette' ? 2 : 1 } },
    plan(v) { P.call(this, v); if (!(v.auT > this.t)) { v.auT = this.t + DAY * .5; this.ausbau(v) } },
    ausbau(v) { for (const b of v.b) if (b.done && istNeu(b) && b.k !== 'zelt' && !b.over && !(b.fire > 0) && b.hp > 90 && stufe(b) < 3 && (b.occ || b.fam) && this.r() < .035) { const S = v.store, k = S.bretter > 14 ? 'bretter' : S.holz > 24 ? 'holz' : null; if (!k) return; S[k] -= 5; b.hs = stufe(b) + 1; b.sm = 0; b.mo = 0; b.hu = this.t; this.emit('done', { b }); return } }
  })
}
export const DAUER = 40;
export const alter = b => b.sm ?? h1(b.id + .9) * .5;
export const wuchs = b => (b.mo ?? 0) * (ART[b.k] > 2 ? .45 : 1);
// Garten: Teile je Zeitalter in zwei Fassungen
const GD = [[5, 4.4], [5.8, 5], [6.2, 5.2], [8.2, 6.2], [8.2, 6.2]], GT = {};
export function garten(b, k) { const T = typ(b); if (!T) return null; const z = +T.n.match(/_z(\d)/)[1], n = 'g' + z + (h1(b.id + .66) < .5 ? 'a' : 'b') + k, D = BD[b.k], q = GT[n + b.k]; if (q !== undefined) return q; const H = HT[n]; return GT[n + b.k] = H ? { n, H, m: (D.w / GD[z][0] + D.d / GD[z][1]) / 2, y: 1, key: 'nb:' + n + b.k, hoch: H.b[4], trauf: 0, tuer: null, g: 1 } : null }
export { h1 as zufall };
