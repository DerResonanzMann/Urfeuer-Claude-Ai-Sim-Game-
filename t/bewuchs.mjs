import {Sim,DAY} from '../game/sim.js';const s=new Sim(9);const v=s.addVillage(0,0,22,2)||s.addVillage(60,40,22,2)||s.addVillage(-80,60,22,2);s.focus={x:v.x,z:v.z,r:80};const W={};const h=s.heim;s.heim=function(p,q){const r=h.call(this,p,q);if(r)W[p.why]=(W[p.why]||0)+1;return r};
const B=()=>v.b.filter(b=>b.done&&b.sm!==undefined),m=k=>{const L=B();return (L.reduce((a,b)=>a+(b[k]||0),0)/L.length).toFixed(2)+' max '+Math.max(...L.map(b=>b[k]||0)).toFixed(2)};
for(const b of B()){b.sm=0;b.mo=0;b.gs=0;b.gv=0;b.fs=0}
for(let d=0;d<=36;d++){if(d%6===0)console.log('Monat',d,'Schmutz',m('sm'),'| Moos',m('mo'),'| Gärten',B().filter(b=>b.gs>0).length,'von',B().length,JSON.stringify(W));for(let i=0;i<DAY*10;i++){s.tick(.1);s.ev.length=0}}
