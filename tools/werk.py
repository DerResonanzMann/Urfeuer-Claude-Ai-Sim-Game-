# Neue Werkstätten (Zimmerei, Ziegelei, Glashütte, Tischlerei), Leiter, Gerüst und die Waren daraus
from buildings import *
import buildings as B0
BRICK=['#a8563c','#b5633f','#9a4a34','#b96f4c']
def ziegelstapel(m,x,y,z,nx,ny,nz,s=.24):
    for j in range(ny):
        for i in range(nx):
            for k in range(nz):m.box((x+(i-(nx-1)/2)*s*1.04,y+.05+j*.105,z+(k-(nz-1)/2)*.13),(s,.095,.12),(0,R.uniform(-.03,.03),0),col=R.choice(BRICK),layer=9,bev=.012);m.hold=True
    m.hold=False
def bock(m,x,z,w=.7,h=.62,y=0,face=0):
    c,s=math.cos(face),math.sin(face);P=lambda u,v:(x+u*c+v*s,z-u*s+v*c)
    a,b=P(-w/2,0),P(w/2,0);m.beam((a[0],y+h,a[1]),(b[0],y+h,b[1]),.12,.12,col=W2)
    for u in(-w/2+.08,w/2-.08):
        for v in(-.24,.24):p,q=P(u,0),P(u,v);m.beam((p[0],y+h,p[1]),(q[0],y,q[1]),.07,.07,col=W2)
# ---------- Zimmerei: offene Halle, darin wird ein Dachstuhl abgebunden
m=M('carpenter',w=8,d=5.6);stonebase(m,7.6,5.2,.2,22);m.box((0,.22,0),(7.4,.08,5.0),col=W3,layer=1)
for x in(-3.5,-1.2,1.2,3.5):
    for z in(-2.3,2.3):
        if x==1.2 and z>0:continue
        m.box((x,1.75,z),(.24,3.0,.24),col=W2,layer=1)
        for a in(-1,1):
            if abs(x+a*.7)<3.6:m.beam((x+a*.06,2.45,z),(x+a*.7,3.12,z),.11,col=W1)
for z in(-2.3,2.3):m.box((0,3.24,z),(7.4,.24,.24),col=W2,layer=1)
for i in range(9):m.box((0,.42+i*.29,-2.34),(7.0,.27,.07),col='#94704c',layer=1,jit=.12)
for i in range(9):m.box((-3.54,.42+i*.29,-.3),(.07,.27,3.8),col='#94704c',layer=1,jit=.12)
bock(m,-1.9,.55,y=.26);bock(m,.5,.55,y=.26)
m.beam((-2.9,1.02,.42),(1.5,1.02,.42),.2,.2,col='#c79a62');m.beam((-2.6,1.02,.75),(1.2,1.02,.75),.17,.17,col='#bd8f58')
m.beam((-2.2,1.2,.58),(-.7,2.15,.58),.15,.15,col='#d2a66e');m.beam((.8,1.2,.58),(-.7,2.15,.58),.15,.15,col='#d2a66e');m.beam((-.7,1.15,.58),(-.7,2.1,.58),.13,.13,col='#c79a62')
for j in range(3):
    for i in range(4-j):m.beam((-3.2,.4+j*.23,-1.9+i*.27+j*.13),(.4,.4+j*.23,-1.9+i*.27+j*.13),.21,.21,col=R.choice(['#b98b56','#c79a62','#ae8250']))
m.box((2.6,.98,-1.5),(1.8,.12,.8),col=W1,layer=1)
for x in(1.85,3.35):
    for z in(-1.8,-1.2):m.box((x,.6,z),(.12,.7,.12),col=W2,layer=1)
