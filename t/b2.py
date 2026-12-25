from sh import *
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.warOn=S.disOn=0;"
L=[('b1',pre+"adv(3);let D=null,R=null;for(const v of S.villages)for(const r of v.roads)for(const d of r.dk||[])if(!D||d[1]-d[0]>D[1]-D[0]){D=d;R=r}if(!D)return 'keine';window.BB=[R,D];const q=R.pts[(D[0]+D[1])>>1];cam(q.x,q.z,24,Math.atan2(R.pts[D[1]].x-R.pts[D[0]].x,R.pts[D[1]].z-R.pts[D[0]].z)+1.1,.33);fr(8);return JSON.stringify([D,R.lv])"),
('b2',"adv(200,()=>[...(S.drv||[])].filter(p=>p.car).length>=1);adv(4);const p=[...(S.drv||[])][0];if(!p)return 'kein Auto';cam(p.x,p.z,22,p.rot+.6,.4);fr(6);return [S.drv.size,p.why,p.mv]"),
('b3',"const v=S.villages[1];cam(v.x,v.z,60,.8,.6);fr(8);return v.age"),('b4',"const v=S.villages[0];cam(v.x,v.z,130,.8,1.1);fr(8);return v.age")]
import sys
shots(L,sys.argv[1])
