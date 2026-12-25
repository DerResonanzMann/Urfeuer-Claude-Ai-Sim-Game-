# Festmärkte ansehen: mk.py modus fest[,fest] [abstand] [neig]
from sh import *
import sys
d=float(sys.argv[3]) if len(sys.argv)>3 else 24;n=float(sys.argv[4]) if len(sys.argv)>4 else .5
J=lambda k:f"const W=S.w;S.warOn=S.disOn=0;const v=S.villages[0];S.zumFest('{k}');for(let i=0;i<110;i++){{S.tick(.2);S.ev.length=0}}S.weather.k='klar';S.weather.snow=0;S.weather.cloud=.15;cam(v.x,v.z,{d},.6,{n});V.bd=V.gd=1;fr(30,.05);return [S.datum.kurz,S.hour,v.age,v.fm&&v.fm.S.map(s=>s.a+Math.hypot(s.x-v.x,s.z-v.z).toFixed(1)).join(' '),S.of(v).map(p=>p.why).join('|').slice(0,400)]"
shots([(k,J(k)) for k in sys.argv[2].split(',')],sys.argv[1],1280,800)
