import {Sim} from '../game/sim.js';import {World} from '../game/world.js'
const T={};const wrap=(o,k)=>{const f=o[k];o[k]=function(...a){const t=performance.now(),r=f.apply(this,a),d=performance.now()-t;const e=T[k]||(T[k]=[0,0,0]);e[0]++;e[1]+=d;e[2]=Math.max(e[2],d);return r}};
for(const k of['site','plan','chooseJob','settlers','wanderer','think','housing','reach','animal','body','nearest','weatherTick','demand','addVillage'])wrap(Sim.prototype,k);for(const k of['path','decay','flatten','regions','setBlock'])wrap(World.prototype,k);
const s=new Sim(14);s.start('welt');for(let i=0;i<40000;i++){s.tick(.1);s.ev.length=0}for(const k in T)console.log(k,T[k].map(x=>+x.toFixed(1)).join(' '))
