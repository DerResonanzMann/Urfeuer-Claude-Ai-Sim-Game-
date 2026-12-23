// Spielregeln, die man jederzeit in den Einstellungen ändern kann. Sie gelten je Welt und werden mitgespeichert
import { DAY, LIFE } from './time.js';
import { clamp } from './world.js';
const SP = { halb: [0, 'Aus'], x5: [.5, 'Langsam'], x1: [1, 'Normal'], x2: [2, 'Schnell'], x4: [4, 'Sehr schnell'] };
// Schlüssel, Bereich, Titel, Erklärung, Auswahl
export const REGELN = [
  ['geburt', 'Menschen', 'Geburten', '', [[0, 'Aus'], [.5, 'Wenige'], [1, 'Normal'], [2, 'Viele']]],
  ['alt', 'Menschen', 'Altern', 'Aus: Niemand wird älter oder stirbt an Altersschwäche', [SP.halb, SP.x5, SP.x1, SP.x2]],
  ['hunger', 'Menschen', 'Hunger und Durst', '', [[0, 'Aus'], [.6, 'Wenig'], [1, 'Normal'], [1.5, 'Viel']]],
  ['krank', 'Menschen', 'Krankheiten', '', [[0, 'Aus'], [1, 'An']]],
  ['armut', 'Menschen', 'Armut', 'Manche verlieren alles und leben auf der Straße', [[0, 'Aus'], [.5, 'Selten'], [1, 'Normal'], [2, 'Viel']]],
  ['feste', 'Menschen', 'Feste', 'Weihnachten, Silvester, Frühlingsfest, Mittsommer, Erntedank', [[0, 'Aus'], [1, 'An']]],
  ['zufall', 'Menschen', 'Zufallsereignisse', '', [[0, 'Aus'], [.5, 'Selten'], [1, 'Normal'], [2.5, 'Oft']]],
  ['bau', 'Orte', 'Bautempo', '', [[.5, 'Langsam'], [1, 'Normal'], [2, 'Schnell'], [4, 'Sehr schnell']]],
  ['wissen', 'Orte', 'Fortschritt durch die Zeitalter', 'Aus: Die Orte bleiben in ihrer Zeit', [SP.halb, SP.x5, SP.x1, SP.x2, SP.x4]],
  ['frei', 'Orte', 'Baumaterial', 'Immer da: Es muss nichts hergestellt werden', [[0, 'Selbst herstellen'], [1, 'Immer da']]],
  ['neu', 'Orte', 'Neue Orte gründen', '', [[0, 'Aus'], [1, 'An']]],
  ['deko', 'Orte', 'Blumen und Schmuck', '', [[0, 'Aus'], [.5, 'Wenig'], [1, 'Normal'], [2.5, 'Viel']]],
  ['wetter', 'Natur', 'Wetter', '', [[0, 'Wechselhaft'], [1, 'Immer schön'], [2, 'Viel Regen'], [3, 'Stürmisch']]],
  ['jahr', 'Natur', 'Jahreszeit', '', [[-1, 'Wechselt'], [0, 'Frühling'], [1, 'Sommer'], [2, 'Herbst'], [3, 'Winter']]],
  ['wuchs', 'Natur', 'Bäume und Felder wachsen', '', [[.5, 'Langsam'], [1, 'Normal'], [2, 'Schnell'], [4, 'Sehr schnell']]],
  ['tiere', 'Natur', 'Wilde Tiere', '', [[.3, 'Wenige'], [1, 'Normal'], [2, 'Viele']]],
  ['wolf', 'Natur', 'Wölfe', '', [[0, 'Friedlich'], [1, 'Jagen auch Menschen']]]
];
const STD = { jahr: -1, wetter: 0, frei: 0 };
const BAU = ['holz', 'stein', 'balken', 'bretter', 'quader', 'ziegel', 'glas', 'eisen'];
export function extendRegeln(Sim) {
  const P = Sim.prototype, live = P.live, fam = P.family, work = P.work, vt = P.villageTick, wt = P.weatherTick, inf = P.infect, wolf = P.wolf, sett = P.settlers, beau = P.beautify, sea = Object.getOwnPropertyDescriptor(P, 'season').get;
  Object.defineProperty(P, 'season', { configurable: true, get() { const j = this.reg?.jahr ?? -1; return j < 0 ? sea.call(this) : j + .5 } });
  Object.assign(P, {
    R(k) { return this.reg?.[k] ?? STD[k] ?? 1 },
    regel(k, x) { this.reg = { ...this.reg, [k]: x }; if (k === 'jahr' || k === 'wetter') this.weather.t = 0; if (k === 'krank' && !x) for (const p of this.people) p.ill = 0 },
    live(p, dt) {
      const r = this.reg; if (!r) return live.call(this, p, dt); const a = p.age, h = p.hunger, t = p.thirst; live.call(this, p, dt); if (p.state !== 'live') return; const A = this.R('alt'), H = this.R('hunger'); if (A !== 1 && p.age > a) p.age = a + (p.age - a) * A; if (H !== 1) { if (p.hunger > h) p.hunger = h + (p.hunger - h) * H; if (p.thirst > t) p.thirst = t + (p.thirst - t) * H; if (!H) { p.hunger = Math.min(p.hunger, 30); p.thirst = Math.min(p.thirst, 30) } }
    },
    family(p, v, d) { const g = this.R('geburt'); if (p.preg || g === 1) return fam.call(this, p, v, d); if (g) fam.call(this, p, v, d * g) },
    work(p, j) { const x = work.call(this, p, j); return j === 'bauen' ? x * this.R('bau') : x },
    villageTick(v, dt) {
      const w = v.wissen; vt.call(this, v, dt); if (!this.reg) return; const f = this.R('wissen'); if (f !== 1 && v.wissen > w) v.wissen = w + (v.wissen - w) * f; if (this.R('frei')) for (const k of BAU) if (v.store[k] < 40) v.store[k] = Math.min(40, this.cap(v))
    },
    weatherTick(dt) { const w = this.weather, m = this.R('wetter'), o = w.t; wt.call(this, dt); if (m && w.t > o) { const kalt = this.temp() < 1, r = this.r(); if (m === 1) w.k = r < .75 ? 'klar' : 'wolkig'; else if (m === 2) w.k = r < .7 ? kalt ? 'schnee' : 'regen' : 'wolkig'; else w.k = r < .5 ? kalt ? 'schnee' : 'gewitter' : r < .8 ? kalt ? 'schnee' : 'regen' : 'wolkig'; w.t = DAY * this.rnd(.3, .8) } },
    infect(p) { return this.R('krank') ? inf.call(this, p) : false },
    wolf(a) { wolf.call(this, a); if (!this.R('wolf') && a.st === 'chase' && this.byId.get(a.prey)?.state) { a.st = 'graze'; a.t = 5 } },
    settlers(v, L) { if (this.R('neu')) return sett.call(this, v, L) },
    beautify(p, v) { const d = this.R('deko'); if (!d || d < 1 && this.r() > d) return false; return beau.call(this, p, v) }
  });
}
