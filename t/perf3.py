import sys
A=sys.argv[1];M=sys.argv[2:];sys.argv=['x','/home/claude/dorf','pf'+A,A]+M;exec(open('kopf_boden.py').read()+'''
    g.evaluate("()=>{blick(v.x,v.z,60,.6,.5)}");shot('x')
    print(A,M,g.evaluate("""()=>{const I=V.r.info;I.autoReset=false;I.reset();malen(1);GAME.step(.016);malen(0);const a={calls:I.render.calls,tri:I.render.triangles,geo:I.memory.geometries,tex:I.memory.textures};let t=0;for(const E of V.nh.D.values())if(E.st===2)for(const s of new Set([E.voll,E.grob,E.weit,E.fern]))t+=s.m.count*s.g0.index.count/3;a.haus=t|0;const t0=performance.now();for(let i=0;i<20;i++){V.buildings()}a.js=((performance.now()-t0)/20).toFixed(1);return JSON.stringify(a)}"""))
    b.close()
''')
