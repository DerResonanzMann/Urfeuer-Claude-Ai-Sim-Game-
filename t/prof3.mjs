import {Sim,DAY} from '../game/sim.js';const s=new Sim(3);s.start(process.argv[2]||'modern');for(let i=0;i<DAY*10*(+process.argv[3]||4);i++){s.tick(.1);s.ev.length=0}
console.log(s.villages.map(v=>v.name+' A'+v.age+' '+s.of(v).length+'/'+s.beds(v)+' '+v.b.filter(b=>!b.done).map(b=>b.k+JSON.stringify(b.got)+JSON.stringify(b.cost)).join()+JSON.stringify(v.store)).join('\n'))
