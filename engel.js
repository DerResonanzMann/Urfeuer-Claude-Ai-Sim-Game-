// Schneeengel der Kinder und freigetretene Wege im Schnee
const DAY = 300;
const dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
const SPRUCH = ['Schau, ein Engel!', 'Meiner hat größere Flügel!', 'Der Schnee ist mir in den Kragen gerutscht!', 'Jetzt du!', 'Nicht drauftreten!', 'Noch einen, gleich daneben!'];
export function extendEngel(Sim) {
  const P = Sim.prototype, { play, tick } = P; Object.assign(P, {
    play(p, v, H) { if (p.age >= 3 && p.age < 14 && !p.me && this.weather.ground > .32 && this.temp() < 3 && !this.night && !(p.enT > this.t) && this.r() < .3 && this.engel(p, v, H)) return true; return play.call(this, p, v, H) },
    // Frischer, unberührter Schnee abseits der Wege
    engelPlatz(p) { const W = this.w; for (let i = 0; i < 30; i++) { const a = this.rnd(6.283), R = this.rnd(3, 16), x = p.x + Math.sin(a) * R, z = p.z + Math.cos(a) * R; let ok = 1; for (let j = -1.4; ok && j <= 1.4; j += .7) for (let k = -1.4; k <= 1.4; k += .7) { const n = W.idx(x + j, z + k); if (!W.walk(x + j, z + k) || W.rd[n] > .1 || W.ln[n] || W.rm[n] > 60 || W.wear[n] > .5 || W.h(x + j, z + k) < .5 || Math.abs(W.h(x + j, z + k) - W.h(x, z)) > .45) { ok = 0; break } } if (ok && !this.hin?.stoss(x, z, 1) && !(this.eng || []).some(e => Math.hypot(e.x - x, e.z - z) < 1.9)) return { x, z } } return null },
    engel(p, v) {
      const q = this.engelPlatz(p); if (!q) return false; const r = this.rnd(6.283), g = .55 + p.age * .035, E = { x: q.x, z: q.z, r, g, t: this.t }; this.eng = (this.eng || []).filter(e => this.t - e.t < DAY); this.eng.push(E); p.enT = this.t + DAY * this.rnd(.4, 1);
      this.go(p, q.x, q.z, 1.2, .08); this.act(p, 'umfallen', 1.1, { start: () => { p.rot = r; p.x = q.x; p.z = q.z }, end: () => this.emit('schnee', q) }); let k = 0; this.act(p, 'engel', this.rnd(6.5, 9), { tick: dt => { p.rot = r; k += dt; const u = Math.min(1, k / 4); if ((p.enS = (p.enS || 0) - dt) < 0) { p.enS = .45; this.emit('engel', { ...E, u }) } } });
      this.act(p, 'aufrappeln', 1.4, {}); this.act(p, 'cheer', 1.6, { start: () => { const a = r + 1.57; p.x = q.x + Math.sin(a) * 1.05; p.z = q.z + Math.cos(a) * 1.05; if (this.r() < .75) p.say = { x: this.pick(SPRUCH), t: this.t + 4 } }, face: q, end: () => { this.funUp(p, 40); p.mood = Math.min(100, p.mood + 5); p.warm = Math.max(20, (p.warm ?? 60) - 8) } });
      // Ein Freund in der Nähe schaut es sich ab
      const o = this.people.find(o => o !== p && o.v === p.v && o.age >= 3 && o.age < 14 && o.state === 'live' && !o.inside && !o.dn && !o.me && !(o.enT > this.t) && dist(o, p) < 14 && !o.q.some(s => s.imp)); if (o && this.r() < .6) { o.enT = this.t + DAY * .3; this.abort(o); this.engel(o, v); o.why = `Macht mit ${p.name} Schneeengel` }
      p.why = o ? `Macht mit ${o.name} Schneeengel` : 'Macht einen Schneeengel'; return true
    },
    tick(dt) {
      tick.call(this, dt); const W = this.w, G = this.weather; W.schneeG = G.ground; if ((this.trT = (this.trT || 0) - dt) > 0) return; this.trT = 4; const T = W.trK; if (!T?.size) return; const weg = G.ground < .04, fall = G.snow > .1 ? Math.ceil(G.snow * .22 * 4) : 0; if (!weg && !fall) return; let n = 0; for (const c of T) { if (n++ > 24 && !weg) break; W.trittWeg(c, weg ? 255 : fall * Math.max(1, T.size / 24)); if (!weg) { T.delete(c); T.add(c) } else T.delete(c) }
    }
  })
}
