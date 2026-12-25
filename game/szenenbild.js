// Anzeige zu Szenen und Geschenken: Dinge in der Hand, Päckchen unter dem Baum, Tische, Zelte, Drachen
import { SZBILD } from './szbild.js';
export function szenenBild(V, dt) {
  const s = V.sim, w = s.w, N = V.nh, cp = V.cam.position, L = V.mobile ? 60 : 120, nah = (x, z, d = L) => Math.hypot(x - cp.x, z - cp.z) < d && V.seenB(x, w.h(x, z), z);
  for (const p of s.people) { if (!p.vis || p.inside || p.car) continue; let g = p.gst, h = 0; if (!g && p.spz && p.spz.t > s.t && p.age < 15 && !p.carry && !p.tool && !p.dn && p.anim !== 'sleep' && p.state === 'live' && ((s.t / 60 + p.id * .37) % 1 < .5 || p.anim === 'play')) { g = p.spz; h = 1 } if (!g || !nah(p.sx, p.sz, 46)) continue;
    const kid = p.age < 14, ht = p.look.ht * .93 * (kid ? .42 + .58 * Math.pow(p.age / 14, .75) : 1), r = p.sr, S = Math.sin(r), C = Math.cos(r), y0 = w.hy(p.sx, p.sz) + (p.sk || 0) + (p.of || 0) * ht, rad = g.n === 'gs_rad', st = g.n === 'gs_steckenpferd'; if (rad) { N.ding(g.n, p.sx + C * .5, w.hy(p.sx, p.sz) + (p.sk || 0), p.sz - S * .5, r, { id: p.id, s: .8, fein: 1 }); continue } if (st && h) { N.ding(g.n, p.sx + S * .12, y0 + .12 * ht, p.sz + C * .12, r, { rx: .45, id: p.id, s: ht, fein: 1 }); continue }
    const f = h ? .2 : g.h ? .3 : g.f || .36, u = h ? -.24 : 0, y = h ? .62 : g.h ? 1.55 : .92; N.ding(g.n, p.sx + (S * f + C * u) * ht, y0 + y * ht, p.sz + (C * f - S * u) * ht, r, { id: p.id, fein: 1, s: h ? .8 : 1 }) }
  for (const g of s.gab || []) if (g.st === 'baum' && nah(g.x, g.z, 60)) N.ding(g.a < 1 ? 'gs_buendel0' : g.a < 3 ? 'gs_buendel1' : 'gs_paket' + g.w, g.x, w.h(g.x, g.z) + (V.schneeH || 0), g.z, g.r, { id: g.id, s: 1.15 });
  for (const v of s.villages) for (const Z of v.sz || []) if (SZBILD[Z.k] && nah(Z.x, Z.z, L * 1.5)) SZBILD[Z.k](V, Z, N, w, s, dt)
}
