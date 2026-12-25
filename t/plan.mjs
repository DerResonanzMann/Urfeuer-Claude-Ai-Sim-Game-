// Grundriss der Orte als Bild: node plan.mjs
import {Sim} from '../game/sim.js';import {BD} from '../game/data.js';import fs from 'fs';
const P=[];for(const [m,sd] of [['stadt',23],['modern',24],['welt',22],['modern',31]]){const s=new Sim(sd);s.start(m);const v=s.villages[0];const h={};for(const b of v.b)if(BD[b.k].beds)h[b.k]=(h[b.k]||0)+1;console.log(m,JSON.stringify(h),'Gassen',v.roads.filter(r=>r.t==='gasse').length);P.push({r:v.roads.map(r=>[r.t,r.pts.map(p=>[p.x-v.x,p.z-v.z])]),b:v.b.filter(b=>b.k!=='laterne').map(b=>[b.x-v.x,b.z-v.z,b.rot,BD[b.k].w,BD[b.k].d,b.k])})}
fs.writeFileSync('/tmp/plan.json',JSON.stringify(P));
