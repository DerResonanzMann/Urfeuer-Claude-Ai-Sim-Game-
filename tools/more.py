from buildings import *
import buildings as B0
WH,RD,BL,YL,GR='#eceff0','#c9382e','#2f5fa8','#e8b52e','#8f949a'
def T(m,t):m.tier=t
def awning(m,x,y,z,w,d,c1,c2='#f2ead8',n=8):
    for i in range(n):m.box((x-w/2+(i+.5)*w/n,y,z+d/2),(w/n-.01,.05,d),(.3,0,0),col=c1 if i%2 else c2,bev=.01)
def tables(m,z0,xs=(-2.2,1.7),wood=True):
    T(m,3)
    for x in xs:
        z=z0+1.45;m.box((x,.74,z),(1.7,.06,.6),col=W3 if wood else WH,layer=1 if wood else 0)
        for s in(-1,1):m.box((x+s*.65,.37,z),(.08,.74,.4),col=W1 if wood else ST,layer=1 if wood else 0);m.box((x,.42,z+s*.52),(1.7,.05,.26),col=W3 if wood else '#b98a5a',layer=1);[m.box((x+a*.65,.2,z+s*.52),(.06,.4,.2),col=W1 if wood else ST,layer=0) for a in(-1,1)]
        m.cyl((x-.3,.77,z),(x-.3,.91,z),.05,seg=8,col='#c9a24a',layer=0);m.cyl((x+.35,.77,z+.1),(x+.35,.9,z+.1),.05,seg=8,col='#c9a24a',layer=0)
def flag(m,x,z,h,y=0):m.cyl((x,y,z),(x,y+h,z),.05,.035,6,col=W2);m.box((x+.5,y+h-.45,z),(.95,.62,.03),col='#ffffff',slot=5)
# ---------- Gasthaus und Café
m=M('inn',w=8,d=6);stonebase(m,7.4,5.0,.4,24);o=m.xf;timber(m,7.2,4.8,.4,2.5);m.box((0,3.0,0),(7.5,.2,5.1),col=W1,layer=1);timber(m,7.3,4.9,3.1,2.1);door(m,0,2.42,1.15,2.05,y=.3)
for x in(-2.6,2.6):window(m,x,1.75,2.42,.95,.95,flower=True)
for x in(-2.6,-.9,.9,2.6):window(m,x,4.15,2.48,.65,.85,flower=x in(-.9,.9))
for s in(-1,1):window(m,s*3.62,1.8,0,.7,.8,face=s*math.pi/2);window(m,s*3.68,4.15,0,.7,.8,face=s*math.pi/2)
for x in(-2,0,2):window(m,x,4.1,-2.47,.6,.8,face=math.pi)
gables(m,7.3,4.9,5.2,2.3);chimney(m,-2.2,-1.2,.4,8.6,.65);roof(m,7.3,4.9,5.2,2.3,.5,.4,'shingle');m.meta['smoke']=[-2.2,8.95,-1.2]
doorlamp(m,.95,2.0,2.45);doorlamp(m,-.95,2.0,2.45)
def mug(s):m.cyl((s*.03,-.12,.42),(s*.05,-.12,.42),.1,seg=9,col='#c9a24a',layer=0)
sign(m,1.55,2.9,2.45,mug);tables(m,3.0);props_barrel(m,-3.6,3.1);props_barrel(m,3.5,3.2);props_barrel(m,3.0,3.45,0,.8);reg(m)
m,y=block('cafe',8,5,2,'#e9ddc8',cols=4,fh=2.9,bal=False,shop=True);T(m,3);awning(m,-2.0,2.75,2.5,3.6,1.3,'#7f4a3a');awning(m,3.0,2.75,2.5,1.8,1.3,'#7f4a3a',n=4);tables(m,3.0,wood=False)
m.box((-1.5,3.35,2.62),(3.0,.6,.1),col='#5a3a2c');m.box((-1.5,3.35,2.69),(2.2,.22,.04),col='#ffe2b0',slot=4)
for x in(-3.7,3.7):m.box((x,.3,3.2),(.45,.6,.45),col='#7d766d',layer=5);m.rock((x,.9,3.2),(.34,.42,.34),sub=2,layer=13,col='#5f8a3e')
reg(m,rays=14)
# ---------- Kaserne
m=M('barracks',w=9.6,d=6.2);stonebase(m,9.0,5.2,.45,30)
for s in(-1,1):m.box((0,1.85,s*2.4),(8.6,2.8,.35),col='#a89f90',layer=9);m.box((s*4.15,1.85,0),(.35,2.8,4.5),col='#a29888',layer=9)
wallstones(m,8.6,5.0,.45,2.7,30);door(m,0,2.58,1.4,2.2,y=.32)
for x in(-3.2,-1.8,1.8,3.2):window(m,x,2.0,2.58,.42,.85,shut=False)
for x in(-2.6,0,2.6):window(m,x,2.0,-2.58,.42,.8,face=math.pi,shut=False)
m.box((0,3.3,0),(8.9,.18,5.2),col=W1,layer=1);gables(m,8.6,4.9,3.35,2.1);roof(m,8.6,4.9,3.35,2.1,.5,.45,'shingle');T(m,3)
for s in(-1,1):flag(m,s*4.55,2.9,5.2);m.cyl((s*1.05,1.45,2.58),(s*1.05,1.45,2.66),.34,seg=14,col='#8a6240',layer=1,cap=1,capcol='#a34a3a');m.beam((s*1.05-.3,1.0,2.7),(s*1.05+.3,1.95,2.68),.04,col='#c9ced6',layer=0);m.beam((s*1.05+.3,1.0,2.7),(s*1.05-.3,1.95,2.68),.04,col='#c9ced6',layer=0)
for i in range(6):m.cyl((-3.6+i*.28,.05,2.95),(-3.6+i*.28,2.2,2.72),.022,seg=5,col=W3,layer=0,cap=None);m.cyl((-3.6+i*.28,2.2,2.72),(-3.6+i*.28,2.5,2.7),.045,.004,5,col='#aab0b8',layer=0,cap=None)
m.box((-2.9,1.2,2.82),(1.8,.08,.1),col=W1,layer=1);m.chim=1;reg(m)
m,y=block('barracks2',9,5.4,2,'#a9ad93',cols=5,bal=False,top='x');T(m,2)
for s in(-1,1):m.box((0,y+.2,s*2.7),(9.16,.4,.16),col='#8c907a',layer=5);m.box((s*4.5,y+.2,0),(.16,.4,5.5),col='#8c907a',layer=5)
T(m,3);m.cyl((3.2,y,-1.5),(3.2,y+4,-1.5),.04,seg=6,col=ST,layer=0);m.box((3.2,y+3.2,-1.5),(1.0,.03,.03),col=ST);m.box((3.2,y+2.6,-1.5),(1.4,.03,.03),col=ST);flag(m,-4.6,3.0,5.6)
for r in range(3):
    for i in range(6-r%2):
        for s in(-1,1):m.rock((s*(2.0+i*.42+.2*(r%2)),.14+r*.22,3.15),(.24,.13,.16),sub=1,layer=7,col='#b5a27a')
reg(m,rays=14)
# ---------- Wachtürme, Plattform auf 5.2 m
m=M('wtower',w=3.2,d=3.2);H=5.2
for a in(-1,1):
    for b in(-1,1):m.rock((a*1.3,.1,b*1.3),(.3,.2,.3),sub=1,col=STONE);m.beam((a*1.3,0,b*1.3),(a*1.1,H,b*1.1),.2,col=W2);m.beam((a*1.1,H,b*1.1),(a*1.1,H+2.3,b*1.1),.15,col=W2)
for y in(1.6,3.4):
    for s in(-1,1):m.box((0,y,s*(1.3-y*.04)),(2.5,.13,.13),col=W1,layer=1);m.box((s*(1.3-y*.04),y,0),(.13,.13,2.5),col=W1,layer=1)
for s in(-1,1):m.beam((-1.2,1.65,s*1.22),(1.15,3.35,s*1.16),.09,col=W1);m.beam((s*1.22,1.65,1.2),(s*1.16,3.35,-1.15),.09,col=W1)
m.box((0,H-.12,0),(2.9,.16,2.9),col=W3,layer=1)
for s in(-1,1):
    for i in range(6):m.box((-1.15+i*.46,H+.45,s*1.36),(.42,.9,.08),col='#8a6847',layer=1,jit=.12);m.box((s*1.36,H+.45,-1.15+i*.46),(.08,.9,.42),col='#8a6847',layer=1,jit=.12)
