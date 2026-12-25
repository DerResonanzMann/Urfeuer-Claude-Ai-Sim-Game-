import {Sim,DAY,YEAR} from '../game/sim.js'
const mode=process.argv[2]||'paar',years=+process.argv[3]||12
for(const seed of (process.argv[4]||'1,2,3').split(',').map(Number)){const s=new Sim(seed);s.start(mode);const t0=Date.now();let out=[],last=0;const an={};
 while(s.year<=years){s.tick(.1);s.ev.length=0;if(s.year!==last){last=s.year;out.push(s.villages.filter(v=>!v.dead).map(v=>{const L=s.of(v);return `${v.name}:${L.length}(${L.filter(p=>p.age<14).length}k) A${v.age} w${v.wissen|0} b${v.b.filter(b=>b.done).length}/${v.b.length} ♥${v.appr|0} m${v.mood|0} `+Object.entries(v.store).map(([k,n])=>k.slice(0,2)+(n|0)).join(' ')}).join(' | '))}
 if((s.t*10|0)%50===0)for(const p of s.people)if(p.state==='live'&&!s.night)an[p.anim]=(an[p.anim]||0)+1}
 console.log('SEED',seed,'ms/simday',((Date.now()-t0)/(years*4)).toFixed(0),JSON.stringify(s.stat));out.forEach((o,i)=>console.log(i+1,o));const c={};for(const e of s.log){const m=e.txt.match(/\((\w+), \d+ Jahr/);if(m)c[m[1]]=(c[m[1]]||0)+1}console.log(c,JSON.stringify(an));if(process.argv[5])console.log(s.log.slice(-60).map(e=>e.y+' '+e.txt).join('\n'))}
