// Alle Gebäude aus der Bauapp zeichnen: ein gemeinsamer Texturstapel, je Modell ein Netz mit vielen Exemplaren. Geladen wird erst, was zu sehen ist
import * as T from 'three';
import { hoch, U, schneeLast } from './gfx.js';
import { SCHICHTEN, HT } from './haustab.js';
import { pflanzen, rankMat, altBild, NZ } from './ranken.js';
import { RAUMGL, RAUMKOPF } from './raum.js';
import { garten, alter, wuchs, zufall, ding, DAUER, AN } from './haustyp.js';
const M4 = new T.Matrix4(), M5 = new T.Matrix4(), Q = new T.Quaternion(), Q2 = new T.Quaternion(), EU = new T.Euler(), UP = new T.Vector3(0, 1, 0), P3 = new T.Vector3(), S3 = new T.Vector3();
const LS = `length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz)`;
const VARY = 'varying vec4 vP,vW,vCo,vMa;varying vec3 vOp,vOn,vWp;varying vec2 vUv2;varying float vHo,vT,vSl;';
const KOPF = 'attribute float aSn,aT;attribute vec4 iP,iW,aCo,aM;attribute vec2 aU;uniform float uSh,uTime,uWind;' + VARY;
// Bauteile sinken beim Einsetzen das letzte Stück auf ihren Platz, Blätter bewegen sich im Wind
const POS = `vec3 transformed=position;vP=iP;vW=iW;vSl=aSn;vT=aT;vCo=aCo;vMa=aM;vUv2=aU/2048.;vOp=position*vec3(${LS});{float ld=length(instanceMatrix[1].xyz);vec3 wq=(instanceMatrix*vec4(position,1.)).xyz;if(iP.x<.999)transformed.y+=.45*smoothstep(iP.x-.03,iP.x,aT)/ld;if(aCo.a>.01){float s=sin(uTime*1.6+wq.x*.9+wq.z*.7)+.5*sin(uTime*3.7+wq.x*2.1);transformed.xz+=vec2(s,cos(uTime*1.3+wq.z))*aCo.a*(.02+.05*uWind)/ld;}`;
const RAU = 'float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}';
// Baufortschritt: jedes Einzelteil trägt den Zeitpunkt, zu dem es eingesetzt wird. Türöffnung: Blatt schwingt auf, dahinter ist es dunkel
const WEG = `if(vP.x<.999&&vT>vP.x)discard;if(vP.w>.5&&uTuer.w>0.&&abs(vOp.x-uTuer.x)<uTuer.w&&vOp.y>uTuer.y&&vOp.y<uTuer.y+uTuer.w*4.05&&abs(vOp.z-uTuer.z)<.35)discard;`;
const ART = 'int art=int(vMa.w*255.+.5)&15;float la=floor(vMa.x*255.+.5);';
// Der Stapel: Farbe und Oberfläche aller Materialien, für alle Gebäude gemeinsam
export const ST = { uKC: { value: null }, uKN: { value: null }, uRaum: { value: 30 } }; let stG = 0, stL = 0, stV = 0;
{ const leer = (r, g, b) => { const t = new T.DataArrayTexture(new Uint8Array([r, g, b, 255]), 1, 1, 1); t.needsUpdate = true; return t }; ST.uKC.value = leer(170, 160, 145); ST.uKN.value = leer(128, 128, 210) }
export async function stapelLaden(s) {
  if (stG === s || stL) return; stL = 1; try {
    const mach = async (k, g, farbe) => { const D = new Uint8Array(g * g * 4 * SCHICHTEN), c = document.createElement('canvas'); c.width = c.height = g; const x = c.getContext('2d', { willReadFrequently: true }); for (let q = 0; q * 16 < SCHICHTEN; q++) { const r = await fetch(`./b/${k}${q}.webp`); if (!r.ok) throw Error(k + q); const im = await createImageBitmap(await r.blob()), l = im.width / 4; x.imageSmoothingQuality = 'high'; for (let j = 0; j < 16 && q * 16 + j < SCHICHTEN; j++) { x.clearRect(0, 0, g, g); x.drawImage(im, (j % 4) * l, (j >> 2) * l, l, l, 0, 0, g, g); D.set(x.getImageData(0, 0, g, g).data, (q * 16 + j) * g * g * 4) } im.close?.(); await new Promise(r => setTimeout(r, 0)) }
      const t = new T.DataArrayTexture(D, g, g, SCHICHTEN); t.format = T.RGBAFormat; t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.anisotropy = s > 256 ? 8 : 3; if (farbe) t.colorSpace = T.SRGBColorSpace; t.onUpdate = () => { t.onUpdate = null; t.image.data = null }; t.needsUpdate = true; return t };
    const a = await mach('k', s, 1), b = await mach('n', s / 2); ST.uKC.value.dispose(); ST.uKN.value.dispose(); ST.uKC.value = a; ST.uKN.value = b; stG = s
  } catch (e) { console.warn('Texturen der Gebäude fehlen', e) } finally { stL = 0; stV++ }
}
const mats = new Set();
function material(o) {
  const m = new T.MeshStandardMaterial({ roughness: .85, metalness: 0, side: T.DoubleSide }); const u = m.u = { uHoch: { value: o.hoch }, uTuer: { value: new T.Vector4(...(o.tuer || [0, 0, 0, 0])) }, uDr: { value: o.drape ? 1 : 0 } };
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, ST, u, { uAltT: { value: altBild() } }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + KOPF + 'uniform sampler2D uHt;uniform vec3 uMap;uniform float uDr;').replace('#include <begin_vertex>', `${POS}transformed.y+=aSn*uSh*(.8+.28*sin(wq.x*1.7+sin(wq.z*1.13)*1.6)+.2*sin(wq.z*2.3+wq.x*.7))/ld;if(uDr>.5)transformed.y+=(textureLod(uHt,((wq.xz+uMap.x)/2.+.5)/uMap.z,0.).r-iW.w)/ld;}vWp=(instanceMatrix*vec4(transformed,1.)).xyz;vOn=normalize(mat3(instanceMatrix)*normal);vHo=vWp.y-textureLod(uHt,((vWp.xz+uMap.x)/2.+.5)/uMap.z,0.).r;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + VARY + 'uniform highp sampler2DArray uKC,uKN;uniform float uSh,uDr,uHoch,uSnow,uWet,uNight,uRaum;uniform sampler2D uAltT,uGlow;uniform vec4 uTuer;uniform vec3 uMap;float gM,gAn;vec4 gN;' + NZ + RAU + RAUMKOPF)
      .replace('#include <map_fragment>', `${ART}${WEG}float vd=length(vViewPosition);if(vP.z<-1.5&&vHo>1.62)discard;if(vP.z<-.5&&vd<4.5&&vHo>1.62||vd<.9)discard;if(vP.z<-.5&&vP.z>-1.5&&vHo>1.7&&mod(floor(gl_FragCoord.x)+floor(gl_FragCoord.y)*2.,5.)>.5)discard;
vec2 dU=dFdx(vUv2),dV=dFdy(vUv2);vec4 tx=textureGrad(uKC,vec3(vUv2,la),dU,dV);gN=textureGrad(uKN,vec3(vUv2,la),dU,dV);if(art==1&&tx.a<.45)discard;if(art==4&&mod(floor(gl_FragCoord.x)+floor(gl_FragCoord.y)*2.,4.)>1.5)discard;
diffuseColor=vec4(art==2?vec3(.03):tx.rgb*vCo.rgb*vCo.rgb,1.);gM=0.;gAn=0.;
{vec3 cc=diffuseColor.rgb;float n=ns(vWp*vec3(1.1,.9,1.1))*.6+ns(vWp*3.7)*.4,wa=1.-abs(vOn.y);cc*=1.+(vec3(fract(vW.z*7.13),fract(vW.z*3.71),fract(vW.z*11.7))-.5)*.16;float mo=vW.y,fr=art==2||art==4||art==3?1.:0.;
{float w=vW.x,fern=smoothstep(18.,42.,vd);vec3 on_=normalize(cross(dFdx(vOp),dFdy(vOp))),an=abs(on_);vec2 q=an.y>max(an.x,an.z)?vOp.xz:an.x>an.z?vOp.zy:vOp.xy;q=q*1.15+vW.z*vec2(17.,31.);vec3 a1=texture2D(uAltT,q*.27).rgb,a2=texture2D(uAltT,q*.093+.37).rgb;float b=a1.b*.4+a2.b*.6,we=1.-an.y,nah=smoothstep(1.5,0.,vHo+(b-.5)*2.4);
if(uDr<.5&&art!=1&&w+mo>.015){float mxx=max(cc.r,max(cc.g,cc.b)),sa=(mxx-min(cc.r,min(cc.g,cc.b)))/max(mxx,.001),pz=smoothstep(.2,.3,dot(cc,vec3(.333)))*(1.-smoothstep(.38,.55,sa))*smoothstep(.55,.8,we)*(1.-fr),ho=smoothstep(.3,.5,sa)*step(cc.b,cc.r)*(1.-fr);
float g5=1.08-w*.62,rb=b+(a1.g-.5)*.07,pe=smoothstep(g5,g5+.012,rb)*pz,ra=smoothstep(g5-.035,g5,rb)*(1.-pe)*pz;vec2 bq=q/vec2(.25,.083);bq.x+=.5*mod(floor(bq.y),2.);vec2 bf=abs(fract(bq)-.5);float hz=fract(sin(dot(floor(bq),vec2(12.99,78.2)))*43758.5);vec3 br=mix(vec3(.36,.33,.29),mix(vec3(.33,.13,.075),vec3(.46,.21,.12),hz),step(bf.x,.47)*step(bf.y,.42));cc=mix(cc*(1.-.35*ra),br*(.7+.5*a1.g),pe);
float cr=smoothstep(1.-w*1.05,1.35-w*.75,a1.r*(.55+.75*a2.b))*smoothstep(.02,.2,w)*(1.-ho)*(1.-fr);cc*=1.-.75*cr;
float fa=smoothstep(.95-w*.8,1.25-w*.6,b)*ho;cc=mix(cc,vec3(dot(cc,vec3(.33)))*vec3(1.02,1.,.96)*.95,fa*.7);cc*=1.-.4*w*ho*smoothstep(.62,.9,a1.g);
float dr=smoothstep(.85-w*.65,1.25-w*.5,b)*.62*w+smoothstep(.5,.95,a1.g)*smoothstep(.35,.75,a2.b)*we*w*.6+nah*w*.5*(.5+a1.g);dr=clamp(dr,0.,.8)*(1.-.7*fr);cc=mix(cc,cc*vec3(.36,.31,.25)+vec3(.012,.01,.007),dr);
float gm=smoothstep(1.1-mo*.62,1.3-mo*.45,b+.34*max(on_.y*sign(vOn.y*on_.y+.0001),0.)+.26*nah+(a1.g-.5)*.2)*(1.-fr);cc=mix(cc,mix(mix(vec3(.04,.075,.025),vec3(.10,.095,.02),a2.b),mix(vec3(.09,.15,.05),vec3(.19,.18,.05),a2.g),a1.g)*(.7+.6*a2.g),gm*.8);
float k=(mo-.28)/.72,iv=0.;if(k>0.){float e=.34*min(1.,vOp.y/(uHoch*.8))+(1.-we)*.22,t=1.+e-k*(1.12+e);iv=smoothstep(t,t+.14,nzW(vOp))*mix(.55,.92,fern)*(1.-fr*(1.-fern));cc=mix(cc,vec3(.045,.085,.024)*(.55+1.1*a1.g+.5*a2.r),iv);}mo=max(max(gm,iv),pe*.4);}else mo=0.;}
if(art==1)cc*=vW.x>.0?1.:1.;cc=mix(cc,vec3(.02),max(0.,vP.z)*.85*smoothstep(.2,.7,n+vP.z*.4));cc*=mix(1.,.72,uWet*.6);float sn=uSnow*smoothstep(.35,.75,vOn.y+(n-.5)*.5);if(uSh>.02)sn=max(sn,max(smoothstep(.88,.96,vSl),abs(vOn.y)<.6?smoothstep(.35,.55,fwidth(vSl)*uSh*.95/max(fwidth(vWp.y),1e-5)):0.)*uSnow);if(sn>.01){float r1=ns(vWp*vec3(.62,.3,.62)+7.),r2=ns(vWp*2.7),r3=ns(vWp*vec3(8.,3.,8.)),rq=r1*.62+r2*.26+r3*.12;sn*=1.-smoothstep(.56,.68,rq-min(.13,uSh*.2))*.9*smoothstep(.2,.5,abs(vOn.y));if(art==1)sn*=.95*smoothstep(.4,.62,r3*.7+vOn.y*.3);sn=min(1.,sn/max(uSnow,.05))*smoothstep(.22,.5,uSnow-(rq-.5)*.45);cc=mix(cc,mix(vec3(.66,.74,.87),vec3(.9,.93,.97),smoothstep(.25,.7,r2*.6+r3*.4)),sn);}gM=max(mo,sn);if(!gl_FrontFacing&&art==0&&vP.z<-1.5)cc=vec3(.42,.37,.3);else if(!gl_FrontFacing&&art!=1&&vP.w>.5&&vOp.y<uTuer.y+uTuer.w*4.2)cc*=.1;diffuseColor.rgb=cc;}
vec3 ce_=floor(vOp*vec3(.55,.4,.55)+vec3(.5,.1,.5));gAn=step(h1(ce_+floor(vW.z*57.)),vP.y)*step(.999,vP.x);`)
      .replace('#include <normal_fragment_begin>', T.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0', 'art==1?1.0:(gl_FrontFacing ? 1.0 : - 1.0)'))
      .replace('#include <normal_fragment_maps>', `if(art!=1&&art!=2&&la>.5){vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition);vec3 c1=cross(q1,normal),c0=cross(normal,q0);vec3 tT=c1*dU.x+c0*dV.x,tB=c1*dU.y+c0*dV.y;float dt=max(dot(tT,tT),dot(tB,tB));float sc=dt==0.?0.:inversesqrt(dt);vec3 mn=vec3(gN.xy*2.-1.,0.);mn.xy*=1.-gM*.7;mn.z=sqrt(max(.05,1.-dot(mn.xy,mn.xy)));normal=normalize(mat3(tT*sc,tB*sc,normal)*mn);}`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=clamp((la>.5&&art!=1?gN.b:1.)*vMa.y,.1,1.);roughnessFactor=mix(mix(roughnessFactor,.92,gM),.5,uWet*smoothstep(0.,.8,vOn.y)*.6);`)
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=vMa.z*.35*(1.-gM);')
      .replace('#include <emissivemap_fragment>', `if(art==3)totalEmissiveRadiance+=vec3(1.,.55,.2)*(.12+uNight*2.6)*step(.999,vP.x);
if(art==2){float an_=gAn*uNight;if(vd<uRaum){${RAUMGL}totalEmissiveRadiance*=mix(mix(.85,.05,uNight),1.15,an_);}else totalEmissiveRadiance+=mix(vec3(.05,.07,.09)*(1.-uNight*.8),vec3(1.5,.95,.5),an_);}
totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.5,.18)*texture2D(uGlow,(vWp.xz+uMap.x)/uMap.y).r*uNight*3.3*exp(-max(0.,vHo-1.2)*.55);`) };
  m.customProgramCacheKey = () => 'nh2'; mats.add(m);
  const d = m.tief = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, side: T.DoubleSide }); d.onBeforeCompile = s => { Object.assign(s.uniforms, ST, u, { uSh: U.uSh, uTime: U.uTime, uWind: U.uWind }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + KOPF).replace('#include <begin_vertex>', POS + 'transformed.y+=aSn*uSh*.95/ld;}vWp=vec3(0.);vOn=normal;vHo=vOp.y;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + VARY + 'uniform highp sampler2DArray uKC;uniform float uHoch;uniform vec4 uTuer;').replace('#include <map_fragment>', ART + WEG + 'if(art==1&&texture(uKC,vec3(vUv2,la)).a<.4)discard;if(vP.z<-1.5&&vHo>1.9)discard;') }; d.customProgramCacheKey = () => 'nhd2'; return m
}
class Satz { // ein Netz mit vielen Exemplaren
  constructor(R, g, m, sh, lay) { this.R = R; this.g0 = g; this.mat = m; this.sh = sh; this.lay = lay; this.cap = 0; this.n = 0; this.bau(4) }
  bau(c) { const alt = this.m, A = this.A, W = this.W; const g = new T.BufferGeometry(); for (const k in this.g0.attributes) g.setAttribute(k, this.g0.attributes[k]); g.setIndex(this.g0.index); g.boundingSphere = this.g0.boundingSphere; this.A = new T.InstancedBufferAttribute(new Float32Array(c * 4), 4); this.W = new T.InstancedBufferAttribute(new Float32Array(c * 4), 4); this.A.setUsage(T.DynamicDrawUsage); this.W.setUsage(T.DynamicDrawUsage); g.setAttribute('iP', this.A); g.setAttribute('iW', this.W); const m = this.m = new T.InstancedMesh(g, this.mat, c); m.instanceMatrix.setUsage(T.DynamicDrawUsage); m.customDepthMaterial = this.mat.tief; m.castShadow = this.sh; m.receiveShadow = this.lay !== 2; m.frustumCulled = false; m.count = 0; if (alt) { m.instanceMatrix.array.set(alt.instanceMatrix.array); this.A.array.set(A.array); this.W.array.set(W.array); this.R.remove(alt); alt.dispose() } this.R.add(m); this.cap = c }
  put(M, p, w) { if (this.n >= this.cap) this.bau(this.cap * 2); const i = this.n++; this.m.instanceMatrix.array.set(M.elements, i * 16); this.A.array.set(p, i * 4); this.W.array.set(w, i * 4) }
  end(D) { const m = this.m; m.count = this.n; m.visible = this.n > 0; if (this.n) { m.layers.mask = this.lay === 2 ? 4 : D ? 2 : 1; hoch(m.instanceMatrix, this.n * 16); hoch(this.A, this.n * 4); hoch(this.W, this.n * 4) } this.n = 0 }
  weg() { this.R.remove(this.m); this.m.dispose() }
}
async function auspacken(u) { const r = await fetch(u); if (!r.ok) throw Error(u); const b = await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), L = []; let o = 0; while (o < b.byteLength) { const l = new DataView(b).getUint32(o, true); L.push(netz(b.slice(o + 4, o + 4 + l))); o += 4 + l } return L }
// Je Ecke: Ort und Bauzeit, Richtung, Bildkoordinate, Farbe mit Windwert, Material (Schicht, Rauheit, Metall, Art)
export function netz(b) {
  const d = new DataView(b), n = d.getUint32(0, true), m = d.getUint32(4, true), F = i => d.getFloat32(8 + i * 4, true); let o = 32; const q = new Uint16Array(b, o, n * 4); o += n * 8; const N = new Int8Array(b, o, n * 4); o += n * 4; const uv = new Int16Array(b, o, n * 2); o += n * 4; const C = new Uint8Array(b, o, n * 4); o += n * 4; const M = new Uint8Array(b, o, n * 4); o += n * 4; const I = new Uint32Array(b, o, m), p = new Float32Array(n * 3), t = new Uint16Array(n), l = [F(0), F(1), F(2)], e = [F(3), F(4), F(5)]; for (let i = 0; i < n; i++) { for (let j = 0; j < 3; j++) p[i * 3 + j] = l[j] + q[i * 4 + j] / 65535 * e[j]; t[i] = q[i * 4 + 3] }
  const g = new T.BufferGeometry(), A = (k, a, s, z) => g.setAttribute(k, new T.BufferAttribute(a, s, z)); A('position', p, 3); A('normal', new Int8Array(N), 4, true); A('aU', new Int16Array(uv), 2, false); A('aCo', new Uint8Array(C), 4, true); A('aM', new Uint8Array(M), 4, true); A('aT', t, 1, true); g.setIndex(new T.BufferAttribute(n < 65536 ? new Uint16Array(I) : new Uint32Array(I), 1)); A('aSn', schneeLast(g.attributes.position, g.attributes.normal, .9, g.index).array, 1, true); g.computeBoundingSphere(); return g
}
// Sehr fern: dieselben Ecken, aber nur der erste Teil der Dreiecke. Der Baukasten sortiert die großen Teile nach vorn
function teilNetz(g0, k) { const g = new T.BufferGeometry(); for (const a in g0.attributes) g.setAttribute(a, g0.attributes[a]); g.setIndex(new T.BufferAttribute(g0.index.array.slice(0, k * 3), 1)); g.boundingSphere = g0.boundingSphere; return g }
export class Neubau {
  constructor(V, R) { this.V = V; this.R = R; this.D = new Map(); this.l = 0; this.Q = []; this.aus = !window.DecompressionStream || !window.createImageBitmap; this.stapel() }
  // Größe der Texturen: Handy klein, PC je nach Stufe
  res() { const V = this.V, q = V.quality; return V.spar ? 128 : V.mobile ? q > 0 ? 256 : 128 : q > 1 ? 512 : 256 }
  stapel() { if (!this.aus) stapelLaden(this.res()) }
  laden() { while (this.l < 3 && this.Q.length) { this.Q.sort((a, b) => a.cd - b.cd); const E = this.Q.shift(); this.l++; this.hole(E).catch(e => { E.st = -1; console.warn('Modell fehlt', E.T.n, e) }).finally(() => { this.l--; this.laden() }) } }
  async hole(E) {
    const V = this.V, u = './b/' + E.T.n, fein = !V.mobile && !V.spar && V.quality > 0, [L, F] = await Promise.all([auspacken(u + '.gz'), fein ? auspacken(u + '_v.gz').catch(() => null) : null]); if (E.st === 9) { for (const g of [...L, ...(F || [])]) g.dispose(); return }
    const tu = E.T.tuer, m = material({ hoch: E.T.hoch, tuer: tu ? [tu[0], tu[1], tu[2], .51 * E.T.m] : null, drape: E.T.g }), g = [F ? F[0] : L[0], L[0], L[1]]; if (L[2]) g.push(L[2]); else { const k = (HT[E.T.n]?.n || [])[3]; if (k) g.push(teilNetz(L[1], k)) } E.g = g; E.mat = m; E.voll = new Satz(this.R, g[0], m, true, 1); E.grob = F ? new Satz(this.R, g[1], m, true, 1) : E.voll; E.weit = new Satz(this.R, g[2], m, true, 1); E.fern = new Satz(this.R, g[2], m, false, 2); E.sehr = g[3] ? new Satz(this.R, g[3], m, true, 1) : E.weit; E.sfern = g[3] ? new Satz(this.R, g[3], m, false, 2) : E.fern; E.st = 2
  }
  frei(E) { if (E.st === 2) { for (const s of new Set([E.voll, E.grob, E.weit, E.fern, E.sehr, E.sfern, E.rk || null])) s?.weg(); mats.delete(E.mat); E.mat.dispose(); E.mat.tief.dispose(); for (const g of new Set(E.g)) g.dispose() } else E.st = 9; this.D.delete(E.key) }
  alles() { for (const E of [...this.D.values()]) this.frei(E); this.Q.length = 0 }
  begin(D) { this.t = performance.now(); this.S = D; this.anz = 0; const V = this.V; AN.an = this.aus ? 0 : 1; this.lod = (V.mobile ? [10, 17, 26, 48] : [20, 34, 60, 120])[V.quality] * V.g('lod') * (V.spar ? .5 : 1); this.lod4 = V.mobile ? Math.min(110, Math.max(75, this.lod * 4.4)) : Math.min(260, Math.max(150, this.lod * 2.6)); ST.uRaum.value = (V.mobile ? [0, 9, 14, 24] : [14, 28, 48, 90])[V.quality] * (V.spar ? 0 : 1); if ((this.stT = (this.stT || 0) + 1) % 240 === 1) this.stapel() }
  hol(T_, cd) { if (!stG && stV < 2) { this.l0 = 1; return null } this.l0 = 0; let E = this.D.get(T_.key); if (!E) { E = { T: T_, key: T_.key, st: 1, cd }; this.D.set(T_.key, E); this.Q.push(E); this.laden() } E.u = this.t; E.cd = cd; return E.st === 2 ? E : null }
  // In die passende Detailstufe einordnen: nah, mittel, weit, und getrennt davon das Fernbild
  reihe(E, x, y, z, cd, p, w, R) { const e = this.V.cam.matrixWorld.elements, cp = this.V.cam.position, d = -((x - cp.x) * e[8] + (y - cp.y) * e[9] + (z - cp.z) * e[10]), D = this.S; if (!D || d - R < D) (cd < this.lod || p[2] < -.5 ? E.voll : cd < this.lod * 2.1 ? E.grob : cd < this.lod4 ? E.weit : E.sehr).put(M4, p, w); if (D && d + R > D * .985) (cd < this.lod4 ? E.fern : E.sfern).put(M4, p, w); return !D || d - R < D }
  // Gibt false zurück, solange das Modell noch lädt
  put(b, T_, y, cd, pr, lit, st, auf) {
    const E = this.hol(T_, cd); if (!E) return false; const V = this.V, t = V.sim.t; if (b.hu && t - b.hu < DAUER && t >= b.hu) pr = Math.min(pr, .35 + .65 * (t - b.hu) / DAUER); const q = b.sx || 1; M4.compose(P3.set(b.x, y - .02, b.z), Q.setFromAxisAngle(UP, b.rot), S3.set(T_.m * q, T_.y * q, T_.m * q)); const p = [pr, lit, st, auf], w = [T_.g ? .02 : Math.min(1, alter(b) * V.g('al')), T_.g ? 0 : Math.min(1, wuchs(b) * V.g('bw')), zufall(b.id + .4), y]; this.anz++;
    if (this.reihe(E, b.x, y, b.z, cd, p, w, 9 + T_.hoch * .6) && w[1] > .1 && !T_.g && T_.H.w && pr > .97 && st > -.5 && cd < this.lod * .9) { if (E.rk === undefined) { const G_ = pflanzen(E.g[1], T_.H, T_.m, T_.y, V.mobile); E.rk = G_ ? new Satz(this.R, G_, rankMat(), false, 1) : null } E.rk?.put(M4, p, w) } return true
  }
  // Einzelnes Ding frei im Raum: Trage, Sarg, Grabstein, Flügel. rx und rz kippen, s skaliert
  ding(n, x, y, z, ry = 0, o = {}) {
    const T_ = ding(n); if (!T_) return false; const cp = this.V.cam.position, cd = Math.hypot(x - cp.x, y - cp.y, z - cp.z), E = this.hol(T_, cd); if (!E) return false; EU.set(o.rx || 0, ry, o.rz || 0, 'YXZ'); const s = o.s || 1; M4.compose(P3.set(x, y, z), Q.setFromEuler(EU), S3.set(s, s * (o.sy || 1), s)); this.reihe(E, x, y, z, cd * (o.fein ? .5 : 1), [o.pr ?? 1, 1, 0, 0], [o.al || 0, 0, zufall(o.id || 1), y], 3 + T_.hoch); return true
  }
  // Nur das Netz eines Modells
  form(n) { const T_ = ding(n), E = T_ && this.hol(T_, 50); return E ? E.g[1] : null }
  // Garten der Familie: so weit, wie sie ihn schon angelegt hat, neue Teile wachsen auf
  gaerten(b, y, cd) { if (!(b.gs > 0) || cd > this.lod * 3) return; const t = this.V.sim.t; for (let k = 1; k <= b.gs; k++) { const T_ = garten(b, k), f = k === b.gs && b.gz !== undefined ? Math.max(0, Math.min(1, (t - b.gz) / 14)) : 1; if (T_) this.put({ id: b.id, x: b.x, z: b.z, rot: b.rot, sx: 1 }, T_, y, cd * 1.5, f, 0, 0, 0) } }
  end() {
    const n = this.t, max = this.V.mobile ? 60 : 150; for (const E of this.D.values()) if (E.st === 2) { E.voll.end(this.S); if (E.grob !== E.voll) E.grob.end(this.S); E.weit.end(this.S); E.fern.end(this.S); if (E.sehr !== E.weit) { E.sehr.end(this.S); E.sfern.end(this.S) } E.rk && E.rk.end(this.S) } if (n - (this.rt || 0) > 2500) { this.rt = n; const L = [...this.D.values()].filter(E => E.st === 2).sort((a, b) => (n - a.u > 1500) - (n - b.u > 1500) || a.cd - b.cd); L.forEach((E, i) => { if (n - E.u > (i >= max ? 5000 : 60000)) this.frei(E) }) }
  }
}
