// Weiche Schatten mit einem Viertel der Lesezugriffe: Die Karte wird als Tiefentextur gelesen, den Vergleich und das Mischen von je vier Punkten
// übernimmt die Grafikkarte. Vier Zugriffe ergeben genau dieselbe Gewichtung wie vorher sechzehn
import * as T from 'three';
export let SCHNELL = 0;
const FS = `float getShadowS(sampler2DShadow m,vec2 size,float inten,float bias,float rad,vec4 q){float s=1.;q.xyz/=q.w;q.z+=bias;if(q.x>=0.&&q.x<=1.&&q.y>=0.&&q.y<=1.&&q.z<=1.){vec2 px=1./size,f=fract(q.xy*size+.5),uv=q.xy-f*px,g0=2.-f,g1=1.+f,o0=(1./g0-1.)*px,o1=(1.+f/g1)*px;
s=(texture(m,vec3(uv+o0,q.z))*g0.x*g0.y+texture(m,vec3(uv+vec2(o1.x,o0.y),q.z))*g1.x*g0.y+texture(m,vec3(uv+vec2(o0.x,o1.y),q.z))*g0.x*g1.y+texture(m,vec3(uv+o1,q.z))*g1.x*g1.y)/9.;}return mix(1.,s,inten);}`;
function karte(r, w) {
  const d = new T.DepthTexture(w, w, T.UnsignedIntType); d.compareFunction = T.LessEqualCompare; d.minFilter = d.magFilter = T.LinearFilter;
  const m = new T.WebGLRenderTarget(w, w, { minFilter: T.NearestFilter, magFilter: T.NearestFilter, depthTexture: d }); m.texture.name = 'sonne.shadowMap'; r.initRenderTarget(m);
  // Beim Beleuchten soll die Tiefe gelesen werden, beim Aufräumen wieder die Farbe
  Object.defineProperty(m, 'texture', { configurable: true, get: () => d }); const weg = m.dispose; m.dispose = function () { delete this.texture; weg.call(this); d.dispose() }; return m
}
// Probe auf dem Gerät: Vergleicht und mischt die Grafikkarte wirklich richtig? Sonst bleibt alles beim alten Verfahren
function probe(r) {
  const alt = r.getRenderTarget(), n = 8, q = new T.Mesh(new T.PlaneGeometry(2, 2)), sc = new T.Scene(), cam = new T.Camera(); q.frustumCulled = false; sc.add(q); let m, z, ok = false; const A = r.autoClear, L = [];
  try {
    m = karte(r, n); r.autoClear = true; const a = new T.ShaderMaterial({ vertexShader: 'void main(){gl_Position=vec4(position.xy,position.x<0.?-.5:.5,1.);}', fragmentShader: 'void main(){gl_FragColor=vec4(1.);}' }); q.material = a; r.setRenderTarget(m); r.clear(); r.render(sc, cam);
    z = new T.WebGLRenderTarget(4, 1, { depthBuffer: false }); const b = new T.ShaderMaterial({ glslVersion: T.GLSL3, depthTest: false, depthWrite: false, uniforms: { m: { value: m.texture } }, vertexShader: 'out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'precision highp float;precision highp sampler2DShadow;in vec2 v;out vec4 o;uniform sampler2DShadow m;void main(){float i=floor(v.x*4.);float z=i<.5?.1:i<1.5?.9:i<2.5?.5:.5;vec2 u=i<2.5?vec2(i<1.5?.5:.0625,.5):vec2(.9375,.5);o=vec4(texture(m,vec3(u,z)));}' }); q.material = b; r.setRenderTarget(z); r.render(sc, cam);
    const p = new Uint8Array(16); r.readRenderTargetPixels(z, 0, 0, 4, 1, p); ok = p[0] > 250 && p[4] < 5 && p[8] < 5 && p[12] > 250; L.push(p[0], p[4], p[8], p[12]); a.dispose(); b.dispose()
  } catch (e) { ok = false; L.push(String(e)) }
  r.setRenderTarget(alt); r.autoClear = A; m?.dispose(); z?.dispose(); q.geometry.dispose(); return [ok, L]
}
// Vor dem ersten Material aufrufen
export function schattenAn(r) {
  if (window.ALTSCHATTEN || SCHNELL || !r.capabilities.isWebGL2) return SCHNELL; const [ok, L] = probe(r); if (!ok) { console.warn('Schatten: altes Verfahren', L); return 0 }
  const C = T.ShaderChunk, P = 'uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];', a = C.shadowmap_pars_fragment, i = a.indexOf('float texture2DCompare('); if (!a.includes(P) || i < 0 || !C.lights_fragment_begin.includes('getShadow( directionalShadowMap[ i ]')) return 0;
  C.shadowmap_pars_fragment = (a.slice(0, i) + FS + '\n' + a.slice(i)).replace(P, 'uniform highp sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];'); for (const k of ['lights_fragment_begin', 'shadowmask_pars_fragment']) C[k] = C[k].replaceAll('getShadow( directionalShadowMap[ i ]', 'getShadowS( directionalShadowMap[ i ]'); return SCHNELL = 1
}
export function schattenKarte(r, sun) { const s = sun.shadow, w = s.mapSize.x; s.map?.dispose(); s.map = SCHNELL ? karte(r, Math.min(w, r.capabilities.maxTextureSize)) : null }
