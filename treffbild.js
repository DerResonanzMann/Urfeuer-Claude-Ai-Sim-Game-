// Dinge, die bei den großen Treffen dabeistehen
import { SZBILD } from './szbild.js';
const H = Math.PI / 2, stell = (Z, N, w) => (n, u, q, r = 0, o = {}) => { const S = Math.sin(Z.r), C = Math.cos(Z.r), x = Z.x + S * u + C * q, z = Z.z + C * u - S * q; N.ding(n, x, w.h(x, z) + (o.y || 0), z, Z.r + r, { id: Z.id + u * 3 + q, ...o }) };
Object.assign(SZBILD, {
  kirmes(V, Z, N, w, s) { const at = stell(Z, N, w); at('karussell', -7, -4, (Z.dreh || 0) - Z.r); at('zuckerstand', 5, -5, 0); at('festzelt', 8.6, 6.4, Math.PI); at('kraftmesser', -1, 6.1, Math.PI); at('obststand', 10.4, -4.6, -H * .4); at('stehtisch', 7.6, 2.9); at('stehtisch', 3.2, 3.4); },
  zirkus(V, Z, N, w) { const at = stell(Z, N, w); at('zirkuszelt', 0, 6.4, Math.PI); at('manege', 0, -4); at('banner0', -3.6, -1.2, Math.PI); at('banner2', 3.6, -1.2, Math.PI) },
  floh(V, Z, N, w) { const at = stell(Z, N, w); for (let i = 0; i < Z.n; i++) at('floh' + i % 4, (i - (Z.n - 1) / 2) * 3.2, 0, H + (i % 2 ? .05 : -.04)) },
  fussball(V, Z, N, w) { const at = stell(Z, N, w), b = Z.ba; at('fusstor', -14.2, 0, Math.PI, { s: 1.05 }); at('fusstor', 14.2, 0, 0, { s: 1.05 }); if (Z.ph !== 'sammeln' && Z.ph !== 'aus') { const k = .14, v = Math.hypot(b.vu, b.vw); b.ro = (b.ro || 0) + v * .016 / k; const S = Math.sin(Z.r), C = Math.cos(Z.r), x = Z.x + S * b.u + C * b.w, z = Z.z + C * b.u - S * b.w, h = Math.max(0, v - 5) * .05 * Math.abs(Math.sin((b.k || 0) * 3)); N.ding('gs_ball', x, w.h(x, z) + h, z, Z.r + Math.atan2(b.vw, b.vu || .01), { id: 1, rx: b.ro, s: 1.25, fein: 1 }) } },
  gericht(V, Z, N, w) { const at = stell(Z, N, w); at('richterpult', -.5, 0, 0); at('schranke', 3.6, -1.6, 0, { s: .8 }); at('schranke', 3.6, 1.6, 0, { s: .8 }) },
  hochzug(V, Z, N, w) { const at = stell(Z, N, w); at('traubogen', -.6, 0, 0); },
  taufe(V, Z, N, w) { stell(Z, N, w)('taufbecken', 0, 0) },
  richtfest(V, Z, N, w, s) { const b = s.byId.get(Z.b); if (!b) return; stell(Z, N, w)('stehtisch', -.2, 1.9); if (Z.ph === 'sammeln' && Z.t < 2) return; const S = Math.sin(b.rot), C = Math.cos(b.rot); N.ding('richtbaum', b.x + S * 1.2 + C * -1.4, w.h(b.x, b.z) - .1, b.z + C * 1.2 - S * -1.4, b.rot, { id: b.id }) },
  schatz(V, Z, N, w) { const b = Z.W[Z.W.length - 1]; for (let i = Math.max(1, Z.i0); i < Z.W.length; i++) { const q = Z.W[i]; N.ding('absperrung', q.x, w.h(q.x, q.z), q.z, i, { id: i, s: .5 }) } if (Z.ph === 'graben' || Z.ph === 'fund') { const k = Z.ph === 'fund' ? 1 : Math.min(1, Z.t / 10); N.ding('schatzkiste', b.x, w.h(b.x, b.z) - .75 + .78 * k, b.z, 1.1, { id: 2 }); if (Z.ph === 'fund' && Math.random() < .25) V.part.add({ x: b.x + (Math.random() - .5) * .7, y: w.h(b.x, b.z) + .6, z: b.z + (Math.random() - .5) * .7, vx: 0, vy: .7, vz: 0, l: .9, s: .06, c: [1, .85, .35], al: 1, add: 1 }) } },
  tier() { }
});
