from sh import *
F=lambda c:'const f=()=>S.people.find(p=>p.state=="live"&&('+c+'));adv(900,()=>S.hour>8&&S.hour<17&&f());const p=f();if(!p)return "nichts";'
shots([('a',F('p.anim=="saw"&&p.at>2')+'cam(p.x,p.z,9.5,p.rot+2.6,.3);fr(14,.02);return p.why'),
('b',F('p.anim=="walk"&&p.carry&&p.carry.k=="bretter"')+'cam(p.x,p.z,8,p.rot+.7,.3);fr(14,.02);return p.why'),
('c',F('(p.anim=="hoe"||p.anim=="pave")&&p.why.includes("Weg")')+'cam(p.x,p.z,10,p.rot+.9,.42);fr(24,.02);return p.why'),
('d','const f=()=>{for(const v of S.villages)for(const b of v.b)if(b.over&&!b.done&&b.prog>.35)return b};adv(9000,()=>S.hour>9&&S.hour<17&&f());const b=f();if(!b)return "kein Ausbau";cam(b.x,b.z,17,b.rot+.6,.4);fr(20,.02);return b.k+b.prog'),
('e',F('p.cart&&p.anim=="walk"')+'cam(p.x,p.z,9,p.rot+.8,.32);fr(20,.02);return p.why'),
('f','const f=()=>{for(const v of S.villages)for(const b of v.b)if(b.done&&(b.dec||[]).length>2)return b};adv(9000,()=>S.hour>9&&S.hour<17&&S.season<2&&f());const b=f();if(!b)return "keine Deko";cam(b.x,b.z,15,b.rot+.5,.36);fr(20,.02);return b.dec.map(d=>d[0])')],mode='welt')