roof(m,2.3,2.5,H+2.3,1.2,.4,.35,'shingle');T(m,3)
for s in(-1,1):m.beam((.75+s*.26,0,1.75),(.75+s*.2,H+.2,1.45),.06,col=W1)
for i in range(13):m.box((.75,.35+i*.38,1.73-i*.022),(.48,.05,.06),col=W1,layer=1)
flag(m,-1.1,-1.1,2.6,H+1.6);reg(m)
m=M('wtower2',w=3.2,d=3.2);m.box((0,.15,0),(3.0,.3,3.0),col='#b5b2aa',layer=5)
for a in(-1,1):
    for b in(-1,1):m.beam((a*1.2,.2,b*1.2),(a*1.0,H,b*1.0),.14,col=ST,layer=0);m.beam((a*1.15,H,b*1.15),(a*1.15,H+2.2,b*1.15),.08,col=ST,layer=0)
for k in range(3):
    for s in(-1,1):y=.4+k*1.6;m.beam((-1.15,y,s*1.15),(1.1,y+1.5,s*1.1),.06,col=ST,layer=0);m.beam((s*1.15,y,-1.15),(s*1.1,y+1.5,1.1),.06,col=ST,layer=0)
m.box((0,H-.1,0),(2.7,.14,2.7),col=GR,layer=0)
for s in(-1,1):m.box((0,H+.5,s*1.25),(2.5,.85,.07),col='#7f8771');m.box((s*1.25,H+.5,0),(.07,.85,2.5),col='#7f8771')
m.box((0,H+2.25,0),(3.1,.14,3.1),col='#6f7566');T(m,3);m.box((0,H+2.5,1.1),(.5,.35,.4),col='#33373b');m.box((0,H+2.5,1.32),(.42,.27,.04),col='#fff3cf',slot=4)
for s in(-1,1):m.beam((s*.24,0,1.5),(s*.24,H,1.36),.05,col=ST,layer=0)
for i in range(13):m.box((0,.35+i*.38,1.5-i*.011),(.46,.04,.05),col=ST)
reg(m)
# ---------- Betriebe
def hall(name,w,d,h,col,rib='#9aa1a9',doors=2):
    m=M(name,w=w,d=d);T(m,0);m.box((0,.1,0),(w,.2,d),col='#a9a69e',layer=5);T(m,1);hd=d*.62;z0=-d*.16
    m.box((0,h/2+.15,z0),(w*.94,h,hd),col=col,layer=0,slot=0);n=int(w/.55)
    for i in range(n):
        x=-w*.47+w*.94*(i+.5)/n
        for s in(-1,1):m.box((x,h/2+.15,z0+s*(hd/2+.02)),(.08,h-.1,.05),col=rib)
    T(m,2);m.box((0,h+.55,z0),(w*.98,.12,hd*.55),(0,0,0),col=GR);[m.box((0,h+.36,z0+s*hd*.39),(w*.98,.1,hd*.36),(s*.28,0,0),col=GR) for s in(-1,1)];T(m,3);return m,z0+hd/2
m,f=hall('lumberyard',11,7.4,3.4,'#7f8f6a')
m.box((-2.2,1.6,f+.05),(3.2,2.9,.1),col='#4c525a');[m.box((-2.2,.5+i*.5,f+.12),(3.1,.05,.04),col='#6b737c') for i in range(6)];door(m,2.2,f+.02,.95,2.0,y=.15);mwin(m,3.9,1.9,f+.04,1.3,1.0);m.box((1.2,3.0,f+.12),(4.6,.6,.1),col='#3f5a33');m.box((1.2,3.0,f+.19),(3.4,.2,.03),col='#ffe9c0',slot=4)
for j in range(4):
    for i in range(6-j):m.cyl((-4.9,.32+j*.36,1.9+(i+.5*j)*.42-.6),(-1.2,.32+j*.36,1.9+(i+.5*j)*.42-.6),.2,seg=8,col='#6b4a30')
for i in range(4):m.box((3.4,.32+i*.16,2.6),(2.6,.12,1.1),col='#d2aa70',layer=1)
reg(m)
m,f=hall('quarryhq',11,7.4,3.8,'#a89c88','#8f8573')
m.box((-2.6,1.8,f+.05),(3.0,3.2,.1),col='#4c525a');door(m,.6,f+.02,.95,2.0,y=.15);m.box((1.2,3.3,f+.12),(4.4,.6,.1),col='#7a4a2c');m.box((1.2,3.3,f+.19),(3.2,.2,.03),col='#ffe9c0',slot=4)
for x in(3.2,4.7):m.cyl((x,1.3,2.0),(x,5.0,2.0),.66,seg=14,col='#c3c7ca',layer=0,cap=0,capcol='#c3c7ca');m.cyl((x,.45,2.0),(x,1.3,2.0),.12,.66,14,col='#aeb3b7',layer=0);[m.beam((x+a*.5,.15,2.0+b*.5),(x+a*.55,1.5,2.0+b*.55),.07,col=ST,layer=0) for a in(-1,1) for b in(-1,1)]
m.beam((-4.4,.4,2.9),(3.0,5.2,2.2),.5,.14,col='#3a3d40',layer=0);[m.beam((x,.1,2.7),(x,.4+(x+4.4)*.62,2.7),.08,col=ST,layer=0) for x in(-2,0.6)]
for k in range(14):m.rock((-4.3+R.uniform(-.8,.8),.25+R.random()*.35,2.6+R.uniform(-.6,.6)),(.34,.26,.32),sub=1,col=R.choice(['#9d978c','#8a857b','#b1aa9d']))
reg(m)
m,f=hall('agrar',11.6,7.6,3.6,'#a94a38','#8f3c2d')
m.box((-2.4,1.75,f+.05),(3.2,3.1,.1),col='#f0ece0');m.box((-2.4,1.75,f+.12),(.1,3.0,.05),col='#a94a38');[m.beam((-2.4+a*1.5,.3,f+.13),(-2.4,3.2,f+.13),.09,.05,col='#a94a38',layer=0) for a in(-1,1)];door(m,1.8,f+.02,.95,2.0,y=.15);mwin(m,3.5,1.9,f+.04,1.2,1.0)
m.cyl((4.6,.2,2.3),(4.6,6.2,2.3),1.0,seg=18,col='#c8ccce',layer=0,cap=None);m.loft([(4.6,6.2,2.3,1.05,1.05),(4.6,6.7,2.3,.75,.75),(4.6,6.95,2.3,.05,.05)],col='#9ba1a5',seg=18);[m.cyl((4.6,1+i*1.2,2.3),(4.6,1.06+i*1.2,2.3),1.03,seg=18,col='#aab0b3',layer=0,cap=None) for i in range(5)]
for i in range(5):m.cyl((-5.0+i*1.02,.5,3.1),(-4.1+i*1.02,.5,3.1),.46,seg=14,col='#d4b25c',layer=3,cap=3,capcol='#e0c270')
reg(m)
m=M('waterworks',w=8.6,d=6.4);T(m,0);m.box((0,.1,0),(8.6,.2,6.4),col='#a9a69e',layer=5);T(m,1);m.box((-2.3,1.6,-.6),(3.4,2.9,3.6),col='#d8d4ca',layer=5,slot=1);T(m,2);m.box((-2.3,3.1,-.6),(3.7,.18,3.9),col=GR,layer=5);T(m,3);door(m,-2.3,1.22,.95,2.0,y=.15);mwin(m,-3.5,1.8,1.22,.7,.9);m.box((-2.3,2.75,1.3),(2.6,.4,.08),col=BL)
for x,z in((1.4,-1.2),(3.1,.9)):
    T(m,1);m.cyl((x,.2,z),(x,2.6,z),1.25,seg=22,col='#b9c4ca',layer=5,cap=None);m.cyl((x,2.45,z),(x,2.5,z),1.2,seg=22,col='#3f7f96',layer=0,cap=0,capcol='#3f7f96');T(m,3);m.cyl((x,2.55,z),(x,2.68,z),1.32,seg=22,col='#8f9aa0',layer=0,cap=None);m.box((x,2.75,z),(2.5,.06,.4),col=ST)
