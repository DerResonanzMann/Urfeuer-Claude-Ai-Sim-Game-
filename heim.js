// Rund ums eigene Haus entscheiden die Bewohner selbst: Garten in drei Schritten, Schmuck an der Fassade, Putzen und Moos entfernen. Häuser verwittern
import { BD } from './data.js';
import { DAY } from './time.js';
import { istNeu, zufall } from './haustyp.js';
const GH = { huette: 1, haus: 1, stadthaus: 1, villa: 1 };
export function extendHeim(Sim) {
  const dec = Sim.prototype.decorate, plan = Sim.prototype.plan, addV = Sim.prototype.addVillage, fin = Sim.prototype.finish; Object.assign(Sim.prototype, {
    // Zustand, den es in alten Spielständen noch nicht gibt, wird aus der Hausnummer abgeleitet
    heimStart(v, b) { if (b.sm === undefined && b.zu >= 0 && b.zu <= 1) { b.sm = b.zu; b.zu = 0 } if (b.sm === undefined) { const n = zufall(b.id + .9), m = zufall(b.id + .2); b.sm = n * n * .7; b.mo = m < .5 ? 0 : (m - .5) * .5 } if (b.fs === undefined) b.fs = b.k !== 'zelt' && zufall(b.id + .7) > .5 ? 1 : 0; if (b.gs === undefined) { const g = zufall(b.id + .4); b.gs = GH[b.k] && g > .55 ? g > .88 ? 3 : g > .72 ? 2 : 1 : 0; b.gv = 0; if (b.gs) this.gartenPruef(v, b) } },
    // Passt ein Garten hin? Höhe 1 braucht nur Platz am Haus, ab dem Zaun muss ringsum frei sein. Zwei Fassungen, gespiegelt
    gartenFrei(v, b, st) {
      const D = BD[b.k], W = this.w, X = D.w / 2 + (st > 1 ? 1.75 : 1.1), B = D.d / 2 + (st > 1 ? 1.75 : 1.1), F = D.d / 2 + (st > 1 ? 2.3 : 1.2), c = this.local(b, 0, (F - B) / 2); for (const o of v.b) if (o !== b && o.id !== b.over && !BD[o.k].deco && Math.abs(o.x - b.x) < 24 && Math.abs(o.z - b.z) < 24 && this.obb(c.x, c.z, b.rot, X * 2, F + B, o.x, o.z, o.rot, BD[o.k].w, BD[o.k].d)) return false;
      for (let i = 0; i < 28; i++) { const f = i / 28 * 4, k = f | 0, t = (f - k) * 2 - 1, u = k === 0 ? t * X : k === 1 ? X : k === 2 ? -t * X : -X, w = k === 0 ? -B : k === 1 ? -B + (t + 1) / 2 * (F + B) : k === 2 ? F : -B + (t + 1) / 2 * (F + B), q = this.local(b, u, w), j = W.idx(q.x, q.z); if (W.h(q.x, q.z) < .5 || (W.ln[j] || W.rd[j] > .45) && !(k === 2 && (st < 2 || Math.abs(u) < D.w * .5))) return false } return true
    },
    gartenPruef(v, b) { while (b.gs > 0 && !this.gartenFrei(v, b, b.gs)) b.gs = b.gs > 1 ? 1 : 0 },
    // Wunsch der Familie: Fleiß, Kinder und Geld sprechen dafür, manche wollen nie einen
    gartenWunsch(b) { const L = this.people.filter(p => p.state === 'live' && p.home === b.id); if (!L.length) return 0; const E = L.filter(p => p.age > 15), n = Math.max(1, E.length), m = k => E.reduce((a, p) => a + (p.tr?.[k] ?? .5), 0) / n, x = zufall(b.id * 3.1 + (E[0]?.id || 0)) * 1.1 + m('fleiss') * .45 + Math.min(.25, L.filter(p => p.age < 14).length * .1) + Math.min(.2, E.reduce((a, p) => a + (p.geld || 0), 0) / 200) - .5; return x < .25 ? 0 : x < .45 ? 1 : x < .7 ? 2 : 3 },
    wetter(v) { // zweimal am Tag
      const feucht = this.weather.rain > .2 || this.weather.snow > .2 ? 1.8 : 1; for (const b of v.b) { if (!b.done || !istNeu(b)) continue; this.heimStart(v, b); const leer = !b.occ && !this.people.some(p => p.state === 'live' && p.home === b.id); b.sm = Math.min(leer ? .95 : .48, b.sm + (leer ? .016 : .007) * feucht * (.5 + zufall(b.id + .9))); if (b.sm > .35) b.mo = Math.min(leer ? .85 : .42, b.mo + (leer ? .013 : .004) * feucht * zufall(b.id + .2) * 1.6); if (b.gs) { b.gv = Math.min(1, (b.gv || 0) + (leer ? .06 : .02)); this.gartenPruef(v, b); if (b.gv >= 1 && leer && this.r() < .06) b.gs-- } }
    },
    plan(v) { plan.call(this, v); if (!(v.wzT > this.t)) { v.wzT = this.t + DAY * .5; this.wetter(v) } },
    addVillage(...a) { const v = addV.apply(this, a); if (v) for (const b of v.b) if (b.done && istNeu(b)) { b.hs = b.sm = b.mo = b.fs = b.gs = undefined; this.heimStart(v, b) } return v },
    finish(b, v, p) { const n = !b.done, o = b.over && this.byId.get(b.over), g = o && GH[b.k] ? o.gs : 0; fin.call(this, b, v, p); if (n && b.done && istNeu(b)) { b.sm = 0; b.mo = 0; b.fs = 0; b.gs = Math.min(1, g || 0); b.gv = 0; if (b.gs) this.gartenPruef(v, b) } },
    decorate(p, v) { return this.heim(p, v) || dec.call(this, p, v) },
    heim(p, v) {
      const b = this.byId.get(p.home), S = v.store; if (!b || !b.done || !istNeu(b) || b.fire > 0 || this.t < (b.ht || 0)) return false; this.heimStart(v, b); const fl = p.tr?.fleiss ?? .5, D = BD[b.k], G = BD[b.k].beds <= 10; let K = null, g = 0;
      if (b.mo > .3 && this.r() < fl * 1.2) K = 'moos'; else if (b.sm > .4 && this.r() < fl * 1.3) K = 'putzen'; else if (b.gs && b.gv > .45 && this.r() < .4 + fl) K = 'pflege'; else if (GH[b.k] && G && b.gs < 3 && (g = b.gs + 1) <= this.gartenWunsch(b) && S.holz + S.bretter > (g > 1 ? 14 : 6) && this.gartenFrei(v, b, g)) K = 'garten'; else if (!b.fs && b.k !== 'zelt' && S.bretter + S.holz > 10 && zufall(b.id + p.id * .37) + fl * .5 > .75) K = 'schmuck'; if (!K) { b.ht = this.t + DAY * .15; return false }
      const si = zufall(b.id + this.t) < .5 ? -1 : 1, q = K === 'garten' ? this.local(b, si * (D.w / 2 + 1), g === 1 ? 0 : -D.d * .2) : this.local(b, si * D.w * .28, D.d / 2 + .9), z = this.local(b, si * D.w * .28, 0); if (!this.w.walk(q.x, q.z)) { b.ht = this.t + DAY * .1; return false } b.ht = this.t + DAY * (K === 'garten' || K === 'schmuck' ? .9 : .5);
      // Beete brauchen Pflanzen, Zaun und Blumenkästen Holz, der große Garten beides. Im Winter gibt es nichts auszugraben
      const M = []; if (K === 'schmuck') M.push(this.stoff(p, v, 'holz', q, 2)); else if (K === 'garten') { if (g > 1) M.push(this.stoff(p, v, 'holz', q, g === 2 ? 5 : 3)); if (g !== 2) M.push(this.stoff(p, v, 'pflanze', q)) } if (M.includes(null)) { this.abort(p); b.ht = this.t + DAY * .3; return false } const weg = () => M.forEach(m => m.weg()), O = M.length ? { free: weg, fail: weg } : {}; this.go(p, q.x, q.z, 0, .4, O);
      this.act(p, K === 'pflege' || K === 'garten' && g !== 2 ? 'gather' : K === 'putzen' || K === 'moos' ? 'saw' : 'hammer', K === 'garten' ? 11 : 8, { tool: K === 'pflege' || K === 'garten' && g !== 2 ? 'basket' : K === 'putzen' || K === 'moos' ? undefined : 'hammer', ...O, face: z, every: 1, on2: () => this.emit(K === 'garten' && g === 2 || K === 'schmuck' ? 'hammer' : 'rustle', q), end: () => {
        if (K === 'moos') { b.mo = Math.max(0, b.mo - .45); b.sm = Math.max(0, b.sm - .1) } else if (K === 'putzen') b.sm = Math.max(0, b.sm - .5); else if (K === 'pflege') { b.gv = 0; if (b.gs > 1) this.add(v, 'essen', 1) } else { if (K === 'garten' ? b.gs >= g : b.fs) { weg(); return } M.forEach(m => m.fertig()); if (K === 'garten') { b.gs = g; b.gz = this.t; b.gv = 0 } else { b.fs = 1; b.fz = this.t } }
        p.mood = Math.min(100, p.mood + 7); p.fun += 20; this.emit('decor', { b }); if (K === 'garten' || K === 'schmuck') this.note(p, K === 'schmuck' ? 'Hat das Haus geschmückt' : ['', 'Hat Beete ums Haus angelegt', 'Hat den Garten eingezäunt', 'Hat Bäumchen gepflanzt und eine Bank aufgestellt'][g])
      } }); p.why = K === 'garten' ? ['', 'Legt Beete ums Haus an', 'Baut einen Zaun um den Garten', 'Pflanzt Bäumchen im eigenen Garten'][g] : { moos: 'Kratzt Moos vom Haus', putzen: 'Putzt das Haus', pflege: 'Jätet den Garten', schmuck: 'Schmückt das Haus mit Blumenkästen' }[K]; return true
    }
  })
}
