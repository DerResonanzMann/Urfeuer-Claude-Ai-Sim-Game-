from sh import *
shots([('a','adv(30);const v=S.villages[0];cam(v.x,v.z,30,.7,.5);fr(45)'),
('b','const v=S.villages[0],p=S.of(v).filter(p=>!p.inside&&p.age>14).sort((a,b)=>Math.hypot(b.x-v.x,b.z-v.z)-Math.hypot(a.x-v.x,a.z-v.z))[0];cam(p.x,p.z,6,p.rot+2.4,.3);fr(24)'),
('c','V.post.ao=0;const v=S.villages[0];fr(1)')])
