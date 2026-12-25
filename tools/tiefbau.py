# Leitungen und Straßenbau: Strommast, Trafo, Hydrant, Rohr, Baustellenzeug, Bagger, Walze, Fertiger
from buildings import *
from more import T,wheels,glass,lamps_
GE='#e0a92a';DK='#2c3036'
def iso(m,x,y,z):m.cyl((x,y,z),(x,y+.12,z),.018,seg=5,col='#3c3c3e',layer=0);m.cyl((x,y+.1,z),(x,y+.2,z),.045,.03,7,col='#e4e0d6',layer=0)
m=M('mast',w=.5,d=.5);m.cyl((0,-.2,0),(0,7.0,0),.12,.085,9,col='#6b4f36',layer=1)
m.box((0,6.55,0),(1.9,.11,.11),col='#6b4f36',layer=1);[m.beam((s*.06,6.0,0),(s*.6,6.5,0),.04,.04,col='#5b626b',layer=0) for s in(-1,1)];[iso(m,x,6.6,0) for x in(-.8,0.28,.8)];m.box((0,1.6,.115),(.22,.28,.02),col='#f0c93a');[m.box((0,2.6+i*.45,0),(.34,.03,.03),col='#5b626b') for i in range(7)];reg(m)
m=M('trafo',w=2.6,d=2.2);m.box((0,.1,0),(2.7,.2,2.3),col='#a9a69c',layer=5);m.box((0,1.25,0),(2.3,2.1,1.9),col='#d8d2c2',layer=5,bev=.05);m.box((0,2.4,0),(2.6,.18,2.2),col='#8f9498',bev=.03);m.box((-.45,1.15,.96),(.85,1.75,.04),col='#5f7a6a');m.box((.55,1.15,.96),(.85,1.75,.04),col='#5f7a6a');m.box((-.45,1.45,.985),(.26,.3,.01),col='#f0c93a')
for i in range(5):m.box((1.16,.9+i*.16,0),(.03,.07,1.1),col='#6d7278')
[iso(m,x,2.48,-.3) for x in(-.7,0,.7)];m.meta['smoke']=None;m.meta.pop('smoke');reg(m)
m=M('hydrant',w=.5,d=.5);m.cyl((0,0,0),(0,.1,0),.17,seg=12,col='#a02c24',layer=0);m.cyl((0,.1,0),(0,.68,0),.115,seg=12,col='#c8392e',layer=0);m.loft([(0,.68,0,.15,.15),(0,.74,0,.15,.15),(0,.84,0,.09,.09),(0,.88,0,.03,.03)],col='#c8392e',seg=12)
for s in(-1,1):m.cyl((s*.1,.5,0),(s*.22,.5,0),.06,seg=9,col='#d9d4c8',layer=0)
m.cyl((0,.42,.1),(0,.42,.2),.075,seg=9,col='#d9d4c8',layer=0);reg(m)
m=M('rohr',w=.3,d=2);m.cyl((0,.13,-1),(0,.13,1),.13,seg=12,col='#5f7f9a',layer=0);m.cyl((0,.13,.82),(0,.13,1.02),.165,seg=12,col='#4a667e',layer=0);reg(m,ground=False)
# Baustelle
m=M('schranke',w=1.7,d=.5)
for s in(-1,1):m.box((s*.68,.5,0),(.06,1.0,.06),col=W2,layer=1);m.box((s*.68,.04,0),(.08,.07,.5),col=W2,layer=1)
for i in range(6):m.box((-.7+i*.28,.86,0),(.28,.2,.04),col='#c8392e' if i%2 else '#f2ede2')
m.box((0,.45,0),(1.4,.08,.04),col='#f2ede2');reg(m)
m=M('huetchen',w=.4,d=.4);m.box((0,.02,0),(.36,.04,.36),col='#d9622a');m.loft([(0,.04,0,.13,.13),(0,.24,0,.09,.09)],col='#e8692a',seg=12);m.loft([(0,.24,0,.09,.09),(0,.38,0,.062,.062)],col='#f4f0e6',seg=12);m.loft([(0,.38,0,.062,.062),(0,.56,0,.025,.025)],col='#e8692a',seg=12);reg(m)
def haufen(name,col,lay,n,ri):
    m=M(name,w=2,d=2);m.loft([(0,-.05,0,1.0,.95),(0,.12,0,.86,.8),(0,.38,0,.55,.5),(0,.6,0,.22,.2),(0,.64,0,.03,.03)],col=col,layer=lay,seg=16)
    for i in range(n):a=i*2.4;q=.25+.72*((i*7)%11)/11;m.rock((math.cos(a)*q,max(.03,.62*(1-q)),math.sin(a)*q*.95),(ri*R.uniform(.7,1.3),ri*.8,ri),sub=1,layer=lay,col=col);m.hold=True
    m.hold=False;reg(m)
