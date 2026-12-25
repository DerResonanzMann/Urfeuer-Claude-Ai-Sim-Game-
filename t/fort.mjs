// Fortschritt: Woran hängt ein Dorf? node fort.mjs modus tage saat
import {Sim,DAY} from '../game/sim.js';import {AGE_NEED,BD} from '../game/data.js';
const [m,D,sd,own]=[process.argv[2]||'paar',+process.argv[3]||60,+process.argv[4]||7,process.argv[5]];
const s=new Sim(sd);s.start(m);s.teile=+(process.env.TEILE??1);let osc=0;const L=new Map();const why={};
for(let d=0;d<D;d++){
 const v=s.villages[0];s.focus=own==='fern'?{x:v.x+400,z:v.z,r:60}:{x:v.x,z:v.z,r:80};
 for(let i=0;i<DAY*10;i++){s.tick(.1);s.ev.length=0;if(i%2===0)for(const p of s.people){if(p.state!=='live')continue;const q=L.get(p.id)||{i:p.inside,t:[],w:p.why};if(q.i!==p.inside){if(!p.inside){q.o=q.i;q.ot=s.t}else if(p.inside===q.o&&s.t-q.ot<25){osc++;const k=(q.lw||'-')+' > '+(p.why||'-');why[k]=(why[k]||0)+1}q.lw=q.w;q.i=p.inside}q.w=p.why;L.set(p.id,q)}}
 if(d%8===7||d===D-1){const n=s.of(v),N=AGE_NEED[v.age]||{};const J={};n.forEach(p=>J[p.job]=(J[p.job]||0)+1);
 console.log('T'+(d+1),'Alter',v.age,'Leute',n.length,'Kinder',n.filter(p=>p.age<14).length,'Paare',n.filter(p=>p.partner&&p.sex==='f').length,'schwanger',n.filter(p=>p.preg).length,'ohneBett',n.filter(p=>!p.home).length,'Betten',s.beds(v),'Wissen',v.wissen|0,'| hat',Object.entries(v.store).filter(e=>e[1]>=1).map(e=>e[0]+':'+(e[1]|0)).join(' '),'| braucht',JSON.stringify(N),'| baut',v.b.filter(b=>!b.done).map(b=>b.k+' '+(b.prog*100|0)+'% '+JSON.stringify(b.got)+'/'+JSON.stringify(b.cost)).join('; '),'|',JSON.stringify(J))}
}
console.log('rein/raus',osc,Object.entries(why).sort((a,b)=>b[1]-a[1]).slice(0,14));
