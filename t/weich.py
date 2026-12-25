import sys;R=sys.argv[1];N=sys.argv[2];sys.argv=['x',R,N,'2'];exec(open('kopf_boden.py').read()+'''
    g.evaluate("V.G={...V.G,ud:.6};blick(v.x,v.z,50,.6,.3)");shot('fern')
    g.evaluate("()=>{S.springe(11,9);S.weather={...S.weather,k:'klar',t:1e5,ground:1,snow:0,fog:0};for(let i=0;i<20;i++)S.tick(.1);zeit(13)}");shot('fernn')
    b.close()
''')