m.cyl((-.6,.55,1.6),(3.1,.55,2.4),.16,seg=9,col='#3f7fb0',layer=0);m.cyl((-.6,.55,1.6),(-.6,.55,-.6),.16,seg=9,col='#3f7fb0',layer=0);m.cyl((.8,.55,1.9),(.8,1.0,1.9),.05,seg=6,col=RD,layer=0);m.cyl((.8,1.0,1.9),(.8,1.05,1.9),.2,seg=10,col=RD,layer=0);reg(m)
# ---------- Blaulicht
def pad(m,x,y,z,r=2.9):
    m.cyl((x,y,z),(x,y+.16,z),r,seg=26,col='#5b6066',layer=0,cap=0,capcol='#5b6066')
    for i in range(26):a=i/26*6.283;m.box((x+math.cos(a)*(r-.3),y+.17,z+math.sin(a)*(r-.3)),(.6,.02,.14),(0,-a-math.pi/2,0),col=WH,bev=.002)
    for s in(-1,1):m.box((x+s*.6,y+.17,z),(.26,.02,1.9),col=WH,bev=.002)
    m.box((x,y+.17,z),(1.1,.02,.26),col=WH,bev=.002)
def para(m,w,d,y,c='#c6c2b8'):
    for s in(-1,1):m.box((0,y+.12,s*d/2),(w+.16,.26,.16),col=c,layer=5);m.box((s*w/2,y+.12,0),(.16,.26,d),col=c,layer=5)
MODELS[:]=[q for q in MODELS if q.name!='clinic']
m,y=block('clinic',11,7,3,'#f0eee8',cols=5,bal=False,acc='#c4473c',top='x');T(m,2);para(m,11,7,y);T(m,3);pad(m,0,y+.02,0,3.0);m.box((-4.2,y-.9,3.62),(.4,1.5,.14),col=RD);m.box((-4.2,y-.9,3.62),(1.5,.4,.14),col=RD);m.box((2.6,2.95,3.62),(4.2,.55,.12),col=RD);m.box((2.6,2.95,3.7),(3.2,.2,.03),col='#ffffff',slot=4);HPk=y+.2;reg(m,rays=12)
m,y=block('police',10,6.4,2,'#e8eaec',cols=5,fh=2.7,bal=False,top='x');T(m,2);para(m,10,6.4,y,BL);T(m,3);pad(m,3.0-.4,y+.02,-.4,2.6);m.box((0,2.95,3.24),(10.1,.34,.08),col=BL);m.box((0,2.95,3.3),(3.0,.22,.04),col='#ffffff',slot=4);m.cyl((-3.6,y,-1.6),(-3.6,y+3.6,-1.6),.04,seg=6,col=ST,layer=0)
for s in(-1,1):m.box((s*1.3,2.3,3.35),(.22,.3,.2),col='#3f7fff',slot=4)
HPp=y+.2;reg(m,rays=12)
m=M('firestation',w=11.4,d=7.6);T(m,0);m.box((0,.1,0),(11.2,.2,7.4),col='#b5b2aa',layer=5);T(m,1);m.box((1.2,2.35,-.4),(8.4,4.3,5.6),col='#a33a30',layer=9);m.box((-4.4,3.9,-.6),(2.3,7.4,2.6),col='#a33a30',layer=9);T(m,2);m.box((1.2,4.6,-.4),(8.7,.22,5.9),col='#d8d4ca',layer=5);m.box((-4.4,7.7,-.6),(2.6,.2,2.9),col='#d8d4ca',layer=5);T(m,3)
for i in range(3):
    x=-1.7+i*2.55;m.box((x,1.75,2.42),(2.2,3.0,.1),col=WH);[m.box((x,.6+k*.55,2.48),(2.1,.04,.03),col='#b9bec2') for k in range(6)];[m.quad([(x-.8+a*.55,2.0,2.485),(x-.35+a*.55,2.0,2.485),(x-.35+a*.55,2.45,2.485),(x-.8+a*.55,2.45,2.485)],GL,slot=3) for a in range(3)]
m.box((1.2,3.75,2.45),(8.0,.6,.08),col=WH);m.box((1.2,3.75,2.52),(3.6,.26,.03),col='#ff8a5a',slot=4);door(m,-4.4,.72,.95,2.0,y=.15)
for y in(3.4,5.4):mwin(m,-4.4,y,.72,1.0,1.2)
m.box((4.9,3.2,2.5),(.24,.3,.22),col='#3f7fff',slot=4);reg(m)
m=M('busstop',w=3,d=1.5);m.box((0,.06,0),(3,.12,1.5),col='#b5b2aa',layer=5)
for s in(-1,1):m.box((s*1.3,1.25,-.5),(.08,2.3,.08),col=ST);m.box((s*1.3,1.25,.35),(.06,2.3,.06),col=ST);m.quad([(s*1.3,.4,-.5),(s*1.3,.4,.3),(s*1.3,2.1,.3),(s*1.3,2.1,-.5)],'#9fc0cc',two=True)
m.quad([(-1.25,.4,-.5),(1.25,.4,-.5),(1.25,2.1,-.5),(-1.25,2.1,-.5)],'#9fc0cc',two=True);m.box((0,2.42,-.05),(3.0,.1,1.4),col='#4f6f6a');m.box((-.2,.5,-.28),(1.9,.07,.36),col='#b98a5a',layer=1);[m.box((-.2+s*.8,.28,-.28),(.07,.4,.3),col=ST) for s in(-1,1)]
m.cyl((1.75,0,.55),(1.75,2.9,.55),.045,seg=7,col=ST,layer=0);m.cyl((1.75,2.95,.52),(1.75,2.95,.58),.32,seg=18,col='#2f8f4a',layer=0,cap=0,capcol=YL);m.box((1.67,2.95,.6),(.05,.3,.02),col='#2f8f4a');m.box((1.83,2.95,.6),(.05,.3,.02),col='#2f8f4a');m.box((1.75,2.95,.6),(.16,.05,.02),col='#2f8f4a');reg(m)
m=M('signal',w=.3,d=.3);m.cyl((0,0,0),(0,3.3,0),.055,.045,7,col='#3f454b',layer=0);m.box((0,3.0,.08),(.34,.95,.2),col='#24282c');[m.cyl((0,3.3-i*.3,.18),(0,3.3-i*.3,.24),.11,seg=10,col='#15181a',layer=0,cap=0,capcol='#15181a') for i in range(3)];m.box((.0,1.9,.08),(.22,.46,.14),col='#24282c');reg(m)
m=M('siglamp',w=.2,d=.2);m.cyl((0,0,0),(0,0,.03),.1,seg=12,col='#ffffff',layer=0,slot=5,cap=0,capcol='#ffffff');m.fin(ground=False,ao=0);MODELS.append(m)
# ---------- Flugplatz: Bahn 80 x 9 m
m=M('airport',w=86,d=24);T(m,0)
for i in range(16):m.box((-37.5+i*5,.03,-5.2),(5,.14,9.4),col='#4a4d52',layer=5,bev=.002,jit=.02)
for i in range(9):m.box((-32+i*8,.105,-5.2),(3.6,.02,.3),col=WH,bev=.002)
for s in(-1,1):
    m.box((0,.105,-5.2+s*4.4),(79,.02,.18),col=WH,bev=.002);[m.box((s*37,.105,-8.6+k*1.13),(3.4,.02,.5),col=WH,bev=.002) for k in range(7)]