haufen('erdhaufen','#6b4f36',14,16,.1);haufen('sandhaufen','#d2b579',14,6,.06);haufen('steinhaufen','#a29c90',8,46,.15)
m=M('karre',w=.7,d=1.6);m.cyl((-.05,.2,.72),(.05,.2,.72),.2,seg=14,col=W1,layer=1);[m.beam((s*.22,.36,-.85),(s*.1,.24,.75),.05,.05,col=W2) for s in(-1,1)];m.loft([(0,.36,.05,.24,.3),(0,.62,.02,.36,.44)],col=W3,layer=1,seg=4);m.loft([(0,.55,.02,.3,.38),(0,.7,.02,.12,.16)],col='#7a5a3c',layer=14,seg=10);[m.beam((s*.2,.33,-.2),(s*.2,0,-.3),.045,.045,col=W2) for s in(-1,1)];reg(m,ground=False)
# Bagger: Unterwagen, Oberwagen, Ausleger. Arm steht in Grabhaltung, das Teil baggerarm bewegt sich im Spiel
m=M('bagger',w=2.6,d=4)
for s in(-1,1):m.loft([(s*.95,.42,-1.45,.24,.28),(s*.95,.42,-1.3,.24,.42),(s*.95,.42,1.3,.24,.42),(s*.95,.42,1.45,.24,.28)],col='#26282b',seg=12,ax='z',pw=4) if 0 else (m.box((s*.95,.42,0),(.46,.8,2.9),col='#26282b',bev=.2),[m.box((s*.95,.84,-1.2+i*.3),(.48,.05,.12),col='#3a3d42') for i in range(9)],[m.cyl((s*1.19,.4,z),(s*1.21,.4,z),.26,seg=12,col='#5b626b',layer=0) for z in(-1,0,1)])
m.box((0,.62,0),(1.5,.3,1.8),col=DK);m.cyl((0,.75,0),(0,.98,0),.62,seg=16,col=DK,layer=0);m.box((0,1.42,-.5),(2.3,.85,2.5),col=GE,bev=.12);m.box((0,1.35,-1.85),(2.2,.8,.5),col=DK,bev=.15);m.box((-.68,2.1,.25),(.95,1.5,1.35),col=GE,bev=.08);glass(m,(-.68,2.3,.94),(.8,.95,.05));[glass(m,(-.68+s*.49,2.3,.25),(.04,.9,1.1)) for s in(-1,1)];m.cyl((.7,1.8,-1.1),(.7,2.35,-1.1),.06,seg=8,col=DK,layer=0);m.box((-.68,2.9,.25),(.5,.06,.5),col='#ffb03a',slot=4) if 0 else None;reg(m,ground=False)
m=M('baggerarm',w=.6,d=4);m.beam((0,0,0),(0,1.55,1.5),.34,.3,col=GE,layer=0);m.beam((0,1.5,1.45),(0,1.25,2.9),.3,.26,col=GE,layer=0);m.beam((0,.35,.55),(0,1.1,1.35),.12,.12,col='#c3c7ca',layer=0);m.beam((0,1.3,2.85),(0,-.35,3.25),.24,.2,col=GE,layer=0);m.beam((.0,1.75,1.8),(0,1.5,2.75),.1,.1,col='#c3c7ca',layer=0)
m.box((0,-.75,3.1),(.85,.75,.08),(.35,0,0),col=DK);m.box((0,-1.05,2.85),(.85,.08,.6),(.2,0,0),col=DK);[m.box((s*.42,-.75,2.86),(.05,.65,.6),(.2,0,0),col=DK) for s in(-1,1)];[m.box((-.32+i*.21,-1.12,2.5),(.09,.06,.18),col='#9aa1a9') for i in range(4)];reg(m,ground=False)
m=M('walze',w=2.1,d=4);m.cyl((-.95,.62,1.35),(.95,.62,1.35),.62,seg=24,col='#a9aeb3',layer=0,cap=0,capcol=DK)
for s in(-1,1):m.box((s*1.03,.75,.95),(.1,.3,1.3),col=GE);m.cyl((s*.62,.58,-1.15),(s*.98,.58,-1.15),.58,seg=18,col='#26282b',layer=0,cap=0,capcol=GE)
m.box((0,1.2,-.95),(1.35,.85,1.7),col=GE,bev=.12);m.box((0,1.0,.25),(1.0,.4,.9),col=DK);m.box((0,1.5,-.05),(.6,.14,.5),col=DK);m.box((0,1.8,-.3),(.55,.5,.1),col=DK);[m.beam((a*.6,1.5,z),(a*.6,2.6,z),.05,.05,col=DK,layer=0) for a in(-1,1) for z in(-.75,.4)];m.box((0,2.63,-.18),(1.5,.08,1.5),col=GE);reg(m,ground=False)
m=M('fertiger',w=2.9,d=4.4)
for s in(-1,1):m.box((s*.85,.38,-.1),(.42,.72,2.6),col='#26282b',bev=.18)
m.box((0,1.05,0),(2.0,.8,2.3),col=GE,bev=.08);m.loft([(0,.75,1.75,.8,.4),(0,1.35,1.85,1.25,.75)],col=GE,seg=4);m.loft([(0,1.2,1.85,1.0,.55),(0,1.45,1.85,.4,.25)],col='#26272a',layer=14,seg=10);m.box((0,.32,-1.85),(2.8,.35,.8),col=DK,bev=.04);m.box((0,.55,-1.85),(2.6,.1,.55),col='#5b626b');[m.beam((s*.9,.9,-.6),(s*1.0,.5,-1.7),.1,.1,col=DK,layer=0) for s in(-1,1)];m.box((0,1.6,-.7),(.55,.12,.5),col=DK);[m.beam((a*.85,1.4,z),(a*.85,2.7,z),.05,.05,col=DK,layer=0) for a in(-1,1) for z in(-1.0,.5)];m.box((0,2.74,-.25),(2.0,.08,1.8),col=GE);reg(m,ground=False)
# ---------- Winter: Schneemann in drei Größen, Tannenbaum mit Schmuck, Kranz, Lichterkette, Schlitten
SN='#f4f8fc'
for q,n in((1,'schneemann'),(.68,'schneemann2')):
    m=M(n,w=1,d=1);m.rock((0,.38*q,0),(.46*q,.42*q,.45*q),sub=3,rough=.05,layer=0,col=SN,flat=False);m.rock((0,.96*q,0),(.33*q,.31*q,.33*q),sub=3,rough=.05,layer=0,col=SN,flat=False);m.rock((0,1.4*q,0),(.23*q,.22*q,.23*q),sub=3,rough=.04,layer=0,col=SN,flat=False)
    m.beam((0,1.4*q,.2*q),(0,1.37*q,.46*q),.05*q,.02,col='#e8792a',layer=0);[m.rock((s*.085*q,1.47*q,.2*q),(.028*q,.03*q,.02*q),sub=1,layer=0,col='#1c1d20') for s in(-1,1)];[m.rock(((i-1.5)*.045*q,(1.31-abs(i-1.5)*-.014)*q,.215*q),(.016*q,.016*q,.012),sub=1,layer=0,col='#1c1d20') for i in range(4)];[m.rock((0,(.82+i*.13)*q,(.32-.02*i)*q),(.03*q,.03*q,.02),sub=1,layer=0,col='#1c1d20') for i in range(3)]
    for s in(-1,1):m.beam((s*.28*q,1.02*q,0),(s*.78*q,1.3*q,.08*q),.028,.028,col='#5a4028',layer=1);m.beam((s*.62*q,1.2*q,.05*q),(s*.7*q,1.38*q,.02),.02,.02,col='#5a4028',layer=1)
    m.cyl((0,1.2*q,0),(0,1.27*q,0),.24*q,seg=14,col='#b5343a',layer=0);m.box((.1*q,1.06*q,.27*q),(.09*q,.3*q,.03),(0,0,.12),col='#b5343a')
    if q==1:m.cyl((0,1.58,0),(0,1.61,0),.27,seg=16,col='#26282b',layer=0);m.cyl((0,1.6,0),(0,1.88,0),.17,.18,16,col='#26282b',layer=0);m.cyl((0,1.62,0),(0,1.67,0),.176,seg=16,col='#b5343a',layer=0)
    else:m.loft([(0,.99,0,.17,.17),(0,1.05,0,.15,.15),(0,1.16,0,.07,.07),(0,1.19,0,.02,.02)],col='#3f6f9a',seg=12)
    reg(m)
