from sh import *
F=lambda c:'const f=()=>S.people.find(p=>p.state=="live"&&('+c+'));adv(900,()=>S.hour>8&&S.hour<17&&f());const p=f();if(!p)return "nichts";'
shots([('a',F('p.anim=="saw"&&p.at>2')+'cam(p.x,p.z,10,p.rot+2.6,.42);fr(14,.02);return p.why'),
('b',F('p.anim=="walk"&&p.carry&&p.carry.k=="bretter"')+'cam(p.x,p.z,9,p.rot+.7,.5);fr(14,.02);return p.why'),
('c',F('(p.anim=="hoe"||p.anim=="pave")&&p.why.includes("Weg")')+'cam(p.x,p.z,11,p.rot+.9,.6);fr(24,.02);return p.why'),
('d',F('p.cart&&p.anim=="walk"&&S.w.rd[S.w.idx(p.x,p.z)]<.1')+'cam(p.x,p.z,9,p.rot+.8,.4);fr(20,.02);return p.why'),
('e','const a=S.animals.find(a=>a.k=="deer"&&a.st!="dead");for(const q of S.animals)if(q.k=="deer"){q.st="walk";q.t=9;q.tx=q.x+Math.sin(q.rot)*20;q.tz=q.z+Math.cos(q.rot)*20}cam(a.x,a.z,8,a.rot+1.2,.35);V.C.tx=a.x+1;fr(26,.03);return V.r.info.render.triangles'),
('f','S.weather.wet=1;S.weather.k="regen";S.weather.t=99;adv(8);const v=S.villages[0];cam(v.x+2,v.z+2,13,.4,.55);fr(120,.04);return [V.post.tri]')],mode='welt')