for i in range(16):m.box((-37.5+i*5,.02,2.8),(5,.12,3.4),col='#55585d',layer=5,bev=.002,jit=.02);m.box((-37.5+i*5,.09,2.8),(3.0,.02,.14),col=YL,bev=.002)
for s in(-1,1):m.box((s*33,.02,0),(6,.12,3),col='#55585d',layer=5,bev=.002)
m.box((3,.03,6.0),(30,.14,4.0),col='#7b7e82',layer=5,bev=.002);T(m,1);m.box((3,2.2,10.0),(20,4.2,3.6),col='#dfe3e6',layer=5);T(m,2);m.box((3,4.45,9.8),(21,.24,4.6),col=GR);T(m,3)
for i in range(9):mwin(m,-5+i*2,2.3,8.18,1.7,2.6,face=math.pi);mwin(m,-5+i*2,2.5,11.82,1.6,2.0) if i!=4 else None
door(m,3,11.82,1.3,2.2,y=.1);T(m,1);m.cyl((-12,0,9.6),(-12,8.6,9.6),1.2,1.0,14,col='#dfe3e6',layer=5);m.cyl((-12,8.6,9.6),(-12,9.0,9.6),1.2,1.9,14,col=GR,layer=0);m.cyl((-12,9.0,9.6),(-12,10.6,9.6),1.75,2.0,14,col='#2f4a58',layer=0,cap=None);m.cyl((-12,10.6,9.6),(-12,10.9,9.6),2.2,seg=14,col=GR,layer=0,cap=0,capcol=GR);T(m,3);m.cyl((-12,10.9,9.6),(-12,13.4,9.6),.05,seg=6,col=RD,layer=0)
T(m,1);m.box((21,2.6,9.6),(9,5,4.4),col='#9fb0ba');T(m,2);m.box((21,5.3,9.6),(9.4,.3,4.8),col='#6f7c84');T(m,3);m.box((21,2.2,7.36),(7.6,4.0,.1),col='#6b737c');[m.box((21,.6+k*.6,7.29),(7.5,.05,.04),col='#8b949c') for k in range(7)]
m.cyl((-24,0,8),(-24,4.4,8),.05,seg=6,col=WH,layer=0);[m.cyl((-24+k*.45,4.25,8),(-23.55+k*.45,4.22,8),.26-k*.04,.22-k*.04,9,col=RD if k%2==0 else WH,layer=0,cap=None) for k in range(4)]
for i in range(17):
    for s in(-1,1):m.box((-40+i*5,.14,-5.2+s*4.9),(.14,.18,.14),col='#fff0c8',slot=4,bev=.01)
reg(m,rays=6)
# ---------- Fahrzeuge, Front nach +z
def wheels(m,xs,zs,r,w=.24):
    for s in(-1,1):
        for z in zs:m.cyl((s*xs,r,z),(s*(xs+w),r,z),r,seg=14,col='#26282b',layer=0,cap=0,capcol='#9aa1a9')
def glass(m,c,d,r=(0,0,0)):m.box(c,d,r,col='#25303a',bev=.03)
def lamps_(m,x,y,zf,zb):
    for s in(-1,1):m.box((s*x,y,zf),(.24,.14,.06),col='#fff3cf',slot=4);m.box((s*x,y,zb),(.2,.12,.05),col='#d2382c')
def bluel(m,y,z,w=.5):
    m.box((0,y,z),(w*2.2,.08,.26),col='#33373b')
    for s in(-1,1):m.box((s*w*.62,y+.1,z),(w*.8,.14,.22),col='#2f6fff',slot=4)
def cab(m,z,w,h,c,sl=0,y=.55):m.box((0,y+h/2,z),(w,h,1.7),col=c,slot=sl,bev=.12);glass(m,(0,y+h*.7,z+.84),(w*.86,h*.38,.06),(-.1,0,0));[glass(m,(s*(w/2+.005),y+h*.7,z+.1),(.04,h*.36,1.0)) for s in(-1,1)]
m=M('truck',w=2.1,d=5.6);wheels(m,.78,(1.75,-1.0,-1.95),.42);m.box((0,.62,-.2),(1.3,.2,5.0),col='#33373b');cab(m,1.85,2.0,1.75,'#ffffff',5,.62);lamps_(m,.72,.85,2.72,-2.72);m.box((0,.85,-.95),(2.0,.12,3.5),col='#7a5a3c',layer=1)
for s in(-1,1):m.box((s*.98,1.15,-.95),(.07,.5,3.5),col='#8b949c')
m.box((0,1.3,.78),(2.0,.9,.08),col='#8b949c');m.box((0,1.15,-2.68),(2.0,.5,.07),col='#8b949c');reg(m,ground=False)
m=M('tractor',w=1.9,d=3.4)
for s in(-1,1):m.cyl((s*.62,.72,-.85),(s*.98,.72,-.85),.72,seg=18,col='#26282b',layer=0,cap=0,capcol=YL);m.cyl((s*.6,.4,1.1),(s*.84,.4,1.1),.4,seg=14,col='#26282b',layer=0,cap=0,capcol=YL)
m.box((0,.95,.75),(.8,.7,1.7),col='#3f8a42',bev=.1);m.box((0,.95,1.62),(.7,.55,.05),col='#2c3036');m.box((0,.85,-.6),(1.0,.5,1.2),col='#3f8a42');m.box((0,1.35,-.75),(.55,.14,.5),col='#2c3036');glass(m,(0,1.75,.02),(1.05,1.0,.04))
for a in(-1,1):
    for z in(.0,-1.25):m.beam((a*.55,1.1,z),(a*.52,2.35,z),.06,col='#2c3036',layer=0)
m.box((0,2.4,-.62),(1.3,.1,1.6),col='#3f8a42');m.cyl((.3,1.3,1.1),(.3,2.0,1.1),.045,seg=7,col='#33373b',layer=0);m.box((0,.5,-1.75),(1.7,.12,.3),col='#8b949c');[m.beam((-.7+i*.35,.5,-1.75),(-.7+i*.35,.05,-1.95),.05,col='#8b949c',layer=0) for i in range(5)];reg(m,ground=False)
def pcar(name,c,stripe,h=0,sl=0):
    m=M(name,w=1.8,d=4.1);wheels(m,.68,(1.25,-1.25),.33,.2);m.box((0,.66,0),(1.76,.5,4.0),col=c,slot=sl,bev=.14);m.box((0,1.12+h/2,-.35),(1.6,.55+h,2.0 if not h else 2.9),col=c,slot=sl,bev=.16);glass(m,(0,1.15+h*.6,.66 if not h else 1.12),(1.4,.42+h*.2,.06),(-.5,0,0));[glass(m,(s*.8,1.16+h*.6,-.3),(.04,.34+h*.1,1.6)) for s in(-1,1)];glass(m,(0,1.15+h*.6,-1.36 if not h else -1.82),(1.3,.36,.06),(.25 if not h else 0,0,0));[m.box((s*.885,.7,0),(.02,.2,3.7),col=stripe,bev=.005) for s in(-1,1) if stripe];lamps_(m,.6,.72,2.0,-2.0);(bluel(m,1.44+h,-.3) if stripe else None);return m
MODELS[:]=[q for q in MODELS if q.name!='car']
m=pcar('car','#ffffff',None,0,5);m.box((0,.42,2.0),(1.6,.16,.08),col='#33373b');m.box((0,.42,-2.0),(1.6,.16,.08),col='#33373b');m.box((0,.66,2.0),(.7,.16,.05),col='#25303a');[m.box((s*.93,1.02,.55),(.14,.1,.12),col='#25303a') for s in(-1,1)];reg(m,ground=False)
m=pcar('policecar',WH,BL);m.box((0,.93,1.35),(1.0,.02,.5),col=BL,bev=.005);reg(m,ground=False)
m=pcar('ambulance',WH,RD,.75);[m.box((s*.815,1.5,-.95),(.03,.5,.16),col=RD) for s in(-1,1)];[m.box((s*.815,1.5,-.95),(.03,.16,.5),col=RD) for s in(-1,1)];reg(m,ground=False)
m=M('firetruck',w=2.2,d=6.2);wheels(m,.82,(2.0,-1.4),.46);m.box((0,.65,-.2),(1.5,.25,5.6),col='#33373b');cab(m,2.1,2.12,1.8,RD,0,.65);m.box((0,1.55,-.95),(2.12,1.7,4.0),col=RD,bev=.08);[m.box((s*1.07,1.45,-1.4+k*1.15),(.03,1.1,1.0),col='#b9bec2') for s in(-1,1) for k in(-1,0,1)];[m.box((s*1.08,.85,-.4),(.02,.18,5.0),col=WH) for s in(-1,1)]
for s in(-1,1):m.beam((s*.32,2.62,1.3),(s*.32,2.62,-3.0),.08,col='#c3c7ca',layer=0)
for i in range(11):m.box((0,2.62,1.1-i*.4),(.62,.05,.05),col='#c3c7ca')
lamps_(m,.78,.9,2.98,-3.0);bluel(m,2.52,2.2,.7);reg(m,ground=False)
m=M('bus',w=2.4,d=8.4);wheels(m,.92,(2.7,-2.5),.45);m.box((0,1.55,0),(2.35,2.3,8.3),col=YL,bev=.18);m.box((0,.75,0),(2.38,.35,8.0),col='#2f8f4a',bev=.05)
for s in(-1,1):[glass(m,(s*1.18,1.95,-3.3+k*1.28),(.04,.85,1.1)) for k in range(6)];m.box((s*1.185,1.4,3.35 if s<0 else 9e-3),(.03,1.7,.9 if s<0 else .02),col='#25303a')
glass(m,(0,1.9,4.14),(2.0,1.2,.06));glass(m,(0,2.05,-4.14),(1.9,.8,.06));m.box((0,2.68,4.16),(1.3,.22,.05),col='#ffb03a',slot=4);lamps_(m,.9,.85,4.16,-4.16);m.box((0,2.8,-.8),(1.5,.2,2.4),col='#d9dcde');reg(m,ground=False)
def heli(name,c,c2):
    m=M(name,w=2,d=8);m.loft([(0,1.35,2.3,.1,.1),(0,1.35,2.1,.5,.45),(0,1.5,1.3,.9,.85),(0,1.6,.2,.98,.95),(0,1.75,-.9,.75,.75),(0,1.95,-1.6,.28,.3),(0,2.15,-4.2,.13,.15),(0,2.2,-4.5,.04,.05)],col=c,seg=16,ax='z',pw=.9);m.loft([(0,1.55,2.12,.25,.2),(0,1.75,1.7,.7,.5),(0,1.95,1.0,.82,.5),(0,2.1,.5,.6,.35)],col='#25303a',seg=14,ax='z')
    for s in(-1,1):m.cyl((s*.85,.12,1.6),(s*.85,.12,-1.4),.06,seg=7,col='#33373b',layer=0);[m.beam((s*.85,.12,z),(s*.5,.95,z),.06,col='#33373b',layer=0) for z in(.9,-.7)];m.box((s*.99,1.4,-.1),(.02,.25,1.6),col=c2)
    m.box((0,2.75,-4.3),(.09,1.2,.6),(.3,0,0),col=c2);m.box((0,2.2,-3.9),(1.3,.06,.4),col=c2);m.box((0,2.55,-.1),(.7,.35,1.4),col=c,bev=.1);m.cyl((0,2.6,0),(0,3.0,0),.09,seg=8,col='#33373b',layer=0);m.box((0,.85,1.9),(.2,.12,.12),col='#fff3cf',slot=4);reg(m,ground=False)
