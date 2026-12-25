// Je Art der Szene: welche Dinge dabeistehen
export const SZBILD = {
  geburtstag(V, Z, N, w) { const y = w.h(Z.x, Z.z); if (Z.a < 1) return; N.ding('stehtisch', Z.x, y, Z.z, Z.r, { id: Z.id, sy: .78, s: 1.25 }); N.ding('gs_kuchen', Z.x + .12, y + 1.07, Z.z, Z.r, { id: Z.id, fein: 1, s: 1.1 }); if (!Z.aus && Z.a > 1) for (let i = 0; i < 3; i++) { const a = i * 2.1 + Z.r; V.part.add({ x: Z.x + .12 + Math.cos(a) * .05, y: y + 1.375, z: Z.z + Math.sin(a) * .05, vx: 0, vy: .02, vz: 0, l: .07, s: .022, s1: .018, c: [1, .72, .28], al: .9, add: 1, q: 25 }) } }
};
