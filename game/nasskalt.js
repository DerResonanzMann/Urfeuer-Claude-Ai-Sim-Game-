// Was das Wetter an der Kleidung hinterlässt: Schnee an Schuhen und Schultern, Nässe, Matsch. Drinnen und am Feuer taut und trocknet es
import { U } from './gfx.js';
import { clamp } from './world.js';
export function wetterspur(V, p, w, dt, mv) {
  const s = V.sim, W = s.weather, k = w.idx(p.sx, p.sz), in_ = p.flo > 0 || p.inside, fahrt = p.car || p.bus; let q = p.wk; if (!q) { q = p.wk = { f: 0, t: 0, n: 0, m: 0 }; if (!in_ && W.ground > .3 && U.uSnow.value > .3) { q.f = .5 + (p.id % 5) * .1; q.t = W.snow > .3 ? .5 : 0 } }
  let warm = in_ ? 1 : 0; if (!warm) for (const f of V.fires || []) if (!f.k && !f.h && (f.x - p.sx) ** 2 + (f.z - p.sz) ** 2 < 14) { warm = .6; break } if (!warm && s.temp() > 5) warm = .25;
  const e = dt * Math.min(12, Math.max(1, s.speed || 1)), frei = Math.max(w.rm[k] / 255, w.rd[k] > .3 && W.ground < .3 ? .6 : 0), lauf = Math.min(1, mv / Math.max(.001, dt) * .7), dk = w.dk[k];
  // Schuhe: Tiefschnee setzt sich beim Laufen schnell fest, auf geräumten Wegen fällt er wieder ab
  if (warm) { const a = Math.min(q.f, e * .09 * warm), b = Math.min(q.t, e * .12 * warm); q.f -= a; q.t -= b; q.n = clamp(q.n + (a + b) * .55) } else if (!fahrt) { const tief = U.uSnow.value * (1 - frei) * (dk ? .15 : 1); if (tief > .25) q.f = Math.min(1, q.f + e * lauf * .16 * tief); else q.f = Math.max(0, q.f - e * (.006 + lauf * .035)); if (W.snow > .15) q.t = Math.min(1, q.t + e * W.snow * .014 * (p.regens ? .2 : 1)); else q.t = Math.max(0, q.t - e * (.002 + lauf * .008)) }
  if (p.anim === 'wasser' || p.anim === 'schwimmen' || p.anim === 'kraulen' || w.h(p.sx, p.sz) < -.5 && !dk && !in_) { q.n = 1; q.f = q.m = 0 } else if (W.rain > .15 && !in_ && !fahrt) q.n = Math.min(1, q.n + e * W.rain * .035); else q.n = Math.max(0, q.n - e * (in_ ? .012 : .005 + warm * .02));
  const ma = !in_ && W.wet > .35 && w.rd[k] < .3 && !dk && U.uSnow.value < .4 ? (w.wear[k] > .15 || w.soil[k] ? 1 : .3) : 0; if (ma) q.m = Math.min(1, q.m + e * lauf * .05 * ma); else q.m = Math.max(0, q.m - e * (in_ ? .008 : .0015));
  const z = x => Math.round(clamp(x) * 15); return z(q.t) + z(q.f) * 16 + z(q.m) * 256 + z(q.n) * 4096
}