m.beam((2.2,1.1,-1.6),(2.9,1.1,-1.35),.05,.05,col=W3);m.box((2.95,1.1,-1.33),(.1,.12,.2),col='#6b7078');m.box((3.1,1.07,-1.7),(.32,.09,.09),col=W2,layer=1)
for i in range(4):m.beam((-3.45,1.6+i*.26,-1.6+i*.42),(-3.45,1.6+i*.26,-1.15+i*.42),.035,.035,col=W3);m.box((-3.43,1.6+i*.26,-1.15+i*.42),(.05,.2,.16),col='#7d838b')
m.rock((-.4,.28,1.15),(1.0,.14,.45),sub=2,rough=.2,layer=15,col='#dcbc80');m.rock((2.4,.28,.6),(.5,.1,.4),sub=2,rough=.2,layer=15,col='#dcbc80')
roof(m,7.4,5.0,3.36,1.8,.5,.4,'shingle')
for i in range(3):m.cyl((1.5,.17,3.1+i*.36),(3.7,.17,3.1+i*.36),.17,.15,9)
sign(m,3.75,2.4,2.2,lambda sx:(m.box((sx*.03,0,.42),(.05,.1,.3),(.7,0,0),col='#c6ccd3'),m.box((sx*.03,-.02,.42),(.04,.34,.05),(.7,0,0),col=W3)),0);reg(m)
# ---------- Ziegelei: Brennofen mit Schlot, Trockengestelle, Lehmgrube
m=M('brickworks',w=8,d=6);stonebase(m,3.9,4.3,.25,14) if 0 else m.box((-1.9,.12,-.2),(3.9,.24,4.4),col='#8f8478',layer=9)
m.box((-1.9,1.25,-.4),(3.2,2.05,3.3),col='#a8604a',layer=9);m.loft([(-1.9,2.2,-.4,1.75,1.8),(-1.9,2.5,-.4,1.65,1.7),(-1.9,2.95,-.4,1.15,1.2),(-1.9,3.2,-.4,.5,.5)],col='#9c5642',layer=9,seg=16)
for y in(.7,1.95):m.box((-1.9,y,-.4),(3.32,.12,3.42),col='#4b4e54',layer=0)
m.box((-1.9,.8,1.24),(1.0,1.05,.12),col='#ff7a2a',slot=4);m.box((-1.9,1.42,1.3),(1.35,.2,.24),col='#8a4632',layer=9)
for s in(-1,1):m.box((-1.9+s*.6,.8,1.3),(.18,1.1,.24),col='#8a4632',layer=9)
m.loft([(-3.0,2.2,-1.5,.52,.52),(-3.0,3.4,-1.5,.44,.44),(-3.0,5.4,-1.5,.34,.34),(-3.0,5.45,-1.5,.44,.44),(-3.0,5.65,-1.5,.44,.44)],col='#a45a44',layer=9,seg=12);m.meta['smoke']=[-3.0,5.8,-1.5]
for x in(.75,3.45):
    for z in(-2.2,.6):m.box((x,1.3,z),(.18,2.6,.18),col=W2,layer=1)
for z in(-2.2,.6):m.box((2.1,2.65,z),(3.0,.18,.18),col=W2,layer=1)
for y in(.55,1.15,1.75):
    m.box((2.1,y,-1.6),(2.6,.06,.7),col=W3,layer=1);ziegelstapel(m,2.1,y+.03,-1.6,9,2,3,.26)
