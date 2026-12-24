// PC-Steuerung: Die Maus dreht die Kamera ohne gedrückte Taste (Zeiger gefangen), alle Menüs liegen auf Tasten
import { clamp } from './world.js';
// Taste, Name, Knopf in der Leiste
export const LEISTE = { g: 'geld', v: 'welt', o: 'village', b: 'bauen', k: 'kraft', l: 'laufen', m: 'karte', t: 'tempo', h: 'weg' };
export const tasteFuer = b => { for (const k in LEISTE) if (LEISTE[k] === b) return k.toUpperCase(); return '' };
export const LISTE = {
  oben: [['Maus', 'Kamera drehen, Klick wählt aus, was in der Bildmitte ist'], ['W A S D', 'Bewegen, mit Umschalt schneller'], ['Q  E', 'Drehen'], ['Mausrad', 'Zoomen'], ['Alt', 'Mauszeiger frei oder wieder einfangen'], ['Leertaste', 'Pause'], ['1 bis 8', 'Tempo, bei offener Bauleiste: Auswahl'], ['G V O B K', 'Geld, Welt, Ort, Bauen, Kräfte'], ['L  M  T  H', 'Laufen, Karte, Tempo, Oberfläche ausblenden'], ['P', 'Einstellungen'], ['R  Enter', 'Beim Bauen: drehen, setzen'], ['Esc', 'Schließen']],
  lauf: [['Maus', 'Umsehen'], ['W A S D', 'Laufen, mit Umschalt rennen'], ['E oder Linksklick', 'Handlung'], ['R', 'Zweite Handlung'], ['Q oder Rechtsklick', 'Alle Möglichkeiten, dann mit 1 bis 9 wählen'], ['F  C  V', 'Zuschlagen, blocken, ausweichen'], ['Leertaste', 'Springen'], ['Alt', 'Mauszeiger frei'], ['P', 'Einstellungen'], ['L', 'Laufen beenden']]
};
export class Maus {
  // A: { cv, an, spielt, V, me, opt, tap, braucht, hint }
  constructor(A) {
    this.A = A; this.frei = false; this.warFest = false; const k = this.kreuz = document.createElement('div'); k.id = 'kreuz'; k.hidden = true; document.body.append(k);
    document.addEventListener('pointerlockchange', () => { const f = this.fest; if (!f && !this.selbst && this.A.spielt()) { this.frei = true; this.warFest = false } this.selbst = 0; if (f && !this.gesagt) { this.gesagt = 1; A.hint('Maus dreht die Kamera. Alt gibt den Mauszeiger frei', 1) } this.zeig() });
    document.addEventListener('mousemove', e => { if (!this.fest) return; const C = A.V().C, s = .0023 * (A.opt.mausT || 1); if (Math.abs(e.movementX) > 400 || Math.abs(e.movementY) > 400) return; C.tyaw -= e.movementX * s; C.tpit = clamp(C.tpit + e.movementY * s * (A.opt.mausU ? -1 : 1), A.me.on ? .06 : .12, 1.45); if (A.me.on) A.me.turnT = 2.5 });
    document.addEventListener('mousedown', e => { if (!this.fest) return; e.preventDefault(); if (A.me.on) { if (e.button === 0) A.me.key('act'); else if (e.button === 2) A.me.key('mehr') } else if (e.button === 0) A.tap(innerWidth / 2, innerHeight / 2) });
    document.addEventListener('contextmenu', e => { if (this.fest) e.preventDefault() });
    document.addEventListener('wheel', e => { if (this.fest) { const C = A.V().C; C.td = clamp(C.td * Math.exp(clamp(e.deltaY, -120, 120) * .0016), 4, 460) } }, { passive: true });
  }
  get an() { return this.A.an && this.A.opt.maus !== 0 } get fest() { return document.pointerLockElement === this.A.cv }
  fang() { if (!this.an || this.fest || !this.A.spielt() || this.A.braucht()) return false; this.frei = false; try { const r = this.A.cv.requestPointerLock(); r?.catch?.(() => { }) } catch { } return true }
  los() { if (this.fest) { this.selbst = 1; document.exitPointerLock() } }
  // Klick in die Welt: fängt die Maus ein, statt etwas auszuwählen
  klick() { if (this.fest) return true; if (!this.an || this.frei && !this.A.me.on) return false; return this.fang() }
  alt() { if (!this.an) return; if (this.fest) { this.frei = true; this.warFest = false; this.los() } else { this.frei = false; this.fang() } this.zeig() }
  // Fenster und Leisten brauchen den Zeiger: solange loslassen, danach wieder einfangen
  tick() { if (!this.A.an) return; const b = !this.A.spielt() || this.A.braucht(); if (this.fest && (b || !this.an)) { this.warFest = this.an; this.los() } else if (!b && this.warFest && !this.fest && !this.frei) { this.warFest = false; this.fang() } if (this.vz !== (this.fest && !this.A.me.on)) this.zeig() }
  zeig() { this.vz = this.fest && !this.A.me.on; this.kreuz.hidden = !this.vz }
}
