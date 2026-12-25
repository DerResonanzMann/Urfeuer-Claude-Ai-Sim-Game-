# Mehr Deko: Ampeln an Laternen, Kübel mit Bäumchen, Beete, Wegweiser, Vogeltränke
from buildings import *
BL=['#e0506a','#f2c14a','#ffffff','#b565c9','#ef8a3c','#6f8fe0']
def busch(m,c,d,col='#5f8a3e',n=26):
    if FEIN:m.rock(c,tuple(q*.8 for q in d),sub=2,rough=.2,layer=13,col=col);m.laub(c,d,col,int(n*1.3))
    else:m.rock(c,d,sub=2,rough=.22,layer=13,col=col)
def blumen(m,c,d,n,cols):
    for i in range(n):
        a=i*2.4;q=math.sqrt((i+.5)/n);x=c[0]+math.cos(a)*d[0]*q;z=c[2]+math.sin(a)*d[2]*q;y=c[1]+d[1]*math.sqrt(max(0,1-q*q*.8))
        if FEIN:m.bluete((x,y+.01,z),.045,R.choice(cols))
        else:m.rock((x,y,z),(.05,.045,.05),sub=1,layer=0,col=R.choice(cols))
        m.hold=True
    m.hold=False
def korb(m,x,y,z,s=1,cols=None):
    m.loft([(x,y-.2*s,z,.06*s,.06*s),(x,y-.12*s,z,.17*s,.17*s),(x,y,z,.22*s,.22*s),(x,y+.02*s,z,.2*s,.2*s)],col='#7a5a38',layer=1,seg=10)
    for a in(0,2.09,4.19):m.beam((x+math.cos(a)*.2*s,y,z+math.sin(a)*.2*s),(x,y+.42*s,z),.012,.012,col='#3c3c3e',layer=0)
    busch(m,(x,y+.05*s,z),(.27*s,.15*s,.27*s),n=22)
    for i in range(6):a=i*1.05;busch(m,(x+math.cos(a)*.24*s,y-.1*s,z+math.sin(a)*.24*s),(.06*s,.17*s,.06*s),'#6f9a48',5)
    blumen(m,(x,y+.05*s,z),(.27*s,.15*s,.27*s),14,cols or BL[:3])
# Ampeln hängen an der Laterne (altes Modell und Straßenlampe)
m=M('ampel1',w=.5,d=.5);m.beam((0,2.35,0),(-.42,2.45,0),.04,.04,col='#3c3c3e',layer=0);korb(m,-.4,2.03,0,1.0);reg(m,ao=0)
m=M('ampel5',w=.8,d=.5)
for s in(-1,1):m.beam((0,3.4,0),(s*.5,3.5,0),.035,.035,col='#5b626b',layer=0);korb(m,s*.48,3.05,0,1.15,BL[:2]+BL[3:4])
reg(m,ao=0)
def topf(m,r=.34,h=.46,col='#a8674a'):m.loft([(0,0,0,r*.68,r*.68),(0,.07,0,r*.78,r*.78),(0,h*.85,0,r,r),(0,h,0,r*1.1,r*1.1),(0,h+.01,0,r*.9,r*.9),(0,h-.05,0,.02,.02)],col=col,layer=8,seg=14)
m=M('kuebel_b',w=.9,d=.9);topf(m);m.cyl((0,.4,0),(0,1.0,0),.035,.028,7,col='#6b5136')
for y,r in((1.25,.34),(1.72,.21)):busch(m,(0,y,0),(r,r*.95,r),'#54813a',44)
m.cyl((0,1.45,0),(0,1.6,0),.025,seg=6,col='#6b5136');blumen(m,(0,.42,0),(.26,.06,.26),9,BL[1:3]);reg(m)
m=M('kuebel_z',w=.9,d=.9);topf(m,.36,.5,'#8d8a84')
for i in range(5):r=.27-i*.045;busch(m,(0,.72+i*.3,0),(r,.24,r),'#48753a',22)
reg(m)
m=M('kuebel_r',w=.9,d=.9);topf(m,.4,.42);busch(m,(0,.6,0),(.4,.26,.4),'#5f8f45',44);blumen(m,(0,.6,0),(.4,.26,.4),22,['#d8344e','#f0617a','#ffffff']);reg(m)
# Holzkasten mit echtem Bäumchen
m=M('baumkasten',w=1.3,d=1.3)
for x in(-.5,.5):
    for z in(-.5,.5):m.box((x,.32,z),(.1,.64,.1),col=W2,layer=1)
for i in range(4):
    for s in(-1,1):m.box((0,.12+i*.14,s*.5),(.92,.125,.05),col=W3,layer=1);m.box((s*.5,.12+i*.14,0),(.05,.125,.92),col=W3,layer=1)
