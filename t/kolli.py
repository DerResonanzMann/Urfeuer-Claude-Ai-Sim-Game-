# kolli.py zeitalter: laufen Spieler und Bewohner noch durch Dinge? Schwimmbilder
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','ko'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("()=>{S.springe(1.6,11);for(let i=0;i<600;i++)S.tick(.1);S.weather.k='klar';S.weather.t=1e5;S.weather.ground=0;S.ev.length=0;blick(v.x,v.z,26,.6,.8)}");g.evaluate("()=>{const o=GAME.step,gl=V.r.getContext();let n=0;GAME.step=d=>{o(d);if(++n%8===0)gl.finish()}}");shot('x');g.wait_for_timeout(2500);shot('x')
    print(g.evaluate("""()=>{GAME.setSpeed(1);const H=S.hin;let a=0,b=0,c=0,hop=0,nah=0,ms=0;for(let i=0;i<900;i++){S.weather.k='klar';const t0=performance.now();GAME.step(.05);ms+=performance.now()-t0;for(const p of H.P){if(p.anim!=='walk'&&p.anim!=='run'||p.mount)continue;a++;const s=H.stoss(p.x,p.z,.1,p);if(s)b++;if(p.ohne>S.t)c++;if(p.hop>S.t-.05)hop++;for(const q of H.P)if(q.id>p.id&&Math.hypot(q.x-p.x,q.z-p.z)<.2)nah++}}return JSON.stringify({Hindernisse:H.n,Laufbilder:a,imDing:b,ohne:c,Spruenge:hop,Leute_ineinander:nah,ms:(ms/900).toFixed(1)})}"""))
    print(g.evaluate("""()=>{const H=S.hin;H.t=-1;GAME.step(.02);const O={};for(const L of H.K.values())for(const E of L)O[E[0].toFixed(1)+','+E[1].toFixed(1)]=E;return Object.values(O).length}"""))
    b.close()
''')
