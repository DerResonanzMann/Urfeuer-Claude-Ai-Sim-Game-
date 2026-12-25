# Rechenzeit je Bild ohne Grafikkarte: Ansicht und Simulation, dazu die teuersten Funktionen. cpu.py modus entfernung [tempo]
from pw import *
import sys,json
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(280000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate('''([m,d])=>{GAME.begin(m);const V=GAME.V,S=GAME.S;V.setQ(1);V.post.render=()=>{};V.r.render=()=>{};const v=S.villages[0];Object.assign(V.C,{x:v.x,z:v.z,tx:v.x,tz:v.z,d,td:d,yaw:.5,tyaw:.5,pit:.55,tpit:.55});V.cy=undefined;for(let i=0;i<40;i++)GAME.step(.05)}''',[sys.argv[1],float(sys.argv[2])])
    c=g.context.new_cdp_session(g);c.send('Profiler.enable');c.send('Profiler.start')
    print(g.evaluate('''(sp)=>{GAME.setSpeed(sp);const V=GAME.V,S=GAME.S;let t0=performance.now();const N=150;for(let i=0;i<N;i++){V.C.tyaw+=.004;GAME.step(.05)}return 'ms je Bild '+((performance.now()-t0)/N).toFixed(1)+' Menschen '+S.alive+' Bauten '+S.villages.reduce((a,v)=>a+v.b.length,0)}''',float(sys.argv[3]) if len(sys.argv)>3 else 1))
    P=c.send('Profiler.stop')['profile'];N={n['id']:n for n in P['nodes']};T={}
    for s,d in zip(P['samples'],P['timeDeltas']):f=N[s]['callFrame'];k=f['functionName']+' '+f['url'].split('/')[-1]+':'+str(f['lineNumber']+1);T[k]=T.get(k,0)+d
    tot=sum(T.values());print(', '.join(f'{k} {v/tot*100:.0f}%' for k,v in sorted(T.items(),key=lambda e:-e[1])[:22]));b.close()
