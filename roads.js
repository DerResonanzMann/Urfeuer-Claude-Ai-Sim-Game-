// Straßen, Gehwege, Markierungen und Brücken als eigene Flächen mit gleichmäßiger Breite
import * as T from 'three';
import { HW, WALK } from './city.js';
import { U } from './gfx.js';
import { SIZE } from './world.js';
// Belag: 1 Pflaster 2 Asphalt 3 Gehweg 4 Markierung 5 Bordstein 6 Holz 7 Stein 8 Beton 9 Zebrastreifen
export class RoadMesh {
  constructor(root) {
    this.root = root; this.M = new Map(); const m = this.mat = new T.MeshStandardMaterial({ roughness: .9, side: T.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); m.customProgramCacheKey = () => 'str' + SIZE; m.onBeforeCompile = s => {
      Object.assign(s.uniforms, U); const R = (a, b, c) => { if (!s[a].includes(b)) console.warn('Straße: Stelle fehlt', b); s[a] = s[a].replace(b, c) }; R('vertexShader', '#include <common>', '#include <common>\nattribute vec3 aK;varying vec3 vK;varying vec3 vWp;'); R('vertexShader', '#include <begin_vertex>', 'vec3 transformed=position;vK=aK;vWp=position;');
      R('fragmentShader', '#include <common>', `#include <common>
uniform highp sampler2DArray uTex;uniform sampler2D uGlow;uniform vec3 uMap;uniform float uNight,uSnow,uWet,uFar;varying vec3 vK;varying vec3 vWp;vec3 rN;float rR;vec3 TX(vec2 p,float l){return texture(uTex,vec3(p,l)).rgb;}
vec3 bmp(vec3 n,vec2 uv,vec2 nm,vec3 vp){vec3 q0=dFdx(vp),q1=dFdy(vp);vec2 s0=dFdx(uv),s1=dFdy(uv);vec3 a=cross(q1,n),b=cross(n,q0);vec3 t=a*s0.x+b*s1.x,bt=a*s0.y+b*s1.y;float d=max(dot(t,t),dot(bt,bt));float s=d==0.?0.:inversesqrt(d);return normalize(n+(t*nm.x+bt*nm.y)*s);}`);
      R('fragmentShader', '#include <map_fragment>', `float k=floor(vK.x+.5);vec2 p=vWp.xz,q=vK.yz;float n0=TX(p*.13,5.).r,n1=TX(p*.6,14.).r;vec3 c;rN=vec3(.5);rR=.92;
if(k<1.5){vec3 t=TX(p*.55,4.);c=vec3(.36,.33,.29)*t.r*2.*(.8+.4*n0);rN=t;}
else if(k<2.5){float g=TX(p*1.7,18.).r;c=vec3(.082,.085,.092)*(.72+.56*g)*(.82+.36*n0);c=mix(c,c*1.35,smoothstep(.55,.9,abs(q.x))*.35);float cr=smoothstep(.018,.0,abs(fract(q.x*.5+.5)-.5+.012*n1))*0.;c*=1.-cr;rR=.86;}
else if(k<3.5){vec2 g=vec2(q.x*WALKW,q.y);vec2 f=fract(g*1.6);float j=min(min(f.x,1.-f.x),min(f.y,1.-f.y));float id=fract(sin(dot(floor(g*1.6),vec2(12.9,78.2)))*43758.5);c=vec3(.42,.41,.39)*(.86+.2*id)*(.8+.4*n1)*mix(1.,mix(.62,1.,smoothstep(.0,.06,j)),1.-uFar);}
else if(k<4.5){c=vec3(.72,.71,.66)*(.75+.4*n1);}
else if(k<5.5){c=vec3(.52,.51,.48)*(.8+.35*n1);}
else if(k<6.5){vec3 t=TX(vec2(q.x*.9,q.y*.25),1.);float b=smoothstep(.0,.05,min(fract(q.y*2.6),1.-fract(q.y*2.6)));c=vec3(.34,.21,.11)*t.r*2.*(.8+.4*fract(sin(floor(q.y*2.6)*7.3)*91.))*mix(.45,1.,b);}
else if(k<7.5){vec3 t=TX(vec2(p.x+p.y,vWp.y)*.5,9.);c=vec3(.38,.35,.31)*t.r*2.;}
else if(k<8.5){c=vec3(.5,.5,.48)*(.75+.5*TX(vec2(p.x+p.y,vWp.y)*.3,5.).r);}
else{float z=step(.5,fract(q.x*2.6));c=mix(vec3(.085),vec3(.7),z*(.75+.25*n1));}
c*=mix(1.,.6,uWet*.8);rR=mix(rR,.32,uWet*(k<2.5?.8:.45));float up=smoothstep(.4,.8,abs(normalize(cross(dFdx(vWp),dFdy(vWp))).y));float sn=smoothstep(.35,.75,uSnow*up+(n1-.5)*.5-(k<2.5&&abs(q.x)>.35&&abs(q.x)<.75?.28:.08));c=mix(c,vec3(.84,.88,.95),sn*.92);diffuseColor.rgb=c;`.replace('WALKW', WALK.toFixed(2)));
      R('fragmentShader', '#include <roughnessmap_fragment>', 'float roughnessFactor=rR;'); R('fragmentShader', '#include <normal_fragment_maps>', 'if(k<1.5)normal=bmp(normal,p*.55,(rN.gb-.5)*1.5*(1.-uFar*.8),-vViewPosition);'); R('fragmentShader', '#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.5,.18)*texture2D(uGlow,(vWp.xz+uMap.x)/uMap.y).r*uNight*5.5;')
    }
  }
  update(sim) { const w = sim.w; for (const [id, o] of this.M) if (!sim.villages.some(v => v.id === id)) { this.root.remove(o.m); o.m.geometry.dispose(); this.M.delete(id) } for (const v of sim.villages) { let k = ''; for (const r of v.roads || []) k += r.id + ':' + r.n + ':' + r.p + ':' + r.lv + ';'; const o = this.M.get(v.id); if (o && o.k === k) continue; if (o) { this.root.remove(o.m); o.m.geometry.dispose() } const m = new T.Mesh(this.build(sim, v), this.mat); m.receiveShadow = true; m.castShadow = false; this.root.add(m); this.M.set(v.id, { m, k }); break } }
  build(sim, v) {
    const w = sim.w, P = [], N = [], K = [], I = []; const vert = (x, y, z, k, u, s, nx = 0, ny = 1, nz = 0) => { P.push(x, y, z); N.push(nx, ny, nz); K.push(k, u, s); return P.length / 3 - 1 };
    const dirs = R => R.map((q, i) => { const a = R[Math.max(0, i - 1)], b = R[Math.min(R.length - 1, i + 1)], L = Math.hypot(b.x - a.x, b.z - a.z) || 1; return [(b.x - a.x) / L, (b.z - a.z) / L] }), hAt = (r, i, x, z) => { const D = r.dk?.find(d => i >= d[0] && i <= d[1]); return D ? sim.deckY(D, i) : w.h(x, z) };
    // Band entlang der Straße: o0..o1 seitlicher Bereich
    const band = (r, D, a, b, o0, o1, k, y, seg = 4) => { if (b - a < 1) return; const wd = Math.max(Math.abs(o0), Math.abs(o1)); let prev = null; for (let i = a; i <= b; i++) { const q = r.pts[i], [dx, dz] = D[i], row = []; for (let s = 0; s <= seg; s++) { const o = o0 + (o1 - o0) * s / seg, x = q.x + dz * o, z = q.z - dx * o; row.push(vert(x, hAt(r, i, x, z) + y, z, k, o / wd, i)) } if (prev) for (let s = 0; s < seg; s++) I.push(prev[s], row[s], prev[s + 1], prev[s + 1], row[s], row[s + 1]); prev = row } };
    const disk = (x, z, R, k, y) => { const c = vert(x, w.h(x, z) + y, z, k, 0, 0), S = []; for (let i = 0; i <= 18; i++) { const a = i / 18 * Math.PI * 2, X = x + Math.cos(a) * R, Z = z + Math.sin(a) * R; S.push(vert(X, w.h(X, Z) + y, Z, k, Math.cos(a), Math.sin(a) * 2)) } for (let i = 0; i < 18; i++)I.push(c, S[i + 1], S[i]) };
    const wall = (r, D, a, b, o, y0, y1, k) => { let p = null; for (let i = a; i <= b; i++) { const q = r.pts[i], [dx, dz] = D[i], x = q.x + dz * o, z = q.z - dx * o, h = hAt(r, i, x, z), s = Math.sign(o), e = [vert(x, h + y0, z, k, y0, i, dz * s, 0, -dx * s), vert(x, h + y1, z, k, y1, i, dz * s, 0, -dx * s)]; if (p) I.push(p[0], e[0], p[1], p[1], e[0], e[1]); p = e } };
    const box = (x, y0, y1, z, a, b, dx, dz, k) => { const c = [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([s, t]) => [x + dz * a * s + dx * b * t, z - dx * a * s + dz * b * t]); for (let i = 0; i < 4; i++) { const p = c[i], q = c[(i + 1) % 4], nx = q[1] - p[1], nz = p[0] - q[0], L = Math.hypot(nx, nz) || 1, e = [vert(p[0], y0, p[1], k, 0, y0, nx / L, 0, nz / L), vert(q[0], y0, q[1], k, 1, y0, nx / L, 0, nz / L), vert(q[0], y1, q[1], k, 1, y1, nx / L, 0, nz / L), vert(p[0], y1, p[1], k, 0, y1, nx / L, 0, nz / L)]; I.push(e[0], e[1], e[2], e[0], e[2], e[3]) } const t = c.map(p => vert(p[0], y1, p[1], k, 0, 0)); I.push(t[0], t[1], t[2], t[0], t[2], t[3]) };
    for (const r of v.roads || []) {
      const L = Math.min(r.n, r.pts.length) - 1; if (L < 1) continue; const D = dirs(r.pts), full = L >= r.pts.length - 1, up = Math.min(L, r.p), W = (l, a, b, ends) => {
        if (b - a < 1 || !l) return; const hw = HW[r.t][Math.min(2, l)]; if (r.t !== 'str') { band(r, D, a, b, -hw, hw, l > 1 ? 3 : 1, .05, 2); return } if (l === 1) { band(r, D, a, b, -hw, hw, 1, .055); if (ends) { if (a === 0) disk(r.pts[a].x, r.pts[a].z, hw, 1, .055); if (b === r.pts.length - 1) disk(r.pts[b].x, r.pts[b].z, hw, 1, .055) } return }
        const wk = r.trade ? hw + .45 : WALK; band(r, D, a, b, -wk, wk, r.trade ? 5 : 3, .05, 6); band(r, D, a, b, -hw, hw, 2, .078); if (ends && r.e !== 'ring') for (const e of [0, r.pts.length - 1]) if (e >= a && e <= b) { const q = r.pts[e]; disk(q.x, q.z, wk, r.trade ? 5 : 3, .05); disk(q.x, q.z, hw * 1.04, 2, .079) } const m = r.e === 'ring' ? 0 : 5; if (!r.trade) for (const s of [1, -1]) band(r, D, a + (r.e === 'ring' ? 0 : 4), b - (r.e === 'ring' ? 0 : 4), s * hw, s * (hw + .14), 5, .1, 1); if (r.e !== 'ring') { for (let i = a + m; i + 2 <= b - m; i += 4) band(r, D, i, i + 2, -.06, .06, 4, .092, 1); if (!r.trade && b - a > 16) for (const i of [a + 4, b - 5]) band(r, D, i, i + 1, -hw + .1, hw - .1, 9, .094, 1) } };
      W(r.lv + 1, 0, up, 1); W(r.lv, up, L, full || up === 0);
      for (const d of r.dk || []) {
        if (L < d[0] + 1) continue; const e = Math.min(L, d[1]), l = r.lv, k = l > 1 ? 8 : l ? 7 : 6, hw = (l > 1 && !r.trade ? WALK : HW[r.t][Math.min(2, l)]) + .3; if (!l) band(r, D, d[0], e, -hw, hw, 6, .06, 2); for (const s of [1, -1]) { wall(r, D, d[0], e, s * hw, -.45, .06, k); if (l) wall(r, D, d[0], e, s * hw, .06, l > 1 ? .35 : .75, k); for (let i = d[0]; i <= e; i += 2) { const q = r.pts[i], [dx, dz] = D[i], x = q.x + dz * s * hw, z = q.z - dx * s * hw, h = hAt(r, i, x, z); if (l !== 1) box(x, h, h + 1.05, z, .05, .05, dx, dz, k) } if (l !== 1) { wall(r, D, d[0], e, s * hw, .92, 1.05, k); wall(r, D, d[0], e, s * hw, .5, .58, k) } } for (let i = d[0] + 2; i < e; i += l ? 6 : 4) { const q = r.pts[i], [dx, dz] = D[i], h = hAt(r, i, q.x, q.z), g = w.h(q.x, q.z); for (const s of l ? [0] : [.8, -.8]) { const o = s * hw; box(q.x + dz * o, g - .3, h - .02, q.z - dx * o, l ? hw * .92 : .13, l ? .42 : .13, dx, dz, k) } }
      }
    }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aK', new T.Float32BufferAttribute(K, 3)); g.setIndex(P.length / 3 > 65535 ? new T.Uint32BufferAttribute(I, 1) : I); g.computeBoundingSphere(); return g;
  }
}
