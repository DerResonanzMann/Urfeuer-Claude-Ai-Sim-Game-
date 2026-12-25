# Deko aus der Nähe: alle neuen Stücke in einer Reihe, dann Straße im Ort
from sh import *
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.weather.rain=0;S.weather.ground=0;S.warOn=S.disOn=0;const v=S.villages[0],W=S.w;adv(1);"
L=[('dk1',pre+"let q=null;for(let i=0;i<3000&&!q;i++){const a=i*.7,R=30+i*.04,x=v.x+Math.cos(a)*R,z=v.z+Math.sin(a)*R;let ok=W.h(x,z)>.8;for(let u=-8;u<=8&&ok;u+=2)for(let w=-4;w<=5;w+=3)if(!W.walk(x+u,z+w)||W.ln[W.idx(x+u,z+w)]||W.slope(x+u,z+w)>.15)ok=0;if(ok&&!W.trees.some(t=>t.st<3&&Math.hypot(t.x-x,t.z-z)<9))q={x,z}}window.Q=q;const K=['blumenkuebel','blumenkuebel','blumenkuebel','baumkuebel','rundbeet','ampelpfosten','wegweiser','vogelbad'];K.forEach((k,i)=>{const b=S.place(v,k,q.x+(i-3.5)*2.1,q.z,0,true);if(i<3)b.m=i+1});cam(q.x,q.z,14,0,.22);fr(6);return !!q"),
('dk2',"const v=S.villages[0],W=S.w;const l=v.b.filter(b=>b.k==='laterne'&&b.amp)[0];const r=W.trees.filter(t=>t.ring)[0];cam(l.x,l.z,11,l.rot+.5,.25);fr(6);return [v.b.filter(b=>b.amp).length,W.trees.filter(t=>t.ring).length]"),
('dk3',"const t=S.w.trees.filter(t=>t.ring&&t.g>.6)[0]||S.w.trees.filter(t=>t.ring)[0];cam(t.x,t.z,10,.4,.3);fr(6);return t.g"),
('dk4',"const v=S.villages[0];cam(v.x+14,v.z+10,30,.7,.35);fr(6);return 1")]
shots(L,sys.argv[1] if len(sys.argv)>1 else 'stadt',1280,720)