heli('heli',WH,RD);heli('heli2',BL,WH)
m=M('rotor',w=1,d=1);m.cyl((0,-.05,0),(0,.1,0),.16,seg=8,col='#33373b',layer=0)
for k in range(4):m.xf=(rot(0,k*math.pi/2,0),np.zeros(3));m.box((0,.05,1.95),(.24,.03,3.6),col='#2c3036',bev=.005)
m.xf=None;m.fin(ground=False,ao=0);MODELS.append(m)
m=M('plane',w=13,d=13);m.loft([(0,1.75,6.3,.05,.05),(0,1.75,6.0,.4,.38),(0,1.85,5.0,.8,.8),(0,1.95,3.5,.95,.98),(0,1.95,-2.0,.95,.98),(0,2.2,-4.6,.5,.6),(0,2.45,-6.2,.12,.18)],col=WH,seg=18,ax='z');m.box((0,2.25,5.05),(1.0,.3,.5),(-.4,0,0),col='#25303a',bev=.06)
for s in(-1,1):
    m.box((s*.945,2.15,.7),(.03,.28,6.6),col='#ffffff',slot=5);[m.box((s*.96,2.2,3.2-k*.75),(.03,.24,.28),col='#25303a',bev=.01) for k in range(8)]
    P=[(s*.6,1.55,1.6),(s*.6,1.55,-.9),(s*6.4,1.95,-1.4),(s*6.4,1.95,-.4)];m.quad(P if s>0 else P[::-1],'#dfe3e6',two=True);m.quad([(p[0],p[1]-.14,p[2]) for p in(P[::-1] if s>0 else P)],'#cfd4d8',two=True);m.beam((s*.6,1.48,1.6),(s*6.4,1.88,-.4),.13,col='#cfd4d8',layer=0)
    m.loft([(s*2.6,1.3,1.9,.3,.3),(s*2.6,1.3,1.5,.42,.42),(s*2.6,1.35,-.1,.36,.36),(s*2.6,1.35,-.5,.18,.18)],col='#b9bec2',seg=14,ax='z');m.box((s*1.35,2.65,-5.6),(2.5,.08,1.0),(0,s*.2,0),col='#dfe3e6');m.cyl((s*1.3,.35,-.6),(s*1.5,.35,-.6),.35,seg=12,col='#26282b',layer=0);m.beam((s*1.4,.35,-.6),(s*1.2,1.5,-.4),.12,col=ST,layer=0)
m.box((0,3.75,-5.6),(.12,2.4,1.5),(.35,0,0),col='#ffffff',slot=5);m.cyl((-.09,.28,4.4),(.09,.28,4.4),.28,seg=12,col='#26282b',layer=0);m.beam((0,.28,4.4),(0,1.2,4.3),.1,col=ST,layer=0);reg(m,ground=False)
# ---------- Türblätter: Scharnier links, zum Öffnen drehbar
m=M('leaf0',w=1,d=.1);W_,H_=.95,1.95
for i in range(4):m.box((W_/8+i*W_/4,H_/2,0),(W_/4-.01,H_,.07),col=W2,layer=1,jit=.12)
for y in(.25,.75):m.box((W_/2,H_*y,.05),(W_*.9,.12,.04),col=W2,layer=1);m.box((W_/2,H_*y,-.05),(W_*.9,.12,.04),col=W2,layer=1)

if FEIN:
    for y in(.25,.75):
        for z_ in(-1,1):
            m.box((W_*.40,H_*y,z_*.076),(W_*.74,.05,.010),col='#2a2c2f',bev=.004)
            for i in range(6):m.rock((.10+i*.125,H_*y,z_*.084),(.014,.014,.010),sub=0,rough=0,col='#1d1f21',layer=0,nr=1)
    for i in range(1,4):m.box((i*W_/4,H_/2,0),(.008,H_-.02,.064),col='#1d130c',bev=.001)
    for z_ in(-1,1):
        m.box((W_*.86,H_*.5,z_*.045),(.09,.20,.014),col='#2a2c2f',bev=.006);p_=[(W_*.86+math.sin(a_)*.05,H_*.50-.05-math.cos(a_)*.05,z_*.075) for a_ in np.linspace(0,6.283,11)]
        for q0,q1 in zip(p_,p_[1:]):m.cyl(q0,q1,.009,seg=5,col='#3a3d40',layer=0,cap=None)
m.box((W_*.85,H_*.5,.07),(.05,.05,.08),col='#3a3a3a',bev=.01);m.fin(ground=False,ao=0);MODELS.append(m)
m=M('leaf1',w=1,d=.1);m.box((.475,.975,0),(.95,1.95,.07),col='#3f4a54');m.quad([(.14,.25,.04),(.81,.25,.04),(.81,1.8,.04),(.14,1.8,.04)],GL,slot=3);m.quad([(.81,.25,-.04),(.14,.25,-.04),(.14,1.8,-.04),(.81,1.8,-.04)],GL,slot=3);m.box((.86,1.0,.08),(.04,.5,.05),col='#c3c7ca');
if FEIN:
    for z_ in(-1,1):
        for a_ in(.14,.81):m.box((a_,1.02,z_*.042),(.035,1.6,.02),col='#8f979e',bev=.006)
        for a_ in(.24,1.80):m.box((.475,a_,z_*.042),(.70,.035,.02),col='#8f979e',bev=.006)
        m.box((.475,.14,z_*.040),(.85,.20,.012),col='#a9b0b6',bev=.004);m.cyl((.86,.80,z_*.095),(.86,1.25,z_*.095),.018,seg=8,col='#c3c7ca',layer=0);[m.cyl((.86,y_,z_*.03),(.86,y_,z_*.095),.012,seg=6,col='#c3c7ca',layer=0,cap=None) for y_ in(.84,1.21)]