o=m.xf;m.xf=(np.eye(3),np.array([2.1,0,-.8]));roof(m,2.9,2.9,2.74,1.0,.35,.3,'shingle');m.xf=o
m.box((2.0,.5,.35),(1.9,.1,.75),col=W1,layer=1)
for x in(1.2,2.8):m.box((x,.24,.35),(.12,.48,.6),col=W2,layer=1)
ziegelstapel(m,1.5,.55,.35,2,2,3);m.rock((2.4,.62,.35),(.3,.16,.24),sub=2,rough=.2,layer=15,col='#a07050')
ziegelstapel(m,.3,0,2.3,4,5,4);m.rock((2.5,.18,2.1),(1.0,.42,.6),sub=2,rough=.25,layer=15,col='#a5714f');m.rock((3.2,.12,1.7),(.5,.25,.4),sub=2,rough=.25,layer=15,col='#96633f')
woodstack(m,-3.4,2.1,4,1.2,.1,3);m.beam((2.0,.1,1.5),(2.5,1.5,2.0),.045,.045,col=W3);reg(m)
# ---------- Glashütte: Steinhaus mit glühendem Ofen und Scheibengestell
m=M('glassworks',w=7,d=5.4);stonebase(m,4.6,4.8,.3,16) if 0 else m.box((-1.0,.15,0),(4.7,.3,4.7),col=STONE,layer=4)
for s in(-1,1):m.box((-1.0,1.62,s*2.1),(4.3,2.7,.3),col='#b3a899',layer=4)
m.box((-3.0,1.62,0),(.3,2.7,4.0),col='#a89f90',layer=4)
for z in(-1.45,1.45):m.box((1.0,1.62,z),(.3,2.7,1.2),col='#a89f90',layer=4)
m.box((1.0,2.72,0),(.34,.4,2.0),col=W2,layer=1);window(m,-1.9,1.8,2.27,.8,.9,shut=False);door(m,-.3,2.22,.95,1.95,y=.28)
m.loft([(-.9,.3,-.5,1.05,1.05),(-.9,1.3,-.5,1.0,1.0),(-.9,1.75,-.5,.75,.75),(-.9,2.2,-.5,.4,.4)],col='#9a6a55',layer=9,seg=14)
m.box((.12,.95,-.5),(.2,.5,.55),col='#ff8a30',slot=4);chimney(m,-1.6,-1.2,2.0,5.6,.8);m.meta['smoke']=[-1.6,5.9,-1.2]
o=m.xf;m.xf=(np.eye(3),np.array([-1.0,0,0]));gables(m,4.2,4.2,2.95,1.8);roof(m,4.3,4.3,2.95,1.8,.45,.35,'slate' if 0 else 'shingle');m.xf=o
for x in(1.7,3.2):
    for z in(-1.7,-.5):m.box((x,.75,z),(.1,1.5,.1),col=W2,layer=1)
for y in(.25,1.45):m.box((2.45,y,-1.1),(1.6,.08,1.3),col=W2,layer=1)
for i in range(6):m.box((1.95+i*.2,.86,-1.1),(.03,1.0,1.0),(0,0,.09),col='#a8d4dc',layer=0,slot=3,bev=.004)
m.box((2.4,.85,1.0),(1.4,.1,.8),col=W1,layer=1)
for x in(1.85,2.95):
    for z in(.7,1.3):m.box((x,.42,z),(.1,.84,.1),col=W2,layer=1)
for i,(x,z,c) in enumerate(((2.0,.9,'#7fc0c8'),(2.3,1.15,'#a6cf9a'),(2.62,.9,'#d9b070'),(2.85,1.15,'#8fb4dc'))):m.loft([(x,.9,z,.1,.1),(x,1.05,z,.12,.12),(x,1.2,z,.05,.05),(x,1.34,z,.045,.045)],col=c,layer=0,seg=10)
m.rock((2.9,.12,2.1),(.7,.3,.5),sub=2,rough=.2,layer=12,col='#dcc896');props_barrel(m,1.6,2.1);reg(m)
# ---------- Tischlerei: Fachwerkhaus mit Verkaufstisch und Möbeln davor
def stuhl(m,x,z,y=0,f=0,c='#b98a56'):
    C,S=math.cos(f),math.sin(f);P=lambda u,h,v:(x+u*C+v*S,y+h,z-u*S+v*C)
    m.box(P(0,.45,0),(.42,.05,.42),(0,f,0),col=c,layer=1)
    for u in(-.17,.17):
        for v in(-.17,.17):m.box(P(u,.22,v),(.05,.45,.05),(0,f,0),col=c,layer=1)
        m.box(P(u,.72,-.18),(.05,.55,.05),(0,f,0),col=c,layer=1)
    for h in(.65,.86):m.box(P(0,h,-.18),(.36,.09,.03),(0,f,0),col=c,layer=1)
