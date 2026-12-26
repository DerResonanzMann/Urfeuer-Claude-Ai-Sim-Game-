// Welches Modell aus der Bauapp gehört zu welchem Gebäude? Rechnet ohne Grafik, damit Türen, Wege und Baustellen in Simulation und Bild übereinstimmen
import { BD } from './data.js';
import { DAY } from './time.js';
import { DOORS } from './doors.js';
import { HT } from './haustab.js';
const h1 = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x) };
// Elf Zeitalter: 0 Eiszeit, 1 Lagerfeuer, 2 Holz, 3 Handwerk, 4 Antike, 5 Markt, 6 Ritter, 7 Dampf, 8 Weltkrieg, 9 Moderne, 10 Zukunft. Jede Hausart steht in ihren eigenen
const EPV = [1, 2, 3, 5, 7, 9], EPR = { zelt: [1, 1], huette: [2, 2], haus: [3, 6], stadthaus: [5, 8], villa: [9, 10], wohnblock: [9, 10], hochhaus: [9, 10] };
export const epoche = b => { const R = EPR[b.k]; if (!R) return 0; return Math.max(R[0], Math.min(R[1], b.ep ?? EPV[b.za ?? BD[b.k].age])) };
// Zerfall: 0 heil, 1 beschädigt, 2 verfallen, 3 Ruine. Er kommt von selbst, wenn niemand sich kümmert, oder durch Schäden
export const zerfall = b => { if (!b.done || b.k === 'zelt') return 0; const v = Math.max(b.vf || 0, b.hp < 100 ? (78 - b.hp) / 70 : 0); return v < .3 ? 0 : v < .58 ? 1 : v < .85 ? 2 : 3 };
const ART = { zelt: 0, huette: 0, haus: 1, stadthaus: 2, villa: 3, wohnblock: 3, hochhaus: 4 }, SY = .9, TY = new Map();
export const istNeu = b => ART[b.k] !== undefined;
// Alle übrigen Gebäude: Modell ab welchem Zeitalter
const MOD = { truppenplatz: [['truppenplatz', 0], ['truppenplatz_z2', 4]], suessstand: [['zuckerstand', 0]], schmiede: [['schmiede', 0], ['schmiede_z2', 4]], baeckerei: [['baeckerei', 0], ['baeckerei_z2', 4]], gasthaus: [['gasthaus', 0], ['gasthaus_z3', 5]], markt: [['markt', 0], ['markt_z3', 5]], kaserne: [['kaserne', 0], ['kaserne_z3', 5]], wachturm: [['wachturm', 0], ['wachturm_z3', 5]], laterne: [['laterne_z1', 0], ['laterne_z2', 3], ['laterne_z3', 5]], kraemer: [['kraemer_z1', 0], ['kraemer_z2', 4], ['kraemer_z3', 5]], waren: [['waren_z1', 0], ['waren_z2', 4], ['waren_z3', 5]], blumen: [['blumen_z1', 0], ['blumen_z2', 4], ['blumen_z3', 5]], parkbank: [['parkbank_a', 0], ['parkbank_b', 5]], beet: [['beet_a', 0], ['beet_b', 3], ['beet_c', 5]], blumenkuebel: [['blumenkuebel_a', 0], ['blumenkuebel_b', 3], ['blumenkuebel_c', 5]], feuer: [['feuer', 0], ['springbrunnen', 5]] };
const ZWEIT = new Set(['gasthaus', 'kaserne', 'laterne', 'kraemer', 'waren', 'blumen']);
// Zeitalter, in dem das Gebäude steht: wird beim Bauen gemerkt und beim Renovieren erhöht
export const zeitVon = b => ZWEIT.has(b.k) && b.m > 0 ? 5 : b.za ?? BD[b.k].age;
export const stufe = b => b.k === 'huette' ? Math.max(2, b.hs || (h1(b.id) < .5 ? 2 : 3)) : b.hs || (h1(b.id + .3) < .5 ? 1 : h1(b.id + .6) < .6 ? 2 : 3);
function mach(n, k, m, sy) {
  const key = 'nb:' + n + ':' + k; const H = HT[n], B = H.b, y = m * sy, T = { n, H, m, y, key, hoch: B[4] * y, trauf: ((H.e || 1) * 3 + .4) * y, tuer: H.tu ? [H.tu[0] * m, H.tu[1] * y, H.tu[2] * m] : null, rauch: H.ra ? [H.ra[0] * m, H.ra[1] * y, H.ra[2] * m] : null, li: H.li ? H.li.map((x, i) => x * (i === 1 ? y : m)) : null, hw: Math.max(Math.abs(B[0]), Math.abs(B[3])) * m, hd: Math.max(Math.abs(B[2]), Math.abs(B[5])) * m }; if (!DOORS[key] && T.tuer) DOORS[key] = [[T.tuer[0], T.tuer[1], T.tuer[2] + .02, 0, 1.02 * m, 2.1 * y, 0]]; return T
}
const KEIN = {};
export function typ(b) {
  const z0 = ART[b.k]; if (z0 === undefined) { const L = MOD[b.k], z = L ? zeitVon(b) : 0, q = TY.get(b); if (q && q.z === z && q.k === b.k) return q.T; let T = null, n = b.k; if (L) for (const [m, a] of L) if (z >= a) n = m; if (HT[n]) { const D = BD[b.k], B = HT[n].b; T = mach(n, b.k, D.w < 3 || b.k === 'flugplatz' || b.k === 'feuer' ? 1 : Math.min(1.04, (D.w + 1.3) / (B[3] - B[0]), (D.d + 1.5) / (B[5] - B[2])), 1) } else KEIN[b.k] = 1; TY.set(b, { z, k: b.k, T }); if (TY.size > 6000) TY.clear(); return T }
  const s0 = stufe(b), ka = zerfall(b), ep = epoche(b), s = s0 + ka * 10 + ep * 100, q = TY.get(b); if (q && q.s === s && q.k === b.k) return q.T; const D = BD[b.k], r = h1(b.id + .1); let n; {
    const gross = b.k === 'wohnblock' || b.k === 'hochhaus' || (b.k === 'haus' || b.k === 'stadthaus') && h1(b.id + .8) < .28; n = (gross ? 'm' + 'abc'[r * 3 | 0] : 'e' + 'abc'[r * 3 | 0]) + '_e' + ep + '_s' + s0; if (ka && HT[n + '_k' + ka]) n += '_k' + ka;
  } let T = null; if (HT[n]) { const B = HT[n.replace(/_k\d$/, '')].b; T = mach(n, b.k, Math.min(1.06, (D.w + (b.k === 'huette' || b.k === 'zelt' ? 1.3 : .7)) / (B[3] - B[0]), (D.d + 1) / (HT[n].d ? Math.min(B[5] - B[2], -2 * B[2] + .4) : B[5] - B[2])), b.k === 'zelt' || b.k === 'huette' ? 1 : SY) } TY.set(b, { s, k: b.k, T }); if (TY.size > 6000) TY.clear(); return T
}
export const AN = { an: 1 };
// Name des Modells, mit dem Türen, Rauch und Schmuck nachgeschlagen werden
export const modell = b => { const D = BD[b.k], t = AN.an && typ(b); return t && t.tuer ? t.key : D.m[b.m % Math.max(1, D.m.length)] };
// Baustelle: Welches Teil sitzt bei welchem Fortschritt wo? Rechnet mit den echten Bauteilen des Modells
const TP = new Map();
export function teile(b) {
  let T = typ(b); if (T && !T.H.fo) T = typ({ ...b, vf: 0, hp: 100 }); if (!T?.H.fo) return null; let P = TP.get(T.key); if (P) return P; const F = T.H.fo, at = f => { let l = 0, h = F.length - 1; while (l < h) { const m = (l + h) >> 1; if (F[m][0] < f) l = m + 1; else h = m } const q = l && f - F[l - 1][0] < F[l][0] - f ? F[l - 1] : F[l]; return [q[1] * T.m, q[3] * T.m, Math.max(.05, q[2] * T.y)] };
  let hw = 0, hd = 0; for (const q of F) if (q[0] < .5) { hw = Math.max(hw, Math.abs(q[1]) * T.m); hd = Math.max(hd, Math.abs(q[3]) * T.m) } const NA = { Fundament: 'Fundament', Wände: 'Rohbau', Dach: 'Dach' }; P = { at, hw, hd, ph: T.H.ph.map(([n, e]) => [NA[n] || 'Ausbau', e]), parts: 40, ctr: Array.from({ length: 64 }, (_, i) => at((i + .5) / 64)) }; TP.set(T.key, P); return P
}
// Häuser werden mit der Zeit ausgebaut, altern und werden dabei wieder aufgefrischt
export function extendAusbau(Sim) {
  const F = Sim.prototype.finish, P = Sim.prototype.plan, PL = Sim.prototype.place; Object.assign(Sim.prototype, {
    place(v, ...a) { const b = PL.call(this, v, ...a); if (b && b.za === undefined) b.za = Math.max(BD[b.k].age, this.ka(v)); return b },
    finish(b, v, p) { const neu = !b.done; F.call(this, b, v, p); if (neu && b.done && istNeu(b)) { b.hs = b.k === 'huette' ? 2 : 1 } },
    plan(v) { P.call(this, v); if (!(v.auT > this.t)) { v.auT = this.t + DAY * .5; this.ausbau(v); this.renovieren(v) } },
    ausbau(v) { for (const b of v.b) if (b.done && istNeu(b) && !b.over && !(b.fire > 0) && b.hp > 90 && stufe(b) < 3 && (b.occ || b.fam) && this.r() < .035) { const S = v.store, k = S.bretter > 14 ? 'bretter' : S.holz > 24 ? 'holz' : null; if (!k) return; S[k] -= 5; b.hs = stufe(b) + 1; b.sm = 0; b.mo = 0; b.hu = this.t; this.emit('done', { b }); return } },
    // Läden, Werkstätten und Laternen ziehen mit dem Zeitalter nach, eins nach dem anderen
    renovieren(v) { const a = this.ka(v); for (const b of v.b) if (b.k === 'feuer') b.za = a; else if (b.done && !b.over && MOD[b.k] && b.k !== 'feuer' && (b.za ?? BD[b.k].age) < a && !(b.fire > 0) && this.r() < .12) { const n = typ(b)?.n; b.za = a; const T = typ(b); if (T && T.n !== n) { b.hu = this.t; this.emit('done', { b }); return } } }
  })
}
export const DAUER = 40;
export const alter = b => b.sm ?? (istNeu(b) || b.k in KEIN ? h1(b.id + .9) * .5 : BD[b.k]?.w > 3 ? h1(b.id + .9) * .3 : 0);
export const wuchs = b => (b.mo ?? 0) * (ART[b.k] > 2 ? .45 : 1);
// Garten: Teile je Zeitalter in zwei Fassungen
const GD = [[5, 4.4], [5.8, 5], [6.2, 5.2], [8.2, 6.2], [8.2, 6.2]], GT = {};
export function garten(b, k) { const T = typ(b); if (!T) return null; const z = [0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4][epoche(b)], n = 'g' + z + (h1(b.id + .66) < .5 ? 'a' : 'b') + k, D = BD[b.k], q = GT[n + b.k]; if (q !== undefined) return q; const H = HT[n]; return GT[n + b.k] = H ? { n, H, m: (D.w / GD[z][0] + D.d / GD[z][1]) / 2, y: 1, key: 'nb:' + n + b.k, hoch: H.b[4], trauf: 0, tuer: null, g: 1 } : null }
export const ding = n => HT[n] ? GT['d' + n] || (GT['d' + n] = { n, H: HT[n], m: 1, y: 1, key: 'nb:d:' + n, hoch: HT[n].b[4], trauf: 0, tuer: null, hw: Math.max(-HT[n].b[0], HT[n].b[3]), hd: Math.max(-HT[n].b[2], HT[n].b[5]) }) : null;
export { h1 as zufall };
// Arbeitsplatz im Gebäude (Ort, Blickpunkt), passend zum Modell
export const platzWp = b => { const D = BD[b.k], T = typ(b), q = T?.H.wp; return q ? q.map(x => x * T.m) : [D.wp[0], D.wp[1], D.wp[0], D.wp[1] - 1.4] };