m.fin(ground=False,ao=0);MODELS.append(m)
print('Landeplätze',HPk,HPp)
# ---------- Tankstelle: Dach mit zwei Säulen vorn, Kassenhaus hinten
m=M('fuel',w=10.4,d=8.2);T(m,0);m.box((0,.06,.7),(10.2,.12,9.4),col='#8b8d8f',layer=5);T(m,1);m.box((0,1.6,-2.6),(7.6,2.9,2.6),col='#e9ebec',layer=5,slot=1);T(m,2);m.box((0,3.12,-2.6),(8.0,.18,3.0),col=GR,layer=5);m.box((0,4.2,1.2),(9.4,.5,4.6),col=WH);m.box((0,4.2,3.52),(9.44,.52,.06),col=RD);m.box((0,4.2,3.56),(3.2,.26,.04),col='#ffe9c0',slot=4)
for s in(-1,1):T(m,1);m.box((s*2.6,2.1,1.2),(.3,4.1,.3),col=ST);m.box((s*2.6,.2,1.2),(.9,.2,3.0),col='#c6c2b8',layer=5);T(m,3);[(m.box((s*2.6,1.05,1.2+a*.85),(.62,1.6,.5),col=RD,bev=.04),m.box((s*2.6+s*.32,1.45,1.2+a*.85),(.03,.4,.36),col='#cfe6c0',slot=4),m.beam((s*2.6-s*.2,1.5,1.2+a*1.12),(s*2.6-s*.1,.7,1.2+a*1.16),.035,col='#26282b',layer=0)) for a in(-1,1)];m.box((s*2.4,3.92,1.2),(1.6,.05,.5),col='#fff6dd',slot=4)
door(m,1.2,-1.28,1.0,2.0,y=.12)
for x in(-2.6,-.9,2.9):mwin(m,x,1.6,-1.28,1.3,1.5)
m.box((-4.6,2.4,3.3),(.16,4.8,.16),col=ST);m.box((-4.6,4.1,3.32),(1.0,1.7,.14),col=RD);[m.box((-4.6,4.6-i*.42,3.41),(.8,.26,.03),col='#ffe9c0',slot=4) for i in range(3)];reg(m)
# ---------- Mehr Dekoration rund ums Haus
m=M('dec_fass',w=1.5,d=.9);props_barrel(m,-.45,0);props_barrel(m,.12,-.1,0,.9);crate(m,.62,.1,0,.42,.3);m.cyl((-.2,.17,.34),(.2,.17,.34),.17,seg=9,col='#94683f',layer=1,cap=1);reg(m)
m=M('dec_rad',w=1.6,d=.6);a0=.0
for k in range(12):
    a=k/12*6.283;b=(k+1)/12*6.283;m.beam((math.cos(a)*.55,.57+math.sin(a)*.55,-.12),(math.cos(b)*.55,.57+math.sin(b)*.55,-.12),.09,.07,col=W2)
for k in range(4):a=k/4*3.1416;m.beam((-math.cos(a)*.52,.57-math.sin(a)*.52,-.12),(math.cos(a)*.52,.57+math.sin(a)*.52,-.12),.045,.045,col=W3)
m.cyl((0,.57,-.2),(0,.57,-.02),.09,seg=8,col=W1);pot(m,.72,.05,0,.9);pot(m,-.68,.1,0,.75,'#8d7a68');reg(m)
m=M('dec_bienen',w=1.6,d=.6);m.box((0,.36,0),(1.5,.06,.5),col=W3,layer=1);[m.box((s*.65,.17,0),(.08,.34,.4),col=W2,layer=1) for s in(-1,1)]
for x in(-.42,.38):m.loft([(x,.39,0,.25,.25),(x,.55,0,.27,.27),(x,.72,0,.22,.22),(x,.86,0,.11,.11),(x,.9,0,.02,.02)],col='#d3aa55',layer=3,seg=11);m.box((x,.46,.25),(.13,.05,.06),col='#1f1812')
reg(m)
m=M('dec_spalier',w=1.8,d=.3)
for x in(-.75,0,.75):m.box((x,.85,0),(.05,1.7,.05),col=W3,layer=1)
for y in(.4,.85,1.3,1.65):m.box((0,y,.02),(1.7,.05,.04),col=W3,layer=1)
for i in range(26):
    m.rock((R.uniform(-.75,.75),R.uniform(.1,1.65),.07),(.14,.13,.06),sub=1,layer=13,col=R.choice(['#4f7a35','#5f8a3e','#6f9a45']),nr=1);m.hold=True
for i in range(12):m.rock((R.uniform(-.7,.7),R.uniform(.4,1.6),.14),(.05,.05,.04),sub=1,layer=0,col=R.choice(['#d9455a','#e8879a','#6a4a9a']),nr=1)
m.hold=False;reg(m)
m=M('dec_vogel',w=.5,d=.5);m.cyl((0,0,0),(0,1.45,0),.045,seg=7);m.box((0,1.6,0),(.34,.3,.3),col='#c9b48a',layer=1);[m.box((s*.12,1.82,0),(.32,.04,.42),(0,0,-s*.7),col='#8a4a3a',layer=1) for s in(-1,1)];m.cyl((0,1.62,.15),(0,1.62,.16),.05,seg=8,col='#1a1410',layer=0,cap=0,capcol='#1a1410');[m.rock((math.cos(i*1.6)*.2,.07,math.sin(i*1.6)*.2),(.13,.1,.12),sub=1,layer=13,col='#5f8a3e') for i in range(4)];reg(m)
m=M('dec_tisch',w=1.8,d=1.6);tables(m,-1.45,(0,));reg(m)
m=M('dec_schirm',w=2.2,d=2.2);T(m,3);m.cyl((0,0,0),(0,2.2,0),.035,seg=7,col=ST,layer=0);m.cyl((0,.7,0),(0,.74,0),.6,seg=16,col=WH,layer=0,cap=0,capcol=WH)
for k in range(8):
    a=k/8*6.283;b=(k+1)/8*6.283;c='#d8695a' if k%2 else '#f2ead8';m.quad([(0,2.3,0),(math.cos(b)*1.1,1.95,math.sin(b)*1.1),(math.cos(a)*1.1,1.95,math.sin(a)*1.1),(math.cos(a)*1.1,1.95,math.sin(a)*1.1)],c,7,two=True)
for a in(.4,2.5,4.6):x,z=math.cos(a)*.95,math.sin(a)*.95;m.box((x,.42,z),(.4,.05,.4),(0,-a,0),col='#b98a5a',layer=1);m.box((x+math.cos(a)*.19,.68,z+math.sin(a)*.19),(.05,.5,.38),(0,-a,0),col='#b98a5a',layer=1);[m.box((x+q*.15,.2,z+r*.15),(.035,.4,.035),col=ST) for q in(-1,1) for r in(-1,1)]
reg(m)
m=M('dec_grill',w=1,d=.6);m.loft([(0,.62,0,.05,.05),(0,.68,0,.24,.24),(0,.84,0,.3,.3),(0,.98,0,.24,.24),(0,1.06,0,.05,.05)],col='#26282b',seg=12);[m.beam((math.cos(a)*.15,.68,math.sin(a)*.15),(math.cos(a)*.3,0,math.sin(a)*.3),.03,.03,col=ST,layer=0) for a in(.3,2.4,4.5)];m.box((.52,.7,0),(.4,.04,.34),col='#b98a5a',layer=1);pot(m,-.6,.0,0,1.1,'#5b626b');reg(m)
m=M('dec_rad2',w=1.9,d=.6)
for x in(-.55,.0,.55):m.beam((x,0,-.2),(x,.75,-.2),.04,.04,col='#9aa1a9',layer=0);m.beam((x,.75,-.2),(x,.75,.2),.04,.04,col='#9aa1a9',layer=0);m.beam((x,.75,.2),(x,0,.2),.04,.04,col='#9aa1a9',layer=0)
for x,c in((-.3,'#c9382e'),(.3,'#2f5fa8')):
    for z in(-.45,.45):
        for k in range(10):a=k/10*6.283;b=(k+1)/10*6.283;m.beam((x,.3+math.sin(a)*.28,z+math.cos(a)*.28),(x,.3+math.sin(b)*.28,z+math.cos(b)*.28),.035,.035,col='#26282b',layer=0);m.hold=True
        m.hold=False
    m.beam((x,.3,-.45),(x,.68,-.12),.035,.035,col=c,layer=0);m.beam((x,.68,-.12),(x,.68,.34),.035,.035,col=c,layer=0);m.beam((x,.3,0),(x,.68,.34),.035,.035,col=c,layer=0);m.beam((x,.3,.45),(x,.8,.33),.035,.035,col=c,layer=0);m.beam((x,.3,-.45),(x,.3,0),.035,.035,col=c,layer=0);m.box((x,.76,-.12),(.1,.05,.22),col='#26282b');m.box((x,.84,.33),(.42,.03,.03),col='#26282b')
