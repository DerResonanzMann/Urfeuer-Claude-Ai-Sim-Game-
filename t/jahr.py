# Jahreszeiten, Wege, Wiesenfarben, Wolkenschatten: jahr.py modus namen
from sh import *
pre="S.warOn=S.disOn=0;const v=S.villages[0],W=S.w;const J=(j,g=0)=>{S.regel('jahr',j);S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.3;S.weather.rain=S.weather.wet=0;S.weather.ground=g;V.bd=1};"
L=[('j%d'%i,pre+f"J({i},{0.9 if i==3 else 0});adv(.3);cam(v.x+20,v.z+16,46,.7,.32);fr(5);return S.season") for i in range(4)]
L+=[('jw',pre+"J(1);adv(.3);cam(v.x+8,v.z+3,15,.5,.45);fr(5);return 1"),('jo',pre+"J(1);adv(.3);cam(v.x+30,v.z+10,190,.3,.75);fr(5);return 1"),('jn',pre+"J(2.2);adv(.3);const t=W.trees.filter(t=>t.st===0&&t.g>.9&&['oak','maple','birch'].includes(t.sp)&&Math.hypot(t.x-v.x,t.z-v.z)<90)[7];cam(t.x,t.z,17,.6,.15);fr(5);return t.sp")]
L=[l for l in L if len(sys.argv)<3 or l[0] in sys.argv[2].split(',')]
shots(L,sys.argv[1] if len(sys.argv)>1 else 'stadt',1280,720)
