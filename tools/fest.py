# Buden, Tische und Schmuck für Märkte und Feste. Eigener Lauf, ergänzt models.json: cd tools; python3 fest.py
import os,json
from buildings import *
import buildings,lib
N0=len(MODELS);lib.R.seed(41);lib.R2.seed(42)
LI=['#ffd27a','#ff8a6a','#ffe9a8','#8fd0ff','#a8f08a']
def birnen(m,x0,x1,y,z,n,hang=.05):
    for i in range(n):
        f=i/(n-1);u=f*2-1;m.rock((x0+(x1-x0)*f,y-hang*(1-u*u),z),(.03,.04,.03),sub=1,layer=0,col=LI[i%2*2],slot=4);m.hold=True
    m.hold=False
def tresen(m,w,z,h=.92):
    n=int(w/.2)
    for i in range(n):m.box((-w/2+(i+.5)*w/n,h/2-.02,z),(w/n-.012,h-.08,.04),col=W1 if i%2 else W3,layer=1)
    m.box((0,h,z-.13),(w+.12,.05,.5),col=W3,layer=1)
def tasse(m,x,y,z,c):m.cyl((x,y,z),(x,y+.1,z),.038,.042,8,col=c,layer=0,capcol='#6a1f2a')
def kerze(m,x,y,z,c='#f0e6cc',h=.14):m.cyl((x,y,z),(x,y+h,z),.03,seg=8,col=c,layer=0);m.rock((x,y+h+.03,z),(.012,.026,.012),sub=1,layer=0,col='#ffcf6a',slot=4)
def bude(name,ware):
    w,d=2.3,1.5;m=M(name,w=w,d=d)
    for a in(-1,1):
        for z in(-d/2,d/2):m.box((a*w/2,1.1 if z>0 else 1.05,z),(.1,2.2 if z>0 else 2.1,.1),col=W2,layer=1)
    tresen(m,w-.1,d/2)
    for a in(-1,1):
        for i in range(7):m.box((a*w/2,1.06,-d/2+.14+i*.205),(.045,2.0,.195),col=W1 if i%2 else W3,layer=1)
    for i in range(11):m.box((-w/2+.13+i*.205,1.06,-d/2),(.195,2.0,.045),col=W1 if (i+1)%2 else W3,layer=1)
    m.box((0,1.55,-d/2+.16),(w-.2,.04,.24),col=W2,layer=1);m.box((0,2.14,d/2),(w+.1,.12,.1),col=W2,layer=1)
    for a in(-1,1):m.prism(.05,d+.02,2.15,.62,x=a*w/2,col=W1,layer=1)
    roof(m,w+.1,d,2.14,.64,over=.3,gover=.2,kind='shingle',raft=False,col='#8a4438')
    # Schild, Tannengrün und Lichter an der Traufe
    m.box((0,2.32,d/2+.36),(1.25,.27,.05),col='#6a2a26',layer=1)
    for i in range(13):m.rock((-w/2-.05+i*(w+.1)/12,2.03-.05*(i%2),d/2+.33),(.12,.075,.07),sub=1,layer=13,col='#335f3a' if i%2 else '#3f7045')
    birnen(m,-w/2-.05,w/2+.05,1.97,d/2+.38,13)
    for a in(-1,1):
        m.rock((a*(w/2+.02),2.0,d/2+.36),(.07,.07,.05),sub=1,layer=0,col='#c8343a')
        m.box((a*.95,1.72,d/2-.06),(.02,.22,.02),col='#3c3c3e',layer=0);m.box((a*.95,1.55,d/2-.06),(.12,.17,.12),col='#ffca6a',layer=0,slot=4)
    ware(m,d/2-.13);reg(m)
