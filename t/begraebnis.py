# begraebnis.py zeitalter: Abholen, Sarg am Grab, Rede, Ablassen, Zuschütten, fertiges Grab, Verletzter auf der Trage
import sys
A=sys.argv[1];NUR=sys.argv[2:];sys.argv=['x','/home/claude/dorf','bg'+A,A];exec(open('kopf_boden.py').read()+'''
    g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("""()=>{S.disOn=0;S.warOn=0;for(let i=0;i<500;i++){S.tick(.1);S.ev.length=0}S.springe(6,8);window.K=S.king(v)||S.of(v).find(p=>p.age>25);S.focus={x:v.x,z:v.z,r:300};S.die(K,'Altersschwäche');
     window.bis=(f,n=9000)=>{for(let i=0;i<n;i++){S.tick(.1);S.weather.k='klar';S.weather.t=1e5;S.ev.length=0;const T=(v.tra||[]).find(T=>T.p===K.id);if(f(T))return [T&&T.ph,T&&T.t.toFixed(1),T&&T.ga&&T.ga.length,S.hour.toFixed(1)]}return 'nie'};
     window.schau=(o,d,y,p,n=14)=>{GAME.setSpeed(1);for(let i=0;i<n;i++){S.weather.k='klar';S.weather.rain=0;const q=typeof o==='function'?o():o;blick(q.x,q.z,d,y,p);GAME.step(.05)}GAME.setSpeed(0);const h=S.hour;if(h<8||h>17)zeit(13)}}""")
    L=[('weg','T=>T&&T.ph==="weg"&&T.t>5','T.b',9,.5,.3),('gaeste','T=>T&&T.ph==="rede"&&T.t>5','T.g',12,2.3,.45),('tief','T=>T&&T.ph==="tief"&&T.t>5.5','T.g',7,2.5,.5),('zu','T=>T&&T.ph==="zu"&&T.f>.35','T.g',7,2.2,.5),('fertig','T=>!T','G',13,.5,.45)]
    for n,f,o,d,y,p_ in L:
        if NUR and n not in NUR and n!='verletzt':
            print(n,g.evaluate("f=>bis(eval(f))",f));continue
        print(n,g.evaluate("f=>bis(eval(f))",f),flush=True);g.evaluate("([o,d,y,p])=>{const T=(v.tra||[]).find(T=>T.p===K.id),c=v.cem;const q=o==='G'?{x:S.graves.at(-1).x,z:S.graves.at(-1).z}:eval(o);const r=o==='T.b'?q.r:c.r;schau(o==='T.b'?()=>T.b||q:q,d,r+y,p)}",[o,d,y,p_]);shot(n)
    print(g.evaluate("""()=>{const q=S.frisch(v,v,9).at(-1);window.Q=q;q.hp=20;S.verletzt(q,'bruch',1,'Test');for(let i=0;i<4000;i++){S.tick(.1);S.ev.length=0;const R=(v.ret||[]).find(R=>R.p===q.id);if(R&&R.ph==='weg'&&R.t>3){window.RR=R;return R.b.k}}return q.why}"""));g.evaluate("()=>{if(window.RR)schau(()=>RR.b,8,RR.b.r+2.2,.3,10)}");shot('trage')
    b.close()
''')
