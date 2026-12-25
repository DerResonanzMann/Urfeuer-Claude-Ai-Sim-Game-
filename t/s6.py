from sh import *
shots([('n1','let n=0;while(!S.trains.length&&n++<80){for(const v of S.villages)v.store.eisen=v.store.bretter=Math.max(60,v.store.eisen);adv(40)};adv(900,()=>S.trains.some(t=>t.v>4&&Math.abs(t.s-t.L/2)<10)&&S.hour>8&&S.hour<17&&S.season<2.5&&S.weather.rain<.1&&S.weather.snow<.1);const t=S.trains[0],q=S.railAt(S.byId.get(t.r),t.s);cam(q.x,q.z,20,q.r+2.3,.3);fr(40,.03);return [S.year,S.season]'),
('n2','const v=S.villages[0];adv(400,()=>S.hour>19.6&&S.hour<20.4);cam(v.x,v.z,40,2.4,.42);fr(60,.03)'),
('n3','const v=S.villages[0];adv(400,()=>S.hour>10&&S.hour<12&&S.weather.rain<.1&&S.weather.snow<.1&&S.weather.ground<.05);const p=S.of(v).find(p=>!p.inside&&p.age>15&&p.anim=="walk")||S.people[0];cam(v.x+1,v.z+1,15,.9,.42);fr(60,.03);return S.season')],mode='stadt')
shots([('w1','S.weather.k="schnee";S.weather.t=300;S.weather.ground=.9;adv(12);S.t=S.t;const v=S.villages[0];cam(v.x+2,v.z,15,.5,.5);fr(260,.05);return S.hour')],mode='welt')