reg(m)
# ---------- Einrichtung (nur im aufgeschnittenen Haus zu sehen)
F0=M
def fu(n,w=1,d=1):return M('f_'+n,w=w,d=d)
def legs(m,w,d,h,c=W2,t=.07):[m.box((a*(w/2-.06),h/2,b*(d/2-.06)),(t,h,t),col=c,layer=1) for a in(-1,1) for b in(-1,1)]
m=fu('dielen');[m.box((-.8+i*.4,-.02,R.uniform(-.0,.0)),(.385,.04,2.0),col=R.choice(['#a07a50','#94704a','#ab845a','#8c6844']),layer=1) for i in range(5)];reg(m,ground=False)
m=fu('fliesen');[m.box((-.67+i*.667,-.02,-.67+j*.667),(.65,.04,.65),col=R.choice(['#cfccc4','#c6c3ba','#d6d3cb']),layer=5) for i in range(3) for j in range(3)];reg(m,ground=False)
m=fu('wand');m.box((0,.62,0),(1.0,1.24,.09),col='#d9ccb0',layer=5);m.box((0,1.25,0),(1.02,.06,.12),col=W2,layer=1);reg(m)
m=fu('bett');legs(m,.95,1.9,.36);m.box((0,.32,0),(.95,.12,1.9),col=W2,layer=1);m.box((0,.44,.02),(.86,.16,1.8),col='#e6dfcf',layer=7,bev=.05);m.box((0,.5,.3),(.9,.12,1.2),col='#ffffff',layer=7,slot=5,bev=.05);m.box((0,.56,-.68),(.6,.13,.36),col='#f3eee2',layer=7,bev=.05);m.box((0,.55,-.95),(.95,.6,.06),col=W2,layer=1);reg(m)
m=fu('bett5');m.box((0,.2,0),(1.1,.3,1.95),col='#8a8f96',layer=7);m.box((0,.42,.02),(1.05,.18,1.88),col='#f1f1ef',layer=7,bev=.06);m.box((0,.5,.32),(1.1,.1,1.2),col='#ffffff',layer=7,slot=5,bev=.04);m.box((0,.56,-.68),(.62,.14,.38),col='#ffffff',layer=7,bev=.05);m.box((0,.55,-.97),(1.1,.75,.06),col='#5b4a3a',layer=1);reg(m)
m=fu('tisch');legs(m,1.5,.85,.72);m.box((0,.75,0),(1.55,.07,.9),col=W3,layer=1);m.cyl((-.35,.79,.1),(-.35,.93,.1),.055,seg=8,col='#c9a24a',layer=0);m.cyl((.3,.79,-.12),(.3,.83,-.12),.14,seg=12,col='#b98f56',layer=0);m.rock((.3,.87,-.12),(.11,.07,.09),sub=1,col='#c98f4a',layer=0);m.cyl((0,.79,0),(0,.97,0),.03,seg=7,col='#efe6d2',layer=0);m.box((0,1.0,0),(.03,.06,.03),col='#ffc46a',slot=4);reg(m)
m=fu('tisch5');legs(m,1.4,.8,.72,'#3a3f45',.05);m.box((0,.75,0),(1.45,.05,.85),col='#d8d3c8',layer=1);m.cyl((0,.78,0),(0,.95,0),.07,seg=9,col='#5f8f9a',layer=0);[m.rock((math.cos(i*2.1)*.06,1.04,math.sin(i*2.1)*.06),(.06,.08,.06),sub=1,col='#d9574f',layer=0) for i in range(3)];reg(m)
m=fu('stuhl');legs(m,.42,.42,.43);m.box((0,.45,0),(.44,.05,.44),col=W3,layer=1);[m.box((s*.17,.7,-.2),(.05,.5,.05),col=W2,layer=1) for s in(-1,1)];m.box((0,.82,-.2),(.4,.16,.04),col=W3,layer=1);reg(m)
m=fu('stuhl5');m.cyl((0,0,0),(0,.42,0),.03,seg=7,col=ST,layer=0);m.cyl((0,0,0),(0,.03,0),.22,seg=12,col=ST,layer=0,cap=0,capcol=ST);m.box((0,.45,0),(.44,.07,.44),col='#ffffff',slot=5,layer=7,bev=.03);m.box((0,.75,-.2),(.42,.42,.06),(-.1,0,0),col='#ffffff',slot=5,layer=7,bev=.03);reg(m)
m=fu('herd');m.box((0,.35,0),(1.2,.7,.75),col='#9c9184',layer=4);m.box((0,.5,.3),(.7,.5,.2),col='#1a1410');m.box((0,.36,.33),(.6,.1,.16),col='#ff8a3a',slot=4);m.cyl((-.25,.18+.1,.36),(.3,.3,.33),.06,seg=7,col='#5a4330');m.box((0,.74,0),(1.3,.08,.85),col='#b3ab9d',layer=4);m.box((0,1.2,-.15),(.8,.9,.45),col='#8f897e',layer=4);m.loft([(.32,.78,.12,.13,.13),(.32,.95,.12,.17,.17),(.32,1.0,.12,.15,.15),(.32,.98,.12,.01,.01)],col='#3a3a3c',seg=10);reg(m)
m=fu('kueche');m.box((0,.44,0),(2.2,.88,.6),col='#e9e7e2');m.box((0,.9,.01),(2.24,.05,.64),col='#6f6a64',layer=5);[m.box((-.82+i*.55,.46,.31),(.5,.74,.02),col='#f6f5f2') for i in range(4)];m.box((.55,.93,0),(.55,.02,.42),col='#26282b');[m.cyl((.42+a*.26,.94,b*.1),(.42+a*.26,.95,b*.1),.08,seg=12,col='#c9382e' if a==b else '#3a3f45',layer=0) for a in(0,1) for b in(0,1)];m.box((-.55,.92,0),(.5,.04,.38),col='#b9bec3');m.cyl((-.55,.92,-.2),(-.55,1.15,-.12),.02,seg=6,col='#d8dde1',layer=0);m.box((-1.35,.95,0),(.6,1.9,.62),col='#dfe3e6',bev=.04);reg(m)
m=fu('schrank');m.box((0,.8,0),(1.0,1.6,.45),col='#8a6240',layer=1);m.box((0,1.63,0),(1.1,.08,.52),col=W2,layer=1);[m.box((s*.24,.8,.23),(.44,1.4,.03),col='#9a7048',layer=1) for s in(-1,1)];reg(m)
m=fu('regal');[m.box((0,.25+i*.42,0),(1.2,.05,.34),col=W3,layer=1) for i in range(4)];[m.box((s*.6,.8,0),(.05,1.6,.36),col=W2,layer=1) for s in(-1,1)]
for i in range(3):
    for k in range(6):m.box((-.48+k*.18,.40+i*.42,0),(.1,.2+R.random()*.1,.2),col=R.choice(['#b0694a','#5d7a8c','#d9b36a','#7a8f5a','#c4a27a','#8a5a6a']),layer=0)
