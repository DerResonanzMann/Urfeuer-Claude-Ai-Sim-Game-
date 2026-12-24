// Sense und Rasenmäher: kleine, hier zusammengesetzte Modelle, die den Bewohnern in den Händen liegen
import * as T from 'three';
import { G, Pool, U } from './gfx.js';
import { senseW } from './poses.js';
// Teile: [Form, Farbe, Material (Texturebene), Art (0 matt, 7 Metall), Platz, Drehung]
function baue(L) {
  const P = [], N = [], V = [], C = [], E = [], I = []; const m = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), n3 = new T.Matrix3(), v = new T.Vector3(), eins = new T.Vector3(1, 1, 1);
  for (const [g, f, lay, art, o, r = [0, 0, 0]] of L) { m.compose(new T.Vector3(...o), q.setFromEuler(e.set(...r)), eins); n3.getNormalMatrix(m); const b = P.length / 3, p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv, c = new T.Color(f).convertLinearToSRGB(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m); P.push(v.x, v.y, v.z); v.fromBufferAttribute(n, i).applyMatrix3(n3).normalize(); N.push(v.x, v.y, v.z); V.push(u.getX(i) * .4, u.getY(i) * .4); C.push(c.r * 255, c.g * 255, c.b * 255, 235); E.push(lay, 0, art, 0) } for (let i = 0; i < g.index.count; i++) I.push(b + g.index.getX(i)) }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aUv', new T.Float32BufferAttribute(V, 2)); g.setAttribute('aCol', new T.BufferAttribute(new Uint8Array(C), 4, true)); g.setAttribute('aExt', new T.BufferAttribute(new Uint8Array(E), 4)); g.setIndex(new T.BufferAttribute(new Uint16Array(I), 1)); g.boundingSphere = new T.Sphere(new T.Vector3(), 1e6); return g
}
const kasten = (a, b, c) => new T.BoxGeometry(a, b, c), rohr = (r, l, n = 8) => new T.CylinderGeometry(r, r, l, n);
// Stab zwischen zwei Punkten
const stab = (a, b, r, f, lay, art) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), l = d.length(), e = new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize())), m = A.add(B).multiplyScalar(.5); return [rohr(r, l), f, lay, art, m.toArray(), [e.x, e.y, e.z]] };
function klinge() { const p = [], n = [], u = [], ix = [], S = 9; for (const s of [1, -1]) { const o = p.length / 3; for (let i = 0; i <= S; i++) { const t = i / S, a = t * 1.15, x = Math.sin(a) * .82, z = -(1 - Math.cos(a)) * .62, w = .085 * (1 - t * t * .93); for (const k of [0, 1]) { p.push(x, (k ? 0 : .012) + s * .004, z - (k ? w : 0)); n.push(0, s, 0); u.push(t, k) } } for (let i = 0; i < S; i++) { const a = o + i * 2; s > 0 ? ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3) : ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2) } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(ix); return g }
export function geraetPools(V, R) {
  if (!G.sense) {
    const holz = '#9a7446', eisen = '#aab0b4', rot = '#b3261e', gummi = '#1b1c1e';
    G.sense = baue([stab([.12, 1.22, .1], [-.18, .07, 1.2], .017, holz, 1, 0), stab([.05, 1.0, .29], [.17, 1.04, .33], .013, holz, 1, 0), stab([-.03, .72, .57], [-.2, .8, .53], .013, holz, 1, 0), [klinge(), eisen, 0, 7, [-.2, .055, 1.22], [0, 0, 0]]]);
    const rad = (x, z, r) => [rohr(r, .05, 14), gummi, 0, 0, [x, r, z], [0, 0, Math.PI / 2]], nabe = (x, z, r) => [rohr(r * .5, .056, 10), '#c9ccd0', 0, 7, [x, r, z], [0, 0, Math.PI / 2]];
    G.maeher = baue([[kasten(.5, .12, .56), rot, 0, 0, [0, .19, .95]], [kasten(.42, .05, .46), '#8d1c16', 0, 0, [0, .27, .95]], [rohr(.13, .13, 14), '#2a2c30', 0, 0, [0, .36, 1.0]], [rohr(.09, .04, 14), '#c9ccd0', 0, 7, [0, .44, 1.0]], [kasten(.08, .06, .1), '#2a2c30', 0, 0, [.15, .33, 1.08]], [kasten(.36, .24, .3), '#3a3d40', 13, 0, [0, .3, .56]], ...[-1, 1].flatMap(s => [rad(s * .27, .74, .1), rad(s * .27, 1.18, .08), nabe(s * .272, .74, .1), nabe(s * .272, 1.18, .08), stab([s * .2, .24, .76], [s * .2, .95, .3], .012, '#2a2c30', 0, 0)]), stab([-.2, .95, .3], [.2, .95, .3], .016, gummi, 0, 0)])
  }
  if (!G.fraese) {
    const o = '#d9691e', d = '#26282b', m = '#b9bdc1', rad = (x, z, r) => [rohr(r, .12, 14), '#1b1c1e', 0, 0, [x, r, z], [0, 0, Math.PI / 2]];
    G.fraese = baue([[kasten(.86, .5, .1), o, 0, 0, [0, .3, .98]], [kasten(.06, .5, .42), o, 0, 0, [-.43, .3, 1.16]], [kasten(.06, .5, .42), o, 0, 0, [.43, .3, 1.16]], [kasten(.86, .05, .42), o, 0, 0, [0, .56, 1.16]], [rohr(.05, .82, 8), m, 0, 7, [0, .24, 1.2], [0, 0, Math.PI / 2]], ...[-.33, -.2, -.07, .07, .2, .33].map((x, i) => [rohr(.17, .025, 10), '#8f3a10', 0, 0, [x, .24, 1.2], [0, i & 1 ? .22 : -.22, Math.PI / 2]]), [kasten(.42, .3, .5), d, 0, 0, [0, .42, .68]], [rohr(.12, .16, 12), o, 0, 0, [0, .64, .66]], [rohr(.075, .5, 12), o, 0, 0, [0, .82, 1.0]], rad(-.27, .66, .17), rad(.27, .66, .17), stab([-.2, .5, .5], [-.2, .98, .28], .016, d, 0, 0), stab([.2, .5, .5], [.2, .98, .28], .016, d, 0, 0), stab([-.24, .98, .28], [.24, .98, .28], .018, '#111214', 0, 0)]);
    // Eiszapfen: ein Büschel von 80 cm Breite, hängt nach unten
    const Z = []; for (const [x, l, r] of [[-.4, .16, .018], [-.3, .3, .026], [-.19, .2, .02], [-.08, .42, .032], [.03, .24, .024], [.14, .34, .028], [.25, .13, .017], [.35, .27, .025]]) { const g = new T.ConeGeometry(r, l, 6, 1, true); Z.push([g, '#cfe4f2', 0, 6, [x, -l / 2, 0], [Math.PI, 0, 0]]) } G.zapfen = baue(Z)
  }
  V.bp.fraese = new Pool(R, 'fraese', 16); V.bp.zapfen = new Pool(R, 'zapfen', V.mobile ? 160 : 420, undefined, undefined, false); V.hfM = new Haufen(R, V.mobile ? 700 : 2600, V.mobile);
  V.bp.sense = new Pool(R, 'sense', 24); V.bp.maeher = new Pool(R, 'maeher', 24)
}
export function geraete(V) {
  const s = V.sim, w = s.w, A = V.bp.sense, B = V.bp.maeher; V.ger = []; for (const p of s.people) if (p.vis && !p.inside && (p.tool === 'sense' || p.tool === 'maeher' || p.tool === 'fraese') && V.C.d < 95) V.ger.push(p)
}
// Wird nach dem Zurücksetzen aller Behälter aufgerufen
export function geraetZeichnen(V) {
  const w = V.sim.w; for (const p of V.ger || []) { const Q = V.bp[p.tool], mit = p.anim === p.tool, k = p.tool === 'sense' ? (mit ? senseW(p.at) : 0) : 0, y = w.hy(p.sx, p.sz), i = Q.put(p.sx, y + (p.tool === 'sense' && !mit ? .1 : 0), p.sz, p.sr + k * .95, 1, p.tool !== 'sense' ? { rx: Math.atan2(y - w.hy(p.sx + Math.sin(p.sr), p.sz + Math.cos(p.sr)), 1) } : undefined); if (i >= 0) { Q.attr(i, 'iA', 1, 1, 1, 1); Q.attr(i, 'iB', 1, 1, 1, 0); Q.attr(i, 'iC', 1, 1, 1, 0) } if (p.tool === 'fraese' && mit) frasStrahl(V, p, y) }
}
// Schneestrahl der Fräse zur Seite
function frasStrahl(V, p, y) { if (!V.spd0) return; const s = p.sd || 1, C = Math.cos(p.sr), S = Math.sin(p.sr), w = (p.sw || 1.4) + .1, t = .62; for (let i = 0; i < 3; i++) { const e = w * (.8 + Math.random() * .4); V.part.add({ x: p.sx + S, y: y + 1.05, z: p.sz + C, vx: C * s * e / t + (Math.random() - .5) * .7, vz: -S * s * e / t + (Math.random() - .5) * .7, vy: 1.5 + Math.random() * .6, g: 8.5, l: t + .12, s: .07 + Math.random() * .05, s1: .13, c: Math.random() < .5 ? [.94, .97, 1] : [.84, .89, .97], al: .95, q: 28, vr: 5 }) } }

