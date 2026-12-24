// Bewohner laufen um Hindernisse und Leute herum, schwimmen und gehen im Sommer baden
export function extendHindernis(Sim) {
  const step = Sim.prototype.step, live = Sim.prototype.live; Object.assign(Sim.prototype, {
    step(p, dt) {
      const H = this.hin, s = p.q[0]; if (!H || !s || s.k !== 'go' || p.lv || !p.vis || p.me || p.car || p.mount || p.wagon || p.inside || p.up || p.flo || p.ohne > this.t || dt > .3) return step.call(this, p, dt); const x0 = p.x, z0 = p.z, r = step.call(this, p, dt); if (p.q[0] !== s || p.inside || p.car) return r; const mx = p.x - x0, mz = p.z - z0, L = Math.hypot(mx, mz); if (L < 1e-4 || L > 1.5 || Math.hypot(s.x - p.x, s.z - p.z) < 1.35 + (s.near || 0)) return r;
      const W = this.w; if (H.stoss(x0, z0, .16, p)) return r; const c = H.stoss(p.x, p.z, .23, p); if (c) {
        const n = p.path?.[p.pi]; if (n && !n.c && p.pi < p.path.length - 1 && Math.hypot(n.x - p.x, n.z - p.z) < .7 && H.stoss(n.x, n.z, .2, p)) p.pi++;
        let tx = -c[2], tz = c[1], d = tx * mx + tz * mz; if (Math.abs(d) < L * .35 && p.blS) d = p.blS; const g = p.blS = d >= 0 ? 1 : -1; let x = x0 + tx * g * L * .95 + c[1] * .015, z = z0 + tz * g * L * .95 + c[2] * .015; if (H.stoss(x, z, .2, p) || !W.walk(x, z)) { x = x0; z = z0 } p.x = x; p.z = z; p.blT = this.t; p.bl = (p.bl || 0) + dt;
        if (p.bl > (c[3] < 1.3 ? .7 : 1.8)) { p.bl = 0; p.ohne = this.t + 1; if (c[3] < 1.3 && !p.cart) p.hop = this.t } return r
      } if (p.bl && this.t - p.blT > 1.2) { p.bl = 0; p.blS = 0 }
      // Leuten ausweichen: seitlich vorbei statt mitten hindurch
      for (const q of H.P) { if (q === p || q.car || q.mount) continue; const dx = p.x - q.x, dz = p.z - q.z, d = Math.hypot(dx, dz); if (d > .52 || d < .02) continue; const vor = -(dx * mx + dz * mz) / d / L; if (vor < -.2) continue; const k = Math.min(L * .9, .52 - d), S = vor > .85 ? (p.id < q.id ? 1 : -1) : Math.sign(mz * dx - mx * dz) || 1, x = p.x + mz / L * k * S, z = p.z - mx / L * k * S; if (W.walk(x, z) && !H.stoss(x, z, .2, p)) { p.x = x; p.z = z } break } return r
    },
    // Wer im tiefen Wasser ist und nicht gesteuert wird, schwimmt ans nächste Ufer
    live(p, dt) {
      if (p.schw && !p.me && p.state === 'live' && !(p.q[0]?.bad) && !p.lv) { const W = this.w; if (W.walk(p.x, p.z) && W.h(p.x, p.z) > -.42) { p.schw = 0; p.ufer = null } else { let u = p.ufer; if (!u) { for (let R = 1; R < 60 && !u; R += 1) for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283, x = p.x + Math.cos(a) * R, z = p.z + Math.sin(a) * R; if (W.walk(x, z)) { u = p.ufer = { x, z }; break } } if (!u) { p.schw = 0; return live.call(this, p, dt) } this.abort(p) } const d = Math.hypot(u.x - p.x, u.z - p.z) || .01, l = Math.min(d, 1.3 * dt); p.x += (u.x - p.x) / d * l; p.z += (u.z - p.z) / d * l; this.turn(p, Math.atan2(u.x - p.x, u.z - p.z), dt * 5); p.anim = 'walk'; p.why = 'Schwimmt ans Ufer'; if (d < .1) { p.schw = 0; p.ufer = null; p.anim = 'idle' } return } } return live.call(this, p, dt)
    },
    // Baden im Sommer
    z_baden(p, v) {
      const W = this.w; if (p.carry || p.cart || this.ka(v) < 0) return false; let s = null, bd = 85; for (let i = 0; i < 60; i++) { const q = this.pick(W.shore); if (!q) return false; const d = Math.hypot(q.x - p.x, q.z - p.z); if (d < bd && this.reach(v, q)) { bd = d; s = q } } if (!s) return false; const l = Math.hypot(s.fx - s.x, s.fz - s.z), ux = (s.fx - s.x) / l, uz = (s.fz - s.z) / l; let e = 0; for (let k = 3; k < 16; k++) { const h = W.h(s.x + ux * k, s.z + uz * k); if (W.block[W.idx(s.x + ux * k, s.z + uz * k)] || W.dk[W.idx(s.x + ux * k, s.z + uz * k)]) break; if (h < -.85) e = k } if (!e) return false; const M = { x: s.x + ux * e, z: s.z + uz * e }, T = this.rnd(16, 30); let Z = M;
      this.go(p, s.x, s.z, 0, .4); this.act(p, 'walk', T + 26, { bad: 1, start: () => { p.schw = 1; p.badT = 0 }, tick: dt => { p.badT += dt; if (p.badT > T) Z = s; const d = Math.hypot(Z.x - p.x, Z.z - p.z); if (d < .35) { if (Z === s) { const a = p.q[0]; a.t = a.dur; return } const a = this.rnd(6.283), R = this.rnd(1, 5), x = M.x + Math.cos(a) * R, z = M.z + Math.sin(a) * R; if (this.r() < .35) { p.pau = this.rnd(1.5, 4) } if (W.h(x, z) < -.85 && !W.block[W.idx(x, z)]) Z = { x, z } } if (p.pau > 0 && Z !== s) { p.pau -= dt; p.anim = 'idle'; return } const tief = W.h(p.x, p.z) < -.75, m = Math.min(d, (tief ? 1 : .8) * dt); p.anim = 'walk'; p.mv = 1; if (d > .01) { p.x += (Z.x - p.x) / d * m; p.z += (Z.z - p.z) / d * m; this.turn(p, Math.atan2(Z.x - p.x, Z.z - p.z), dt * 4) } }, end: () => { p.schw = 0; p.x = s.x; p.z = s.z; this.funUp(p, 45); p.hy = 100; p.mood = Math.min(100, p.mood + 8) } }); p.why = 'Geht baden'; return true
    }
  })
}
