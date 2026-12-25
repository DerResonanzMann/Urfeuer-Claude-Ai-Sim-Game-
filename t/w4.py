from sh import *
import sys
pre="S.warOn=0;S.disOn=0;S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.2;"
war="window.W0=S.declare(S.villages[0],S.villages[1],'');W0.ph;"
def ph(p,ex='',cap=1500): return f"adv({cap},()=>W0.ph=='{p}');adv({ex or 3});"
mid="const A=W0.A,B=W0.B||A;const mx=(A.x+B.x)/2,mz=(A.z+B.z)/2;"
day="S.t=Math.floor(S.t/300)*300+300+DD*300/24;".replace('DD','2')
L=[('a1',pre+day+war+"adv(40);const A=W0.A;cam(A.x,A.z,13,A.rot+2.6,.42);fr(10);return W0.ph"),
('a2',ph('marsch','12')+"const A=W0.A;cam(A.x,A.z,14,A.rot+.7,.33);fr(10);return W0.ph"),
('a3',ph('stellung','5')+mid+"cam(mx,mz,26,A.rot+1.4,.38);fr(10);return W0.ph"),
('a4',ph('schlacht','9')+mid+"const F=S.people.filter(p=>p.army&&p.state=='live'&&!p.army.out);const c=F[0];cam(mx,mz,20,A.rot+1.2,.36);fr(10);return W0.ph+F.length")]
m=sys.argv[1];sd=sys.argv[2:]
shots(L,m)