m.box((0,.56,0),(.9,.05,.9),col='#4a3626',layer=14);m.cyl((0,.5,0),(.05,1.7,0),.055,.04,8,col='#6b5136')
for a in(0,2.1,4.2):m.cyl((.04,1.45,0),(math.cos(a)*.35,2.0,math.sin(a)*.35),.028,.015,6,col='#6b5136');busch(m,(math.cos(a)*.36,2.15,math.sin(a)*.36),(.42,.36,.42),'#668f3c',46)
busch(m,(0,2.45,0),(.45,.38,.45),'#6f9a42',46);blumen(m,(0,.58,0),(.4,.1,.4),14,BL[2:5]);reg(m)
# Rundbeet mit Steinrand
m=M('rundbeet',w=2.4,d=2.4)
for i in range(18):a=i/18*6.283;m.rock((math.cos(a)*1.08,.08,math.sin(a)*1.08),(.17,.12,.13),sub=1,col=R.choice([STONE,'#8f897e','#b3ab9d']))
m.cyl((0,-.05,0),(0,.1,0),1.05,seg=20,col='#4a3626',layer=14,cap=14,capcol='#4a3626');busch(m,(0,.5,0),(.36,.42,.36),'#4f7d38',50);blumen(m,(0,.5,0),(.36,.42,.36),12,['#ffffff','#f7d0dc'])
for i in range(16):a=i*2.4;q=.5+.38*((i*7)%5)/5;busch(m,(math.cos(a)*q,.16,math.sin(a)*q),(.13,.12,.13),'#5f8a3e',9);blumen(m,(math.cos(a)*q,.2,math.sin(a)*q),(.11,.09,.11),4,[BL[i%6]])
reg(m)
# Pfosten mit zwei Blumenampeln
m=M('ampelpfosten',w=1.2,d=.5);m.box((0,1.15,0),(.12,2.3,.12),col=W2,layer=1);m.box((0,2.25,0),(1.1,.09,.09),col=W2,layer=1)
for s in(-1,1):m.beam((s*.04,1.85,0),(s*.36,2.2,0),.05,.05,col=W2);korb(m,s*.45,1.8,0,1,BL[(1+s):(1+s)+3])
for i in range(5):m.rock((math.cos(i*1.26)*.16,.05,math.sin(i*1.26)*.16),(.12,.09,.12),sub=1)
reg(m)
m=M('wegweiser',w=1,d=.5);m.box((0,1.05,0),(.11,2.1,.11),col=W2,layer=1);m.rock((0,.05,0),(.2,.12,.2),sub=1)
for y,s,a in((1.85,1,.25),(1.6,-1,-.3),(1.35,1,-.5)):
    m.box((s*.36*math.cos(a),y,-s*.36*math.sin(a)),(.72,.17,.035),(0,a,0),col=W3,layer=1);m.box((s*.74*math.cos(a),y,-s*.74*math.sin(a)),(.12,.12,.033),(0,a,math.pi/4),col=W3,layer=1)
busch(m,(.12,.12,.1),(.2,.14,.2),n=12);blumen(m,(.12,.12,.1),(.2,.14,.2),6,BL[:3]);reg(m)
m=M('vogelbad',w=.9,d=.9);m.loft([(0,0,0,.24,.24),(0,.08,0,.24,.24),(0,.14,0,.12,.12),(0,.62,0,.09,.09),(0,.7,0,.2,.2),(0,.8,0,.4,.4),(0,.86,0,.42,.42),(0,.85,0,.36,.36),(0,.79,0,.02,.02)],col='#b3ada2',layer=8,seg=16);m.cyl((0,.8,0),(0,.83,0),.35,seg=16,col='#5b9cb5',layer=0,cap=0,capcol='#6fb0c8')
for i in range(7):a=i*.9;busch(m,(math.cos(a)*.32,.1,math.sin(a)*.32),(.13,.13,.13),n=8);blumen(m,(math.cos(a)*.32,.1,math.sin(a)*.32),(.12,.13,.12),3,[BL[i%6]])
reg(m)
# Einfassung um einen Baum: Steinring, Erde und Blumen
m=M('baumring',w=1.8,d=1.8)
for i in range(13):a=i/13*6.283;m.rock((math.cos(a)*.78,.07,math.sin(a)*.78),(.17,.11,.12),sub=1,col=R.choice([STONE,'#8f897e','#b3ab9d']))
m.cyl((0,-.08,0),(0,.07,0),.76,seg=16,col='#4a3626',layer=14,cap=14,capcol='#4a3626')
for i in range(9):a=i*.698;busch(m,(math.cos(a)*.56,.12,math.sin(a)*.56),(.13,.12,.13),'#5f8a3e',9);blumen(m,(math.cos(a)*.56,.16,math.sin(a)*.56),(.11,.09,.11),4,[BL[(i*2)%6]])
reg(m)
