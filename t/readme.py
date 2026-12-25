# readme.py zeitalter jahreszeit: Bilder für die README
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','rd'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("A=>{S.springe(A===3?2.35:1.35,10);for(let i=0;i<(A<2?500:900);i++)S.tick(.1);S.weather.k='klar';S.weather.t=1e5;S.weather.ground=0;S.weather.cloud=.25;S.weather.rain=0;S.ev.length=0}",int(A))
    g.evaluate("blick(v.x,v.z,30,.7,.5)");shot('warm')
    for n,z,d,y,p in (('a',10,36,.7,.45),('b',15,27,2.5,.36),('c',12,52,3.9,.5),('n',19.6,30,.9,.4)):
        g.evaluate("([z,d,y,p])=>{zeit(z);S.weather.wet=0;blick(v.x,v.z,d,y,p);GAME.step(.02);const c=V.cam.position,L=Math.hypot(c.x-v.x,c.z-v.z);for(const t of S.w.trees){if(t.st>3)continue;const u=((t.x-v.x)*(c.x-v.x)+(t.z-v.z)*(c.z-v.z))/L/L,q=Math.abs((t.x-v.x)*(c.z-v.z)-(t.z-v.z)*(c.x-v.x))/L;if(u>.35&&u<1.4&&q<7+16*(u-.35)*1.2){t.st=4;V.treeSet(t)}}}",[z,d,y,p]);shot(n)
    b.close()
''')
