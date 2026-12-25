from sh import *
shots([('a','adv(5);const v=S.villages[0];const a=S.w;cam(v.x+30,v.z+30,26,.7,.6);fr(14,.02)'),
('b','const u=V.post.mC.defines;delete u.AO;V.post.mC.needsUpdate=true;fr(1)'),
('c','V.grs.m.visible=false;V.post.mC.defines.AO=1;V.post.mC.needsUpdate=true;const g=V.grs.m;Object.defineProperty(g,"visible",{get:()=>false,set(){}});fr(1)')],mode='welt')
