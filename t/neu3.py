# neu3.py zeitalter name [handy]: Ort mit neuen Gebäuden von oben und nah
import sys
A=sys.argv[1];N=sys.argv[2];R=sys.argv[3:];sys.argv=['x','/home/claude/dorf',N,A]+[x for x in R if x=='handy'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:1500],flush=True) if m.type in('error','warning') and 'ReadPixels' not in m.text else None);g.on('requestfailed',lambda r:print('NETZ',r.url));g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("()=>{blick(v.x,v.z,70,.6,.75)}");shot('oben')
    g.evaluate("()=>{const b=v.b.find(b=>['haus','huette','stadthaus','villa','zelt'].includes(b.k));blick(b.x,b.z,17,b.rot+.5,.28)}");shot('nah')
    print(g.evaluate("[...V.nh.D.values()].map(E=>E.T.n+':'+E.st).join(' ')"))
    b.close()
''')