m=M('joinery',w=7.4,d=5.6);o=m.xf;stonebase(m,7.0,4.3,.4,22);timber(m,6.8,4.1,.4,2.45);door(m,-.3,2.05,.95,1.95,y=.28);canopy(m,-.3,2.6,2.05)
window(m,-2.3,1.8,2.05,.9,.9,flower=True);window(m,2.0,1.8,2.05,1.3,1.0,shut=False);window(m,3.4,1.8,0,.7,.8,face=math.pi/2)
gables(m,6.8,4.1,2.85,1.9);roof(m,6.9,4.2,2.85,1.9,.45,.4,'shingle');chimney(m,-2.2,-.9,3.0,5.5,.6);m.meta['smoke']=[-2.2,5.8,-.9]
m.box((2.2,.72,2.75),(1.3,.07,.7),col='#c79a62',layer=1)
for x in(1.65,2.75):
    for z in(2.5,3.0):m.box((x,.35,z),(.07,.7,.07),col='#b98a56',layer=1)
stuhl(m,1.2,2.8,f=1.4);stuhl(m,3.2,2.75,f=-1.4);stuhl(m,-1.9,2.75,f=.3,c='#8f5f3a');m.box((-2.9,.62,2.6),(.9,1.24,.45),col='#a8784a',layer=1);m.box((-2.9,.62,2.84),(.04,1.1,.02),col=W2,layer=1)
for s in(-1,1):m.box((-2.9+s*.08,.65,2.86),(.03,.1,.04),col='#c9b060')
sign(m,1.0,2.6,2.2,lambda sx:(m.box((sx*.03,.02,.42),(.05,.05,.26),col=W3),m.box((sx*.03,.14,.52),(.05,.24,.04),col=W3),[m.box((sx*.03,-.1,.42+a),(.05,.2,.04),col=W3) for a in(-.1,.1)]),0);reg(m)
# ---------- Leiter und Gerüst für die Baustellen
m=M('leiter',w=.5,d=.1);ladder(m,0,0,0,3.0);reg(m)
m=M('geruest',w=2,d=1)
for x in(-1,1):
    for z in(-.42,.42):m.cyl((x,0,z),(x,2.02,z),.05,.045,6,col=W3)
for z in(-.42,.42):m.beam((-1,1.88,z),(1,1.88,z),.07,.07,col=W1)
for x in(-1,1):m.beam((x,1.88,-.42),(x,1.88,.42),.07,.07,col=W1)
m.beam((-1,.15,.42),(1,1.8,.42),.05,.05,col=W3)
for i in range(3):m.box((0,1.95,-.29+i*.29),(2.05,.05,.26),col=W3,layer=1,jit=.1)
reg(m)
# ---------- Waren
m=M('balken1',w=.3,d=1.8);m.beam((0,.1,-.95),(0,.1,.95),.19,.19,col='#c1935c');reg(m)
m=M('ziegel1',w=.5,d=.4);ziegelstapel(m,0,0,0,2,3,3);reg(m)
m=M('lehm1',w=.5,d=.5);m.rock((0,.1,0),(.32,.2,.28),sub=2,rough=.2,layer=15,col='#a5714f');reg(m)
m=M('glas1',w=.7,d=.3)
for x in(-.32,.32):m.box((x,.28,0),(.06,.56,.26),col=W3,layer=1)
m.box((0,.04,0),(.7,.06,.26),col=W3,layer=1)
for i in range(3):m.box((0,.32,-.08+i*.08),(.58,.5,.018),col='#a8d4dc',layer=0,slot=3,bev=.004)
reg(m)
m=M('moebel1',w=.5,d=.5);stuhl(m,0,0);reg(m)