LI=['#ffd27a','#ff8a6a','#8fd0ff','#ffe9a8','#a8f08a']
m=M('festbaum',w=2.6,d=2.6);m.cyl((0,0,0),(0,.9,0),.16,.13,9,col='#5a4028',layer=2)
for i in range(7):
    y=.75+i*.72;r=1.42*(1-i/7.6);m.loft([(0,y,0,r,r),(0,y+.12,0,r*.9,r*.9),(0,y+1.05,0,r*.24,r*.24)],col='#2f5a38' if i%2 else '#35653f',layer=13,seg=14)
    for k in range(int(5+r*7)):a=k*6.283/int(5+r*7)+i;m.rock((math.cos(a)*r*.99,y+.02,math.sin(a)*r*.99),(.05,.055,.05),sub=1,layer=0,col=LI[(k+i)%5],slot=4);m.hold=True
    m.hold=False
    for k in range(3):a=k*2.1+i*.8;m.rock((math.cos(a)*r*.8,y+.24,math.sin(a)*r*.8),(.1,.11,.1),sub=2,rough=.02,layer=0,col=['#c8343a','#d9a83a','#dfe5ea'][(k+i)%3])
m.loft([(0,5.75,0,.02,.02),(0,5.95,0,.2,.05),(0,6.15,0,.02,.02)],col='#ffd860',seg=4,slot=4);m.box((0,5.95,0),(.34,.1,.06),(0,0,.78),col='#ffd860',slot=4);reg(m,ground=False)
m=M('winterkranz',w=.6,d=.2)
for i in range(14):a=i/14*6.283;m.rock((math.cos(a)*.21,math.sin(a)*.21,0),(.075,.075,.05),sub=1,layer=13,col='#335f3a' if i%2 else '#3f7045')
for i in range(5):a=i*1.256+.3;m.rock((math.cos(a)*.21,math.sin(a)*.21,.05),(.026,.026,.02),sub=1,layer=0,col='#c8343a')
for s in(-1,1):m.box((s*.07,-.21,.06),(.12,.07,.02),(0,0,s*.4),col='#c8343a')
reg(m,ground=False)
# Lichterkette, zwei Meter breit, hängt durch
m=M('lichterkette',w=2,d=.1);YY=lambda x:-.2*(1-x*x)
for i in range(10):x0=-1+i*.2;m.beam((x0,YY(x0),0),(x0+.2,YY(x0+.2),0),.012,.012,col='#26382a',layer=0)
for i in range(9):x=-.9+i*.225;m.rock((x,YY(x)-.045,0),(.032,.042,.032),sub=1,layer=0,col=LI[i%5],slot=4)
reg(m,ground=False)
m=M('schlitten',w=.6,d=1.2)
for s in(-1,1):m.box((s*.2,.04,-.05),(.04,.04,1.05),col='#8f5f3a',layer=1);m.beam((s*.2,.04,.46),(s*.2,.26,.62),.04,.04,col='#8f5f3a',layer=1);[m.box((s*.2,.14,z),(.035,.18,.035),col='#8f5f3a',layer=1) for z in(-.35,.25)]
[m.box((x,.25,-.05),(.085,.025,1.0),col='#c8343a',layer=1) for x in(-.2,-.1,0,.1,.2)];reg(m,ground=False)
# Schlafplatz im Freien: Pappe, Decke, Rucksack, Kiste
m=M('schlafplatz',w=2.1,d=1);m.box((0,.02,0),(1.9,.03,.85),col='#a98455');m.box((.15,.07,0),(1.5,.09,.66),col='#5f6b58',layer=7,bev=.04);m.box((-.68,.11,0),(.36,.14,.5),col='#b9ad95',layer=7,bev=.06);m.box((.45,.13,.05),(.75,.06,.7),(0,.15,.02),col='#7a4a3a',layer=7,bev=.03)
m.box((-1.12,.2,.2),(.34,.4,.3),(0,.4,0),col='#4a5a6a',layer=7,bev=.09);crate(m,1.2,-.1,0,.36,.5);m.cyl((1.2,.36,-.1),(1.2,.44,-.1),.05,seg=8,col='#c9a24a',layer=0);reg(m)
