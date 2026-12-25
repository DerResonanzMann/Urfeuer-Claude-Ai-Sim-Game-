# festbaum.py zeitalter: Festbaum tragen, binden, ziehen, fertig
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','fb'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""()=>{V.G={...V.G,sn:1};S.springe(9,10);S.weather.t=1e5;window.ph=(f)=>{for(let i=0;i<9000;i++){S.tick(.1);S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=1;S.ev.length=0;const o=v.fb;if(o&&f(o,o.a))return [o.a&&o.a.ph,o.a&&o.a.t.toFixed(1),i,o.a&&o.a.cr.filter(x=>x).length]}return null};window.lauf=(n,d,y,p)=>{GAME.setSpeed(1);const o=v.fb;for(let i=0;i<n;i++){S.weather.ground=1;S.weather.snow=0;S.weather.k='klar';blick(o.x,o.z,d,(o.a?o.a.r:0)+y,p);GAME.step(.05)}GAME.setSpeed(0)}}""")
    for n,f,d in [('zieh2','a&&a.ph==="ziehen"&&a.t>8.8',15)] if len(sys.argv)>9 else [('trag','a&&a.ph==="tragen"&&a.d<6',16),('bind','a&&a.ph==="binden"&&a.t>4',15),('zieh1','a&&a.ph==="ziehen"&&a.t>2.4',15),('zieh2','a&&a.ph==="ziehen"&&a.t>8.8',15),('zieh3','a&&a.ph==="ziehen"&&a.t>13.4',15),('fertig','o.g>=1&&!a',15)]:
        print(n,g.evaluate("f=>ph((o,a)=>eval(f))",f),flush=True);g.evaluate("d=>lauf(12,d,1.75,.3)",d);shot(n)
    b.close()
''')
