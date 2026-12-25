import { Sim, DAY } from '../game/sim.js';
const s=new Sim(9,640);let v=null;for(let r=0;r<400&&!v;r+=20)v=s.addVillage(r*Math.cos(r),r*Math.sin(r),24,5);
const Z={ruf:0,kand:0,wieseN:0,wieseJ:0,start:0,schnitt:0,menge:0,ab:0,fertig:0};
const w0=s.wiese;s.wiese=function(p,v){const q=w0.call(this,p,v);q?Z.wieseJ++:Z.wieseN++;return q};const k0=s.kuerzen;s.kuerzen=function(...a){const n=k0.apply(this,a);if(a[3]!==45){Z.schnitt++;Z.menge+=n}return n};const m0=s.maehen;s.maehen=function(p,v){const q=m0.call(this,p,v);if(q)Z.start++;return q};const r0=s.mahdRuf;s.mahdRuf=function(v){Z.ruf++;return r0.call(this,v)};const a0=s.abort;s.abort=function(p){if(p.mahA>this.t){Z.ab++;p.mahA=0}return a0.call(this,p)};
for(let i=0;i<5;i++){for(let k=0;k<DAY*10;k++){s.tick(.1);s.ev.length=0}console.log(s.season.toFixed(2),s.weather.k,JSON.stringify(Z))}
