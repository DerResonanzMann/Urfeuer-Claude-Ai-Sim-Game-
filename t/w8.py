from sh import *
import sys
pre="S.warOn=0;S.disOn=0;S.weather.k='klar';S.weather.t=1e5;"
L=[('c1',pre+"adv(20);const h=S.home;const d=S.disaster('sturm',h.x+8,h.z+6,1);window.D=d;adv(5);cam(h.x,h.z,48,Math.atan2(h.x-d.x,h.z-d.z),.28);fr(30);return d.t"),
('c2',"S.dis=[];const h=S.home;const d=S.disaster('flut',h.x,h.z,1);adv(40);let b=null,bd=1e9;for(const v of S.villages)for(const q of v.b){const y=S.w.h(q.x,q.z);if(y<bd){bd=y;b=q}}cam(b.x,b.z,42,.9,.4);fr(12);return bd+' '+S.flood"),
('c3',"S.dis=[];S.flood=0;S.weather.dry=1;let b=null,bn=0;for(const t of S.w.trees)if(t.st==0&&Math.hypot(t.x-S.home.x,t.z-S.home.z)<150){let n=0;for(const u of S.w.trees)if(u.st==0&&Math.abs(u.x-t.x)<14&&Math.abs(u.z-t.z)<14)n++;if(n>bn){bn=n;b=t}}const d=S.disaster('brand',b.x,b.z,1);adv(38);cam(d.x,d.z,34,.5,.4);fr(40);return bn+' '+d.n+' brennt '+S.w.trees.filter(t=>t.burn>0).length"),
('c4',"S.dis=[];const v=S.villages[0];for(const p of S.people)p.cool=0;const a=S.people.filter(p=>p.v==v.id&&p.age>17);S.herd('horse',2,{x:v.x+6,z:v.z});for(const h of S.animals.slice(-2)){h.own=v.id;h.care=1}const p=a[0];S.abort(p);S.hitch(p,v);p.cart={k:'holz',n:30};const T=S.villages[1];S.go(p,T.x,T.z,0,2);p.q[0].imp=1;adv(9);cam(p.x,p.z,11,p.rot+1.2,.32);fr(14);return p.why+' '+!!p.wagon")]
shots(L,sys.argv[1] if len(sys.argv)>1 else 'stadt')