def punsch(m,z):
    m.loft([(-.55,.96,z,.16,.16),(-.55,1.0,z,.21,.21),(-.55,1.2,z,.2,.2),(-.55,1.22,z,.17,.17),(-.55,1.17,z,.16,.16)],col='#b9703a',seg=14,layer=0);m.cyl((-.55,1.16,z),(-.55,1.18,z),.165,seg=14,col='#7a1f2c',layer=0,capcol='#7a1f2c');m.beam((-.5,1.18,z),(-.36,1.45,z+.02),.02,.02,col='#d9d4c8',layer=0)
    for i in range(9):tasse(m,-.18+i%5*.13,.945,z-.1+(i//5)*.15,['#c8343a','#3f6f9a','#4f7d48'][i%3])
    props_barrel(m,.75,.0,.0,.8);[m.cyl((-.8+i*.2,1.57,-.6),(-.8+i*.2,1.8,-.6),.045,.03,8,col=['#3f6b3a','#7a2f3a','#8a6a2a'][i%3],layer=0) for i in range(8)]
    m.rock((.8,1.05,z),(.13,.1,.13),sub=2,layer=0,col='#d98a2a');m.rock((.72,1.0,z+.1),(.05,.05,.05),sub=1,layer=0,col='#d98a2a')
def lebkuchen(m,z):
    for i in range(6):
        x=-.8+i*.32
        for s in(-1,1):m.rock((x+s*.045,1.76,.62),(.075,.075,.02),sub=2,rough=.02,layer=0,col='#8a5228',flat=False)
        m.rock((x,1.70,.62),(.07,.095,.02),sub=1,rough=.02,layer=0,col='#8a5228',flat=False);m.box((x,1.74,.645),(.09,.02,.01),col='#f6efe2');m.box((x,1.9,.61),(.012,.16,.012),col='#c8343a')
    for k,(x,c) in enumerate(((-.8,'#8a5228'),(-.4,'#c99a5a'),(0,'#f0e6d2'),(.4,'#7a4a26'),(.8,'#d9b36a'))):
        m.box((x,.965,z),(.32,.03,.36),col=W1,layer=1)
        for i in range(7):m.rock((x-.1+(i%3)*.1,1.01+.045*(i>5),z-.1+(i//3)*.1),(.05,.03,.05),sub=1,layer=0,col=c)
    for i in range(6):m.cyl((-.8+i*.32,1.57,-.6),(-.8+i*.32,1.77,-.6),.08,seg=10,col=['#d9e4e8','#e8c9a0','#d98a8a'][i%3],layer=0,capcol='#c8343a')
def spielzeug(m,z):
    for i in range(6):kerze(m,-.95+i*.13,.945,z+.08*(i%2),['#f0e6cc','#c8343a','#3f7045'][i%3],.12+.05*(i%3))
    x=.0;m.box((x,1.12,z),(.26,.12,.09),col='#b9743a',layer=1);[m.box((x+a*.1,1.02,z),(.03,.12,.06),col='#b9743a',layer=1) for a in(-1,1)];m.box((x+.14,1.24,z),(.07,.2,.07),(0,0,-.4),col='#b9743a',layer=1);m.box((x+.2,1.32,z),(.13,.07,.07),col='#b9743a',layer=1);m.box((x-.01,1.19,z),(.12,.03,.1),col='#c8343a')
    for i in range(3):m.box((.45+i*.17,1.0,z-.08),(.13,.11,.13),(0,i*.4,0),col=['#c8343a','#3f6f9a','#d9a83a'][i],layer=0);m.box((.45+i*.17,1.0,z-.08),(.135,.115,.025),(0,i*.4,0),col='#f4f0e6')
    for i in range(8):m.rock((-.85+i*.24,1.75,.62),(.06,.065,.06),sub=2,rough=.02,layer=0,col=['#c8343a','#d9a83a','#dfe5ea','#3f6f9a'][i%4],flat=False);m.box((-.85+i*.24,1.88,.62),(.01,.15,.01),col='#d9d4c8')
    for i in range(5):m.cyl((-.8+i*.4,1.57,-.6),(-.8+i*.4,1.72,-.6),.06,.05,8,col=['#c8343a','#4f7d48'][i%2],layer=0);m.rock((-.8+i*.4,1.78,-.6),(.05,.055,.05),sub=1,layer=0,col='#e8c9a0')
bude('bude_punsch',punsch);bude('bude_lebkuchen',lebkuchen);bude('bude_spiel',spielzeug)
# Marktstand mit Stoffdach für die warmen Feste, Streifenfarbe kommt aus dem Spiel (Platz 1)
def stand(name,ware):
    w,d=2.3,1.5;m=M(name,w=w,d=d)
    for a in(-1,1):m.cyl((a*w/2,0,-d/2),(a*w/2,2.35,-d/2),.05,seg=8,col=W1,layer=1);m.cyl((a*w/2,0,d/2),(a*w/2,2.0,d/2),.05,seg=8,col=W1,layer=1)
    m.box((0,2.33,-d/2),(w+.2,.07,.07),col=W1,layer=1);m.box((0,1.98,d/2),(w+.2,.07,.07),col=W1,layer=1);tresen(m,w-.1,d/2)
    n=10;ww=w+.36
    for i in range(n):
        x=-ww/2+(i+.5)*ww/n;k=dict(slot=1,col='#f4efe4') if i%2 else dict(col='#f2ead8');m.box((x,2.21,-.02),(ww/n+.002,.03,d+.62),(.21,0,0),layer=7,**k);m.box((x,1.93,d/2+.31),(ww/n-.004,.2,.02),layer=7,**k)
    ware(m,d/2-.13);reg(m)
def obst(m,z):
    for k,c in enumerate(('#c23b30','#d9a53a','#7a9a3a','#d9772a')):
        x=-.78+k*.52;m.box((x,1.0,z),(.46,.1,.4),col=W1,layer=1)
        for i in range(12):m.rock((x-.15+(i%4)*.1,1.07+.05*(i>7),z-.12+(i//4%3)*.12),(.055,.052,.055),sub=1,layer=0,col=c)
    crate(m,-.7,-.3,0,.5,.2);crate(m,.7,-.35,0,.55,.1)
    for i in range(8):m.rock((.55+(i%3)*.13,.6,-.45+(i//3)*.13),(.075,.07,.075),sub=1,layer=0,col='#c23b30')
def blumenstand(m,z):
    for k,c in enumerate(('#d8344e','#f0c040','#ffffff','#a45fc0','#f0617a')):
        x=-.88+k*.44;m.loft([(x,.945,z,.09,.09),(x,1.1,z,.13,.13)],col='#b0694a',seg=10)
        for i in range(9):a=i*2.4;q=.13*math.sqrt(i/9);m.rock((x+math.cos(a)*q,1.24-q*.4,z+math.sin(a)*q),(.05,.045,.05),sub=1,layer=0,col=c)
        for i in range(6):a=i*1.05;m.rock((x+math.cos(a)*.1,1.14,z+math.sin(a)*.1),(.06,.05,.06),sub=1,layer=13,col='#4f8a3e')
    for k in range(4):
        x=-.8+k*.53;m.loft([(x,0,.98,.1,.1),(x,.24,.98,.15,.15)],col='#8a9aa4',seg=10)
        for i in range(8):a=i*2.4;q=.15*math.sqrt(i/8);m.rock((x+math.cos(a)*q,.42-q*.5,.98+math.sin(a)*q),(.055,.05,.055),sub=1,layer=0,col=['#f0c040','#d8344e','#ffffff','#a45fc0'][k])
        for i in range(5):a=i*1.26;m.rock((x+math.cos(a)*.1,.3,.98+math.sin(a)*.1),(.07,.06,.07),sub=1,layer=13,col='#4f8a3e')
def speisen(m,z):
    for i in range(7):m.rock((-.85+i%4*.19,1.02+.1*(i>3),z+(.05 if i%2 else -.07)),(.12,.07,.09),sub=2,layer=0,col=['#c98f4a','#b9743a','#d9a55a'][i%3],flat=False)
    for k in range(2):m.cyl((.05+k*.3,.945,z),(.05+k*.3,1.06,z),.13,seg=14,col='#e8c050',layer=0,capcol='#f0d070')
    for i in range(7):tasse(m,.55+i%4*.11,.945,z-.1+(i//4)*.14,'#a8937a')
    for i in range(5):m.beam((-.7+i*.13,1.86,.62),(-.7+i*.13,1.6,.62),.045,.045,col='#8a3a2c',layer=0)
    props_barrel(m,.7,-.2,0,.85);props_barrel(m,.1,-.4,0,.8)
stand('stand_obst',obst);stand('stand_blumen',blumenstand);stand('stand_speisen',speisen)
# Festtisch mit zwei Bänken
m=M('festtisch',w=1.9,d=1.6);[m.box((0,.74,-.24+i*.16),(1.8,.045,.15),col=W3 if i%2 else W1,layer=1) for i in range(4)]
for a in(-1,1):m.beam((a*.7,.0,-.28),(a*.7,.72,.2),.06,.06,col=W2);m.beam((a*.7,.0,.28),(a*.7,.72,-.2),.06,.06,col=W2)
for z in(-.62,.62):m.box((0,.42,z),(1.8,.05,.26),col=W3,layer=1);[m.box((a*.7,.2,z),(.06,.4,.2),col=W2,layer=1) for a in(-1,1)]
[tasse(m,x,.765,zz,'#a8937a') for x,zz in((-.6,.15),(-.1,-.15),(.35,.14),(.7,-.1))];m.rock((.05,.81,.08),(.13,.06,.08),sub=2,layer=0,col='#c98f4a',flat=False);kerze(m,-.3,.765,0);reg(m)
# Bunte Wimpel, zwei Meter breit
m=M('wimpel',w=2,d=.1);YY=lambda x:-.2*(1-x*x)
for i in range(10):x0=-1+i*.2;m.beam((x0,YY(x0),0),(x0+.2,YY(x0+.2),0),.012,.012,col='#e8e0d0',layer=0)
for i in range(9):x=-.9+i*.225;y=YY(x);m.quad([(x-.075,y,0),(x+.075,y,0),(x+.006,y-.2,0),(x-.006,y-.2,0)],['#d8344e','#f0c040','#3f8fc0','#f4efe4','#5fa04a'][i%5],layer=7,two=True)
reg(m,ground=False)
# Festbaum im Frühling und zur Sommersonnenwende: Stange mit Kränzen und Bändern
m=M('maibaum',w=1.2,d=1.2);m.cyl((0,-.3,0),(0,6.6,0),.11,.07,10,col='#efe6d2',layer=1)
for i in range(9):y=.4+i*.68;m.cyl((0,y,0),(0,y+.22,0),.114-.0042*i,seg=10,col='#3f7fb0' if i%2 else '#c8343a',layer=0,cap=0)
for y,r in((5.3,.75),(4.3,1.0)):
    for i in range(26):a=i/26*6.283;m.rock((math.cos(a)*r,y,math.sin(a)*r),(.12,.09,.12),sub=1,layer=13,col='#4f8a3e' if i%2 else '#5f9a45')
    for i in range(13):a=i/13*6.283+.1;m.rock((math.cos(a)*r*1.06,y+.06,math.sin(a)*r*1.06),(.055,.05,.055),sub=1,layer=0,col=['#d8344e','#f0c040','#ffffff'][i%3])
    for i in range(4):a=i*1.571+.4;m.beam((math.cos(a)*r,y,math.sin(a)*r),(0,y+.75,0),.02,.02,col='#c8343a' if i%2 else '#f4efe4',layer=0)
    for i in range(8):a=i*.785+.2;m.box((math.cos(a)*r,y-.45,math.sin(a)*r),(.05,.8,.012),(0,1.571-a,0),col=['#d8344e','#f0c040','#3f8fc0','#f4efe4'][i%4],layer=7)
for i in range(9):a=i*.698;m.rock((math.cos(a)*.14,6.65+.1*(i%2),math.sin(a)*.14),(.16,.18,.16),sub=1,layer=13,col='#4f8a3e')
for i in range(10):a=i*.628;m.rock((math.cos(a)*.34,.08,math.sin(a)*.34),(.13,.1,.12),sub=1,layer=8,col='#a29c90')
reg(m,ground=False)
# Erntegaben: Strohballen, Kürbisse, Garben
m=M('erntegaben',w=2.4,d=2)
for x,y,z,r in((-.5,.24,-.35,.1),(.55,.24,-.4,-.15),(.02,.7,-.38,.05)):m.box((x,y,z),(1.0,.46,.55),(0,r,0),col='#d8b65a',layer=3,bev=.06);[m.box((x+a*.25,y,z),(.03,.475,.565),(0,r,0),col='#8a5a2a') for a in(-1,1)]
for x,z,s in((-.75,.35,.26),(-.25,.55,.19),(.3,.4,.3),(.82,.5,.2),(.55,.78,.14)):
    for i in range(8):a=i*.785;m.rock((x+math.cos(a)*s*.42,s*.72,z+math.sin(a)*s*.42),(s*.62,s*.74,s*.62),sub=2,rough=.03,layer=0,col='#d9772a' if i%2 else '#cf6a22',flat=False)
    m.beam((x,s*1.38,z),(x+.03,s*1.75,z),.045,.045,col='#5f7a3a',layer=1)
for x in(-1.05,1.1):
    for i in range(16):a=i*2.4;q=.13*math.sqrt(i/16);m.beam((x+math.cos(a)*q,0,-.2+math.sin(a)*q),(x+math.cos(a)*q*1.9,1.15,-.2+math.sin(a)*q*1.9),.022,.022,col='#d8b048',layer=3);m.rock((x+math.cos(a)*q*2,1.22,-.2+math.sin(a)*q*2),(.03,.09,.03),sub=1,layer=0,col='#c99a3a')
    m.cyl((x,.5,-.2),(x,.58,-.2),.2,seg=10,col='#8a3a2c',layer=7,cap=0)
reg(m)
L=MODELS[N0:]
if __name__=='__main__':
    from lib import dump
    for m in L:
        for k in('cls','ctr'):m.meta.pop(k,None)
    c=dump(L,'/tmp/fest.json');A=json.load(open('../game/models.json'));A.update(json.load(open('/tmp/fest.json')));open('../game/models.json','w').write('{\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,separators=(',',':')) for k,v in A.items())+'\n}');print(c)
