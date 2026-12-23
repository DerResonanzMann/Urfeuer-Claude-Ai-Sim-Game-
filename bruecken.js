// Wege entflechten: Läuft ein neuer Weg dicht neben einem bestehenden, mündet er in ihn ein. So entsteht über jeden Fluss nur eine Brücke
const key = (x, z) => Math.floor(x / 4) * 4096 + Math.floor(z / 4);
export function extendBruecken(Sim) {
  const addRoad = Sim.prototype.addRoad; Object.assign(Sim.prototype, {
    // Punkte aller geltenden Wege in Kacheln
    wegNetz(skip) { const M = new Map(); for (const v of this.villages) for (const r of v.roads || []) if (r.t !== 'zu' && r !== skip) this.wegRein(M, r); return M },
    wegRein(M, r) { const dk = new Set(); for (const d of r.dk || []) for (let i = d[0]; i <= d[1]; i++) dk.add(i); r.pts.forEach((q, i) => { const k = key(q.x, q.z); let L = M.get(k); if (!L) M.set(k, L = []); L.push([q.x, q.z, dk.has(i)]) }) },
    naheWeg(M, x, z, R, nurDeck) { let b = null, bd = R; for (let i = -2; i <= 2; i++)for (let j = -2; j <= 2; j++) for (const q of M.get(key(x + i * 4, z + j * 4)) || []) { if (nurDeck && !q[2]) continue; const d = Math.hypot(q[0] - x, q[1] - z); if (d < bd) { bd = d; b = q } } return b },
    // Teilstücke, die nicht schon neben einem anderen Weg liegen
    teileWeg(P, M, dk) {
      const N = P.length, deck = new Uint8Array(N); for (const d of dk || []) for (let i = d[0]; i <= d[1]; i++) deck[i] = 1; const nah = P.map((q, i) => this.naheWeg(M, q.x, q.z, 2.6) || deck[i] && this.naheWeg(M, q.x, q.z, 8, 1) ? 1 : 0); let run = 0; for (let i = 0; i <= N; i++) { if (i < N && nah[i]) run++; else { if (run && run < 7) for (let k = i - run; k < i; k++) if (!deck[k]) nah[k] = 0; run = 0 } } if (!nah.includes(1)) return null;
      // Liegt eine Brücke zu dicht an einer anderen, geht der Weg schon an Land zu ihr hinüber
      const O = []; let a = -1; for (let i = 0; i <= N; i++) { if (i < N && !nah[i]) { if (a < 0) a = i } else if (a >= 0) { const S = P.slice(a, i), an = (q, vorn) => { const t = this.naheWeg(M, q.x, q.z, 12); if (!t || Math.hypot(t[0] - q.x, t[1] - q.z) < 1) return; const n = Math.max(1, Math.round(Math.hypot(t[0] - q.x, t[1] - q.z))), E = []; for (let k = 1; k <= n; k++) E.push({ x: Math.round((q.x + (t[0] - q.x) * k / n) * 100) / 100, z: Math.round((q.z + (t[1] - q.z) * k / n) * 100) / 100 }); if (E.some(e => this.w.h(e.x, e.z) < .2)) return; vorn ? S.unshift(...E.reverse()) : S.push(...E) }; if (S.length > 5) { if (a > 0) an(S[0], 1); if (i < N) an(S[S.length - 1], 0); O.push([a, i, S]) } a = -1 } } return O;
    },
    addRoad(v, o) {
      if (o.e || o.t === 'zu' || o.t === 'gasse' || !o.pts || o.pts.length < 6) return addRoad.call(this, v, o); const S = this.teileWeg(o.pts, this.wegNetz(), this.decks(o.pts)); if (!S) return addRoad.call(this, v, o); let r = null; for (const [, , P] of S) { const q = addRoad.call(this, v, { ...o, pts: P }); r = r || q } if (!r) { r = addRoad.call(this, v, { ...o, pts: o.pts.slice(0, 2), t: 'zu', n: 2 }) } return r
    },
    // Bestehende Orte aufräumen (alte Spielstände, neu gegrabene Kanäle)
    entflechte() {
      const M = new Map(), A = []; for (const v of this.villages) for (const r of v.roads || []) if (r.t !== 'zu') A.push([r.e ? 0 : r.trade ? 1 : r.t === 'gasse' ? 3 : 2, v, r]); A.sort((a, b) => a[0] - b[0] || b[2].n - a[2].n); let n = 0; for (const [p, v, r] of A) {
        const dk = r.dk || this.decks(r.pts); if (p && dk.length && dk.some(d => { for (let i = d[0]; i <= d[1]; i++) if (this.naheWeg(M, r.pts[i].x, r.pts[i].z, 8, 1)) return true })) { const S = this.teileWeg(r.pts, M, dk); if (S) { v.roads.splice(v.roads.indexOf(r), 1); n++; for (const [a, b, P] of S) { const f = r.n >= r.pts.length, q = { ...r, id: this.uid++, pts: P, n: f ? P.length : Math.max(0, Math.min(P.length, r.n - a)), p: 0, res: 0 }; q.dk = this.decks(P); v.roads.push(q); this.wegRein(M, q) } continue } } this.wegRein(M, r)
      } if (n) this.roadV = (this.roadV || 0) + 1; return n
    }
  });
}