reg(m)
m=fu('truhe');m.box((0,.24,0),(.9,.46,.5),col='#7d5636',layer=1);m.cyl((-.45,.46,0),(.45,.46,0),.25,seg=10,col='#8a6240',layer=1,cap=1,capcol='#7d5636');[m.box((s*.3,.35,.0),(.06,.72,.54),col='#4a4a4c') for s in(-1,1)];reg(m)
m=fu('teppich');m.box((0,.01,0),(1.8,.02,1.2),col='#ffffff',layer=7,slot=5);m.box((0,.016,0),(1.5,.02,.9),col='#e6d9bd',layer=7);m.box((0,.022,0),(1.2,.02,.62),col='#ffffff',layer=7,slot=5);reg(m,ground=False)
m=fu('sofa');m.box((0,.22,0),(1.9,.3,.8),col='#ffffff',layer=7,slot=5,bev=.06);m.box((0,.55,-.32),(1.9,.55,.22),col='#ffffff',layer=7,slot=5,bev=.07);[m.box((s*.92,.42,0),(.2,.42,.8),col='#ffffff',layer=7,slot=5,bev=.06) for s in(-1,1)];[m.box((s*.4,.42,.05),(.76,.14,.6),col='#e6e2da',layer=7,bev=.05) for s in(-1,1)];reg(m)
m=fu('tv');m.box((0,.22,0),(1.5,.4,.4),col='#8a6a4c',layer=1);m.box((0,.82,0),(1.2,.7,.06),col='#1a1c1f');m.box((0,.82,.035),(1.12,.62,.01),col='#6fa8d8',slot=4);reg(m)
m=fu('theke');m.box((0,.5,0),(2.4,1.0,.5),col='#7d5636',layer=1);m.box((0,1.03,0),(2.55,.08,.66),col=W3,layer=1);[m.cyl((-.9+i*.5,1.07,.05),(-.9+i*.5,1.22,.05),.055,seg=8,col='#c9a24a',layer=0) for i in range(4)];reg(m)
m=fu('fass');props_barrel(m,0,0);props_barrel(m,.55,.05,0,.9);reg(m)
m=fu('pult');legs(m,1.2,.6,.7);m.box((0,.74,0),(1.25,.06,.62),(.12,0,0),col=W3,layer=1);m.box((.2,.79,0),(.3,.02,.22),(.12,0,0),col='#f3eee2');reg(m)
m=fu('desk');legs(m,1.4,.7,.72,ST,.05);m.box((0,.74,0),(1.45,.05,.75),col='#c9b48a',layer=1);m.box((0,1.02,-.18),(.62,.4,.04),col='#1a1c1f');m.box((0,1.02,-.155),(.56,.34,.01),col='#9fc8e8',slot=4);m.box((0,.78,.12),(.42,.02,.15),col='#3a3f45');m.box((.5,.79,.1),(.22,.03,.3),col='#f3f3f0');reg(m)
m=fu('ware');[m.box((0,.2+i*.45,0),(2.0,.05,.7),col='#d8dde1') for i in range(4)];[m.box((s*1.0,.8,0),(.05,1.6,.7),col='#b9bec3') for s in(-1,1)]
for i in range(3):
    for k in range(9):
        for z in(-.2,.2):m.box((-.88+k*.22,.36+i*.45,z),(.16,.24,.2),col=R.choice(['#d9574f','#e9b840','#5f8a3e','#2f6fa8','#efe6da','#c06aa0','#e08a2e']))
reg(m)
m=fu('waffen');[m.box((0,.4+i*.7,0),(1.4,.07,.12),col=W2,layer=1) for i in range(2)];[m.box((s*.68,.7,0),(.08,1.4,.3),col=W2,layer=1) for s in(-1,1)];[m.cyl((-.5+i*.25,.05,.1),(-.5+i*.25,1.7,.02),.02,seg=5,col=W3,layer=0) for i in range(5)];[m.cyl((-.5+i*.25,1.7,.02),(-.5+i*.25,1.95,.0),.045,.004,5,col='#aab0b8',layer=0) for i in range(5)];reg(m)
m=fu('werkbank');legs(m,1.6,.65,.78,W1,.1);m.box((0,.82,0),(1.7,.1,.7),col=W3,layer=1);m.box((-.5,.93,0),(.2,.12,.12),col='#8a9099');m.beam((.2,.89,.1),(.55,.89,-.05),.03,.03,col=W2);m.box((.58,.92,-.06),(.08,.1,.18),col='#8a9099');m.box((.1,.9,-.2),(.7,.05,.14),col='#c9b48a',layer=1);reg(m)
m=fu('thron');m.box((0,.3,0),(.8,.5,.7),col='#8a6240',layer=1);m.box((0,1.0,-.3),(.85,1.4,.12),col='#8a6240',layer=1);m.box((0,.58,.03),(.66,.1,.56),col='#ffffff',layer=7,slot=5,bev=.03);m.box((0,1.05,-.22),(.6,.9,.05),col='#ffffff',layer=7,slot=5);[m.box((s*.4,.7,0),(.1,.35,.6),col='#8a6240',layer=1) for s in(-1,1)];m.rock((0,1.78,-.3),(.12,.12,.08),sub=1,col='#d8b04a',layer=0);reg(m)
# ---------- Viehhof: Zaun, Unterstand, Tränke, Heu
m=M('pasture',w=12,d=9);T(m,1)
for sx in(-1,1):
    for i in range(7):m.box((-5.9+i*1.967,.55,sx*4.4),(.12,1.1,.12),col=W2,layer=1) if not(sx>0 and i==3) else None
    for i in range(1,5):m.box((sx*5.9,.55,-4.4+i*1.76),(.12,1.1,.12),col=W2,layer=1)
    for y in(.4,.85):m.beam((sx*5.9,y,-4.4),(sx*5.9,y,4.4),.06,.09,col=W3)
for y in(.4,.85):
    m.beam((-5.9,y,-4.4),(5.9,y,-4.4),.06,.09,col=W3);m.beam((-5.9,y,4.4),(-1.1,y,4.4),.06,.09,col=W3);m.beam((1.1,y,4.4),(5.9,y,4.4),.06,.09,col=W3)
for s in(-1,1):m.box((s*1.1,.7,4.4),(.14,1.4,.14),col=W1,layer=1)
for x in(-5.3,-2.2):
    for z in(-4.0,-1.7):m.box((x,1.05 if z<-3 else 1.2,z),(.14,2.1 if z<-3 else 2.4,.14),col=W1,layer=1)
for i in range(7):m.box((-3.75,.35+i*.28,-4.05),(3.2,.25,.06),col='#8a6240',layer=1,jit=.12)
for i in range(5):m.box((-5.32,.35+i*.28,-2.85),(.06,.25,2.4),col='#8a6240',layer=1,jit=.12)
T(m,2)
for i in range(9):m.box((-5.55+i*.45,2.3,-2.85),(.43,.06,3.0),(-.12,0,0),col='#8d6a48',layer=1,slot=2,jit=.12)
T(m,3);m.box((3.6,.28,-3.6),(2.2,.5,.7),col=W2,layer=1);m.box((3.6,.47,-3.6),(2.0,.04,.5),col='#4f8fa8')
for x,z,q in((-3.2,-3.4,.55),(-4.4,-3.2,.42)):m.cyl((x-.5,q,z),(x+.5,q,z),q,seg=14,col='#d3aa55',layer=3,cap=3,capcol='#c79c48')
for i in range(5):m.beam((4.6+i*.18,.1,1.2),(4.3+i*.18,.9,1.0),.05,.05,col=W3)
m.box((4.95,.45,1.35),(1.2,.06,.5),col=W3,layer=1);m.rock((4.95,.62,1.3),(.5,.18,.25),sub=2,rough=.6,layer=3,col='#d9b85f')
for s in(-1,1):m.box((s*.55,.62,4.42),(1.0,.08,.05),col=W3,layer=1);m.box((s*.55,.95,4.42),(1.0,.08,.05),col=W3,layer=1);m.beam((s*.1,.6,4.42),(s*1.0,.98,4.42),.05,.05,col=W3)
reg(m)
# ---------- Huhn und Ente
def vogel(n,duck):
    m=M(n,w=.4,d=.5);y=.0 if duck else .13;c='#ffffff'
    m.loft([(0,y+.10,-.19,.02,.03),(0,y+.11,-.13,.075,.07),(0,y+.10,-.02,.11,.10),(0,y+.10,.09,.095,.095),(0,y+.13,.16,.05,.06)],col=c,layer=7,slot=5,seg=10,ax='z')
    m.loft([(0,y+.14,.13,.045,.04),(0,y+.24,.165,.034,.032),(0,y+.29,.175,.04,.042),(0,y+.335,.175,.02,.02)],col=c if not duck else '#e8e6de',layer=7,slot=5 if not duck else 0,seg=8)
    for s in(-1,1):m.rock((s*.095,y+.12,-.02),(.03,.055,.12),sub=1,rough=.1,col='#e9e6df',layer=7,slot=5);m.box((s*.036,y+.3,.19),(.008,.012,.012),col='#111111')
    m.box((0,y+.29,.225 if not duck else .235),(.022,.02,.05) if not duck else (.045,.018,.07),col='#e39a2e' if duck else '#d8a24a')
    if duck:m.box((0,y+.14,-.2),(.06,.03,.08),(-.5,0,0),col='#e9e6df',slot=5,layer=7)
    else:
        m.box((0,y+.35,.175),(.012,.045,.07),col='#c9302a');m.box((0,y+.25,.215),(.014,.04,.02),col='#c9302a');[m.box((a*.02,y+.2,-.2),(.018,.13,.08),(-.5,0,a*.2),col='#e9e6df',slot=5,layer=7) for a in(-1,0,1)]
        for s in(-1,1):m.box((s*.035,.065,.0),(.014,.13,.014),col='#d8a24a');m.box((s*.035,.008,.025),(.05,.012,.07),col='#d8a24a')
    reg(m,ground=False)
vogel('huhn',False);vogel('ente',True)
