# schwimm.py: Schwimmen als Figur, Baden im Sommer
import sys
sys.argv=['x','/home/claude/dorf','sw','2'];exec(open('kopf_boden.py').read()+'''
    g.evaluate("()=>{S.springe(1.6,11);for(let i=0;i<300;i++)S.tick(.1);S.weather.k='klar';S.weather.t=1e5;S.weather.ground=0;S.ev.length=0;GAME.walk(S.of(v).find(p=>p.age>20&&p.age<40&&!p.inside));window.p=GAME.me.p;GAME.setSpeed(1);const W=S.w;for(const s of W.shore){const l=Math.hypot(s.fx-s.x,s.fz-s.z),X=s.x+(s.fx-s.x)/l*9,Z=s.z+(s.fz-s.z)/l*9;if(W.h(X,Z)<-1){window.q=[s,X,Z];break}}p.x=q[0].x;p.z=q[0].z;window.lauf=(n,j,f)=>{for(let i=0;i<n;i++){if(f)V.C.tyaw=V.C.yaw=Math.atan2(p.x-q[1],p.z-q[2]);GAME.me.j=j;GAME.step(.033)}}}")
    def lauf(n,j,f=0):
        for _ in range(n):g.evaluate("([j,f])=>lauf(10,j,f)",[j,f])
    lauf(15,{'dx':0,'dy':-.7},1);cam="([a,d,t])=>{V.C.tyaw=V.C.yaw=p.rot+a;V.C.td=V.C.d=d;V.C.tpit=V.C.pit=t}"
    g.evaluate(cam,[1.5,5,.4]);g.evaluate('zeit(11)');shot('brust1');lauf(2,{'dx':-.7,'dy':0});g.evaluate(cam,[1.9,5,.4]);shot('brust2')
    lauf(3,{'dx':-1,'dy':0});g.evaluate(cam,[1.5,5,.4]);shot('kraul');lauf(6,None);g.evaluate(cam,[2.6,5,.4]);shot('tret')
    g.evaluate("GAME.me.stop()");print('ohne Steuerung',g.evaluate("()=>{const L=[];for(let i=0;i<200;i++){S.tick(.1);if(i%40===0)L.push([p.schw,S.w.h(p.x,p.z).toFixed(1),p.why])}return JSON.stringify(L)}"))
    print('Baden',g.evaluate("()=>{const A=S.of(v).filter(p=>p.age>10&&p.age<60&&!p.inside);let n=0;for(const p of A)if(n<4){S.abort(p);if(S.z_baden(p,v))n++}const L=[];let b=null;for(let i=0;i<1500&&!b;i++){S.tick(.1);S.weather.k='klar';b=S.people.find(p=>p.schw&&S.w.h(p.x,p.z)<-1);}window.p=b;if(b)blick(b.x,b.z,9,.6,.45);return JSON.stringify([n,S.temp(),b&&b.why])}"))
    for _ in range(5):g.evaluate("()=>{GAME.setSpeed(1);for(let i=0;i<10;i++){GAME.step(.04);}blick(p.x,p.z,9,.6,.45)}")
    shot('baden');b.close()
''')
