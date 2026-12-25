import {Sim} from '../game/sim.js';import {World} from '../game/world.js'
const T={};const wrap=(o,k)=>{if(!o[k])return;const f=o[k];o[k]=function(...a){const t=performance.now(),r=f.apply(this,a),d=performance.now()-t;const e=T[k]||(T[k]=[0,0,0]);e[0]++;e[1]+=d;e[2]=Math.max(e[2],d);return r}};
for(const k of['site','plan','think','housing','reach','animal','body','nearest','demand','step','planRail','tick'])wrap(Sim.prototype,k);for(const k of['path','decay','regions'])wrap(World.prototype,k);
const s=new Sim(14);s.start(process.argv[2]||'stadt');for(let i=0;i<20000;i++){s.tick(.1);s.ev.length=0}console.log('Menschen',s.people.filter(p=>p.state=='live').length);for(const k in T)console.log(k.padEnd(9),'n',T[k][0],'ms',T[k][1].toFixed(0),'max',T[k][2].toFixed(1))
