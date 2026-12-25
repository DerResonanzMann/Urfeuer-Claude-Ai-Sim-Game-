from sh import *
import sys
pre="S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.15;S.weather.rain=0;S.weather.ground=0;S.warOn=S.disOn=0;"
q=int(sys.argv[3]) if len(sys.argv)>3 else 2
def H(k,i=0,d=13,yaw=.6,pit=.3):return pre+f"if(V.quality!=={q})V.setQ({q});const L=S.villages.flatMap(v=>v.b).filter(b=>b.k==='{k}'&&b.done),b=L[{i}];if(!b)return 'fehlt';adv(1);if(window.HDW)HDW();Object.defineProperty(V,'cut',{{get:()=>null,set(){{}},configurable:true}});for(const p of S.people)if(Math.hypot(p.x-b.x,p.z-b.z)<11&&!p.inside)p.x+=60;cam(b.x,b.z,{d},b.rot+{yaw},{pit});fr(5);return [b.lv||0,b.m,L.length]"
if sys.argv[2]=='wagen':shots([('wagen',pre+"let p=null;for(let i=0;i<9000&&!p;i++){S.tick(.1);S.ev.length=0;p=S.people.find(p=>p.wagon&&p.mv&&p.wagon.n>0&&S.of(S.villages[0]).includes(p))}if(!p)return 'keiner';for(let i=0;i<25;i++){S.tick(.1);cam(p.x,p.z,9,p.rot+2.1,.3);S.ev.length=0}fr(4);return p.why")],sys.argv[1])
elif sys.argv[2]!='-':shots([(k,H(k)) for k in sys.argv[2].split(',')],sys.argv[1])
