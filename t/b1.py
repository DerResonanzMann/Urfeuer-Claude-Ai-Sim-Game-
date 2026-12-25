from sh import *
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.warOn=S.disOn=0;"
L=[('b1',pre+"adv(3);const h=S.villages[0];cam(h.x,h.z,95,.7,.8);fr(12);return V.post.tri"),('b2',"const h=S.villages[0];cam(h.x,h.z,34,.5,.45);fr(8)"),('b3',"const h=S.villages[0],r=S.streets(h)[1],q=r.pts[20];cam(q.x,q.z,16,1.2,.35);fr(8)"),('b4',"let D=null,R=null;for(const v of S.villages)for(const r of v.roads)for(const d of r.dk||[])if(!D||d[1]-d[0]>D[1]-D[0]){D=d;R=r}if(!D)return 'keine';const q=R.pts[(D[0]+D[1])>>1];cam(q.x,q.z,26,.5,.4);fr(8);return JSON.stringify(D)")]
shots(L,'modern')
