# alltag.py: Schneemann rollen, Schlafsack, Steinwerkzeug, Verband, Tauwetter
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','al'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""()=>{V.G={...V.G,sn:1};S.springe(9,10);window.tk=(n,g=1)=>{for(let i=0;i<n;i++){S.tick(.1);S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=g;S.ev.length=0}};S.weather.t=1e5;tk(1500);window.lauf=(n,d,y,p,h=11)=>{GAME.setSpeed(1);for(let i=0;i<n;i++){S.weather.ground=window.gr??1;S.weather.snow=0;P.hunger=P.thirst=0;blick(P.x,P.z,d,P.rot+y,p);GAME.step(.05)}GAME.setSpeed(0)}}""");g.evaluate("blick(v.x,v.z,20,1,.5)");shot('warm')
    def F(js):print(g.evaluate(js),flush=True)
    F("""()=>{const K=S.of(v).filter(p=>p.age>4&&p.age<40&&!p.inside&&!p.carry).slice(0,3);window.P=K[0];K.forEach(p=>{S.abort(p);p.age=9;p.hunger=p.thirst=0;p.rest=100;p.warm=100;p.wnA=1e9});const H={x:v.x+7,z:v.z+7};for(const p of K)S.schneemann(p,v,H);for(let i=0;i<900&&!(P.kug>.3&&S.schnee.at(-1));i++){S.tick(.05);for(const p of K)p.hunger=p.thirst=0;S.weather.ground=1;S.weather.snow=0;S.weather.k='klar';const q=K.find(p=>p.kug>.3);if(q){P=q;break}}return [P.why,P.kug,S.schnee.length]}""");g.evaluate("lauf(30,7,2.3,.55)");g.evaluate('zeit(12)');shot('kugel')
    F("""()=>{const s=S.schnee.at(-1);window.s=s;for(let i=0;i<2500&&s.ph<2;i++){S.tick(.05);S.weather.ground=1;S.weather.snow=0;S.weather.k='klar'}return [s.ph,s.g,s.tk]}""");g.evaluate("()=>{GAME.setSpeed(1);for(let i=0;i<20;i++){blick(s.x,s.z,7,1,.45);GAME.step(.05)}GAME.setSpeed(0)}");g.evaluate('zeit(12)');shot('stapel')
    F("""()=>{for(let i=0;i<2500&&s.g<1;i++){S.tick(.05);S.weather.ground=1;S.weather.snow=0;S.weather.k='klar'}return [s.ph,s.g]}""");g.evaluate("()=>{GAME.setSpeed(1);for(let i=0;i<20;i++){blick(s.x,s.z,7,1,.45);GAME.step(.05)}GAME.setSpeed(0)}");g.evaluate('zeit(12)');shot('fertig')
    F("""()=>{const L=S.of(v).filter(p=>p.age>16&&!p.inside).slice(0,4);window.P=L[0];const q=S.freiePlatz(v,4,12,2);L.forEach((p,i)=>{S.abort(p);p.x=q.x+i*1.1;p.z=q.z;p.rot=.4;S.act(p,'sleep',400)});return L.length}""");g.evaluate("lauf(40,6,2.4,.6)");g.evaluate('zeit(12)');shot('sack')
    F("""()=>{const p=S.of(v).filter(p=>p.age>16&&!p.inside&&p.anim!=='sleep')[0];window.P=p;S.abort(p);p.rot=0;S.act(p,'klopfen',60);return 1}""");g.evaluate("lauf(27,5,.7,.35)");g.evaluate('zeit(12)');shot('klopfen')
    F("""()=>{const p=P;S.abort(p);S.act(p,'binden',60,{tool:'axe'});return 1}""");g.evaluate("lauf(25,5,.7,.35)");g.evaluate('zeit(12)');shot('binden')
    F("""()=>{const p=P;S.abort(p);S.verletzt(p,'knoechel',.8);p.hiT=0;const r=S.behandeln(p,v);for(let i=0;i<4000;i++){S.tick(.05);S.weather.ground=1;S.weather.k='klar';if(S.people.some(q=>q.anim==='verbinden'&&q.at>1))break}window.P=S.people.find(q=>q.anim==='verbinden')||p;return [r,p.anim,P.why,P.anim]}""");g.evaluate("lauf(20,6,1.6,.4)");g.evaluate('zeit(12)');shot('verband')
    for n,q in (('t1',.6),('t2',.4),('t3',.28),('t4',.15)):
        g.evaluate("q=>{window.gr=q;for(let i=0;i<120;i++){S.tick(.1);S.weather.ground=q;S.weather.k='klar';S.weather.snow=0}S.weather.ground=q;zeit(11);blick(v.x,v.z,34,.9,.6)}",q);shot(n)
    b.close()
''')
