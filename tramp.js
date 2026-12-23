// Spuren: eine Karte der eingedrückten Stellen rund um den Blickpunkt (64 m, 6 cm genau).
// Schnee, Sand und Matsch lesen daraus Tiefe und Kanten, viele Tritte ergeben von selbst einen Trampelpfad.
import * as T from 'three';
import { U } from './gfx.js';
const N = 1024, M = 64, K = N / M, mod = i => ((i % N) + N) % N;
export class Tramp {
  constructor(r) { this.r = r; this.d = new Uint8Array(N * N); const t = this.t = new T.DataTexture(this.d, N, N, T.RedFormat); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = t.magFilter = T.LinearFilter; t.needsUpdate = true; U.uTr.value = t; this.cx = 1e9; this.cz = 0; this.row = 0; this.acc = 0; this.buf = new Uint8Array(64 * 64) }
  // kleines Rechteck hochladen, ohne die ganze Karte zu schicken
  up(x, z, w, h) { const r = this.r, p = r.properties.get(this.t), g = r.getContext(); if (!p.__webglTexture) return; if (this.buf.length < w * h) this.buf = new Uint8Array(w * h); const b = this.buf; for (let j = 0; j < h; j++) b.set(this.d.subarray((z + j) * N + x, (z + j) * N + x + w), j * w); r.state.activeTexture(g.TEXTURE0); r.state.bindTexture(g.TEXTURE_2D, p.__webglTexture); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, false); g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); g.pixelStorei(g.UNPACK_ALIGNMENT, 1); g.texSubImage2D(g.TEXTURE_2D, 0, x, z, w, h, g.RED, g.UNSIGNED_BYTE, b.subarray(0, w * h)); g.pixelStorei(g.UNPACK_ALIGNMENT, 4) }
  rect(x, z, w, h) { const X = mod(x), Z = mod(z); for (const [a, w1] of X + w > N ? [[X, N - X], [0, X + w - N]] : [[X, w]]) for (const [b, h1] of Z + h > N ? [[Z, N - Z], [0, Z + h - N]] : [[Z, h]]) this.up(a, b, w1, h1) }
  stamp(x, z, rot, len, wid, dep) { if (Math.abs(x - this.wx) > M / 2 - 1.5 || Math.abs(z - this.wz) > M / 2 - 1.5) return; const px = x * K, pz = z * K, R = Math.ceil(Math.max(len, wid) * K) + 1, s = Math.sin(rot), c = Math.cos(rot), ix = Math.round(px), iz = Math.round(pz), L = len * K, W = wid * K; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const dx = ix + i - px, dz = iz + j - pz, u = (dx * c - dz * s) / W, v = (dx * s + dz * c) / L, q = u * u + v * v; if (q > 1.5) continue; const k = mod(iz + j) * N + mod(ix + i), a = dep * (q < .55 ? 1 : (1.5 - q) / .95), o = this.d[k]; this.d[k] = Math.min(255, Math.max(o + (255 - o) * a * .22, a * 215)) } this.rect(ix - R, iz - R, 2 * R + 1, 2 * R + 1) }
  update(C, dt, w) {
    const x = Math.round(C.x * K), z = Math.round(C.z * K); this.wx = C.x; this.wz = C.z; U.uTrC.value.set(C.x, C.z, C.d < 75 ? 1 : 0); if (C.d > 75) return; const dx = x - this.cx, dz = z - this.cz; if (Math.abs(dx) >= N / 2 || Math.abs(dz) >= N / 2) { this.d.fill(0); this.t.needsUpdate = true } else {
      if (dx) { const a = dx > 0 ? this.cx + N / 2 : x - N / 2, n = Math.abs(dx); for (let j = 0; j < N; j++) for (let i = 0; i < n; i++) this.d[j * N + mod(a + i)] = 0; const X = mod(a); if (X + n > N) { this.up(X, 0, N - X, N); this.up(0, 0, X + n - N, N) } else this.up(X, 0, n, N) }
      if (dz) { const a = dz > 0 ? this.cz + N / 2 : z - N / 2, n = Math.abs(dz); for (let j = 0; j < n; j++) this.d.fill(0, mod(a + j) * N, mod(a + j) * N + N); const Z = mod(a); if (Z + n > N) { this.up(0, Z, N, N - Z); this.up(0, 0, N, Z + n - N) } else this.up(0, Z, N, n) }
    } this.cx = x; this.cz = z; // langsam zuwehen
    this.acc += dt * (w.snow > .1 ? 1.6 : w.rain > .1 ? 3 : .34); const q = Math.min(255, this.dec || 0); if (q > 0) { const a = this.row * N, e = a + 32 * N; let any = 0; for (let i = a; i < e; i++) if (this.d[i]) { this.d[i] = this.d[i] > q ? this.d[i] - q : 0; any = 1 } if (any) this.up(0, this.row, N, 32) } this.row += 32; if (this.row >= N) { this.row = 0; this.dec = Math.floor(this.acc); this.acc -= this.dec }
  }
}
