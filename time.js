// Zentrale Uhr: Alle Systeme rechnen mit diesen Werten. Eine Einheit = 1 Sekunde bei Geschwindigkeit 1x.
export const DAY = 300;          // Ein Tag dauert 5 Minuten bei 1x
export const SEASOND = 3;        // Tage je Jahreszeit
export const YEARD = SEASOND * 4, YEAR = DAY * YEARD;
export const LIFE = 3;           // Menschen altern ein Lebensjahr in so vielen Tagen
export const SPEEDS = [.5, 1, 2, 3, 4, 6, 8, 10, 15, 25, 50, 100];
// Sonnenauf- und -untergang je Jahreszeit (0 = Frühlingsanfang ... 4)
export const sun = season => { const y = Math.cos((season - 1.5) / 4 * Math.PI * 2); return { rise: 6.4 - y * 1.5, set: 18.9 + y * 1.9 } };
