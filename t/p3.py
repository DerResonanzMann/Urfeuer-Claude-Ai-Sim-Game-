from sh import *
A='const v=S.villages[0];if(!window.K0){window.K0=1;for(let i=0;i<8;i++){const p=S.mkPerson({v,age:4.5+i*1.0,x:v.x+i-4,z:v.z+4,parents:[S.of(v)[0].id,S.of(v)[1].id]});p.hunger=0;p.thirst=0}}for(const q of S.of(v)){q.hunger=Math.min(q.hunger,30);q.thirst=Math.min(q.thirst,30)};S.weather.k="klar";S.weather.t=900;'
G=lambda ty,c:A+'v.game=null;let n=0;const f=()=>{const g=v.game;if(g&&g.ty!="%s"){g.end=0}return g&&g.ty=="%s"&&(%s)};adv(900,()=>S.hour>8&&S.hour<17&&f());const g=v.game;if(!g)return "-";cam(g.c.x,g.c.z,11,.7,.5);fr(30,.03);return S.hour'%(ty,ty,c)
shots([('a',G('reigen','g.t0&&S.t>g.t0+3')),('b',G('ball','g.ball.y>.3')),('c',G('fangen','S.t>g.end-35')),('d',G('verstecken','g.cnt&&S.people.some(p=>p.anim=="crouch")'))],mode='welt')
