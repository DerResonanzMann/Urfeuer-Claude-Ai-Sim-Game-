from sh import *
B=lambda pr:'const b=window.B1;b.prog=%s;b.got={...b.cost};fr(2);return b.prog'%pr
shots([('h0','S.t=100;const v=S.villages[0];const x=S.site(v,"haus")||S.plaza(v,"haus");const b=S.place(v,"haus",x.x,x.z,x.rot);for(const i of b.clear)S.w.trees[i].st=4;V.trees();for(const t of S.w.trees)if(t.st==4)V.treeSet(t);window.B1=b;b.m=0;S.bill(b);b.got={...b.cost};cam(b.x,b.z,13,b.rot+.6,.4);b.prog=.12;fr(40,.001);return b.seq.join(" ")'),('h1',B(.35)),('h2',B(.55)),('h3',B(.72)),('h4',B(.88)),('h5',B(.999)),
('g1','const v=S.villages[0];cam(v.x+6,v.z+10,24,.9,.75);fr(4)'),('g2','cam(S.villages[0].x+40,S.villages[0].z+30,90,.7,.6);fr(4)')],mode='welt')