// Schneewall am Wegrand: Kacheln von 1 m, deren Höhe alle dieselbe Funktion des Ortes ist. Dadurch entsteht ein durchgehender, klumpiger Wall
const NOISE = `float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1.,0.)),f.x),mix(h1(i+vec2(0.,1.)),h1(i+vec2(1.,1.)),f.x),f.y);}
float kl(vec2 p){vec2 i=floor(p),f=p-i;float m=0.;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){vec2 g=vec2(a,b),o=vec2(h1(i+g),h1(i+g+17.3));float r=.45+.45*h1(i+g+5.1),d=length(g+o*.8+.1-f)/r;m=max(m,sqrt(max(0.,1.-d*d))*r);}return m;}
float wall(vec2 w){vec2 v=w+(vec2(vn(w*1.7),vn(w*1.7+9.))-.5)*.55;float s=texture2D(uSw,(v+uMap.x)/uMap.y).b,a=smoothstep(.1,.62,s);if(a<.004)return -.05;float g=.55+.75*vn(w*.55+3.);return a*(.16+.42*s)*g*(.62+.4*vn(w*2.6))+kl(w*1.7)*.26*smoothstep(.12,.7,a)+kl(w*4.1+3.)*.11*smoothstep(.02,.4,a)-.03;}`;
export class Haufen {
  constructor(R, cap, mo) {
    const S = mo ? 5 : 11, g = new T.PlaneGeometry(1, 1, S, S); g.rotateX(-Math.PI / 2); const m = new T.MeshStandardMaterial({ roughness: .92 }); m.onBeforeCompile = s => {
      Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform sampler2D uSw,uHt;uniform vec3 uMap;varying vec3 vWp;varying float vHh;' + NOISE + 'float bd(vec2 p){return textureLod(uHt,((p+uMap.x)/2.+.5)/uMap.z,0.).r;}')
        .replace('#include <beginnormal_vertex>', 'vec2 w0=(instanceMatrix*vec4(position,1.)).xz;float bh=wall(w0),ee=.09;vec3 objectNormal=vec3(bh-wall(w0+vec2(ee,0.)),ee,bh-wall(w0+vec2(0.,ee)));vHh=bh;')
        .replace('#include <begin_vertex>', 'vec3 transformed=position;transformed.y+=bh+bd(w0);vWp=(instanceMatrix*vec4(transformed,1.)).xyz;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;varying float vHh;uniform highp sampler2DArray uTex;uniform sampler2D uGlow;uniform vec3 uMap;uniform float uNight,uSpl;').replace('#include <map_fragment>', 'if(vHh<-.012)discard;float t1=texture(uTex,vec3(vWp.xz*.8+vWp.y*.6,14.)).r-.5,t2=texture(uTex,vec3(vWp.xz*.13,5.)).r-.5;vec3 c=mix(vec3(.66,.74,.86),vec3(.9,.93,.98),smoothstep(-.02,.3,vHh+t1*.7));c=mix(c,vec3(.52,.49,.45),smoothstep(.0,.06,t2+t1*.2)*.4*smoothstep(.16,.0,vHh));diffuseColor.rgb=c;').replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4((texture(uTex,vec3(vWp.xz*1.3+vWp.y*.8,14.)).gbr-.5)*vec3(1.,0.,1.),0.)).xyz*.9);').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.5,.18)*texture2D(uGlow,(vWp.xz+uMap.x)/uMap.y).r*uNight*1.4;').replace('#include <dithering_fragment>', '#include <dithering_fragment>\nif(uSpl>.5)gl_FragColor*=1.-smoothstep(uSpl*.62,uSpl*.97,1./gl_FragCoord.w);') };
    m.customProgramCacheKey = () => 'wall'; const M = this.m = new T.InstancedMesh(g, m, cap); this.neu(M, R); this.cap = cap; this.n = 0;
    // Lose Brocken auf dem Weg und auf der Schaufel
    const k = new T.IcosahedronGeometry(1, 1), p = k.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), f = Math.sin(x * 5.1 + y * 3.7 + 1) * Math.cos(z * 4.3 + y * 2.9), r = .86 + f * .24; p.setXYZ(i, x * r, y * r * .78, z * r) } k.computeVertexNormals(); const km = new T.MeshStandardMaterial({ color: new T.Color(.84, .89, .96), roughness: .9 }); km.onBeforeCompile = s => { Object.assign(s.uniforms, U) }; this.kc = mo ? 300 : 1100; this.k = new T.InstancedMesh(k, km, this.kc); this.neu(this.k, R); this.kn = 0;
    this.q = new T.Quaternion(); this.e = new T.Euler(); this.a = new T.Matrix4(); this.p = new T.Vector3(); this.s = new T.Vector3()
  }
  neu(M, R) { M.instanceMatrix.setUsage(T.DynamicDrawUsage); M.frustumCulled = false; M.receiveShadow = true; M.count = 0; M.layers.set(1); R.add(M) }
  kachel(x, z) { if (this.n >= this.cap) return false; this.m.setMatrixAt(this.n++, this.a.makeTranslation(x, 0, z)); return true }
  brocken(x, y, z, r, rx, ry) { if (this.kn >= this.kc) return; this.k.setMatrixAt(this.kn++, this.a.compose(this.p.set(x, y, z), this.q.setFromEuler(this.e.set(rx, ry, rx * .7)), this.s.set(r, r, r))) }
  end() { for (const [m, n] of [[this.m, this.n], [this.k, this.kn]]) { m.count = n; m.visible = n > 0; if (n) { m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, n * 16); m.instanceMatrix.needsUpdate = true } } this.n = this.kn = 0 }
}
