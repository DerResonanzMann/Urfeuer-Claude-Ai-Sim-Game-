# Kleine Läden: Krämerladen, Warenladen, Blumenladen. Je einmal in Fachwerk und einmal modern
from buildings import *
from more import awning,T
from werk import stuhl
from deko import busch,blumen,topf,BL
OB=['#d9473c','#e8a33a','#7fa63f','#c9b13a','#b5472f','#e2c36a']
def kiste(m,x,y,z,col,w=.5,d=.42):
    for s in(-1,1):m.box((x,y+.1,z+s*d/2),(w,.2,.03),(0,0,0),col=W3,layer=1);m.box((x+s*w/2,y+.1,z),(.03,.2,d),col=W3,layer=1)
    m.box((x,y+.03,z),(w,.03,d),col=W3,layer=1)
    for i in range(6):m.rock((x+(i%3-1)*w*.28,y+.19,z+(i//3-.5)*d*.45),(.085,.08,.085),sub=1,layer=0,col=col);m.hold=True
    m.hold=False
def brot(m,x,y,z,n=4):
    for i in range(n):m.rock((x+i*.19,y+.06,z),(.09,.07,.13),sub=1,layer=0,col='#c98f45');m.hold=True
    m.hold=False
def auslage(m,art,z,x0,x1,y=.72):
    T(m,3);w=x1-x0;xm=(x0+x1)/2;m.box((xm,y,z),(w,.05,.62),col=W3,layer=1)
    for a in(x0+.08,x1-.08):
        for b in(-.24,.24):m.box((a,y/2,z+b),(.07,y,.07),col=W2,layer=1)
    m.box((xm,y*.4,z),(w-.1,.04,.5),col=W3,layer=1);n=int(w/.58)
    for i in range(n):
        x=x0+.32+i*(w-.64)/max(1,n-1)
        if art=='k':
            if i==1:brot(m,x-.2,y,z,3)
            else:kiste(m,x,y,z,OB[i%6])
            kiste(m,x,y*.4,z,OB[(i+3)%6])
        elif art=='b':topf(m,.13,.2,['#a8674a','#8d8a84','#c98a5a'][i%3]) if 0 else m.cyl((x,y,z),(x,y+.24,z),.11,.14,10,col=['#a8674a','#8d8a84','#5f7f8a'][i%3],layer=8);busch(m,(x,y+.38,z),(.19,.17,.19),n=20);blumen(m,(x,y+.38,z),(.19,.17,.19),9,[BL[i%6],BL[(i+2)%6]]);m.cyl((x,y*.4,z),(x,y*.4+.18,z),.1,.12,9,col='#a8674a',layer=8);busch(m,(x,y*.4+.24,z),(.13,.1,.13),n=10)
        else:
            k=i%4
            if k==0:m.cyl((x,y,z),(x,y+.3,z),.13,.16,10,col='#8a8f96',layer=0);m.cyl((x,y+.3,z),(x,y+.33,z),.17,seg=10,col='#6d7278',layer=0)
            elif k==1:pot(m,x,z,y,.7,'#a8674a')
            elif k==2:[m.box((x,y+.05+j*.07,z),(.36,.06,.28),(0,.1*j,0),col=['#b5473c','#4a6f8a','#d9b45a'][j]) for j in range(3)]
            else:m.box((x,y+.16,z),(.3,.32,.2),col='#a8784a',layer=1);m.box((x,y+.16,z+.11),(.2,.2,.01),col='#d9c9a0')
ART={'k':('kraemer','#b5473c',lambda m:lambda sx:([m.cyl((sx*.03,-.1+j*.09,.3+j*.05),(sx*.05,-.1+j*.09,.3+j*.05),.08,seg=9,col=OB[j],layer=0) for j in range(3)])),
 'w':('waren','#3f6f8a',lambda m:lambda sx:(m.box((sx*.03,0,.42),(.04,.2,.2),col='#d9b45a'),m.box((sx*.03,.14,.42),(.04,.05,.12),col='#8a8f96'))),
 'b':('blumen','#5f8a4a',lambda m:lambda sx:([m.rock((sx*.035,.08*math.sin(q*1.26),.42+.08*math.cos(q*1.26)),(.02,.045,.045),sub=1,layer=0,col='#e8788a') for q in range(5)],m.rock((sx*.04,0,.42),(.025,.04,.04),sub=1,layer=0,col='#e8b93a')))}
for a,(name,c,zeich) in ART.items():
    # Fachwerk mit großem Ladenfenster, Markise und Auslage davor
    m=M('l_'+name,w=5.6,d=5);stonebase(m,4.9,3.7,.4,16);o=m.xf;m.xf=comp(m,(np.eye(3),np.array([0,0,-.35])));timber(m,4.7,3.5,.4,2.4);door(m,-1.45,1.76,.95,1.95,y=.28);doorlamp(m,-.72,1.95,1.75);window(m,.75,1.75,1.76,2.1,1.15,shut=False);window(m,2.36,1.8,0,.7,.8,face=math.pi/2);window(m,-2.36,1.8,.2,.7,.8,face=-math.pi/2,flower=True);window(m,0,1.8,-1.76,.8,.8,face=math.pi)
    gables(m,4.7,3.5,2.8,1.75);window(m,0,3.35,1.72,.6,.6,shut=False) if 0 else None;roof(m,4.8,3.6,2.8,1.75,.42,.38,'shingle');chimney(m,-1.5,-.8,2.9,5.1,.5);m.meta['smoke']=[-1.5,5.4,-1.15]
    T(m,2);awning(m,.75,2.62,1.75,2.6,1.05,c,n=9)
    for s in(-1,1):m.beam((.75+s*1.25,2.32,2.75),(.75+s*1.25,2.0,1.78),.04,.04,col='#3c3c3e',layer=0)
    sign(m,-.55,2.55,1.8,zeich(m),0);m.xf=o;auslage(m,a,2.05,-.25,2.35)
    if a=='k':props_barrel(m,-2.35,1.95,0,.8);crate(m,2.6,1.35,0,.5,.3)
    if a=='b':
        for i,x in enumerate((-2.5,-2.2,2.65)):m.cyl((x,0,2.1+i*.1),(x,.3,2.1+i*.1),.15,.19,10,col='#8d8a84',layer=8);busch(m,(x,.5,2.1+i*.1),(.24,.24,.24),n=26);blumen(m,(x,.5,2.1+i*.1),(.24,.24,.24),12,[BL[i*2]])
    if a=='w':stuhl(m,-2.4,2.0,f=.4);lean(m,2.62,0,1.75,'broom') if 0 else crate(m,2.65,1.9,0,.55,.2)
    reg(m)
    # Modern: Glasfront, Leuchtschrift, bunte Markise
    m,y=block('l_'+name+'2',5.8,4.4,2,{'k':'#e6ddcd','w':'#cfd6da','b':'#dfe5d6'}[a],cols=3,fh=2.9,bal=False,shop=True);T(m,3);m.box((0,2.98,2.26),(5.0,.42,.1),col=c);m.box((0,2.98,2.33),(2.9,.2,.04),col='#ffe9c0',slot=4)
    awning(m,-1.9,2.72,2.2,1.8,1.0,c,n=7);awning(m,1.9,2.72,2.2,1.8,1.0,c,n=7);auslage(m,a,2.72,-2.7,-1.1,.66);auslage(m,a,2.72,1.1,2.7,.66)
    reg(m,rays=12)
