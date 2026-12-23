// Wirtschaft: Preise aus Vorrat und Bedarf, Betriebe mit eigener Kasse, Haushalt der Orte, Kredite, Handel nach Preisen
import { clamp, dist } from './world.js';
import { BD, RES } from './data.js';
import { DAY } from './time.js';
import { STAND, betrieb } from './stand.js';
// Grundpreis je Stück, darum schwankt der Preis
export const GP = { holz: .2, stein: .2, kohle: .35, fleisch: .4, essen: .36, wasser: .05, leder: .5, balken: .4, bretter: .3, quader: .35, lehm: .15, ziegel: .35, glas: .7, moebel: 1.5, korn: .2, eisen: .8, energie: .1 };
export const WARE = Object.keys(GP).filter(k => k !== 'energie');
export const STEUERN = [['e', 'Einkommen'], ['b', 'Betriebe'], ['h', 'Handel und Läden'], ['g', 'Häuser']];
const STUFE = [{ e: 6, b: 6, h: 5, g: 5 }, { e: 16, b: 15, h: 12, g: 12 }, { e: 34, b: 32, h: 28, g: 30 }];
const GPJ = new Set(['saeger', 'metz', 'zimmer', 'ziegler', 'glaser', 'tischler', 'baecker', 'koch', 'schmelzer', 'forst', 'bruch', 'agrar']);
const AMT = new Set(['soldat', 'lehrer', 'arzt', 'polizist', 'feuerw', 'bauen', 'wasser', 'versorg', 'technik', 'buero']), PFLEGE = { schule: .5, klinik: 1.2, polizei: 1, feuerwehr: 1, rathaus: 1, kaserne: .5, flugplatz: 3, bahnhof: .8, wasserwerk: .7, kraftwerk: 1, burg: .8, halle: .3, haltestelle: .1 };
const WERK = { saeger: 'bretter', zimmer: 'balken', metz: 'quader', ziegler: 'ziegel', glaser: 'glas', tischler: 'moebel', baecker: 'essen', koch: 'essen', schmelzer: 'eisen' };
const AB = { bretter: 1, balken: 1, kohle: 1, korn: 2, lehm: 2, quader: 2, ziegel: 2, moebel: 2, glas: 3, eisen: 3 };
export const kennt = (v, k) => v.age >= (AB[k] || 0);
export const firma = b => betrieb(b) && b.k !== 'feld';
export const steuerStufe = v => { const s = v.st, m = (s.e * 2 + s.b + s.h * .6 + s.g * .6) / 4.2; return m < 10.5 ? 0 : m < 24 ? 1 : 2 };
export function extendWirtschaft(Sim) {
  const P = Sim.prototype, add = P.add, work = P.work, deliver = P.deliver, shop = P.shop, demand = P.demand, indoor = P.indoor, vt = P.villageTick; Object.assign(P, {
    // ---------- Buchführung je Ort
    wi(v) {
      let w = v.wi; if (!w) w = v.wi = { p: {}, pr: {}, vb: {}, im: {}, ex: {}, zu: {}, l: {}, ein: {}, aus: {}, h: [], t: this.t, kr: 0 }; if (!v.st) { v.st = { ...STUFE[v.steuer ?? 1] }; v.stL = v.steuer = v.steuer ?? 1 }
      const S = v.store, D = Object.getOwnPropertyDescriptor(S, 'geld'); if (!D || !D.get) { const g = S.geld || 0; if (!w.eins) { v.kasse = (v.kasse || 0) + g; w.eins = 1 } v.kasse = v.kasse || 0; Object.defineProperty(S, 'geld', { enumerable: true, configurable: true, get: () => Math.max(0, v.kasse), set: x => { const d = x - Math.max(0, v.kasse); v.kasse += d; this.buch(v, d > 0 ? 'Handel' : 'Einkauf', d) } }) } return w
    },
    buch(v, k, x) { const w = v.wi; if (!w || !x) return; const o = x > 0 ? w.ein : w.aus; o[k] = (o[k] || 0) + Math.abs(x) },
    zahl(v, k, x) { this.wi(v); v.kasse += x; this.buch(v, k, x) },
    add(v, k, n, art) { const w = this.wi(v), S = v.store; if (k === 'geld') { v.kasse += n; this.buch(v, 'Handel', n); return } const a = S[k]; add.call(this, v, k, n); const d = S[k] - a; if (d > 0) { if (art !== 'r') { const o = art === 'im' ? w.im : w.pr; o[k] = (o[k] || 0) + d } w.zu[k] = (w.zu[k] || 0) + d } },
    aus(v, k, n) { const w = this.wi(v); w.ex[k] = (w.ex[k] || 0) + n; w.zu[k] = (w.zu[k] || 0) - n },
    soll(v, k) { const n = this.of(v).length; return k === 'essen' ? n * 2.6 + 6 : k === 'wasser' ? n * 1.2 + 4 : k === 'fleisch' ? n * .6 + 4 : k === 'moebel' ? 4 + n * .08 : Math.min(this.cap(v) * .5, 16 + n * .25) },
    preisv(v, k) { return (this.wi(v).p[k] ?? 1) * (GP[k] || .2) },
    // Preise folgen alle paar Sekunden dem Vorrat und dem Verbrauch, aber träge
    markt(v, d) {
      const w = this.wi(v), S = v.store; w.bi = w.bi || {}; for (const k of WARE) { const net = S[k] - (w.l[k] ?? S[k]), c = Math.max(0, (w.zu[k] || 0) - net); w.vb[k] = (w.vb[k] || 0) + c; w.l[k] = S[k]; w.zu[k] = 0; const s = this.soll(v, k), z = clamp(Math.pow((s + 3) / (S[k] + 3), .75), .35, 3.2), o = w.p[k] ?? z; w.p[k] = o + (z - o) * Math.min(1, d * 2.2) }
      if (this.t - w.t > DAY) { const n = this.of(v), A = n.filter(p => p.age >= 14 && p.age < 66), bip = Object.entries(w.pr).reduce((s, [k, x]) => s + x * this.preisv(v, k), 0) + (w.dl || 0); w.g = { pr: w.pr, vb: w.vb, im: w.im, ex: w.ex, ein: w.ein, aus: w.aus }; w.pr = {}; w.vb = {}; w.im = {}; w.ex = {}; w.ein = {}; w.aus = {}; w.dl = 0; w.t = this.t; w.h.push([this.day, n.length, Math.round(v.kasse), Math.round(bip * 10) / 10, Math.round(this.index(v) * 100), Math.round(A.reduce((s, p) => s + (p.geld || 0), 0) / Math.max(1, A.length) * 10) / 10]); if (w.h.length > 40) w.h.shift(); }
    },
    index(v) { let s = 0, n = 0; for (const [k, g] of [['essen', 4], ['holz', 1], ['bretter', 1], ['quader', 1], ['moebel', .6], ['fleisch', 1]]) { s += (v.wi.p[k] ?? 1) * g; n += g } return s / n },
    // ---------- Betriebe
    fi(b) { return b.fi || (b.fi = { g: 12, u: 0, k: 0, gw: 0, lv: 1, s: 0 }) },
    betriebVon(v, p, k) { if (k) { const L = v.b.filter(b => b.k === k && b.done && !b.over); return p.biz && L.find(b => b.id === p.biz) || L.find(b => !(b.zu > this.t)) || L[0] } const L = v.b.filter(b => BD[b.k].job === p.job && firma(b)); return L[p.id % L.length] },
    // Gelieferte Ware bringt dem Betrieb Umsatz, wer für sich allein arbeitet, verdient selbst
    umsatz(v, p, k, n, b) { const x = n * this.preisv(v, k); b = b || this.betriebVon(v, p); if (b) this.fi(b).u += x; else if (p) p.vd = (p.vd || 0) + x * .5 },
    deliver(p, v) { const c = p.carry; deliver.call(this, p, v); if (c && c.k !== 'deko') this.do(p, () => { this.umsatz(v, p, c.k, c.n); if (c.k2) this.umsatz(v, p, c.k2, c.n2) }) },
    shop(p, v, k, inp, ...r) { const b = this.betriebVon(v, p, k); if (b && b.zu > this.t) return false; const ok = shop.call(this, p, v, k, inp, ...r); if (ok && b) { const f = this.fi(b); for (const q in inp) f.k += inp[q] * this.preisv(v, q) } return ok },
    work(p, j) { const x = work.call(this, p, j); if (j === 'bauen') return x; const v = this.V(p), b = v && this.betriebVon(v, p); return b && b.fi && BD[b.k].job === j ? x * (1 + (b.fi.lv - 1) * .12) : x },
    demand(v) { const D = demand.call(this, v); for (const b of v.b) if (b.zu > this.t && BD[b.k].job && !v.b.some(o => o !== b && o.k === b.k && o.done && !(o.zu > this.t))) D[BD[b.k].job] = 0;
      // Teure Ware lohnt sich, und halb leere Lager werden aufgefüllt, auch für den Verkauf an andere Orte
      if (v.age > 1 && !v.crisis) for (const j in WERK) if (D[j] !== undefined && v.b.some(b => BD[b.k].job === j && b.done && !(b.zu > this.t))) { const k = WERK[j], S = v.store[k], s = this.soll(v, k) * 1.6; D[j] = Math.max(D[j], clamp(1 - S / s) * .42) + clamp((this.wi(v).p[k] ?? 1) - 1.3, 0, 1) * .2 } return D },
    // Dienstleistung: wer in seinem Betrieb arbeitet, verdient auch ohne Ware (Schmied, Schneider, Wirt, Techniker)
    indoor(p, v, k, d, fn, why, ...r) { const D = BD[k], ein = D.job && D.job === p.job && !GPJ.has(p.job); return indoor.call(this, p, v, k, d, ein ? (...a) => { fn && fn(...a); const b = this.betriebVon(v, p, k); if (b && firma(b)) { const x = .16 * d * (1 + .1 * v.age); this.fi(b).u += x; v.wi.dl = (v.wi.dl || 0) + x } } : fn, why, ...r) },
    villageTick(v, dt) { vt.call(this, v, dt); if (v.dead) return; if ((v.mkT = (v.mkT ?? 0) + dt) > 5) { this.markt(v, v.mkT / DAY); v.mkT = 0 } },
    // ---------- Zahltag, zweimal am Tag
    zahltag(v, A, d, K) {
      const w = this.wi(v); if (v.steuer !== v.stL) v.st = { ...STUFE[v.steuer ?? 1] }; let st = v.steuer = v.stL = steuerStufe(v); const T = v.st, a = v.age < 1 ? .5 : 1, leb = .7 * clamp(.5 + this.index(v) * .5, .6, 1.8), F = new Map(), by = new Map(); for (const b of v.b) if (firma(b)) { F.set(b, []); if (!by.has(BD[b.k].job)) by.set(BD[b.k].job, []); by.get(BD[b.k].job).push(b) }
      let ek = 0, oe = 0; for (const p of A) {
        const s = p.job ? p.skill[p.job] || 0 : 0, L = p.job && by.get(p.job), b = L && L[p.id % L.length], biz = p.biz && this.byId.get(p.biz); let g = p.me ? 0 : p.job ? 1.2 + s * 3.4 : .3; g *= d * a; if (b) { F.get(b).push(p); this.fi(b).lo = (this.fi(b).lo || 0) + g } else if (AMT.has(p.job)) oe += g * (v.age < 2 ? .22 : .5); else if (p.vd) { g = g * .55 + Math.min(4 * d, p.vd); }
        p.vd = 0; if (biz) { const f = this.fi(biz), e = Math.max(0, Math.min(f.g * .25, 5 * d)); f.g -= e; g += 1.2 * d * a + e } g += ((p.rat ? 1.5 : 0) + (p === K ? 3 : 0)) * d * a; const t = p === K ? 0 : g * T.e / 100; ek += t; p.geld = Math.max(0, (p.geld || 0) + g - t - (p.me ? 0 : (leb + Math.max(0, (p.geld || 0) - 90) * .02) * d * a));
        if (!p.me) { p.ruf = Math.max(0, (p.ruf || 0) + d * (.9 + s * 1.6 + (p.mood - 50) / 160)); if (!p.gs && s > .3 && p.ruf > 20) { p.gs = 1; this.note(p, `${STAND[1][p.sex === 'f' ? 1 : 0]} geworden`) } } if (st === 2 && K && p !== K && !p.me && this.r() < .3 * d) this.merk(p, K, 'steuer', -5)
      }
      this.zahl(v, 'Einkommensteuer', ek); if (oe) this.zahl(v, 'Löhne der Gemeinde', -oe);
      // Betriebe rechnen ab
      let bs = 0; for (const [b, L] of F) { const f = this.fi(b); if (L.length && !f.u && !WERK[BD[b.k].job]) { f.u = (f.lo || 0) * 1.12 + .5 * d; w.dl = (w.dl || 0) + f.u } const x = f.u - f.k - (f.lo || 0) - (L.length ? .4 : .08) * d * a * f.lv, t = Math.max(0, x) * T.b / 100; bs += t; f.g = Math.min(200 * f.lv, f.g + x - t); f.gw = f.gw * .5 + (x - t) / d * .5; f.um = (f.um || 0) * .5 + f.u / d * .5; f.n = L.length; f.u = f.k = f.lo = 0; this.lage(v, b, f, L, d) } if (bs) this.zahl(v, 'Gewerbesteuer', bs);
      let gs = 0, pf = 0; for (const b of v.b) { if (!b.done) continue; const D = BD[b.k]; if (D.beds) gs += .1 * (1 + D.age) * T.g / 12; if (PFLEGE[b.k]) pf += PFLEGE[b.k]; else if (b.k === 'laterne') pf += .012 } if (v.age >= 1) this.zahl(v, 'Haussteuer', gs * d); if (pf) this.zahl(v, 'Unterhalt', -pf * d * .5); if (w.kr) this.zahl(v, 'Zinsen', -w.kr * .02 * d);
      v.appr = clamp(v.appr + ([2.2, 0, -3.2][st] - Math.max(0, T.e - 34) * .12) * d, 0, 100); if (v.kasse < -20) v.appr = clamp(v.appr - 1.5 * d, 0, 100);
      if (K && !K.me) {
        if (!v.stM && this.r() < .3 * d) { v.steuer = v.kasse < -10 ? 2 : v.appr < 42 ? 0 : K.tr.gier > .62 ? 2 : 1; if (v.steuer === 0 && v.kasse < 30) v.steuer = 1 } if (!v.stM) { if (v.kasse < -30 && w.kr < 200) this.kredit(v, 60); else if (w.kr && v.kasse > 90) this.kredit(v, -Math.min(w.kr, 60)) }
        if (v.kasse > 60 && (v.appr < 55 || v.mood < 52 || v.kasse > 110 && this.r() < .3) && !this.atWar(v)) this.fest(v, K); if (v.kasse > 55) for (const p of A) if (p.geld < 3 && !p.me && v.kasse > 40) { this.zahl(v, 'Hilfe für Arme', -5); p.geld += 5; if (this.r() < .4) this.merk(p, K, 'hilf', 8) }
      }
    },
    setSteuer(v, k, x) { this.wi(v); v.st = { ...v.st, [k]: x }; v.stM = 1; v.steuer = v.stL = steuerStufe(v) },
    kredit(v, x) { const w = this.wi(v); if (x > 0 && w.kr + x > 400 || x < 0 && v.kasse < -x) return false; w.kr = Math.max(0, w.kr + x); v.kasse += x; this.chron(v, x > 0 ? `${v.name} leiht sich ${x} Münzen.` : `${v.name} zahlt ${Math.round(-x)} Münzen zurück.`, 'liste', v); return true },
    // Gute Betriebe wachsen, schlechte gehen pleite. Was der Ort dringend braucht, stützt die Gemeinde
    lage(v, b, f, L, d) {
      if (b.zu > this.t) return; if (b.zu) { b.zu = 0; f.g = 15; this.chron(v, `${BD[b.k].n} in ${v.name} macht wieder auf.`, 'haus', b) }
      const N = BD[b.k].n; if (f.g > 45 * f.lv && f.gw > .5 && f.lv < 4 && L.length) { f.g -= 25 * f.lv; f.lv++; this.chron(v, `${N} in ${v.name} läuft gut und wächst auf Stufe ${f.lv}.`, 'stern', b); return } if (f.g > -18) { f.s = 0; return }
      const zwei = v.b.some(o => o !== b && o.k === b.k && o.done && !(o.zu > this.t)), satt = !L.length; if (!zwei && !satt && (f.s = (f.s || 0) + 1) < 4 || v.age < 2) { const z = Math.min(20, -f.g); this.zahl(v, 'Zuschüsse', -z * .4); f.g = 0; return }
      const o = this.byId.get(b.own); if (o) { o.biz = 0; b.own = 0; this.note(o, `${N} ist pleite`); o.mood = Math.max(0, o.mood - 25) } f.g = 0; f.s = 0; f.lv = Math.max(1, f.lv - 1); f.gw = 0; if (satt) return; b.zu = this.t + DAY * (zwei ? 2 : .7); this.chron(v, `${N} in ${v.name} ist pleite und schließt.`, 'info', b); for (const p of L) if (p.job === BD[b.k].job && !p.me && !p.fix) p.jt = 0
    },
    // Wonach verlangt der Ort? Werte von 0 bis 1
    bedarf(v) { const L = this.of(v), n = L.length || 1, w = this.wi(v), A = L.filter(p => p.age >= 14 && p.age < 66), al = A.filter(p => !p.job).length / Math.max(1, A.length), kn = WARE.filter(k => !['wasser', 'lehm', 'korn'].includes(k) && kennt(v, k)), x = kn.reduce((s, k) => s + clamp(((w.p[k] ?? 1) - 1) / 1.6), 0) / kn.length, lad = v.b.filter(b => BD[b.k].laden && b.done).length, geld = A.reduce((s, p) => s + (p.geld || 0), 0) / Math.max(1, A.length); return { wohnen: clamp((v.hw || 0) / n * 4 +  (v.free < 1 ? .35 : .08)), handel: clamp(v.age < 1 ? 0 : (n / 22 - lad) * .4 + geld / 90), werk: clamp(x * 2.4), amt: clamp(v.age < 2 ? 0 : n / 60 * .5 + al), al } },
    // ---------- Handel richtet sich nach den Preisen beider Orte
    surplus(v, o) {
      const w = this.wi(v), z = this.wi(o); let b = null, bs = 0; for (const k of WARE) { if (k === 'wasser' || k === 'lehm' || v.hx?.[k] === 0 || v.hx?.[k] === 2 || o.hx?.[k] === 0 || o.hx?.[k] === 1) continue; if (k === 'eisen' && v.age >= 3 && v.store.eisen < 60) continue; const m = v.store[k] - (k === 'essen' ? this.of(v).length * 2.5 : 24) - Math.max(0, o.store[k] - 8) * .6; if (m < 2) continue; const s = Math.min(m, 40) * GP[k] * Math.max(.05, (z.p[k] ?? 1) - (w.p[k] ?? 1) * .8) * (o.hx?.[k] === 2 ? 3 : 1) * (v.hx?.[k] === 1 ? 2 : 1); if (s > bs) { bs = s; b = k } } return b
    },
    // Ware wechselt den Ort: der Käufer zahlt, der Händler verdient, beide Orte nehmen Handelssteuer
    verkauf(v, o, k, n, p, spaeter) { const x = n * (this.preisv(v, k) + this.preisv(o, k)) / 2; if (!spaeter) this.add(o, k, n, 'im'); o.kasse -= x * .5; this.buch(o, 'Einkauf', -x * .5); const t = x * (.35 + v.st.h / 100); v.kasse += t; this.buch(v, 'Handel', t); if (p) p.vd = (p.vd || 0) + x * .3; return x }
  });
}
