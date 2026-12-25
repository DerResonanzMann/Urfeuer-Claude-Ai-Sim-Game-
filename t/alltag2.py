# alltag.py: Schneemann rollen, Schlafsack, Steinwerkzeug, Verband, Tauwetter
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','al'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""()=>{V.G={...V.G,sn:1};S.springe(9,10);window.tk=(n,g=1)=>{for(let i=0;i<n;i++){S.tick(.1);S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=g;S.ev.length=0}};S.weather.t=1e5;tk(1500);window.lauf=(n,d,y,p,h=11)=>{GAME.setSpeed(1);for(let i=0;i<n;i++){S.weather.ground=window.gr??1;S.weather.snow=0;P.hunger=P.thirst=0;blick(P.x,P.z,d,P.rot+y,p);GAME.step(.05)}GAME.setSpeed(0)}}""");g.evaluate("blick(v.x,v.z,20,1,.5)");shot('warm')
    def F(js):print(g.evaluate(js),flush=True)
    F("""()=>{const q=S.freiePlatz({x:v.x,z:v.z},10,22,3);S.springe(9,8);tk(20);const K=S.of(v).filter(p=>p.age>4&&p.age<45&&!p.carry).slice(0,3);window.K=K;K.forEach(p=>{S.abort(p);p.inside=0;p.age=9;p.hunger=p.thirst=0;p.rest=100;p.warm=100;p.wnA=1e9;p.x=q.x;p.z=q.z});S.think0=()=>{};for(const p of K)S.schneemann(p,v,q);window.s=S.schnee.at(-1);window.P=K[0];for(const t of S.w.trees)if(t.st<4&&Math.hypot(t.x-s.x,t.z-s.z)<12){t.st=4;V.treeSet(t)}window.gr=1;window.fol=n=>{GAME.setSpeed(1);for(let i=0;i<n;i++){for(const p of K)p.hunger=p.thirst=0;S.weather.ground=1;S.weather.snow=0;S.weather.k='klar';blick(s.x,s.z,9,1,.6);GAME.step(.05)}GAME.setSpeed(0)};return K.map(p=>p.why)}""")
    for _ in range(25):
        g.evaluate("fol(20)")
        if g.evaluate("K.some(p=>p.kug>.3)"):break
    g.evaluate("fol(20)");g.evaluate('zeit(12)');shot('kugel')
    for _ in range(60):
        g.evaluate("fol(12)")
        if g.evaluate("K.some(p=>p.anim==='heben')||s.ph>=2"):break
    g.evaluate("fol(5)");g.evaluate('zeit(12)');shot('stapel')
    for _ in range(90):
        g.evaluate("fol(20)")
        if g.evaluate("s.g>=1"):break
    F("[s.ph,s.g]");g.evaluate('zeit(12)');shot('fertig');g.evaluate("delete S.think0")
    F("""()=>{const L=S.of(v).filter(p=>p.age>16&&!p.inside).slice(0,4);window.P=L[0];const q=S.freiePlatz(v,4,12,2);L.forEach((p,i)=>{S.abort(p);p.x=q.x+i*1.1;p.z=q.z;p.rot=.4;S.act(p,'sleep',400)});return L.length}""");g.evaluate("lauf(40,6,2.4,.6)");g.evaluate('zeit(12)');shot('sack')
    F("""()=>{const p=S.of(v).filter(p=>p.age>16&&!p.inside&&p.anim!=='sleep')[0];window.P=p;S.abort(p);p.rot=0;S.act(p,'klopfen',60);return 1}""");g.evaluate("lauf(27,5,.7,.35)");g.evaluate('zeit(12)');shot('klopfen')
    F("""()=>{const p=P;S.abort(p);S.act(p,'binden',60,{tool:'axe'});return 1}""");g.evaluate("lauf(25,5,.7,.35)");g.evaluate('zeit(12)');shot('binden')
    F("""()=>{const p=P;S.abort(p);S.verletzt(p,'knoechel',.8);p.hiT=0;const r=S.behandeln(p,v);for(let i=0;i<4000;i++){S.tick(.05);S.weather.ground=1;S.weather.k='klar';if(S.people.some(q=>q.anim==='verbinden'&&q.at>1))break}window.P=S.people.find(q=>q.anim==='verbinden')||p;return [r,p.anim,P.why,P.anim]}""");g.evaluate("lauf(20,6,1.6,.4)");g.evaluate('zeit(12)');shot('verband')
    b.close()
''')
