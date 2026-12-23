// Welt: Gelände, Wasser, Pflanzen, Felsen, Wegfindung und Trampelpfade
export const GRID = 2;
export let SIZE = 640, HALF = 320, GN = 321; // Kantenlänge der Welt in Metern, alte Spielstände laufen mit 320 weiter
export function setSize(n) { SIZE = n; HALF = n / 2; GN = n / GRID + 1 }
export const BIOMES = ['Wiese', 'Mischwald', 'Nadelwald', 'Blumenwiese', 'Heide', 'Moor', 'Hochland'];
export function rng(seed) { let a = seed >>> 0; const f = () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 }; f.get = () => a; f.set = v => { a = v }; return f }
export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x) }, dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
function valueNoise(seed) {
  const r = rng(seed), P = new Float32Array(65536).map(() => r());
  const g = (x, y) => P[(x & 255) + ((y & 255) << 8)];
  return (x, y) => { const a = Math.floor(x), b = Math.floor(y); let u = x - a, v = y - b; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return lerp(lerp(g(a, b), g(a + 1, b), u), lerp(g(a, b + 1), g(a + 1, b + 1), u), v) * 2 - 1 };
}
export class World {
  constructor(seed, size = 640, ver = 3) { setSize(size); this.seed = seed; this.ver = ver; ver === 1 ? this.gen() : this.gen2() }
  biome(x, z) { if (!this.bio) return 0; const n = SIZE / 4; return this.bio[clamp((z + HALF) / 4 | 0, 0, n - 1) * n + clamp((x + HALF) / 4 | 0, 0, n - 1)] }
  gen() {
    const n = valueNoise(this.seed), n2 = valueNoise(this.seed + 9), r = this.r = rng(this.seed + 77);
    this.n = n; const fbm = (x, y) => n(x, y) * .55 + n(x * 2.1, y * 2.1) * .28 + n(x * 4.3, y * 4.3) * .12;
    const lx = (r() - .5) * 60 + (r() < .5 ? -62 : 62), lz = (r() - .5) * 80, side = r() < .5 ? -1 : 1, ph = r() * 6;
    this.lake = { x: lx, z: lz };
    this.river = z => lx + Math.sin(z * .025 + ph) * 26 - Math.sin(lz * .025 + ph) * 26 + Math.sin(z * .06 + ph * 2) * 7;
    this.fords = [lz + side * 52, lz + side * 98];
    const H = this.H = new Float32Array(GN * GN);
    for (let j = 0; j < GN; j++) for (let i = 0; i < GN; i++) {
      const x = i * GRID - HALF, z = j * GRID - HALF, e = Math.max(Math.abs(x), Math.abs(z)) / HALF;
      let h = 2.1 + fbm(x * .011 + 5, z * .011) * 3.4 + fbm(x * .045, z * .045) * .7;
      const hill = smooth(.12, .6, n2(x * .014 + 3, z * .014 + 7)); h += hill * 9 * (0.7 + .5 * n(x * .05, z * .05));
      h = Math.max(h, 1.0 + .25 * n(x * .08, z * .08)); h += smooth(.8, 1, e) * 15 * (.75 + .5 * n(x * .03, z * .03));
      const dl = Math.hypot((x - lx) / 1.15, z - lz) + n(x * .05, z * .05) * 7, lake = smooth(38, 20, dl); h = lerp(h, -2.6, lake);
      if ((z - lz) * side > 0) { const dr = Math.abs(x - this.river(z)), w = 6.5 + n(z * .04, 3) * 1.5; let ford = 0; for (const f of this.fords) ford = Math.max(ford, smooth(11, 4, Math.abs(z - f))); const v = smooth(w + 11, w - 3, dr); h = lerp(h, lerp(-1.7, -.22, ford), v) }
      H[j * GN + i] = h;
    }
    this.wear = new Float32Array(SIZE * SIZE); this.pave = new Float32Array(SIZE * SIZE); this.soil = new Uint8Array(SIZE * SIZE); this.block = new Uint8Array(SIZE * SIZE); this.wearDirty = true; this.gnd = new Float32Array(SIZE * SIZE); this.sgnd = new Float32Array(SIZE * SIZE); this.rd = new Float32Array(SIZE * SIZE); this.res = new Uint8Array(SIZE * SIZE); this.ln = new Uint8Array(SIZE * SIZE); this.dk = new Float32Array(SIZE * SIZE);
    this.nav = new Uint8Array(SIZE * SIZE); this.navAll();
    this.trees = []; this.rocks = []; this.bushes = []; this.reeds = [];
    const ok = (x, z, m = 1) => { const h = this.h(x, z); return h > .5 && this.slope(x, z) < .7 && Math.abs(x) < HALF - 8 && Math.abs(z) < HALF - 8 };
    const tn = valueNoise(this.seed + 31), cell = new Map(), near = (x, z, d) => { const a = Math.floor(x / 3), b = Math.floor(z / 3); for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const t of cell.get((a + i) + ',' + (b + j)) || []) if (Math.hypot(t.x - x, t.z - z) < d) return true; return false };
    const put = (x, z, o) => { const k = Math.floor(x / 3) + ',' + Math.floor(z / 3); (cell.get(k) || cell.set(k, []).get(k)).push(o) };
    for (let k = 0; k < 15000 && this.trees.length < 1150; k++) {
      const x = (r() - .5) * (SIZE - 18), z = (r() - .5) * (SIZE - 18), f = tn(x * .022, z * .022) + .35 * tn(x * .07, z * .07), h = this.h(x, z);
      if (!ok(x, z) || r() > smooth(-.02, .42, f) + .03 || near(x, z, 2.1)) continue;
      const cold = h + tn(x * .015 + 50, z * .015) * 5, sp = cold > 6.5 ? (r() < .8 ? 'fir' : 'pine') : cold > 3.8 ? ['fir', 'pine', 'oak', 'birch'][r() * 4 | 0] : ['oak', 'maple', 'birch', 'maple', 'oak', 'pine'][r() * 6 | 0];
      const t = this.mkTree(x, z, sp, .72 + r() * .5, r() < .12 ? .4 + r() * .5 : 1); put(x, z, t);
    }
    const spots = (n, d, fn) => { let c = 0; for (let k = 0; k < 9000 && c < n; k++) { const x = (r() - .5) * (SIZE - 24), z = (r() - .5) * (SIZE - 24); if (!ok(x, z) || near(x, z, d)) continue; if (fn(x, z)) { c++ } } };
    spots(22, 3.2, (x, z) => { if (this.h(x, z) < 2) return 0; const coal = r() < .36, k = 2 + r() * 4 | 0; for (let i = 0; i < k; i++) { const a = r() * 6.28, q = i * 1.5, X = x + Math.cos(a) * q, Z = z + Math.sin(a) * q; if (!ok(X, Z) || near(X, Z, 1.8)) continue; const o = this.mkRock(X, Z, coal ? 'coal' : 'stone', .8 + r() * .8); put(X, Z, o) } return 1 });
    spots(70, 1.8, (x, z) => { if (this.h(x, z) > 9) return 0; const k = 1 + r() * 3 | 0; for (let i = 0; i < k; i++) { const X = x + (r() - .5) * 5, Z = z + (r() - .5) * 5; if (!ok(X, Z) || near(X, Z, 1.6)) continue; const o = { id: this.bushes.length, x: X, z: Z, s: .8 + r() * .5, rot: r() * 6, n: 8, max: 8 }; this.bushes.push(o); put(X, Z, o) } return 1 });
    for (let k = 0; k < 5000 && this.reeds.length < 260; k++) { const x = (r() - .5) * (SIZE - 24), z = (r() - .5) * (SIZE - 24), h = this.h(x, z); if (h < .25 && h > -.45) this.reeds.push({ x, z, s: .7 + r() * .7, rot: r() * 6 }) }
    this.reshore();
  }
  layers() { const N = SIZE * SIZE; this.wear = new Float32Array(N); this.pave = new Float32Array(N); this.soil = new Uint8Array(N); this.block = new Uint8Array(N); this.gnd = new Float32Array(N); this.sgnd = new Float32Array(N); this.rd = new Float32Array(N); this.nav = new Uint8Array(N); this.res = new Uint8Array(N); this.ln = new Uint8Array(N); this.dk = new Float32Array(N); this.wearDirty = true; this.navAll(); this.trees = []; this.rocks = []; this.bushes = []; this.reeds = []; this.scatter = [] }
  // Große Welt: Gebirge, Seen, Fluss mit Furten und sieben Landschaften
  gen2() {
    const n = valueNoise(this.seed), n2 = valueNoise(this.seed + 9), n3 = valueNoise(this.seed + 21), r = this.r = rng(this.seed + 77); this.n = n; const fbm = (x, y) => n(x, y) * .55 + n(x * 2.1, y * 2.1) * .28 + n(x * 4.3, y * 4.3) * .12;
    const ph = r() * 6, off = (r() - .5) * SIZE * .3, bend = 34 + r() * 26; this.river = z => off + Math.sin(z * .011 + ph) * bend + Math.sin(z * .031 + ph * 2) * 13 + Math.sin(z * .07 + ph) * 4; const L = this.lakes = []; for (let i = 0; i < (this.ver > 2 ? Math.round(5 * Math.pow(SIZE / 640, 1.7)) : 5); i++) { const on = i < 2, z = on ? (i ? 1 : -1) * SIZE * (.1 + r() * .22) : (r() - .5) * SIZE * .74, x = on ? this.river(z) + (r() - .5) * 16 : (r() - .5) * SIZE * .74; L.push({ x, z, R: on ? 27 + r() * 13 : 15 + r() * 15 }) } this.lake = L[0]; this.fords = []; for (let z = -HALF + 26; z < HALF - 20; z += 40 + r() * 16) this.fords.push(z);
    const mt = (x, z) => smooth(.1, .58, n3(x * .0062 + 11, z * .0062 + 4)), H = this.H = new Float32Array(GN * GN); for (let j = 0; j < GN; j++) for (let i = 0; i < GN; i++) {
      const x = i * GRID - HALF, z = j * GRID - HALF, e = Math.max(Math.abs(x), Math.abs(z)) / HALF, m = mt(x, z), rg = 1 - Math.abs(n2(x * .019, z * .019)); let h = 2.3 + fbm(x * .01 + 5, z * .01) * 3.2 + fbm(x * .045, z * .045) * .7 + smooth(.12, .6, n2(x * .014 + 3, z * .014 + 7)) * 6 * (.7 + .5 * n(x * .05, z * .05)) + m * (3.5 + 17 * rg * rg + 3 * n(x * .06, z * .06)); h = Math.max(h, 1.0 + .25 * n(x * .08, z * .08)); h += smooth(.86, 1, e) * 17 * (.75 + .5 * n(x * .03, z * .03));
      for (const l of L) { const d = Math.hypot((x - l.x) / 1.12, z - l.z) + n(x * .05, z * .05) * 6; h = lerp(h, -2.6, smooth(l.R + 16, l.R - 2, d)) } const dr = Math.abs(x - this.river(z)), w = 6 + n(z * .04, 3) * 1.5; let ford = 0; for (const f of this.fords) ford = Math.max(ford, smooth(9, 3.5, Math.abs(z - f))); h = lerp(h, lerp(-1.7, -.2, ford), smooth(w + 10 + m * 9, w - 3, dr)); H[j * GN + i] = h;
    }
    const bn = SIZE / 4, bio = this.bio = new Uint8Array(bn * bn), hu = (x, z) => n2(x * .0085 + 40, z * .0085) + .3 * n(x * .03, z * .03), te = (x, z) => n3(x * .007 + 70, z * .007 + 30) + .25 * n(x * .025 + 9, z * .025); for (let j = 0; j < bn; j++)for (let i = 0; i < bn; i++) { const x = i * 4 - HALF + 2, z = j * 4 - HALF + 2, h = this.h(x, z), a = hu(x, z), b = te(x, z); bio[j * bn + i] = h > 11 ? 6 : h > 6.5 && a > -.25 ? 2 : a > (this.ver > 2 ? .4 : .3) && h < 2.6 ? 5 : a > (this.ver > 2 ? -.045 : .06) ? (b < -.12 ? 2 : 1) : b > .3 ? 4 : a < -.22 ? 3 : 0 }
    this.layers(); const ok = (x, z) => this.h(x, z) > .5 && this.slope(x, z) < .75 && Math.abs(x) < HALF - 8 && Math.abs(z) < HALF - 8, cell = new Map(), key = (a, b) => a * 4096 + b, near = (x, z, d) => { const a = Math.floor(x / 3) + 2000, b = Math.floor(z / 3) + 2000; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) { const L = cell.get(key(a + i, b + j)); if (L) for (const t of L) if (Math.hypot(t.x - x, t.z - z) < d) return true } return false }, put = (x, z, o) => { const k = key(Math.floor(x / 3) + 2000, Math.floor(z / 3) + 2000); (cell.get(k) || cell.set(k, []).get(k)).push(o) };
    const dicht = this.ver > 2, tn = valueNoise(this.seed + 31), DN = dicht ? [.1, 1.7, 1.65, .06, .09, .2, .14] : [.10, .86, .8, .05, .07, .16, .1], SP = [['oak', 'maple', 'birch'], ['oak', 'maple', 'birch', 'oak', 'pine'], ['fir', 'fir', 'fir', 'pine'], ['birch', 'maple'], ['pine', 'birch'], ['birch', 'pine'], ['fir', 'pine']], T = Math.round((dicht ? SIZE > 1100 ? 7600 : 9600 : 3700) * (SIZE / 640) ** 2);
    for (let k = 0; k < (dicht ? 170000 * (SIZE / 640) ** 2 : 60000) && this.trees.length < T; k++) { const x = (r() - .5) * (SIZE - 18), z = (r() - .5) * (SIZE - 18), b = this.biome(x, z), cl = smooth(-.35, .3, tn(x * .03, z * .03) + .4 * tn(x * .09, z * .09)); if (r() > DN[b] * (b === 1 || b === 2 ? .35 + .65 * cl : cl * cl * 1.6) || !ok(x, z) || near(x, z, dicht && (b === 1 || b === 2) ? b === 2 ? 1.65 : 1.85 : b === 2 ? 1.9 : 2.2)) continue; put(x, z, this.mkTree(x, z, SP[b][r() * SP[b].length | 0], (b === 5 || b === 4 ? .55 : .72) + r() * .55, r() < .12 ? .35 + r() * .5 : 1)) }
    const spots = (c, d, f) => { let q = 0; for (let k = 0; k < 24000 * (dicht ? A : 1) && q < c; k++) { const x = (r() - .5) * (SIZE - 26), z = (r() - .5) * (SIZE - 26); if (ok(x, z) && !near(x, z, d) && f(x, z)) q++ } }, A = (SIZE / 640) ** 2; this.A = A;
    // Fels vor allem im Hochland und an Hängen, dazu verstreute Vorkommen, damit jede Gegend Steine findet
    spots(78 * A, 3.2, (x, z) => { const b = this.biome(x, z), s = this.slope(x, z), h = this.h(x, z); if (h < 1.6 || r() > .22 + (b === 6 ? .8 : b === 2 ? .3 : 0) + s) return 0; const coal = tn(x * .012 + 90, z * .012) > .05 && r() < .7, k = 2 + r() * (b === 6 ? 6 : 4) | 0; for (let i = 0; i < k; i++) { const a = r() * 6.28, q = i * 1.45, X = x + Math.cos(a) * q, Z = z + Math.sin(a) * q; if (ok(X, Z) && !near(X, Z, 1.8)) put(X, Z, this.mkRock(X, Z, coal ? 'coal' : 'stone', .75 + r() * .95)) } return 1 });
    spots(215 * A, 1.8, (x, z) => { const b = this.biome(x, z); if (this.h(x, z) > 10 || r() > [.5, 1, .35, .6, .7, .5, .1][b]) return 0; const k = 1 + r() * 3.4 | 0; for (let i = 0; i < k; i++) { const X = x + (r() - .5) * 6, Z = z + (r() - .5) * 6; if (!ok(X, Z) || near(X, Z, 1.6)) continue; const o = { id: this.bushes.length, x: X, z: Z, s: .75 + r() * .6, rot: r() * 6, n: 8, max: 8 }; this.bushes.push(o); put(X, Z, o) } return 1 });
    for (let k = 0; k < 26000 * (dicht ? A : 1) && this.reeds.length < 900 * A; k++) { const x = (r() - .5) * (SIZE - 24), z = (r() - .5) * (SIZE - 24), h = this.h(x, z); if (h < .3 && h > -.5 || h < 1.5 && h > 0 && this.biome(x, z) === 5 && r() < .5) this.reeds.push({ x, z, s: .7 + r() * .8, rot: r() * 6 }) }
    // Dekoration ohne Spielwirkung: Farn, Pilze, Totholz, Kiesel, Heidekraut
    const S = this.scatter; for (let k = 0; k < 60000 * (dicht ? A : 1) && S.length < 5200 * A; k++) { const x = (r() - .5) * (SIZE - 16), z = (r() - .5) * (SIZE - 16), b = this.biome(x, z), h = this.h(x, z); if (h < .3 || this.slope(x, z) > .9) continue; const q = r(), m = b === 1 ? (q < .55 ? 'fern_l' : q < .75 ? 'mush' : q < .84 ? 'deadlog' : q < .93 ? 'pebbles' : '') : b === 2 ? (q < .42 ? 'fern_l' : q < .6 ? 'mush' : q < .74 ? 'deadlog' : 'pebbles') : b === 4 ? (q < .92 ? 'heather_l' : 'pebbles') : b === 5 ? (q < .5 ? 'fern_l' : q < .7 ? 'deadlog' : '') : b === 6 ? (q < .75 ? 'pebbles' : 'heather_l') : q < .13 ? 'pebbles' : ''; if (m) S.push({ m, x, z, s: .7 + r() * .7, r: r() * 6.28 }) }
    this.reshore(); this.H0 = this.H.slice(); this.n0 = this.trees.length; this.maxT = this.ver > 2 ? Math.round(this.n0 * 1.1) : 4100;
  }
  // Bäume und Felsen in 16-m-Zellen, damit Bauplatzsuche nicht jedes Mal die ganze Welt prüft
  cellAdd(o) { const G = this.tg || (this.tg = new Map()), k = ((o.z + HALF) >> 4) * 256 + ((o.x + HALF) >> 4), L = G.get(k); L ? L.push(o) : G.set(k, [o]) }
  around(x, z, R, fn) { if (!this.tg) for (const t of this.trees) this.cellAdd(t); const a0 = (x - R + HALF) >> 4, a1 = (x + R + HALF) >> 4, b0 = (z - R + HALF) >> 4, b1 = (z + R + HALF) >> 4; for (let b = b0; b <= b1; b++)for (let a = a0; a <= a1; a++) { const L = this.tg.get(b * 256 + a); if (L) for (const o of L) if (fn(o)) return true } return false }
  mkTree(x, z, sp, s, g = 1) { const t = { id: this.trees.length, x, z, sp, s, rot: this.r() * 6.28, g, g0: g, st: 0, ft: 0, fd: 0, shake: 0 }; this.trees.push(t); if (this.tg) this.cellAdd(t); return t }
  mkRock(x, z, k, s) { const o = { id: this.rocks.length, x, z, k, s, rot: this.r() * 6.28, n: Math.round(14 * s * s) + 6, v: this.r() * 3 | 0, shake: 0 }; o.max = o.n; this.rocks.push(o); return o }
  h(x, z) { const a = clamp((x + HALF) / GRID, 0, GN - 1.001), b = clamp((z + HALF) / GRID, 0, GN - 1.001), i = a | 0, j = b | 0, u = a - i, v = b - j, H = this.H, k = j * GN + i; return (H[k] * (1 - u) + H[k + 1] * u) * (1 - v) + (H[k + GN] * (1 - u) + H[k + GN + 1] * u) * v }
  // Höhe zum Stehen: Brückendeck oder Gelände plus Straßenbelag
  hy(x, z) { const k = this.idx(x, z), d = this.dk[k]; if (d) return d + .05; const l = this.ln[k]; return this.h(x, z) + (l === 2 ? .085 : l === 1 ? .06 : l === 3 ? .05 : 0) }
  // Straßenbett: glättet das Gelände quer zur Fahrbahn
  bedRoad(x, z, h, R) { const a = GN; for (let j = Math.floor((z - R - 3 + HALF) / GRID); j <= (z + R + 3 + HALF) / GRID; j++)for (let i = Math.floor((x - R - 3 + HALF) / GRID); i <= (x + R + 3 + HALF) / GRID; i++) { if (i < 0 || j < 0 || i >= a || j >= a) continue; const X = i * GRID - HALF, Z = j * GRID - HALF, d = Math.hypot(X - x, Z - z), t = smooth(R + 2.6, R, d) * .55; if (t <= 0 || this.block[this.idx(X, Z)] || this.H[j * a + i] < .25) continue; this.H[j * a + i] = lerp(this.H[j * a + i], h, t) } this.mark(x, z, R + 4) }
  reshore() {
    this.shore = []; for (let i = 6; i < SIZE - 6; i += 2) for (let j = 6; j < SIZE - 6; j += 2) { const x = i - HALF, z = j - HALF, h = this.h(x, z); if (h > .12 && h < .6 && this.walk(x, z)) for (const [a, b] of [[3, 0], [-3, 0], [0, 3], [0, -3]]) if (this.h(x + a, z + b) < -.25) { this.shore.push({ x, z, fx: x + a, fz: z + b }); break } } }
  // Gelände auf eine Zielhöhe bringen; ohne Zielfunktion wird ein Graben mit Böschung ausgehoben
  grade(x, z, R, fn, k = 1, wet = 0) {
    const a = GN, B = fn ? 3 : 1.6 + Math.max(0, this.h(x, z)) * 1.25, E = R + B; for (let j = Math.floor((z - E + HALF) / GRID); j <= (z + E + HALF) / GRID + 1; j++)for (let i = Math.floor((x - E + HALF) / GRID); i <= (x + E + HALF) / GRID + 1; i++) { if (i < 0 || j < 0 || i >= a || j >= a) continue; const X = i * GRID - HALF, Z = j * GRID - HALF, d = Math.hypot(X - x, Z - z), t = smooth(E, R, d) * k, c = j * a + i; if (t <= 0 || this.block[this.idx(X, Z)]) continue; if (fn) { if (this.H[c] < .4 && !wet) continue; this.H[c] = lerp(this.H[c], fn(X, Z), t) } else this.H[c] = Math.min(this.H[c], lerp(this.H[c], -.95, t)) }
    const q = Math.ceil(E + 2); for (let j = -q; j <= q; j++)for (let i = -q; i <= q; i++) { const X = Math.floor(x + HALF) + i, Z = Math.floor(z + HALF) + j; if (X >= 0 && Z >= 0 && X < SIZE && Z < SIZE) this.navCell(X, Z) } this.regD = 1; this.mark(x, z, E + 2) }
  mark(x, z, R) { const b = this.hBox || (this.hBox = [1e9, 1e9, -1e9, -1e9]); b[0] = Math.min(b[0], x - R); b[1] = Math.min(b[1], z - R); b[2] = Math.max(b[2], x + R); b[3] = Math.max(b[3], z + R); this.hDirty = true }
  slope(x, z) { return Math.hypot(this.h(x + 1, z) - this.h(x - 1, z), this.h(x, z + 1) - this.h(x, z - 1)) / 2 }
  idx(x, z) { return clamp(Math.floor(z + HALF), 0, SIZE - 1) * SIZE + clamp(Math.floor(x + HALF), 0, SIZE - 1) }
  walk(x, z) { return Math.abs(x) < HALF - 3 && Math.abs(z) < HALF - 3 && this.nav[this.idx(x, z)] > 0 }
  navAll() { for (let j = 0; j < SIZE; j++) for (let i = 0; i < SIZE; i++)this.navCell(i, j) }
  navCell(i, j) { const k = j * SIZE + i, x = i - HALF + .5, z = j - HALF + .5, h = this.h(x, z), s = this.slope(x, z); if (this.dk && this.dk[k]) { this.nav[k] = 9; return } this.nav[k] = this.block[k] || h < -.42 || s > 1.05 || i < 4 || j < 4 || i > SIZE - 5 || j > SIZE - 5 ? 0 : this.soil && this.soil[k] ? 70 : h < .05 ? 28 : 10 + Math.min(20, s * 14 | 0) }
  // Rechteck (gedreht) sperren oder freigeben
  rect(b, w, d, fn, pad = 0) { const c = Math.cos(b.rot), s = Math.sin(b.rot), R = Math.hypot(w, d) / 2 + pad + 1; for (let j = Math.floor(b.z - R + HALF); j <= b.z + R + HALF; j++)for (let i = Math.floor(b.x - R + HALF); i <= b.x + R + HALF; i++) { if (i < 0 || j < 0 || i >= SIZE || j >= SIZE) continue; const x = i - HALF + .5 - b.x, z = j - HALF + .5 - b.z, u = x * c - z * s, v = x * s + z * c; if (Math.abs(u) <= w / 2 + pad && Math.abs(v) <= d / 2 + pad) fn(j * SIZE + i, i, j, u, v) } }
  setBlock(b, w, d, on) { this.regD = 1; this.rect(b, w, d, (k, i, j) => { this.block[k] = on ? 1 : 0; this.navCell(i, j) }, .15) }
  // Bahndamm: Gelände auf Schienenhöhe bringen
  bed(x, z, h) { const a = GN; for (let j = Math.floor((z - 6 + HALF) / GRID); j <= (z + 6 + HALF) / GRID; j++)for (let i = Math.floor((x - 6 + HALF) / GRID); i <= (x + 6 + HALF) / GRID; i++) { if (i < 0 || j < 0 || i >= a || j >= a) continue; const d = Math.hypot(i * GRID - HALF - x, j * GRID - HALF - z), t = smooth(5.5, 2.3, d); this.H[j * a + i] = lerp(this.H[j * a + i], h, t) } for (let j = -5; j <= 5; j++)for (let i = -5; i <= 5; i++) { const X = Math.floor(x + HALF) + i, Z = Math.floor(z + HALF) + j; if (X >= 0 && Z >= 0 && X < SIZE && Z < SIZE) this.navCell(X, Z) } this.mark(x, z, 8) }
  // Weicher Erdboden rund um Gebäude und Felder
  ground(L) { this.gnd.fill(0); this.sgnd.fill(0); for (const [b, w, d, soft, amt, soil] of L) this.rect(b, w, d, (k, i, j, u, v) => { const dx = Math.max(0, Math.abs(u) - w / 2), dz = Math.max(0, Math.abs(v) - d / 2), q = Math.hypot(dx, dz), a = amt * smooth(soft, 0, q); if (soil) this.sgnd[k] = Math.max(this.sgnd[k], smooth(.9, -.1, q)); this.gnd[k] = Math.max(this.gnd[k], a) }, soft); this.wearDirty = true }
  flatten(x, z, R, y) { const h0 = Math.max(.75, y ?? this.h(x, z)); let mx = 0; for (let k = 0; k < 8; k++) mx = Math.max(mx, Math.abs(this.h(x + Math.cos(k * .785) * (R + 3), z + Math.sin(k * .785) * (R + 3)) - h0)); const B = Math.min(11, Math.max(5, mx * 2.4)); const a = GN; for (let j = Math.floor((z - R - B + HALF) / GRID); j <= (z + R + B + HALF) / GRID; j++)for (let i = Math.floor((x - R - B + HALF) / GRID); i <= (x + R + B + HALF) / GRID; i++) { if (i < 0 || j < 0 || i >= a || j >= a) continue; const d = Math.hypot(i * GRID - HALF - x, j * GRID - HALF - z), t = smooth(R + B, R, d); this.H[j * a + i] = lerp(this.H[j * a + i], h0, t) } const q = Math.ceil(R + B + 1); for (let j = -q; j <= q; j++)for (let i = -q; i <= q; i++) { const X = Math.floor(x + HALF) + i, Z = Math.floor(z + HALF) + j; if (X >= 0 && Z >= 0 && X < SIZE && Z < SIZE) this.navCell(X, Z) } this.mark(x, z, R + B + 2) }
  // A* auf 1-m-Raster, danach geglättet
  path(ax, az, bx, bz, limit = 14000) {
    if (Math.hypot(bx - ax, bz - az) < 64) { const f = this.fine(ax, az, bx, bz, Math.min(limit, 14000)); if (f || Math.hypot(bx - ax, bz - az) < 12 || limit <= 14000 || !this.same(ax, az, bx, bz)) return f; return this.coarse(ax, az, bx, bz) } if (!this.lab) this.regions(); const la = this.near(ax, az), lb = this.near(bx, bz); if (la && lb && la !== lb) return null; const C = this.coarse(ax, az, bx, bz); if (!C) return this.fine(ax, az, bx, bz, 20000); return C;
  }
  // Gebietsnummer am Punkt oder direkt daneben
  near(x, z) { const L = this.lab; let k = L[this.idx(x, z)]; if (k) return k; for (let q = 1; q < 5; q++)for (const [a, b] of [[q, 0], [-q, 0], [0, q], [0, -q], [q, q], [-q, -q], [q, -q], [-q, q]]) { k = L[this.idx(x + a, z + b)]; if (k) return k } return 0 }
  same(ax, az, bx, bz) { if (!this.lab) this.regions(); const a = this.near(ax, az), b = this.near(bx, bz); return a > 0 && a === b }
  // Grobes Netz (4 m): liefert Zwischenziele, die beim Laufen fein berechnet werden
  coarse(ax, az, bx, bz) {
    const n = SIZE / 4, cn = this.cn, id = (x, z) => { const a = clamp((x + HALF) / 4 | 0, 0, n - 1), b = clamp((z + HALF) / 4 | 0, 0, n - 1); if (cn[b * n + a]) return b * n + a; for (let q = 1; q < 5; q++)for (let j = -q; j <= q; j++)for (let i = -q; i <= q; i++) { const X = a + i, Y = b + j; if (X >= 0 && Y >= 0 && X < n && Y < n && cn[Y * n + X]) return Y * n + X } return -1 }, s = id(ax, az), e = id(bx, bz); if (s < 0 || e < 0) return null; if (!this.cG || this.cG.length !== n * n) { this.cG = new Float32Array(n * n); this.cP = new Int32Array(n * n); this.cS = new Uint32Array(n * n); this.cr = 0; this.ck = new Float32Array(n * n * 4); this.cv = new Int32Array(n * n * 4) } const { cG: G, cP: P, cS: S, ck: K, cv: V } = this, run = this.cr += 2, ex = e % n, ey = e / n | 0; let m = 0;
    const push = (f, v) => { let i = m++; while (i > 0) { const p = i - 1 >> 1; if (K[p] <= f) break; K[i] = K[p]; V[i] = V[p]; i = p } K[i] = f; V[i] = v }, pop = () => { const v = V[0], f = K[--m], w = V[m]; let i = 0; for (; ;) { let c = 2 * i + 1; if (c >= m) break; if (c + 1 < m && K[c + 1] < K[c]) c++; if (K[c] >= f) break; K[i] = K[c]; V[i] = V[c]; i = c } K[i] = f; V[i] = w; return v }; G[s] = 0; P[s] = -1; S[s] = run; push(0, s); let ok = 0;
    while (m) { const c = pop(); if (S[c] === run + 1) continue; S[c] = run + 1; if (c === e) { ok = 1; break } const cx = c % n, cy = c / n | 0; for (let q = 0; q < 8; q++) { const dx = [1, -1, 0, 0, 1, 1, -1, -1][q], dy = [0, 0, 1, -1, 1, -1, 1, -1][q], X = cx + dx, Y = cy + dy; if (X < 0 || Y < 0 || X >= n || Y >= n) continue; const k = Y * n + X; if (!cn[k] || S[k] === run + 1 || q > 3 && (!cn[cy * n + X] || !cn[Y * n + cx])) continue; const g = G[c] + (q > 3 ? 1.414 : 1) * cn[k]; if (S[k] === run && g >= G[k]) continue; G[k] = g; P[k] = c; S[k] = run; push(g + Math.hypot(ex - X, ey - Y) * 6, k) } } if (!ok) return null;
    const O = []; for (let c = e; c >= 0; c = P[c]) O.push({ x: (c % n) * 4 - HALF + 2, z: (c / n | 0) * 4 - HALF + 2, c: 1 }); O.reverse(); const R = []; for (let i = 6; i < O.length - 3; i += 6)R.push(O[i]); R.push({ x: bx, z: bz, c: 1 }); return R;
  }
  full(ax, az, bx, bz, limit) { const P = this.path(ax, az, bx, bz, limit); if (!P || !P[0].c) return P; const O = []; let x = ax, z = az; for (const q of P) { const f = this.fine(x, z, q.x, q.z, 14000); if (!f) { if (this.walk(q.x, q.z)) { x = q.x; z = q.z; O.push({ x, z }) } continue } O.push(...f); const e = f[f.length - 1]; x = e.x; z = e.z } return O.length ? O : null }
  fine(ax, az, bx, bz, limit = 14000) {
    const N = SIZE, nav = this.nav; let s = this.idx(ax, az), e = this.idx(bx, bz);
    if (!nav[e]) { let best = -1, bd = 1e9; const ex = e % N, ey = e / N | 0; for (let q = 1; q < 7 && best < 0; q++)for (let j = -q; j <= q; j++)for (let i = -q; i <= q; i++) { const X = ex + i, Y = ey + j; if (X < 0 || Y < 0 || X >= N || Y >= N) continue; const k = Y * N + X; if (nav[k]) { const d = Math.hypot(X + .5 - HALF - ax, Y + .5 - HALF - az) * .3 + Math.hypot(i, j); if (d < bd) { bd = d; best = k } } } if (best < 0) return null; e = best; bx = e % N - HALF + .5; bz = (e / N | 0) - HALF + .5 }
    // Der gerade Weg gilt nur, wenn er nicht quer über Wiesen führt, während daneben eine Straße liegt
    if (this.line(ax, az, bx, bz) && (this.eil || this.frei(ax, az, bx, bz))) return [{ x: bx, z: bz }];
    if (!this.lab) this.regions(); const la = this.lab[s], lb = this.lab[e]; if (la && lb && la !== lb) return null;
    if (!this.G || this.G.length !== N * N) { this.G = new Float32Array(N * N); this.Pn = new Int32Array(N * N); this.St = new Uint32Array(N * N); this.run = 0; this.hk = new Float32Array(120000); this.hv = new Int32Array(120000) }
    const { G, Pn, St, hk, hv } = this, run = this.run += 2; let n = 0; const ex = e % N, ey = e / N | 0;
    const push = (f, v) => { if (n > 119990) return; let i = n++; while (i > 0) { const p = i - 1 >> 1; if (hk[p] <= f) break; hk[i] = hk[p]; hv[i] = hv[p]; i = p } hk[i] = f; hv[i] = v };
    const pop = () => { const v = hv[0], f = hk[--n], w = hv[n]; let i = 0; for (; ;) { let c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && hk[c + 1] < hk[c]) c++; if (hk[c] >= f) break; hk[i] = hk[c]; hv[i] = hv[c]; i = c } hk[i] = f; hv[i] = w; return v };
    G[s] = 0; Pn[s] = -1; St[s] = run; push(0, s); let it = 0, ok = false;
    while (n && it++ < limit) {
      const c = pop(); if (St[c] === run + 1) continue; St[c] = run + 1; if (c === e) { ok = true; break } const cx = c % N, cy = c / N | 0;
      for (let q = 0; q < 8; q++) {
        const dx = [1, -1, 0, 0, 1, 1, -1, -1][q], dy = [0, 0, 1, -1, 1, -1, 1, -1][q], k = c + dx + dy * N; if (!nav[k] || St[k] === run + 1) continue; if (q > 3 && (!nav[c + dx] || !nav[c + dy * N])) continue;
        const g = G[c] + (q > 3 ? 1.414 : 1) * nav[k] * this.pk(k); if (St[k] === run && g >= G[k]) continue; G[k] = g; Pn[k] = c; St[k] = run; push(g + Math.hypot(ex - cx - dx, ey - cy - dy) * (this.eil ? 6.5 : 4.4), k);
      }
    }
    if (!ok) return null; const P = []; for (let c = e; c >= 0; c = Pn[c])P.push({ x: c % N - HALF + .5, z: (c / N | 0) - HALF + .5 }); P.reverse(); P[P.length - 1] = { x: bx, z: bz };
    const o = []; let i = 0; while (i < P.length - 1) { let j = Math.min(P.length - 1, i + 9); while (j > i + 1 && !(this.line(P[i].x, P[i].z, P[j].x, P[j].z) && (this.eil || this.eben(P, i, j)))) j--; o.push(P[j]); i = j } return o;
  }
  // Kosten für Fußgänger: Wege und Gehwege sind am angenehmsten, die Fahrbahn meidet man, Trampelpfade helfen ein wenig
  pk(k) { return this.ln[k] === 2 ? 1.5 : this.ln[k] || this.rd[k] > .35 ? .4 : 1 - .3 * Math.min(1, this.wear[k]) }
  weg(k) { return this.ln[k] === 1 || this.ln[k] === 3 || this.rd[k] > .35 && this.ln[k] !== 2 }
  frei(ax, az, bx, bz) { const d = Math.hypot(bx - ax, bz - az); if (d < 5) return true; const n = Math.ceil(d / 2); let on = 0, near = 0; for (let i = 0; i <= n; i++) { const t = i / n, x = lerp(ax, bx, t), z = lerp(az, bz, t); if (this.weg(this.idx(x, z))) on++; else if (!near) for (const [a, b] of [[4, 0], [-4, 0], [0, 4], [0, -4], [9, 0], [-9, 0], [0, 9], [0, -9]]) if (this.weg(this.idx(x + a, z + b))) { near = 1; break } } return !on && !near || on > n * .85 }
  // Eine Abkürzung beim Glätten darf nicht mehr Wiese enthalten als der gefundene Weg
  eben(P, i, j) { let a = 0; for (let k = i; k <= j; k++) if (this.weg(this.idx(P[k].x, P[k].z))) a++; const n = j - i; let b = 0; for (let k = 0; k <= n; k++) if (this.weg(this.idx(lerp(P[i].x, P[j].x, k / n), lerp(P[i].z, P[j].z, k / n)))) b++; return b >= a - (n > 5 ? 1 : 0) }
  // Zusammenhängende Gebiete, damit unerreichbare Ziele sofort erkannt werden
  regions() { const N = SIZE, L = this.lab = new Uint16Array(N * N), q = new Int32Array(N * N), nav = this.nav; let id = 0; for (let i = 0; i < N * N; i++) { if (!nav[i] || L[i]) continue; id++; let a = 0, b = 0; q[b++] = i; L[i] = id; while (a < b) { const c = q[a++]; for (const d of [1, -1, N, -N]) { const k = c + d; if (nav[k] && !L[k]) { L[k] = id; q[b++] = k } } } } this.labN = 0; const n = N / 4, C = this.cn = new Uint8Array(n * n); for (let j = 0; j < n; j++)for (let i = 0; i < n; i++) { let c = 0, s = 0; for (let b = 0; b < 4; b++)for (let a = 0; a < 4; a++) { const k = (j * 4 + b) * N + i * 4 + a; if (nav[k]) { c++; s += nav[k] * (1 - .62 * Math.min(1, Math.max(this.wear[k] * .4, this.rd[k]))) } } if (c > 9) C[j * n + i] = Math.max(1, Math.min(250, s / c)) } }
  // Dieselbe Rechnung in kleinen Portionen: die alten Gebiete gelten weiter, bis die neuen fertig sind
  regStep(n) {
    const N = SIZE, nav = this.nav; let J = this.rj; if (!J) { if (!this.regD || !this.lab) return; this.regD = 0; J = this.rj = { L: new Uint16Array(N * N), q: this.rq || (this.rq = new Int32Array(N * N)), i: 0, id: 0, a: 0, b: 0, c: 0, C: null } } const { L, q } = J;
    if (!J.C) { while (n > 0) { if (J.a < J.b) { const c = q[J.a++]; n--; for (let d = 0; d < 4; d++) { const k = c + (d === 0 ? 1 : d === 1 ? -1 : d === 2 ? N : -N); if (nav[k] && !L[k]) { L[k] = J.id; q[J.b++] = k } } } else { let i = J.i; const e = Math.min(N * N, i + n * 4); while (i < e && (!nav[i] || L[i])) i++; n -= (i - J.i) / 4 + .1; J.i = i; if (i >= N * N) { J.C = new Uint8Array((N / 4) ** 2); return } if (nav[i] && !L[i]) { J.id++; J.a = 0; J.b = 1; q[0] = i; L[i] = J.id } } } return }
    const m = N / 4, e = Math.min(m * m, J.c + (n >> 3)); for (; J.c < e; J.c++) J.C[J.c] = this.cellCost(J.c % m, J.c / m | 0); if (J.c >= m * m) { this.lab = L; this.cn = J.C; this.rj = null }
  }
  cellCost(i, j) { const N = SIZE, nav = this.nav; let c = 0, s = 0; for (let b = 0; b < 4; b++)for (let a = 0; a < 4; a++) { const k = (j * 4 + b) * N + i * 4 + a; if (nav[k]) { c++; s += nav[k] * (1 - .62 * Math.min(1, Math.max(this.wear[k] * .4, this.rd[k]))) } } return c > 9 ? Math.max(1, Math.min(250, s / c)) : 0 }
  line(ax, az, bx, bz) { const d = Math.hypot(bx - ax, bz - az); if (d > 40) return false; const n = Math.ceil(d * 1.6); let w0 = 0; for (let i = 0; i <= n; i++) { const t = i / n, k = this.idx(lerp(ax, bx, t), lerp(az, bz, t)); if (!this.nav[k] || (this.nav[k] > 26 || this.ln[k] === 2) && i > 1 && i < n - 1) return false } return true }
  tread(x, z, a) { const k = this.idx(x, z); if (this.wear[k] < 1.6) { this.wear[k] += a; this.wearDirty = true } }
  decay(f) { for (let i = 0; i < this.wear.length; i++)if (this.wear[i] > 0) this.wear[i] = Math.max(0, this.wear[i] * f - .002); this.wearDirty = true }
}
