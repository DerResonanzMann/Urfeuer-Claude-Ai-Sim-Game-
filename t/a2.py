from sh import *
base="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.1;const h=S.home;let b=null;for(let i=0;i<4000&&!b;i++){const x=h.x+S.rnd(-150,150),z=h.z+S.rnd(-150,150);if(S.w.walk(x,z)&&S.w.h(x,z)>1&&S.w.slope(x,z)<.1&&!S.w.trees.some(t=>t.st<3&&Math.hypot(t.x-x,t.z-z)<14))b={x,z}}const p=S.people.find(p=>p.age>18&&!p.inside);window.PP=p;S.abort(p);p.x=b.x;p.z=b.z;p.sx=undefined;S.act(p,'cheer',99,{imp:1});"
L=[('a1',base+"V.setQ(2);cam(p.x,p.z,8,.7,.4);fr(8);return [V.hum.n,V.hul.n]"),('a2',"V.setQ(1);cam(PP.x,PP.z,8,.7,.4);fr(8);return [V.hum.n,V.hul.n]"),('a3',"V.setQ(1);cam(PP.x,PP.z,32,.7,.4);fr(9);return [V.hum.n,V.hul.n]")]
shots(L,'stadt',700,500)
