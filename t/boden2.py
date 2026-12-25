# Mähen, Spuren und Wachstum: boden2.py mahd|spur|baum [zeitalter] [schneehoehe]
import sys
W=sys.argv[1];A=sys.argv[2] if len(sys.argv)>2 else '2';HO=sys.argv[3] if len(sys.argv)>3 else '1'
sys.argv=['x','/home/claude/dorf','neu'+W+A,A];s=open('boden.py').read();i=s.index("    g.evaluate(\"blick(v.x,v.z,42")
J={'mahd':'''
    print(g.evaluate("""()=>{S.springe&&S.springe(4,10);S.weather={...S.weather,k:"klar",t:1e5,ground:0,rain:0,snow:0};for(let i=0;i<20;i++){S.zr&&S.rasenWachsen(v)}const P=S.of(v).filter(p=>p.age>16&&!p.inside);let n=0;window.M=[];for(const p of P){S.abort(p);p.mahT=0;v.mahN=0;if(S.maehen(p,v)){M.push(p);n++;if(n>2)break}}return n+' '+M.map(p=>p.why)}"""))
    for k in range(3):
        print(g.evaluate("""k=>{const da=()=>M.find(p=>p.anim==='sense'||p.anim==='maeher'||/hohe Gras/.test(p.why)&&p.anim==='gather');zeit(10);for(let i=0;i<1600&&!da();i++){if(i%150===149)for(const p of S.of(v).filter(p=>p.age>16&&!p.inside&&!p.carry).slice(0,5)){S.abort(p);p.mahT=0;if(S.maehen(p,v)&&!M.includes(p))M.push(p)}S.tick(.1)}const p=da()||M[0];for(let i=0;i<(k?60:30);i++)S.tick(.1);blick(p.x,p.z,8,p.rot+2.2,.42);for(let i=0;i<12;i++)GAME.step(.03);if(p.x!==undefined)blick(p.x,p.z,8,p.rot+2.2,.42);return [p.anim,p.tool,p.why]}""",k));shot('mahd%s_%d'%(A,k))
''','spur':'''
    g.evaluate("""h=>{V.G={...V.G,sn:h};S.springe(11,9);for(let i=0;i<200;i++){S.tick(.1);S.weather.ground=1;S.weather.snow=0;S.weather.k='klar'}zeit(11)}""",int(HO))
    print(g.evaluate("""()=>{const W=S.w,ok=(x,z)=>{for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){const k=W.idx(x+i*2,z+j*2);if(!W.walk(x+i*2,z+j*2)||W.rd[k]>.1||W.wear[k]>.2)return 0}return 1};let q=null;for(let r=8;r<90&&!q;r+=2)for(let a=0;a<6.28;a+=.3){const x=v.x+Math.cos(a)*r,z=v.z+Math.sin(a)*r;if(ok(x,z)&&!W.around(x,z,7,t=>t.st<3&&Math.hypot(t.x-x,t.z-z)<7)){q={x,z};break}}if(!q)return 'kein Platz';window.q=q;const P=S.of(v).filter(p=>p.age>16).slice(0,3);blick(q.x,q.z,11,.6,.5);GAME.step(.02);P.forEach((p,i)=>{S.abort(p);p.inside=0;p.x=q.x-6+i*1.6;p.z=q.z-5;p.sx=undefined;S.go(p,q.x+4-i*3,q.z+5-i*2);S.act(p,'idle',99)});for(let i=0;i<260;i++){S.weather.ground=1;S.weather.snow=0;S.tick(.05);GAME.step(.05)}return [V.C.d]}"""))
    g.evaluate("blick(q.x,q.z,11,.6,.5)");shot('spur'+HO);g.evaluate("blick(v.x+2,v.z+2,24,2.4,.35)");shot('dorf'+HO)
'''}[W]
exec(s[:i]+J+"    b.close()\n")
