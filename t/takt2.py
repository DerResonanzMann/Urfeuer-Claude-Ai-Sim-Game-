# Bildzeit alt gegen neu (reine Rechenlast ohne Grafikkarte, nur zum Vergleich): takt2.py ORDNER name [groesse]
import sys
sys.argv=['x',sys.argv[1],sys.argv[2],'2','handy'];s=open('boden.py').read();i=s.index("    g.evaluate(\"blick(v.x,v.z,42")
exec(s[:i].replace('gr:640','gr:1024')+'''
    for n,bl in(('nah',"blick(v.x+6,v.z+6,17,.6,.5)"),('weit',"blick(v.x,v.z,75,.6,.45)"),('wald',"blick(v.x+70,v.z+40,45,.6,.35)")):
        g.evaluate(bl);shot(n);print(T_,n,'ms',g.evaluate("()=>{malen(1);const G=V.r.getContext(),px=new Uint8Array(4),L=[];for(let i=0;i<9;i++){const t=performance.now();GAME.step(.016);G.readPixels(0,0,1,1,G.RGBA,G.UNSIGNED_BYTE,px);L.push(performance.now()-t)}malen(0);L.sort((a,b)=>a-b);return [Math.round(L[4]),V.flo.kinds.filter(k=>k.f1).map(k=>k.near[0].n+k.far[0].n+k.f1[0].n+k.f2[0].n).join('+')]}"),flush=True)
    g.evaluate("()=>{S.weather.ground=1;S.weather.k='klar'}");shot('winter');print(T_,'Winter ms',g.evaluate("()=>{malen(1);const G=V.r.getContext(),px=new Uint8Array(4),L=[];for(let i=0;i<9;i++){S.weather.ground=1;const t=performance.now();GAME.step(.016);G.readPixels(0,0,1,1,G.RGBA,G.UNSIGNED_BYTE,px);L.push(performance.now()-t)}malen(0);L.sort((a,b)=>a-b);return Math.round(L[4])}"),flush=True)
    b.close()
''')
