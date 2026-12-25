// Sichtbare Naturgewalten: Wirbelsturm als drehender Trichter
import * as T from 'three';
import { U } from './gfx.js';
export class Tornado {
  constructor(sc) {
    const g = new T.CylinderGeometry(1, 1, 1, 28, 26, true).translate(0, .5, 0); this.u = { uTime: U.uTime, uTex: U.uTex, uA: { value: 0 }, uC: { value: new T.Color('#8a8478') }, uP: { value: new T.Vector3() } };
    this.m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: this.u, vertexShader: `uniform float uTime;uniform vec3 uP;varying vec2 v;varying float f;void main(){float y=position.y;v=vec2(uv.x,y);float r=1.1+y*y*11.+.5*sin(uTime*3.+y*9.);vec3 p=vec3(position.x*r+sin(uTime*1.1+y*4.)*2.6*y,y*46.,position.z*r+cos(uTime*.9+y*3.3)*2.6*y);vec4 w=viewMatrix*vec4(p+uP,1.);vec3 n=normalize(mat3(viewMatrix)*vec3(position.x,0.,position.z));f=abs(dot(n,normalize(-w.xyz)));gl_Position=projectionMatrix*w;}`, fragmentShader: `precision highp float;precision highp sampler2DArray;uniform sampler2DArray uTex;uniform float uTime,uA;uniform vec3 uC;varying vec2 v;varying float f;void main(){float a=texture(uTex,vec3(v.x*3.+uTime*.55+v.y*1.2,v.y*1.3-uTime*.16,0.)).r;float b=texture(uTex,vec3(v.x*6.+uTime*1.1+v.y*2.,v.y*2.6,5.)).r;float n=smoothstep(.62,1.15,a+b*.7);float o=(.62+.5*n)*smoothstep(0.,.45,f)*smoothstep(1.,.72,v.y)*smoothstep(0.,.03,v.y+.02)*uA;gl_FragColor=vec4(uC*(.45+.75*n),o*.92);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` })); this.m.frustumCulled = false; this.m.renderOrder = 4; this.m.visible = false; sc.add(this.m);
  }
  set(d, y, light) { this.m.visible = !!d; if (!d) return; this.u.uA.value = Math.min(1, d.t / 3, (d.dur - d.t) / 4); this.u.uP.value.set(d.x, y - .3, d.z); this.u.uC.value.setRGB(.3, .28, .25).multiplyScalar(.12 + .8 * light) }
}
