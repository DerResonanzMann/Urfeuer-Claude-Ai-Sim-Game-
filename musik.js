// Hintergrundmusik: vierzehn eigene Stücke, ausgewählt nach dem, was gerade zu sehen ist. Wichtiges blendet sofort über,
// Ruhiges wechselt erst, wenn ein Stück zu Ende ist, mit einer Pause dazwischen. Gestreamt, damit es kaum Speicher braucht
import { DAY } from './time.js';
const NAH = (a, x, z, r) => a && Math.abs(a.x - x) < r && Math.abs(a.z - z) < r;
// Was passt gerade? Liefert [Stück, dringend]
export function stimmung(S, C, spielt) {
  if (!spielt) return ['titel', 1]; const x = C.x, z = C.z; let v = null, d = 1e9; for (const q of S.villages) if (!q.dead) { const e = Math.hypot(q.x - x, q.z - z); if (e < d) { d = e; v = q } }
  if (S.wars.some(w => w.ph === 'stellung' || w.ph === 'schlacht' ? !w.A || Math.hypot(w.A.rx - x, w.A.rz - z) < 200 : 0) || S.wk && ['feuer', 'sturm', 'front'].includes(S.wk.ph) && Math.hypot(S.wk.x - x, S.wk.z - z) < 160) return ['krieg', 1];
  if (S.dis.some(q => !(q.dur > DAY * 2) && NAH(q.x === undefined ? v : q, x, z, 130)) || v && d < 90 && v.b.filter(b => b.fire > 0).length > 1) return ['gefahr', 1];
  if (v && d < 110) {
    if (v.tra?.some(T => T.ph && T.ph !== 'warte')) return ['trauer', 1]; const F = S.festJetzt?.(v); if (F) return [F[0] === 'weihnacht' ? 'weihnacht' : 'fest', 1]; const Z = v.sz || []; if (Z.some(q => q.k === 'turnier')) return ['ritter', 1]; if (Z.some(q => ['kirmes', 'zirkus', 'hochzug', 'richtfest'].includes(q.k))) return ['fest', 1]
  }
  const h = S.hour, s = S.sun; if (h > s.set + 1.2 || h < s.rise - .6) return ['nacht', 0]; if (h > s.set - 1.4) return ['abend', 0]; const L = []; if (S.weather.ground > .35) L.push('winter', 'winter'); if (v && d < 220) { if (S.rz?.(v)) L.push('ritter', 'tag'); else L.push(...[['ruhig'], ['ruhig', 'tag'], ['tag', 'ruhig'], ['tag', 'ritter'], ['dampf', 'tag'], ['modern', 'modern', 'tag']][v.age] || ['tag']) } else L.push('ruhig', 'titel'); return [L[(S.day + (S.hour / 3 | 0)) % L.length], 0]
}
export class Musik {
  constructor(snd) { this.snd = snd; this.vol = .5; this.an = true; this.P = []; this.i = 0; this.jetzt = null; this.pause = 0; this.t = 0 }
  // Muss bei der ersten Berührung aufgerufen werden, sonst sperren Handys die Wiedergabe
  start() {
    if (this.P.length || !this.snd.c) return; const c = this.snd.c; try {
      this.g = c.createGain(); this.g.gain.value = 0; this.g.connect(c.destination); for (let i = 0; i < 2; i++) { const a = new Audio(); a.preload = 'auto'; a.playsInline = true; a.src = './k/m_titel.mp3'; const q = c.createMediaElementSource(a), g = c.createGain(); g.gain.value = 0; q.connect(g); g.connect(this.g); this.P.push({ a, g, n: 'titel' }); const p = a.play(); p?.then?.(() => { if (this.akt !== this.P[i]) a.pause() }).catch(() => { }) } this.laut(.1)
    } catch (e) { console.warn('Musik geht nicht', e); this.P = [] }
    document.addEventListener('visibilitychange', () => { if (document.hidden) for (const p of this.P) p.a.pause(); else if (this.akt) this.akt.a.play().catch(() => { }) })
  }
  laut(z = .6) { if (this.g) this.g.gain.setTargetAtTime(this.an && !this.snd.m ? this.vol * .62 * Math.min(1.2, this.snd.vol ?? 1) : 0, this.snd.c.currentTime, z) }
  spiel(n, z = 2.4) { const t = this.snd.c.currentTime, alt = this.akt; if (alt) { alt.g.gain.cancelScheduledValues(t); alt.g.gain.setTargetAtTime(0, t, z / 3); setTimeout(() => { if (this.akt !== alt) alt.a.pause() }, z * 1700) } if (!n) { this.akt = null; this.jetzt = null; return } const p = this.P[this.i ^= 1]; this.akt = p; this.jetzt = n; if (p.n !== n) { p.a.src = `./k/m_${n}.mp3`; p.n = n } try { p.a.currentTime = .3 } catch { } p.g.gain.cancelScheduledValues(t); p.g.gain.setValueAtTime(0, t); p.g.gain.setTargetAtTime(1, t + .1, z / 3); p.a.play().catch(() => { }) }
  tick(dt, S, C, spielt) {
    if (!this.P.length || document.hidden || (this.t -= dt) > 0) return; this.t = .7; if (!this.an || this.snd.m) { if (this.akt) this.spiel(null, 1); return } const [n, eilt] = stimmung(S, C, spielt), a = this.akt?.a, D = a && a.duration; this.wunsch = n;
    if (eilt && n !== this.jetzt) { if (n !== this.w0) { this.w0 = n; this.wN = 0 } if (++this.wN > (this.jetzt ? 2 : 0)) { this.dr = 1; this.spiel(n); this.pause = 0 } return } this.w0 = null;
    // Vorbei, was dringend war: sanft ausblenden, dann erst einmal Ruhe
    if (!eilt && this.dr) { this.dr = 0; this.spiel(null, 5); this.pause = 14; return }
    if (a && D && (a.ended || a.currentTime > D - 3)) { if (eilt) this.spiel(n, 2.4); else { this.spiel(null, 4); this.pause = 22 + Math.random() * 38 } return }
    if (!this.akt) { if ((this.pause -= .7) <= 0) this.spiel(n, 4) } else if (a.paused && !a.ended) a.play().catch(() => { })
  }
}
