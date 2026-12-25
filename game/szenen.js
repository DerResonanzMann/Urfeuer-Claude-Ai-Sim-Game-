// Gemeinsame Auftritte: Mehrere Menschen treffen sich, jeder hat eine Rolle, und die Szene läuft Schritt für Schritt ab.
// Jede Art steht als Funktion in SZ. Sie bekommt (v, Z, dt) und lenkt ihre Leute selbst. Am Ende gehen alle wieder ihrer Wege
import { DAY } from './time.js';
import { clamp, dist } from './world.js';
export const SZ = {}, SZENDE = {};
const TAU = Math.PI * 2;
export function extendSzenen(Sim) {
  const P = Sim.prototype, { tick } = P, laden = Sim.load; Object.assign(P, {
    szene(v, k, o = {}) { const Z = { id: this.uid++, k, ph: 'sammeln', t: 0, t0: this.t, R: {}, a: this.ka(v), ...o }; (v.sz = v.sz || []).push(Z); return Z },
    // Leute für eine Rolle holen. Sie laufen selbst zu ihrem Platz und warten dort
    szHol(Z, rolle, L, why, start, o) { const I = Z.R[rolle] = Z.R[rolle] || []; L.forEach((p, i) => { const s = typeof start === 'function' ? start(p, i) : start; this.dienst(p, Z.id, typeof why === 'function' ? why(p) : why, s && this.w.walk(s.x, s.z) ? s : s ? { x: Z.x, z: Z.z } : null, o); I.push(p.id) }) },
    szL(Z, rolle) { return (Z.R[rolle] || []).map(i => this.byId.get(i)).filter(p => p && p.state === 'live' && p.dn === Z.id) },
    szAlle(Z) { return Object.keys(Z.R).flatMap(k => this.szL(Z, k)) },
    szDa(Z, L = this.szAlle(Z)) { return L.filter(p => p.da === Z.id) },
    szPh(Z, ph) { Z.ph = ph; Z.t = 0; Z.i = 0 },
    szEnde(v, Z, froh = 0) { for (const p of this.szAlle(Z)) { p.gst = null; p.hop = 0; if (froh) { p.mood = Math.min(100, p.mood + froh); this.funUp(p, froh * 2) } this.entlassen(p, Z.id) } SZENDE[Z.k]?.call(this, v, Z); v.sz = (v.sz || []).filter(q => q !== Z) },
    // Gerade Strecke zu Fuß, ohne Sprung. true, wenn angekommen
    schreite(p, z, dt, sp = 1.4, anim = 'idle', lauf = 'walk') { const dx = z.x - p.x, dz = z.z - p.z, d = Math.hypot(dx, dz); if (d > .12) { const m = Math.min(d, sp * dt); p.x += dx / d * m; p.z += dz / d * m; this.turn(p, Math.atan2(dx, dz), dt * 9); if (p.anim !== lauf) { p.anim = lauf; p.at = 0 } p.mv = sp; return false } if (z.r !== undefined) this.turn(p, z.r, dt * 9); if (p.anim !== anim) { p.anim = anim; p.at = 0 } p.mv = 0; return true },
    pose(p, a, zu, dt = .1) { if (p.anim !== a) { p.anim = a; p.at = 0 } p.mv = 0; if (zu) this.turn(p, Math.atan2(zu.x - p.x, zu.z - p.z), dt * 7) },
    sag(p, L, d = 3) { p.say = { x: typeof L === 'string' ? L : this.pick(L), t: this.t + d } },
    funUp(p, n) { p.fun = Math.min(100, (p.fun || 0) + n) },
    kreisum(z, i, n, R, a0 = 0) { const a = a0 + i / n * TAU; return { x: z.x + Math.sin(a) * R, z: z.z + Math.cos(a) * R, r: a + Math.PI } },
    szStoert(v) { return v.crisis || this.atWar(v) || this.weather.rain > .6 || this.weather.k === 'gewitter' || (this.dis || []).some(d => d.v === v.id || Math.hypot((d.x ?? 1e4) - v.x, (d.z ?? 1e4) - v.z) < 120) },
    // Feuer, Angriff oder Unwetter brechen jede Feier ab
    szTick(v, dt) { for (const Z of [...(v.sz || [])]) { Z.t += dt; const L = this.szAlle(Z); if (!Z.ernst && (v.b.some(b => b.fire > 0) || this.atWar(v) || this.weather.k === 'orkan') || this.t - Z.t0 > (Z.max || DAY * .6) || !L.length && Z.ph !== 'leer') { this.szEnde(v, Z); continue } try { SZ[Z.k].call(this, v, Z, dt) } catch (e) { console.warn('Szene', Z.k, Z.ph, e); this.szEnde(v, Z) } } },
    tick(dt) { tick.call(this, dt); for (const v of this.villages) if (v.sz?.length) { if (v.dead) { v.sz = []; continue } this.szTick(v, dt) } }
  });
  const alt = Sim.prototype.funUp; void alt; void clamp; void dist;
  Sim.load = d => { const s = laden.call(Sim, d); for (const v of s.villages) v.sz = []; for (const p of s.people) p.gst = null; return s }
}
