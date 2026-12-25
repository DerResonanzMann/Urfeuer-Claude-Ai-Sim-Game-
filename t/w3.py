from sh import *
import sys
L=[('w1',"const a=S.animals.find(a=>a.k=='horse'&&!a.own);cam(a.x,a.z,9,a.rot+1.3,.25);fr(8);return V.post.tri"),
('w2',"const a=S.animals.find(a=>a.k=='cow');cam(a.x,a.z,10,a.rot+1.3,.3);fr(8);return V.post.tri"),
('w4',"const w=S.w;let b=null;for(let i=0;i<9000&&!b;i++){const x=S.rnd(-260,260),z=S.rnd(-260,260);if(w.biome(x,z)==2&&w.biome(x+20,z)==2&&w.walk(x,z))b={x,z}}cam(b.x,b.z,20,.4,.45);fr(8);return V.post.tri")]
shots(L[:3],'welt')
L=[('w3',"adv(5);const h=S.home;cam(h.x,h.z,75,.7,.55);fr(12);return V.post.tri")]
shots(L,'modern')
