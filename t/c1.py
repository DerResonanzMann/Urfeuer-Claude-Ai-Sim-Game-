from sh import *
import sys
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.weather.rain=0;S.warOn=S.disOn=0;const v=S.villages[0];"
at=lambda k,d,yaw,pit,sec=2:pre+f"adv({sec});const b=v.b.find(b=>b.k==='{k}');if(!b)return 'fehlt';cam(b.x,b.z,{d},b.rot+{yaw},{pit});fr(6);return b.k"
L={
'a1':pre+"adv(20);const L=S.LT&&S.LT[0];if(!L)return 'keine Ampel';cam(L.x,L.z,26,.7,.62);fr(6);return S.LT.length",
'a2':pre+"adv(1);let D=null,R=null;for(const v of S.villages)for(const r of v.roads)for(const d of r.dk||[])if(!D||d[1]-d[0]>D[1]-D[0]){D=d;R=r}if(!D)return 'keine';const q=R.pts[(D[0]+D[1])>>1];cam(q.x,q.z,26,Math.atan2(R.pts[D[1]].x-R.pts[D[0]].x,R.pts[D[1]].z-R.pts[D[0]].z)+1.0,.4);fr(8);return JSON.stringify(D)",
'a3':pre+"adv(2);cam(v.x,v.z,95,.8,.75);fr(6);return v.b.length",
'a4':at('polizei',26,.5,.45),'a5':at('feuerwehr',24,-.4,.4),'a6':at('klinik',30,.5,.6),'a7':at('haltestelle',12,.6,.35),
'a8':pre+"const b=v.b.find(b=>b.k==='flugplatz');if(!b)return 'fehlt';adv(900,()=>S.air.some(a=>a.k==='plane'&&a.st==='taxi'&&a.t>3));cam(b.x,b.z,70,b.rot+.4,.5);fr(6);return JSON.stringify(S.air)",
'b1':at('gasthaus',20,.5,.4,1),'b2':at('kaserne',24,.5,.4,1),'b3':at('wachturm',18,.5,.25,1),'b4':at('forsthof',26,.5,.45,1),'b5':at('steinwerk',26,.5,.45,1),'b6':at('agrarhof',26,.5,.45,1),'b7':at('wasserwerk',22,.5,.45,1),
'b8':pre+"adv(60,()=>S.people.some(p=>p.v===v.id&&p.age>20&&!p.inside&&p.say));const p=S.people.find(p=>p.say&&!p.inside)||S.people[0];cam(p.x,p.z,9,.6,.3);fr(6);return p.why+' '+(p.say&&p.say.x)",
}
shots([(k,L[k]) for k in (sys.argv[2].split(',') if len(sys.argv)>2 else L)],sys.argv[1])
