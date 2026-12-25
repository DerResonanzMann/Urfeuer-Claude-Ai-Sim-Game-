from sh import *
import sys
pre="S.warOn=0;S.disOn=0;S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.2;for(const v of S.villages){const p=S.of(v).slice(0,14);}"
war="window.W0=S.declare(S.villages[0],S.villages[1],'');"
mid="const A=W0.A,B=W0.B||A;const mx=(A.x+B.x)/2,mz=(A.z+B.z)/2;"
near="const L=S.people.filter(p=>p.army&&p.state=='live'&&!p.army.out);let b=null,bd=1e9;for(const p of L)for(const q of L)if(p.army.side<q.army.side){const d=Math.hypot(p.x-q.x,p.z-q.z);if(d<bd){bd=d;b={x:(p.x+q.x)/2,z:(p.z+q.z)/2}}}"
def go(m,pre2='',k=0):
    shots([(f'b{k}1',pre+pre2+war+"window.T9="+("1" if k==2 else "0")+";adv(1500,()=>W0.ph=='stellung');adv(5);"+mid+"cam(mx,mz,24,A.rot+1.35,.3);fr(10);return W0.ph+S.hour.toFixed(1)"),
    (f'b{k}2',"adv(300,()=>W0.ph=='schlacht');adv(200,()=>W0.B.storm||W0.ph!='schlacht'||T9&&S.t-W0.t>4);adv(T9?0:4);"+near+"cam(b.x,b.z,T9?22:11,W0.A.rot+1.5,.3);fr(10);return W0.ph+L.length+' '+bd.toFixed(1)")],m)
A=sys.argv[1]
if A=='1':go('welt',"S.villages[0].age=3;S.villages[1].age=2;for(const v of S.villages.slice(0,2)){for(let i=0;i<14;i++)S.mkPerson({v,x:v.x+3,z:v.z+3,age:25});S.herd('horse',3,{x:v.x+9,z:v.z});for(const a of S.animals.slice(-3)){a.own=v.id;a.care=1}}",1)
if A=='2':go('modern',"",2)
