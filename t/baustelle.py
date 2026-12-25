# baustelle.py zeitalter bau: Bauablauf in mehreren Schritten, Leute am Bauteil
import sys
A,K=sys.argv[1],sys.argv[2];sys.argv=['x','/home/claude/dorf','bs'+A,A];exec(open('kopf_boden.py').read()+'''
    g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    print(g.evaluate("""K=>{S.disOn=0;S.warOn=0;S.reg={zufall:0,feste:0,deko:0};for(const b of v.b)if(!b.done)S.destroy(b);for(const k in v.store)v.store[k]=300;const s=S.site(v,K);if(!s)return 'kein Platz';const b=window.BB=S.place(v,K,s.x,s.z,s.rot);b.e=s.e;b.dug=1;for(const k in b.cost)b.got[k]=b.cost[k];b.prio=99;for(const i of b.clear||[])S.w.trees[i].st=4;S.focus={x:b.x,z:b.z,r:200};window.bau=f=>{let i=0;for(;i<30000&&!(b.done||b.prog>=f&&S.people.filter(p=>p.tb===b.id&&(p.anim==='hammer'||p.carry&&p.carry.tb)).length>=2);i++){S.tick(.1);S.weather.k='klar';S.weather.t=1e5;S.ev.length=0;if(S.hour<8||S.hour>17)S.kal+=.1/24*300;for(const p of S.of(v)){p.hunger=20;p.thirst=20;p.rest=90;p.lv=0}}return [i,b.prog.toFixed(2),b.workers,S.hour.toFixed(1)]};return [b.k,b.seq.length]}""",K))
    for n,f,y in [('a',.05,.6),('b',.22,.6),('c',.42,.6),('d',.62,.5),('e',.8,.6)]:
        print(n,g.evaluate("f=>bau(f)",f),g.evaluate("()=>S.people.filter(p=>p.tb===BB.id).map(p=>p.why+' '+p.anim+(p.jy?' h'+p.jy.toFixed(1):''))"),flush=True);g.evaluate("([y])=>{const h=S.hour;if(h<8||h>17)zeit(12);GAME.setSpeed(1);for(let i=0;i<6;i++){blick(BB.x,BB.z,15,BB.rot+y,.33);GAME.step(.03)}GAME.setSpeed(0)}",[y]);shot(n)
    b.close()
''')
