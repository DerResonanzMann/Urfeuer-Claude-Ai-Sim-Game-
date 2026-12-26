// Modelle aus der Bauapp anstelle der eigenen: Fahrzeuge, Waren, Möbel, Zäune, Schmuck, Winter und Markt.
// Jeder Behälter rechnet weiter wie bisher; ist das neue Modell geladen, wird es statt des alten gezeichnet. Fehlt es noch, bleibt das alte sichtbar
import * as T from 'three';
import { HT } from './haustab.js';
import { ding, zufall } from './haustyp.js';
// Je Behälter: ab welchem der zehn Zeitalter welche Modelle. Mehrere Namen = Auswahl
const autos = ['x_auto0', 'x_auto1', 'x_auto2', 'x_auto3', 'x_auto4', 'x_auto5', 'x_auto6'];
export const ERS = {
  car: [[1, ['x_oldt0', 'x_oldt1', 'x_oldt2']], [9, autos], [10, ['x_auto_z0', 'x_auto_z1', 'x_auto_z2']]], truck: [[1, ['x_laster0', 'x_laster1']]], tractor: [[1, ['x_traktor']]], policecar: [[1, ['x_polizei']]], ambulance: [[1, ['x_rettung']]], firetruck: [[1, ['x_feuerwehr']]], bus: [[1, ['x_bus']]],
  heli: [[1, ['x_heli']]], heli2: [[1, ['x_heli2']]], plane: [[1, ['x_flug']]], loco: [[1, ['x_lok']]], coach: [[1, ['x_personenw']]], wagon: [[1, ['x_gueterw']]], bagger: [[1, ['x_bagger']]], baggerarm: [[1, ['x_baggerarm']]],
  cart: [[1, ['x_karren0']], [3, ['x_karren1']], [5, ['x_karren2']]], coachcart: [[1, ['x_kutschw']]], cover: [[1, ['x_kutschp']]], boat: [[1, ['x_boot0']], [4, ['x_boot1']]], karre: [[1, ['x_schubk']]],
  logpile1: [[1, ['x_stamm']]], stone1: [[1, ['x_stein']]], coal1: [[1, ['x_kohle']]], lehm1: [[1, ['x_lehm']]], basket1: [[1, ['x_korb1', 'x_korb2']]], hide1: [[1, ['x_ballen']]], barrel1: [[1, ['x_fass']]], crate1: [[1, ['x_kiste']]], korn1: [[1, ['x_sack']]], bretter1: [[1, ['x_bretter']]], balken1: [[1, ['x_balken']]], quader1: [[1, ['x_quader']]], ziegel1: [[1, ['x_ziegel']]], eisen1: [[1, ['x_barren']]], moebel1: [[1, ['x_stuhlware']]], coin1: [[1, ['x_muenzen']]], leiter: [[1, ['x_leiter']]], arrow: [[1, ['x_pfeil']]], spear: [[1, ['x_speer0']], [3, ['x_speer1']]],
  fence: [[1, ['x_flecht']], [3, ['x_zaun']], [7, ['x_latte']]], dec_wood: [[1, ['x_scheite']]], dec_flower: [[1, ['x_beeth']]], dec_bench: [[1, ['x_bankh']]], dec_garden: [[1, ['x_beetg']]], dec_fass: [[1, ['x_fassr']]], dec_spalier: [[1, ['x_ranke']]], dec_schirm: [[1, ['x_schirm']]], dec_grill: [[1, ['x_grill']]], dec_rad2: [[1, ['x_rad0']]], dec_tisch: [[1, ['x_tischh']]],
  f_bett: [[1, ['x_bett']]], f_bett5: [[1, ['x_bettm']]], f_tisch: [[1, ['x_tisch']]], f_tisch5: [[1, ['x_tischm']]], f_stuhl: [[1, ['x_stuhl']]], f_stuhl5: [[1, ['x_stuhlm']]], f_herd: [[1, ['x_kamin']]], f_kueche: [[1, ['x_kueche']]], f_schrank: [[1, ['x_schrank']]], f_regal: [[1, ['x_regal']]], f_truhe: [[1, ['x_truhe']]], f_teppich: [[1, ['x_teppich']]], f_sofa: [[1, ['x_sofa']]], f_tv: [[1, ['x_fernseher']]], f_theke: [[1, ['x_theke']]], f_fass: [[1, ['x_faesser']]], f_pult: [[1, ['x_pult']]], f_desk: [[1, ['x_pult']], [8, ['x_schreib']]], f_ware: [[1, ['x_warenreg']]], f_werkbank: [[1, ['x_werkbank']]],
  schneemann: [[1, ['x_schneemann']]], schneemann2: [[1, ['x_schneemannk']]], winterkranz: [[1, ['x_kranz']]], lichterkette: [[1, ['x_lichter']]], schlitten: [[1, ['x_schlitten']]], wimpel: [[1, ['x_wimpel']]], maibaum: [[1, ['x_maibaum']]],
  stand_obst: [[1, ['x_stand0']]], stand_blumen: [[1, ['x_stand1']]], stand_speisen: [[1, ['x_stand2']]], bude_punsch: [[1, ['x_bude0']]], bude_lebkuchen: [[1, ['x_bude1']]], bude_spiel: [[1, ['x_bude2']]],
  huhn: [[1, ['x_huhn', 'x_huhn1', 'x_hahn']]], ente: [[1, ['x_ente', 'x_ente1']]]
};
const STARR = /^(fence|dec_|f_|stone1|logpile1|coal1|barrel1|crate1)/, ROLL = /^(car|truck|tractor|policecar|ambulance|firetruck|bus|loco|coach|wagon|cart|coachcart|karre)$/;
for (const k in ERS) { ERS[k] = ERS[k].map(([e, L]) => [e, L.filter(n => HT[n])]).filter(q => q[1].length); if (!ERS[k].length) delete ERS[k] }
const EZ = new Map(); let ezT = -1;
// Zeitalter am Ort: das des nächsten Dorfes
function epAn(V, x, z) { const s = V.sim; if (Math.abs(s.t - ezT) > 5) { EZ.clear(); ezT = s.t } const k = (Math.round(x / 24) + 5000) * 10000 + Math.round(z / 24) + 5000; let e = EZ.get(k); if (e === undefined) { let d = 1e12, b = null; for (const v of s.villages) { if (v.dead) continue; const q = (v.x - x) ** 2 + (v.z - z) ** 2; if (q < d) { d = q; b = v } } e = b ? s.epNr ? s.epNr(b) : 1 : 1; EZ.set(k, e) } return e }
const M = new T.Matrix4(), pack = (r, g, b) => { const f = v => Math.round(Math.sqrt(Math.max(0, Math.min(1, v))) * 31); return f(r) * 1024 + f(g) * 32 + f(b) };
// Werkzeug und Waffen in der Hand: nahe Menschen halten das Modell aus der Bauapp, ferne das einfache aus dem Menschennetz
const HAND = {}; for (const n in HT) { const q = /^x_w_(\w+)_(\d+)$/.exec(n); if (q) (HAND[q[1]] || (HAND[q[1]] = [])).push([+q[2], n]) } for (const k in HAND) HAND[k].sort((a, b) => a[0] - b[0]);
const LINKS = { bow: 1, basket: 1, shield: 1 }, HM = [];
export function inHand(V, k, C, e, x, y, z) {
  const L = HAND[k]; if (!L || V.nh.aus) return false; let n = L[0][1]; for (const [a, m] of L) if (e >= a) n = m; const cp = V.cam.position, cd = Math.hypot(x - cp.x, y - cp.y, z - cp.z), E = V.nh.hol(ding(n), cd); if (!E) return false;
  const W = C.W, o = (LINKS[k] ? 5 : 8) * 12, m = new T.Matrix4().set(W[o], W[o + 1], W[o + 2], W[o + 3], W[o + 4], W[o + 5], W[o + 6], W[o + 7], W[o + 8], W[o + 9], W[o + 10], W[o + 11], 0, 0, 0, 1); HM.push([E, m, x, y, z, cd]); return true
}
export function haende(V) { for (const [E, m, x, y, z, cd] of HM) if (E.st === 2) V.nh.frei_(E, m, x, y, z, cd * 1.6, [1, 1, 0, 0], [0, 0, .5, y], 3); HM.length = 0 }
export const hatErsatz = k => !!ERS[k];
// Welches Modell für welches Exemplar? Gibt false zurück, solange noch eins davon lädt
function auswahl(V, P) {
  const L = ERS[P.name], n = P.n, A = P.m.instanceMatrix.array, c = P.g.getAttribute('iC').array, cp = V.cam.position, W = P.wahl || (P.wahl = []); let gut = true; const starr = STARR.test(P.name) || P.name === 'basket1', vieh = P.name === 'huhn' || P.name === 'ente';
  for (let i = 0; i < n; i++) {
    const o = i * 16, e = L.length > 1 ? epAn(V, A[o + 12], A[o + 14]) : 1; let N = L[0][1]; for (const [z, l] of L) if (e >= z) N = l;
    let j = 0; if (N.length > 1) { const q = i * 4; j = starr ? zufall(Math.round(A[o + 12] * 3) + Math.round(A[o + 14] * 3) * 91) * N.length | 0 : vieh ? (c[q] > .7 && c[q + 2] > .5 ? 1 : c[q] > .8 && N[2] ? 2 : 0) : Math.round(c[q] * 37 + c[q + 1] * 91 + c[q + 2] * 53) % N.length }
    const E = V.nh.hol(ding(N[j]), Math.hypot(A[o + 12] - cp.x, A[o + 13] - cp.y, A[o + 14] - cp.z)); if (!E) gut = false; W[i] = E
  } return gut
}
export const ersatzDa = (V, P) => !V.nh.aus && !!ERS[P.name] && auswahl(V, P);
// Zeichnet die Exemplare eines Behälters mit den neuen Modellen
export function umleiten(V, P) {
  if (!ersatzDa(V, P)) return !!P.da_; const nh = V.nh, n = P.n, A = P.m.instanceMatrix.array, a = P.g.getAttribute('iA').array, c = P.g.getAttribute('iC').array, cp = V.cam.position, W = P.wahl, roll = ROLL.test(P.name), R = roll && P.rw || [], neu = roll && [], starr = STARR.test(P.name);
  for (let i = 0; i < n; i++) {
    const o = i * 16, q = i * 4, E = W[i], x = A[o + 12], y = A[o + 13], z = A[o + 14]; if (!E) continue; M.fromArray(A, o); const cd = Math.hypot(x - cp.x, y - cp.y, z - cp.z), g = E.T.gr || (E.T.gr = Math.max(E.T.hw, E.T.hd) * 2 + E.T.hoch); let r = 0;
    // Räder rollen um den gefahrenen Weg weiter
    if (roll && E.T.H.rd) { let b = R[i]; if (!b || Math.abs(b.x - x) + Math.abs(b.z - z) > 2) b = R.find(k => Math.abs(k.x - x) + Math.abs(k.z - z) < 2); if (b) r = (b.r + ((x - b.x) * A[o + 8] + (z - b.z) * A[o + 10]) / Math.max(1e-4, A[o + 8] ** 2 + A[o + 10] ** 2)) % 1000; neu.push({ x, z, r }) }
    nh.frei_(E, M, x, y, z, cd * Math.max(1, Math.min(3.2, 5.5 / g)), [Math.min(1, a[q + 3] || 1), 1, 0, r], [0, 0, E.T.H.la ? pack(c[q], c[q + 1], c[q + 2]) : starr ? zufall(Math.round(x * 5) + Math.round(z * 5) * 77) : .5, y], g + 1)
  } if (roll) P.rw = neu; return true
}
