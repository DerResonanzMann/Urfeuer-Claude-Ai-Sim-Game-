import sys
sys.argv=['x','/home/claude/dorf','pd','2'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:1800],flush=True) if m.type in('error','warning') and 'ReadPixels' not in m.text else None)
    g.evaluate("()=>{const t=S.w.trees.filter(t=>t.st===0&&t.g>.9&&t.sp==='oak')[0];window.E=t;blick(t.x,t.z,14,1.2,.25)}");shot('a')
    print(g.evaluate("()=>{const r=V.tr.oak;return JSON.stringify([r.k.map(k=>[k.near[0].n,k.near[0].name,k.far[0].n,k.f1[0].n,k.f2[0].n]),V.sim.season,r.m.u.uAmt.value,Array.from(r.k[E.id%3].near[0].iA.slice(0,8))])}"))
    b.close()
''')
