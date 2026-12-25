// Feste Berufe: Jeder lernt seine Arbeit und bleibt dabei. Der Ort achtet darauf, dass alle nötigen Berufe besetzt sind
import { dist, clamp } from './world.js';
import { JOBS, JOBF, BD } from './data.js';
import { LIM } from './firm.js';
import { DAY } from './time.js';
import { allesDa } from './build.js';
import { privat } from './bauen.js';
const ESSEN = ['sammeln', 'jagen', 'fischen', 'farm', 'baecker', 'koch', 'wasser', 'agrar', 'laden', 'versorg'];
// Wer gerade nichts zu tun hat, hilft bei verwandter Arbeit und nicht irgendwo
const NAH = { holz: ['saeger', 'zimmer'], saeger: ['holz', 'zimmer'], zimmer: ['saeger', 'bauen'], tischler: ['zimmer', 'holz'], stein: ['metz', 'kohle'], kohle: ['stein', 'schmelzer'], metz: ['stein', 'ziegler'], ziegler: ['metz', 'glaser'], glaser: ['ziegler', 'kohle'], schmelzer: ['kohle', 'schmied'], schmied: ['schmelzer', 'kohle'], sammeln: ['farm', 'fischen'], jagen: ['fischen', 'sammeln'], fischen: ['jagen', 'sammeln'], farm: ['sammeln', 'baecker'], baecker: ['koch', 'farm'], koch: ['baecker', 'jagen'], wasser: ['farm', 'sammeln'], bauen: ['holz', 'stein'], schneider: ['jagen'], handel: ['stall'], stall: ['farm', 'handel'] };
export function extendBerufe(Sim) {
  const P = Sim.prototype, demand = P.demand, think = P.think, vt = P.villageTick, darf = P.darfBauen, beau = P.beautify, deco = P.decorate, team = P.teamster; Object.assign(P, {
    // Bedarf über etwa einen Tag gemittelt: ein leeres Regal wirft nicht sofort alle Pläne um
    demand(v) { const D = demand.call(this, v), N = v.nd || (v.nd = { ...D }), f = v.ndT === undefined ? 1 : clamp((this.t - v.ndT) / DAY * (v.crisis ? 5 : 1.6)); v.ndT = this.t; for (const j in D) N[j] = (N[j] || 0) + ((D[j] || 0) - (N[j] || 0)) * f; return D },
    // Wie viele Leute braucht jeder Beruf? Die Wurzel gleicht aus, damit nicht alle dasselbe machen
    berufSoll(v) {
      if (v.sollT > this.t && v.sollX) return v.sollX; const N = v.nd || (this.demand(v), v.nd), Q = LIM(v.ad || 0), L = this.of(v).filter(p => p.age >= 14 && p.job !== 'soldat' && !p.obd), W = {}; let sum = 0; for (const j in JOBS) { if (j === 'soldat') continue; const d = (v.need?.[j] || 0) > .02 || (N[j] || 0) > .12 ? N[j] || 0 : 0; if (d < .05) continue; const w = Math.sqrt(d) * (v.crisis && ESSEN.includes(j) ? 2.2 : 1); W[j] = w; sum += w } let rest = L.length; const X = {}; for (const j in W) { X[j] = Math.min(W[j] / sum * L.length, Q[j] ?? 1e9, Math.max(2, L.length * .3)); rest -= X[j] } const O = Object.keys(X).filter(j => Q[j] === undefined); for (const j of O) X[j] += Math.max(0, rest) / O.length; const bs = v.b.filter(b => !b.done && !BD[b.k].deco).length; if (bs) X.bauen = Math.max(X.bauen || 0, Math.min(1 + bs * 1.2, L.length * (.1 + .03 * Math.min(4, bs)))); v.sollX = X; v.sollT = this.t + 8; return X
    },
    zaehl(v) { const C = {}; for (const p of this.of(v)) if (p.job && p.age >= 14) C[p.job] = (C[p.job] || 0) + 1; return C },
    werde(p, v, j, why) { const old = p.job; if (j === old) return; p.job = j; p.jobWhy = why; p.jt = this.t + DAY * this.rnd(8, 14); p.jt0 = this.t; p.leer = 0; p.vk = null; v.cnt = this.zaehl(v); this.note(p, `${old ? 'Jetzt ' : 'Wird '}${p.sex === 'm' ? JOBS[j][0] : JOBF[j]}, ${why}`) },
    chooseJob(p, v) {
      if (!v.cnt) this.demand(v); const X = this.berufSoll(v), C = this.zaehl(v), ego = clamp(p.tr.gier * .7 + (1 - p.tr.hilfe) * .6 - .25); let b = null, bs = -1e9, why = ''; for (const j in X) { const c = (C[j] || 0) - (p.job === j ? 1 : 0), need = clamp((X[j] - c) / Math.max(1, X[j]), -1, 1), fit = p.tal[JOBS[j][1]] * .7 + p.skill[j] * .9, s = need * 1.5 + (c === 0 ? .25 : 0) + fit * (.4 + ego * .3) + (p.job === j ? .9 : 0); if (s > bs) { bs = s; b = j; why = need > fit ? 'weil das Dorf es braucht' : p.skill[j] > .4 ? 'weil es am besten klappt' : 'weil es gut liegt' } }
      if (b && b !== p.job) this.werde(p, v, b, why); else p.jt = this.t + DAY * this.rnd(8, 14)
    },
    // Alle paar Stunden wechselt höchstens eine Handvoll Leute aus einem überfüllten in einen fehlenden Beruf
    ausgleich(v) {
      const X = this.berufSoll(v), C = this.zaehl(v), L = this.of(v).filter(p => p.age >= 14 && p.job && p.job !== 'soldat' && !p.fix && !p.me && !p.army && !p.biz && this.t - (p.jt0 || 0) > DAY * (v.crisis ? .8 : 2.5)); let n = 1 + (L.length / 30 | 0) + (v.crisis ? 1 + (L.length / 14 | 0) : 0); while (n-- > 0) { let zu = null, d = .75; for (const j in X) { const e = X[j] - (C[j] || 0) + (C[j] ? 0 : .3); if (e > d) { d = e; zu = j } } if (!zu) return; let von = null, bs = -1e9; for (const p of L) { const e = (C[p.job] || 0) - (X[p.job] || 0); if (e < .6 && X[p.job] || p.job === zu) continue; const s = Math.min(3, e) + p.tal[JOBS[zu][1]] * .8 + p.skill[zu] - p.skill[p.job] * 1.2 + (p.leer || 0) / DAY; if (s > bs) { bs = s; von = p } } if (!von) return; L.splice(L.indexOf(von), 1); C[von.job]--; C[zu] = (C[zu] || 0) + 1; this.werde(von, v, zu, 'weil dort jemand fehlt') }
    },
    villageTick(v, dt) { vt.call(this, v, dt); if (!v.dead && (v.agT = (v.agT || 0) - dt) < 0) { v.agT = DAY * (v.crisis ? .12 : .3); this.ausgleich(v) } },
    // Keine Arbeit im eigenen Beruf: verwandte Arbeit oder tragen helfen, der Beruf bleibt
    aushilfe(p, v) { p.leer = Math.min(DAY * 2, (p.leer || 0) + 12); for (const j of NAH[p.job] || []) if ((v.need?.[j] || 0) > .1 && this['j_' + j] && this['j_' + j](p, v)) return true; if (!v.crisis && this.vollBau(p, v)) return true; if (p.leer > DAY * .5 && !p.fix && this.t - (p.jt0 || 0) > DAY) { p.leer = 0; const o = p.job; p.job = null; this.chooseJob(p, v); if (!p.job) p.job = o; return !!(p.job !== o && this['j_' + p.job](p, v)) } return false },
    // ---------- Baustellen, an denen schon alles liegt, werden ohne Pause fertig gebaut
    vollBau(p, v) { let B = null, bs = 1e9; for (const b of v.b) { if (b.done || BD[b.k].deco || !allesDa(b) || !this.darfBauen(p, v, b)) continue; const s = dist(b, p) + (b.id === p.bst ? -500 : 0) + (b.workers || 0) * 12; if (s < bs) { bs = s; B = b } } if (!B) return false; if (!B.vollT) B.vollT = this.t; if (this.construct(p, v, B)) { p.bst = B.id; return true } return false },
    darfBauen(p, v, b) { if (allesDa(b) && b.vollT && this.t - b.vollT > DAY * .35) return true; return darf.call(this, p, v, b) },
    beautify(p, v) { return p.job && !['bauen', 'schmied', 'tischler', 'zimmer', 'metz', 'schneider'].includes(p.job) && this.hour < this.sun.set - 1.3 && this.r() < .8 ? false : beau.call(this, p, v) },
    decorate(p, v) { return this.hour < this.sun.set - 1.3 && this.r() < .75 ? false : deco.call(this, p, v) },
    teamster(p, v) { return p.job && !['handel', 'stall', 'bauen', 'holz', 'stein', 'farm'].includes(p.job) && this.r() < .85 ? false : team.call(this, p, v) },
    think(p) {
      if (!(p.cool > 0) && !p.me && !p.army && p.state === 'live' && p.age >= 15 && !p.inside && !p.carry && !p.cart && !p.car && !p.obd && !this.night && p.hunger < 72 && p.thirst < 70 && p.rest > 16 && !(p.ill > 0) && p.vbT !== this.t) {
        const v = this.V(p); if (v && !v.dead && !(this.wars?.length && this.atWar?.(v))) { p.vbT = this.t; const alt = p.bst && this.byId.get(p.bst); if (alt && !alt.done && v.b.includes(alt) && allesDa(alt) && (p.job === 'bauen' || privat(alt) || !v.crisis) && this.construct(p, v, alt)) return true; if (alt && (alt.done || !v.b.includes(alt))) p.bst = 0; const e = this.eigenBau(p, v); if (e && allesDa(e) && this.construct(p, v, e)) { p.bst = e.id; return true } if (p.job === 'bauen') { if (v.age >= 5 && this.has(v, 'kraftwerk') && this.r() < .5 && this.leitungsbau(p, v)) return true; if (this.vollBau(p, v)) return true; if (this.hour > this.sun.rise + .6 && this.hour < this.sun.set - 1 && this.r() < .5 && this.construct(p, v)) return true } }
      }
      return think.call(this, p)
    }
  });
}
