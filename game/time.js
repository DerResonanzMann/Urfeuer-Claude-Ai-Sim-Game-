// Zentrale Uhr: Alle Systeme rechnen mit diesen Werten. Eine Einheit = 1 Sekunde bei Geschwindigkeit 1x.
export const DAY = 300;          // Ein Tag dauert 5 Minuten bei 1x
export const SEASOND = 3;        // Tage je Jahreszeit
export const YEARD = SEASOND * 4, YEAR = DAY * YEARD;
export const LIFE = 3;           // Menschen altern ein Lebensjahr in so vielen Tagen
export const SPEEDS = [.5, 1, 2, 3, 4, 6, 8, 10, 15, 25, 50, 100];
// Sonnenauf- und -untergang je Jahreszeit (0 = Frühlingsanfang ... 4)
export const sun = season => { const y = Math.cos((season - 1.5) / 4 * Math.PI * 2); return { rise: 6.4 - y * 1.5, set: 18.9 + y * 1.9 } };
// Ein Spieltag steht für einen Monat. Der erste Frühlingstag ist der März, das Jahr wechselt am 1. Januar
export const MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'], MTAGE = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
export const datum = (d, h) => { const m = (d + 2) % 12, t = Math.min(MTAGE[m], Math.floor(h / 24 * MTAGE[m]) + 1); return { m, t, lang: `${t}. ${MONATE[m]}`, kurz: `${t}. ${m === 4 || m === 2 || m === 5 || m === 6 ? MONATE[m] : MONATE[m].slice(0, 3)}` } };
