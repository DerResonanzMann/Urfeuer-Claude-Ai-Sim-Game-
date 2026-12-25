# pflanzen.py zeitalter name season wind snow [handy]
import sys
A,N,SE,WI,SN=sys.argv[1:6];R=sys.argv[6:];sys.argv=['x','/home/claude/dorf',N,A]+[x for x in R if x=='handy'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:1800],flush=True) if m.type in('error','warning') and 'ReadPixels' not in m.text else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate(f"()=>{{S.seasonFix={SE};const y=S.kal;for(let i=0;i<900&&Math.abs(S.season-{SE})>.03;i++)S.kal+=30;zeit(12);S.weather={{...S.weather,k:'klar',t:1e5,wind:{WI},ground:{SN},snow:0,cloud:.2}};V.U&&0}}")
    g.evaluate("()=>{window.T0=S.w.trees.filter(t=>t.st===0&&t.g>.8);const n=t=>T0.filter(o=>Math.hypot(o.x-t.x,o.z-t.z)<16).length;window.T1=T0.slice(0,900).sort((a,b)=>new Set(T0.filter(o=>Math.hypot(o.x-b.x,o.z-b.z)<16).map(o=>o.sp)).size*3+n(b)*.3-new Set(T0.filter(o=>Math.hypot(o.x-a.x,o.z-a.z)<16).map(o=>o.sp)).size*3-n(a)*.3)[0];}")
    g.evaluate("()=>{const F=T0.filter(t=>!T0.some(o=>o!==t&&Math.hypot(o.x-t.x,o.z-t.z)<7)&&S.w.h(t.x,t.z)>.6);window.XM=1;window.E1=['oak','maple','birch','fir','pine'].map(k=>F.find(t=>t.sp===k));}")
    for i in ((0,3) if '-kurz' in ''.join(R) else range(5)):
        if g.evaluate("i=>{const t=E1[i];if(!t)return 0;blick(t.x,t.z,17,1.2,.16);V.C.y0=3;return 1}",i):shot('b%d'%i)
    g.evaluate("()=>blick(T1.x,T1.z,60,.6,.38)");shot('weit');print(g.evaluate("[V.r.info.render.triangles,V.r.info.programs.length]"))
    b.close()
''')
