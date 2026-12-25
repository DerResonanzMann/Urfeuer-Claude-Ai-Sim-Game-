# wall.py zeitalter schneehoehe [handy]: Schneewall am Straßenrand aus der Nähe
import sys
A=sys.argv[1];H0=sys.argv[2];M=sys.argv[3:];sys.argv=['x','/home/claude/dorf','wa'+A,A,*M];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""h=>{V.G={...V.G,sn:h};S.springe(9,8);window.tk=n=>{for(let i=0;i<n;i++){S.tick(.1);if(S.weather.k==='schnee'||S.weather.k==='nebel')S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=1;S.ev.length=0}};S.weather.t=1e5;S.weather.k='klar';tk(6500);S.springe(9,11);tk(30)}""",int(H0))
    print(g.evaluate("""()=>{const W=S.w,F=W.hf,Z=F.length**.5,L=[];for(let j=4;j<Z-4;j+=3)for(let i=4;i<Z-4;i+=3){let s=0,r=0;for(let a=-4;a<5;a++)for(let b=-4;b<5;b++){const k=(j+a)*Z+i+b;s+=Math.min(F[k],80);r+=W.rm[k]>120}if(r>15)L.push([s,i-Z/2,j-Z/2])}L.sort((a,b)=>b[0]-a[0]);window.L=L;let n=0,m=0,q=0;for(const h of F){n+=h>10;q+=h>200;m=Math.max(m,h)}return JSON.stringify([L.slice(0,4),n,q,m])}"""))
    for i,(d,yaw,pit) in enumerate([(9,.6,.35),(14,2.2,.5),(8,4.,.3)]):
        g.evaluate("([i,d,y,p])=>{const q=L[i*9]||L[0];blick(q[1],q[2],d,y,p);GAME.setSpeed(1);GAME.step(.05);GAME.setSpeed(0)}",[i,d,yaw,pit]);shot('w%d'%i)
    b.close()
''')
