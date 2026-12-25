// Rechnet eine Welt im Hintergrund aus und malt sie als Karte für das Startmenü. Sagt auch, wo ein Dorf stehen kann
import { Sim } from './sim.js';
import { SIZE, HALF, clamp, dist } from './world.js';
const BC = [[126, 156, 82], [88, 128, 66], [58, 102, 70], [154, 172, 92], [152, 128, 98], [100, 112, 72], [146, 142, 126]]; let S = null;
function bild(W) {
  const N = 384, q = SIZE / N, D = new Uint8ClampedArray(N * N * 4); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i + .5) * q - HALF, z = (j + .5) * q - HALF, h = W.h(x, z), k = (j * N + i) * 4; let r, g, b; if (h < 0) { const d = clamp(-h / 2.4); r = 92 - 50 * d; g = 158 - 58 * d; b = 176 - 34 * d } else { const c = BC[W.biome(x, z)], s = clamp(.94 + (W.h(x - 3, z - 3) - W.h(x + 3, z + 3)) * .1, .5, 1.4), t = clamp((h - 9) / 12), u = h < .55 ? 1 : 0; r = (u ? 206 : c[0] + (172 - c[0]) * t) * s; g = (u ? 190 : c[1] + (168 - c[1]) * t) * s; b = (u ? 148 : c[2] + (160 - c[2]) * t) * s } D[k] = r; D[k + 1] = g; D[k + 2] = b; D[k + 3] = 255 }
  const f = (x, z, c, a) => { const i = (x + HALF) / q | 0, j = (z + HALF) / q | 0; if (i < 0 || j < 0 || i >= N || j >= N) return; const k = (j * N + i) * 4; for (let n = 0; n < 3; n++) D[k + n] += (c[n] - D[k + n]) * a }; for (const t of W.trees) f(t.x, t.z, t.sp === 'fir' || t.sp === 'pine' ? [34, 72, 50] : t.sp === 'birch' ? [100, 138, 62] : [56, 98, 46], .5); for (const r of W.rocks) f(r.x, r.z, r.k === 'coal' ? [38, 38, 42] : [128, 124, 118], .85); return [D, N]
}
function gut(x, z) { const W = S.w; if (!W.walk(x, z) || W.h(x, z) < 1 || W.slope(x, z) > .3) return false; let n = 0; for (let a = 0; a < 16; a++) { const q = a % 2 ? 10 : 18, X = x + Math.cos(a * .39) * q, Z = z + Math.sin(a * .39) * q; if (W.h(X, Z) > .7 && W.slope(X, Z) < .38) n++ } return n > 11 }
function info(o) { const W = S.w, nah = L => { let d = 1e9; for (const p of L) d = Math.min(d, dist(p, o)); return d }, m = d => d < 1e8 ? Math.max(5, Math.round(d / 5) * 5) : 0; let w = 0; for (const t of W.trees) if (dist(t, o) < 60) w++; return { wasser: m(nah(W.shore)), stein: m(nah(W.rocks.filter(r => r.k !== 'coal'))), kohle: m(nah(W.rocks.filter(r => r.k === 'coal'))), baum: w } }
self.onmessage = e => {
  const c = e.data; if (c.tipp) { if (!S || c.id !== S.vid) return; let b = null; for (let i = 0; i < 700 && !b; i++) { const a = i * 2.4, q = 70 * Math.sqrt(i / 700), x = c.x + Math.cos(a) * q, z = c.z + Math.sin(a) * q; if (gut(x, z)) b = { x, z } } self.postMessage({ id: c.id, ort: b, info: b && info(b), nein: b ? 0 : 1 }); return }
  S = new Sim(c.seed, c.gr, c.ver); S.vid = c.id; const o = S.goodSpot(60), [D, N] = bild(S.w); self.postMessage({ id: c.id, bild: D, n: N, gr: SIZE, ort: o && { x: o.x, z: o.z }, info: o && info(o) }, [D.buffer])
};
