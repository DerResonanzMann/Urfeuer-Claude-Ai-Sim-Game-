from sh import *
import sys
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.weather.rain=0;S.warOn=S.disOn=0;const v=S.villages[0];"
line=pre+"adv(75);const r=S.streets(v)[0],q=r.pts[r.pts.length>>1];const A=S.of(v).slice(0,14);A.forEach((p,i)=>{S.abort(p);p.inside=0;p.en=null;p.hold=0;p.car=0;p.bus=0;p.x=q.x+(i%7-3)*1.0;p.z=q.z+(i/7|0)*1.5;p.rot=.0;p.sx=undefined;p.vk=null;S.act(p,['idle','chat','phone','idle','idle','watch','idle'][i%7],99)});cam(q.x,q.z+.6,8.5,0,.22);fr(12);return A.map(p=>p.job).join()+S.temp()"
door=pre+"let P=null;adv(400,()=>{P=S.people.find(p=>p.en&&S.t-p.en.t0>.7&&S.t-p.en.t0<1);return P});if(!P)return 'niemand';cam(P.en.x0,P.en.z0,9,P.rot+(P.en.k?Math.PI:0)+.5,.3);V.C.d=9;S.focus={x:P.x,z:P.z,r:60};V.frame(.12,.01);return P.why+P.en"
talk=pre+"let P=null;adv(400,()=>{P=S.people.find(p=>p.say&&!p.inside&&p.anim==='chat');return P});if(!P)return 'niemand';document.querySelector('#hud').style.visibility='';cam(P.x,P.z,9,P.rot+1.4,.25);fr(5,.02);return P.say&&P.say.x"
L={'k':line,'t':door,'g':talk}
for m in sys.argv[1].split(','):shots([(m+k,L[k]) for k in sys.argv[2]],m)
