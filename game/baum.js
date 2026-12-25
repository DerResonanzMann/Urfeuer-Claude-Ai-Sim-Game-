// Größe und Gestalt der Bäume: jeder Baum ist anders hoch und breit, je nach Art. Junge Bäume wachsen vom Keimling an sichtbar mit
const A = { oak: [1.3, 1.16], maple: [1.25, 1.1], birch: [1.25, 1.02], fir: [1.62, 1.14], pine: [1.5, 1.14] };
const z = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x) };
// [Höhe, Breite] ausgewachsen, bezogen auf das Modell. Bäume im Ort bleiben kleiner als die im Wald
export function form(t) { const a = z(t.id), b = z(t.id + .5), q = A[t.sp] || A.oak, h = q[0] * (t.keep ? .7 + .42 * a : .66 + 1.02 * Math.pow(a, 1.5)); return [t.s * h, .88 * t.s * q[1] * (.82 + .36 * b) * (.62 + .3 * h)] }
export const reife = g => g >= 1 ? 1 : .05 + .95 * Math.pow(Math.max(0, g), 1.15);
export const hoehe = t => form(t)[0] * reife(t.g) * 6;
// Aus einem gefällten Baum wird an derselben Stelle ein neuer Setzling
export function neuGepflanzt(t, r) { Object.assign(t, { st: 0, g: .03, s: .72 + r() * .5, ft: 0, fd: 0, shake: 0, trim: 0, lost: 0, res: 0, burn: 0, bad: 0, old: 0 }) }
