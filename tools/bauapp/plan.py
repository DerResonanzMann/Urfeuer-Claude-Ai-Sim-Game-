#!/usr/bin/env python3
"""Welche Gebäude das Spiel braucht und wie sie aus Teilen der Bauapp entstehen. Maße in Metern, Tür nach +z."""
import json,math,sys
L=[]
EF={'efh_a':(10,[[(4,4,1),(4,4,1),(6,4,1)],[(6,4,1),(6,4,2),(6,6,2)],[(6,4,2),(6,6,2),(6,6,3)],[(8,6,1),(8,6,2),(8,6,2)],[(8,6,1),(8,6,2),(8,6,3)]]),
'efh_b':(8,[[(4,4,1),(4,4,1),(4,6,1)],[(4,6,1),(6,6,1),(6,6,2)],[(6,6,2),(4,6,3),(6,6,3)],[(6,6,2),(8,6,2),(6,6,3)],[(6,6,2),(8,6,2),(6,6,3)]]),
'efh_c':(9,[[(4,4,1),(4,4,1),(6,6,1)],[(6,6,1),(8,4,1),(8,6,1)],[(8,4,1),(8,4,2),(8,6,2)],[(10,6,1),(8,8,1),(10,6,2)],[(10,6,1),(8,8,1),(10,6,2)]])}
MF={'mfh_a':(4,[None,[(6,6,2),(6,6,2),(6,6,3)],[(6,6,3),(8,6,3),(8,6,4)],[(10,8,4),(10,8,5),(10,8,6)],[(10,10,7),(10,10,8),(10,10,9)]]),
'mfh_b':(5,[None,[(6,6,2),(6,6,3),(6,6,3)],[(6,6,3),(6,6,4),(6,6,4)],[(8,8,4),(8,8,5),(8,8,6)],[(8,10,7),(8,10,8),(8,10,10)]]),
'mfh_c':(6,[None,[(8,6,2),(8,4,2),(8,6,2)],[(8,6,2),(8,6,3),(8,4,3)],[(12,8,3),(12,8,4),(12,8,5)],[(12,10,5),(12,10,6),(12,10,7)]])}
H0=dict(art='haus',mehr=0,innen=0,garten=0,zaun=0,fassade=0,fenster='raum',alter=.12,moos=0,krumm=35)
def H(z,s,w,d,e,seed=10,**k):return {**H0,'zeitalter':z,'stufe':s,'w':w,'d':d,'e':e,'seed':seed,**k}
def add(n,base=None,plus=(),**k):L.append({'datei':n,**(base or {}),'plus':[list(p) for p in plus],**k})
for m,G in((0,EF),(1,MF)):
    for n,(sd,D) in G.items():
        for z in range(5):
            if not D[z]:continue
            for l in range(3):
                if (z,l)==(0,0):continue
                w,d,e=D[z][l];add(f'{n}_z{z}_s{l+1}',H(z,l+1,w,d,e,sd,mehr=m),NUR=1)
# Zelte: sechs Formen
ZT=[[4.3,3.9,4.3],[4.2,3.4,4.2],[5.0,3.4,4.0],[4.6,2.3,4.3],[4.4,2.3,4.2],[4.6,2.5,4.6]]
for i,d in enumerate(ZT):add('zelt_'+'abcdef'[i],None,[('zelt',0,0,0,0,d,{'e':99,**({'zt':i} if i else {})}),('fellbett',-.75,0,-.4,14,[.8,.24,1.7]),('fellbett',.75,0,-.4,-14,[.8,.24,1.7])],zeitalter=0,stufe=1)
def dach(w,d,h,y=2.6,n=3,t='satteldach',pf='pfosten',r=0,s=.24,mitte=0):
    """Offenes Dach auf Pfosten"""
    P=[(pf,-w/2+i*w/(n-1),0,q*d/2,0,[s,y,s]) for i in range(n) for q in(-1,1)]+[('traeger',0,y-.02,q*d/2,0,[w+.3,.2,.22]) for q in(-1,1)]
    return P+[(t,0,y+.15,0,r,[w,h,d] if r%180==0 else [d,h,w],{'e':99})]
def stapel(t,x,z,r,d,nx=1,ny=1,dx=0,dy=0):return [(t,x+i*dx,k*dy,z,r,d) for i in range(nx) for k in range(ny)]
A=add
A('feuer',None,[('feuer',0,0,0,0,[1.25,.7,1.25])],zeitalter=0,stufe=1)
A('lager0',None,dach(5,3.4,1.2,2.3)+[('kiste',-1.8,0,-.7,8,[.8,.7,.8]),('kiste',-1.7,.7,-.7,20,[.6,.5,.6]),('fass',-.6,0,-.9,0),('fass',.1,0,-1,0),('sack',1,0,-.8,15),('holzstapel',1.9,0,.3,90,[1.8,1,.7]),('korbw',-1.7,0,.8,0,[1.1,.5,.55])],zeitalter=0,stufe=2)
A('lager1',H(0,3,6,4,1,12,fensterzahl=0),[('kiste',2.1,0,2.8,10),('kiste',2.2,.8,2.8,30,[.7,.6,.7]),('fass',1.2,0,2.7,0),('sack',-2.6,0,2.7,0),('holzstapel',-3.6,0,0,90,[2.4,1.2,.7])],NUR=1)
A('brunnen',None,[('brunnen',0,0,0,0,[1.9,2.7,1.9])],zeitalter=1)
A('jagd',H(0,3,4,4,1,9,fensterzahl=20),[('gestell',2.9,0,1.0,70,[1.7,1.6,.8]),('fischg',2.8,0,-.9,90,[1.8,1.6,.8]),('fass',-1.7,0,2.7,0,[.6,.8,.6]),('holzstapel',-2.75,0,-.3,90,[1.8,1,.6])],NUR=1)
A('schmiede',H(1,2,4,4,1,10,b='w:schmied'),mitte=1,weg='^aush',xmax=2.5)
A('schmiede_z2',H(2,2,4,4,1,9,b='w:schmied'),mitte=1,weg='^aush',xmax=2.5)
A('schneider',H(1,2,4,4,1,9,b='w:schneider'),mitte=1,xmax=2.5)
A('baeckerei',H(1,2,4,4,1,8,b='w:baecker'),mitte=1,xmax=2.5)
A('baeckerei_z2',H(2,2,4,4,1,8,b='w:baecker'),mitte=1,xmax=2.5)
A('zimmerei',H(1,2,4,4,1,7,b='w:tischler'),mitte=1,xmax=2.5)
A('tischlerei',H(2,2,4,4,1,10,b='w:tischler'),mitte=1,xmax=2.5)
A('raeucher',H(1,1,4,4,1,11,b='w:fischer',fensterzahl=10),[('schornstein',1.1,3.9,-.6,0,[1,2.6,1])],mitte=1,xmax=2.5)
A('gasthaus',H(1,3,6,6,2,10,b='l:cafe'))
A('gasthaus_z3',H(3,2,8,6,2,10,b='l:cafe'))
A('saegewerk',None,dach(7.6,5,2,2.9,4)+[('saegeb',-1.2,0,.35,0,[1.9,.95,.8]),('traeger',-1.2,.95,.35,90,[2.6,.3,.3]),('werkbank',1.7,0,-1.6,0),('bretter9',2.7,0,.6,90,[2.6,1,.9]),('bretter9',1.4,0,1.1,90,[2.4,.6,.8]),('holzstapel',-3,0,-1.4,90,[2.4,1.3,.9]),('traeger',-2.9,.0,1.6,90,[2.6,.42,.42]),('traeger',-2.4,.0,1.6,90,[2.6,.42,.42]),('traeger',-2.65,.38,1.6,90,[2.6,.4,.4])],zeitalter=1,stufe=2)
A('steinmetz',None,dach(6.2,4.6,1.7,2.7,3)+[('steinwall',0,0,-2.3,0,[6.2,1.6,.4]),('werkbank',1.7,0,.6,0),('quader',1.7,.95,.6,8,[.7,.5,.5],{'m':{'wall':'stein_7'}}),('quader',-1.9,0,-.9,5,[1.1,.7,.8],{'m':{'wall':'stein_8'}}),('quader',-1.8,.7,-.9,-8,[.9,.55,.7],{'m':{'wall':'stein_7'}}),('quader',-2.0,0,1.1,14,[.9,.6,.7],{'m':{'wall':'stein_7'}}),('fels',.1,0,-1.1,40,[1.4,1,1.2]),('schleif',2.6,0,-1.1,90)],zeitalter=1,stufe=2)
A('scheune',H(0,3,8,6,1,10,fensterzahl=0),[('sack',2.9,0,3.7,0,[1.2,.8,.8]),('karren',-2.8,0,4.0,70),('korbw',1.5,0,3.6,0)],NUR=1)
A('halle',H(1,3,10,8,2,10),[('wimpel',0,3.1,4.45,0,[4,.6,.2]),('fackel',-1.6,0,5.0,0),('fackel',1.6,0,5.0,0)])
A('mine',None,[('fels',-1.9,0,-.9,20,[2.8,3.2,3.0]),('fels',1.9,0,-1.0,200,[2.8,3.0,3.0]),('fels',0,1.9,-1.2,80,[3.6,2.6,3.0]),('fels',0,0,-2.1,10,[3.4,3.2,1.6]),('quader',0,0,-.35,0,[1.9,2.1,.3],{'m':{'wall':'gummi'},'f':{'wall':'#0b0a09'}})]+[(('pfosten'),q*1.05,0,z,0,[.26,2.2,.26]) for q in(-1,1) for z in(.1,1.2)]+[('traeger',0,2.2,z,0,[2.6,.28,.3]) for z in(.1,1.2)]+[('platt',0,2.48,.65,0,[2.5,.08,1.5]),('gleis',0,0,1.1,90,[2.0,.18,1.1]),('fackel',1.55,0,1.7,0,[.3,1.7,.3]),('fels',-2.0,0,1.5,30,[.9,.6,.8]),('kiste',2.1,0,.9,15,[.8,.6,.8])],zeitalter=1,stufe=2)
A('markt',H(1,3,8,6,1,10,b='m:gemuese'),mitte=1)
A('markt_z3',H(3,3,8,6,1,10,b='m:obst'),mitte=1)
A('muehle',None,[('rundwand',0,0,0,0,[4.3,6.6,4.3]),('kegeldach',0,6.6,0,0,[5.0,2.7,5.0],{'e':99}),('sack',2.2,0,1.6,40),('kiste',-2.0,0,1.8,20,[.7,.6,.7])],zeitalter=1,stufe=3)
A('schule',H(2,2,6,6,1,8),[('quader',0,5.9,.6,0,[1.5,1.5,1.5],{'e':99,'m':{'wall':'ziegel_3'}}),('kegeldach',0,7.4,.6,0,[2.1,1.9,2.1],{'e':99})])
def burg():
    P=[]
    for x in(-4.1,4.1):
        for z in(-3.3,3.3):P+=[('rundwand',x,0,z,0,[2.7,7.2,2.7],{'m':{'wall':'mauer'}}),('zinnen',x,7.2,z,0,[3.0,1,3.0],{'e':99,'m':{'wall':'mauer'}})]
    for z in(-3.3,):P+=[('quader',0,0,z,0,[5.8,5,.9],{'m':{'wall':'mauer'}})]+[('quader',-2.4+i*1.2,5,z,0,[.7,.7,.9],{'m':{'wall':'mauer'}}) for i in range(5)]
    for x in(-4.1,4.1):P+=[('quader',x,0,0,0,[.9,5,4.2],{'m':{'wall':'mauer'}})]+[('quader',x,5,-1.5+i*1.0,0,[.9,.7,.6],{'m':{'wall':'mauer'}}) for i in range(4)]
    P+=[('quader',q*2.2,0,3.3,0,[1.5,5,.9],{'m':{'wall':'mauer'}}) for q in(-1,1)]+[('quader',0,3,3.3,0,[3,2,.9],{'m':{'wall':'mauer'}}),('bogen',0,0,3.3,0,[3,3,1])]+[('quader',-2.4+i*1.2,5,3.3,0,[.7,.7,.9],{'m':{'wall':'mauer'}}) for i in range(5)]
    return P+[('fackel',-1.9,0,4.1,0),('fackel',1.9,0,4.1,0)]
A('burg',H(1,2,4,4,3,8,fensterzahl=30,krumm=0),burg(),NUR=1)
for z in(1,2,3,4):A(f'laterne_z{z}',None,[('laterne',0,0,0,0,[.5,3 if z<3 else 3.9,.5])],zeitalter=z,stufe=2)
R=lambda x,z,r,d,**k:[('pfl',x,0,z,r,None,k)]
# Schmuck und kleine Bauten
A('springbrunnen',None,[('zylinder',0,0,0,0,[3.7,.55,3.7],{'m':{'wall':'stein_7'}}),('zylinder',0,.5,0,0,[3.3,.08,3.3],{'m':{'wall':'glas'},'f':{'wall':'#3f7f9c'}}),('zylinder',0,.5,0,0,[.5,1.1,.5],{'m':{'wall':'stein_7'}}),('zylinder',0,1.6,0,0,[1.5,.16,1.5],{'m':{'wall':'stein_7'}}),('zylinder',0,1.7,0,0,[.3,.6,.3],{'m':{'wall':'stein_7'}}),('kugel',0,2.25,0,0,[.36,.36,.36],{'m':{'wall':'stein_7'}})],zeitalter=2)
A('pavillon',None,[('zylinder',0,0,0,0,[4.4,.22,4.4],{'m':{'wall':'stein_7'}})]+[('saeule',1.75*math.cos(i*math.pi/3),.22,1.75*math.sin(i*math.pi/3),0,[.3,2.5,.3]) for i in range(6)]+[('kegeldach',0,2.7,0,0,[4.7,1.7,4.7],{'e':99}),('bank',0,.22,-1.1,0)],zeitalter=2)
A('blumenbogen',None,[('pfosten',-1.05,0,0,0,[.16,2.3,.16]),('pfosten',1.05,0,0,0,[.16,2.3,.16]),('traeger',0,2.3,-.15,0,[2.6,.12,.12]),('traeger',0,2.3,.15,0,[2.6,.12,.12]),('blumen',-.7,2.42,0,0,[1.1,.4,.3]),('blumen',.6,2.42,0,0,[1.1,.4,.3])],zeitalter=1)
for i,s in enumerate((3,8,14)):A('blumenkuebel_'+'abc'[i],None,[('kuebel',0,0,0,0,[.62,1.1,.62],{'s':s*101})],zeitalter=(1,2,3)[i])
A('wegweiser',None,[('pfosten',0,0,0,0,[.14,2.1,.14]),('quader',.32,1.65,.06,0,[.8,.2,.05],{'m':{'wall':'bretter'}}),('quader',-.28,1.35,.06,8,[.75,.2,.05],{'m':{'wall':'holz_6'}})],zeitalter=1)
A('vogelbad',None,[('zylinder',0,0,0,0,[.42,.1,.42],{'m':{'wall':'stein_7'}}),('zylinder',0,.1,0,0,[.16,.62,.16],{'m':{'wall':'stein_7'}}),('zylinder',0,.72,0,0,[.8,.13,.8],{'m':{'wall':'stein_7'}}),('zylinder',0,.83,0,0,[.66,.04,.66],{'m':{'wall':'glas'},'f':{'wall':'#3f7f9c'}})],zeitalter=2)
for i in range(2):A('parkbank_'+'ab'[i],None,[('bank',0,0,0,0,[1.5,.5,.45]),('quader',0,.55,-.2,0,[1.5,.32,.05],{'m':{'wall':('bretter','holz_7')[i]}}),('quader',-.6,.4,-.2,0,[.06,.4,.05],{'m':{'wall':'balken'}}),('quader',.6,.4,-.2,0,[.06,.4,.05],{'m':{'wall':'balken'}})],zeitalter=(1,3)[i])
for i in range(3):A('beet_'+'abc'[i],None,[('beet',0,0,0,0,[1.9,.5,.65],{'s':i*77+5})],zeitalter=(1,2,3)[i])
A('fahne',None,[('pfosten',0,0,0,0,[.12,4.2,.12]),('quader',.42,3.1,0,0,[.75,1.0,.03],{'m':{'wall':'stoff'},'f':{'wall':'#a83a32'}})],zeitalter=1)
A('mast',None,[('zylinder',0,0,0,0,[.24,7,.24],{'m':{'wall':'balken'}}),('quader',0,6.55,0,0,[1.9,.13,.13],{'m':{'wall':'balken'}})]+[('zylinder',x,6.68,0,0,[.09,.16,.09],{'m':{'wall':'marmor_2'}}) for x in(-.8,.28,.8)],zeitalter=3)
A('hydrant',None,[('zylinder',0,0,0,0,[.3,.62,.3],{'m':{'wall':'bemalt'},'f':{'wall':'#b3261e'}}),('kugel',0,.55,0,0,[.3,.26,.3],{'m':{'wall':'bemalt'},'f':{'wall':'#b3261e'}}),('zylinder',0,.32,0,0,[.44,.12,.12],{'m':{'wall':'bemalt'},'f':{'wall':'#b3261e'}})],zeitalter=3)
# Läden je Zeitalter
for k,b in(('kraemer','l:lebensmittel'),('waren','l:kleidung'),('blumen','l:blumen')):
    for z in(1,2,3):A(f'{k}_z{z}',H(z,2,4 if z<3 else 6,4,1 if z>2 or k=='blumen' else 2,{'kraemer':8,'waren':9,'blumen':10}[k],b=b))
A('schmelze',None,dach(5.8,4.6,1.6,2.9,3)+[('ziegelm',0,0,-2.3,0,[5.8,2.4,.3]),('ofen',-1.5,0,-1.1,0,[1.9,3.4,1.7]),('esse',.8,0,-1.2,0),('trog',2.3,0,-.2,90),('amboss',.4,0,.8,0),('kiste',2.2,0,1.5,20),('sack',-2.3,0,1.4,0)],zeitalter=2,stufe=2)
A('ziegelei',None,dach(7.6,5.2,1.8,2.9,4)+[('ofen',-2.4,0,-1.2,0,[2.0,3.6,1.9]),('ofen',-.3,0,-1.4,0,[1.7,2.8,1.6]),('werkbank',1.6,0,.3,0),('regalw',2.9,0,-1.6,0,[1.6,1.8,.5],{'wa':'krug'})]+stapel('ziegelm',2.9,1.0,90,[1.6,.8,.5])+stapel('ziegelm',-2.8,1.6,0,[1.5,.7,.5]),zeitalter=2,stufe=2)
A('glashuette',H(2,2,4,4,1,9,b='w:toepfer'),mitte=1,xmax=2.5)
A('bahnhof',H(2,2,10,4,2,10),[('platt',0,-.02,3.9,0,[12.2,.2,3.4],{'m':{'wall':'pflaster_9'}})]+[('saeule',-5.4+i*2.7,.1,4.9,0,[.3,2.9,.3]) for i in range(5)]+[('pultdach',0,3.0,3.7,0,[12.2,.6,3.2],{'e':99}),('bank',-3.4,.15,2.9,0),('bank',3.4,.15,2.9,0),('laterne',-5.9,.15,5.2,0),('laterne',5.9,.15,5.2,0)],mitte=1)
def koppel(w,d,t='zaun'):
    P=[];n=round(w/2);m=round(d/2)
    for i in range(n):P.append((t,-w/2+(i+.5)*w/n,0,-d/2,0,[w/n,1.1,.15]));
    for i in range(n):
        if abs(-w/2+(i+.5)*w/n)>1.1:P.append((t,-w/2+(i+.5)*w/n,0,d/2,0,[w/n,1.1,.15]))
    for i in range(m):P+= [(t,q*w/2,0,-d/2+(i+.5)*d/m,90,[d/m,1.1,.15]) for q in(-1,1)]
    return P
A('viehhof',None,koppel(11.8,8.8,'lattenz')+[('pfosten',x,0,z,0,[.22,2.3,.22]) for x in(-5.4,-2.6) for z in(-4,-1.8)]+[('pultdach',-4,2.2,-2.9,0,[3.4,.7,2.8],{'e':99}),('trog',-4,0,-2.2,0),('sack',-5,0,-3.6,0),('trog',4,0,-3.6,0)],zeitalter=1,stufe=2)
A('stall',H(0,3,8,4,1,9,fensterzahl=10),[('trog',2.6,0,2.8,0),('sack',-2.9,0,2.8,0),('lattenz',3.0,0,3.3,0),('karren',-1.2,0,3.4,80)],NUR=1)
A('waffenkammer',H(1,2,6,4,1,11,fensterzahl=20),[('gestell',2.2,0,2.7,0,[1.4,1.4,.6]),('fackel',-1.8,0,2.8,0),('schild',-2.4,0,2.9,0),('kiste',2.9,0,2.9,10)],NUR=1)
A('kaserne',H(1,2,10,6,1,10),[('fackel',-1.6,0,3.8,0),('fackel',1.6,0,3.8,0),('gestell',-3.6,0,3.8,0,[1.6,1.5,.6]),('fass',4,0,3.7,0),('wimpel',0,3.0,3.5,0,[3,.5,.2])],NUR=1)
A('kaserne_z3',H(3,2,10,6,2,9),[],NUR=1)
def turm(z):
    s=dict(m={'wood':'balken'}) if z<3 else {}
    P=[('pfosten',x,0,q,0,[.26,6.6,.26]) for x in(-1.2,1.2) for q in(-1.2,1.2)]+[('traeger',0,y,q*1.2,0,[2.7,.16,.16]) for y in(1.6,3.2) for q in(-1,1)]+[('traeger',q*1.2,y,0,90,[2.7,.16,.16]) for y in(1.6,3.2) for q in(-1,1)]+[('boden',0,4.4,0,0,[3,.14,3])]+[('gelaender',0,4.5,q*1.42,0,[2.9,.95,.1]) for q in(-1,1)]+[('gelaender',q*1.42,4.5,0,90,[2.9,.95,.1]) for q in(-1,1)]+[('kegeldach' if z<3 else 'flachdach',0,6.6,0,0,[3.4,1.6 if z<3 else .3,3.4],{'e':99})]
    return P+[('pfosten',x,0,1.55,0,[.09,4.6,.09]) for x in(-.25,.25)]+[('traeger',0,.4+i*.42,1.55,0,[.5,.06,.06]) for i in range(10)]
A('wachturm',None,turm(1),zeitalter=1);A('wachturm_z3',None,turm(3),zeitalter=3)
A('statue',None,[('quader',0,0,0,0,[2.0,.35,2.0],{'m':{'wall':'stein_7'}}),('quader',0,.35,0,0,[1.4,.95,1.4],{'m':{'wall':'stein_7'}}),('figur',0,1.3,0,0,[.85,2.3,.55],{'gold':1})],zeitalter=2)
# Moderne
A('supermarkt',H(3,3,12,8,1,10,b='l:lebensmittel',fl=1),[('kistew',4.3,0,4.9,0)])
A('klinik',H(3,3,12,8,3,4,fl=1),[('quader',4.6,8.0,4.2,0,[.45,1.5,.12],{'m':{'wall':'bemalt'},'f':{'wall':'#c8281e'}}),('quader',4.6,8.52,4.2,0,[1.5,.45,.13],{'m':{'wall':'bemalt'},'f':{'wall':'#c8281e'}})],weg='^(solar|liege|schirm2)')
A('rathaus',H(2,3,10,8,2,9),[('saeule',x,.5,4.7,0,[.42,3,.42]) for x in(-2.6,-1.0,1.0,2.6)]+[('platt',0,3.5,4.6,0,[6.4,.24,1.5],{'m':{'wall':'stein_7'}})]+[('pfosten',q*5.4,0,4.9,0,[.12,5.2,.12]) for q in(-1,1)]+[('quader',q*5.4+.45,4.0,4.9,0,[.8,1.0,.03],{'m':{'wall':'stoff'},'f':{'wall':'#2f5d9a'}}) for q in(-1,1)])
A('kraftwerk',H(3,1,10,8,1,9,fensterzahl=20,fl=1),[('zylinder',x,0,-2.2,0,[1.7,11,1.7],{'m':{'wall':'ziegel_4'}}) for x in(6.0,)]+[('zylinder',6.0,10.2,-2.2,0,[1.8,.6,1.8],{'m':{'wall':'beton_2'}}),('zylinder',6.0,0,1.3,0,[2.4,3.2,2.4],{'m':{'wall':'metall_4'}}),('zylinder',6,2.4,-.4,90,[2.4,.4,.4],{'m':{'wall':'metall_4'},'q':[0,0,0]}),('tonnendach',-1,3.7,0,0,[6,1.4,6],{'e':99}),('rad',0,3.9,3.3,0)],weg='^solar',mitte=1)
A('windrad',None,[('zylinder',0,0,0,0,[1.5,.3,1.5],{'m':{'wall':'beton_2'}})]+[('quader',0,12.0,-.1,0,[.75,.8,2.2],{'m':{'wall':'bemalt'}})]+[('kegel' if 0 else 'zylinder',0,.3+i*2.35,0,0,[.62-i*.05,2.36,.62-i*.05],{'m':{'wall':'bemalt'}}) for i in range(5)],zeitalter=3)
A('forsthof',H(3,1,8,6,1,10,fl=1,fensterzahl=30),[('garage',5.6,0,0,0,[3.4,3,5.6]),('holzstapel',-5.0,0,1.2,90,[2.8,1.4,.9]),('bretter9',-5.1,0,-1.6,90,[2.4,1,.9])],mitte=1)
A('steinwerk',H(3,1,8,6,1,8,fl=1,fensterzahl=30),[('garage',5.6,0,0,0,[3.4,3,5.6]),('quader',-5.0,0,1.4,5,[1.4,.9,1],{'m':{'wall':'stein_7'}}),('quader',-5.1,0,0,-6,[1.2,.8,1],{'m':{'wall':'stein_8'}}),('quader',-5.0,.9,1.3,12,[1,.7,.8],{'m':{'wall':'stein_8'}}),('fels',-5.0,0,-1.9,0,[1.6,1.1,1.4])],mitte=1)
A('agrarhof',H(3,1,8,6,1,9,fl=0,fensterzahl=30),[('garage',5.6,0,0,0,[3.4,3,5.6]),('zylinder',-5.3,0,-.8,0,[2.2,5.2,2.2],{'m':{'wall':'metall_4'}}),('kegeldach',-5.3,5.2,-.8,0,[2.4,.9,2.4],{'e':99}),('sack',-5.0,0,1.6,0)],mitte=1)
A('wasserwerk',H(3,1,6,6,1,9,fl=1,fensterzahl=30),[('zylinder',4.6,0,-1.2,0,[2.6,2.8,2.6],{'m':{'wall':'metall_4'}}),('zylinder',4.6,0,1.7,0,[2.4,2.2,2.4],{'m':{'wall':'metall_4'}}),('quader',3.4,.6,-1.2,0,[1.2,.3,.3],{'m':{'wall':'metall_7'}})],mitte=1)
A('polizei',H(3,2,8,6,2,8,fl=1),[('garage',5.6,0,0,0,[3.2,3,5.6]),('quader',0,3.2,3.35,0,[3.4,.55,.12],{'m':{'wall':'bemalt'},'f':{'wall':'#1f4fa0'}}),('laterne',-3.4,0,3.9,0,[.5,3.4,.5])],weg='^(solar|liege|schirm2)',mitte=1)
A('feuerwehr',H(3,1,6,6,2,10,fl=1),[('garage',4.8,0,.2,0,[3.4,3.4,6]),('garage',8.2,0,.2,0,[3.4,3.4,6]),('quader',-4.2,0,-1.4,0,[2.4,9.5,2.4],{'m':{'wall':'ziegel_4'}}),('quader',-4.2,9.5,-1.4,0,[2.8,.25,2.8],{'m':{'wall':'beton_2'}}),('quader',6.5,3.45,3.3,0,[4.6,.5,.12],{'m':{'wall':'bemalt'},'f':{'wall':'#b3261e'}})],weg='^solar',mitte=1)
A('haltestelle',None,[('quader',0,0,0,0,[3,.1,1.5],{'m':{'wall':'beton_2'}}),('glasbruest',0,.1,-.6,0,[2.7,2.1,.06]),('pfosten',-1.35,.1,-.6,0,[.1,2.4,.1]),('pfosten',1.35,.1,-.6,0,[.1,2.4,.1]),('pfosten',-1.35,.1,.45,0,[.08,2.4,.08]),('pfosten',1.35,.1,.45,0,[.08,2.4,.08]),('quader',0,2.45,-.05,0,[3.0,.12,1.5],{'m':{'wall':'metall_7'}}),('bank',0,.1,-.3,0,[1.7,.5,.4])],zeitalter=3)
A('tankstelle',H(3,1,6,4,1,8,fl=1,b='l:cafe'),[('saeule',x,0,z,0,[.34,4.2,.34]) for x in(-3.2,3.2) for z in(4.2,7.6)]+[('quader',0,4.2,5.9,0,[8,.5,5],{'m':{'wall':'bemalt'}}),('quader',0,4.3,8.45,0,[8,.3,.1],{'m':{'wall':'bemalt'},'f':{'wall':'#c8281e'}})]+[('saule',x,.12,5.9,0,[.7,1.7,.5]) for x in(-1.9,1.9)]+[('quader',x,0,5.9,0,[1.2,.14,2.6],{'m':{'wall':'beton_2'}}) for x in(-1.9,1.9)],weg='^(stehtisch|stuhl|schirm2|solar)',mitte=1)
A('flugplatz',None,[('quader',-32.25+i*21.5,-.04,6,0,[21.5,.09,9],{'m':{'wall':'beton_3'}}) for i in range(4)]+[('quader',0,-.04,-2.5,0,[34,.08,9],{'m':{'wall':'beton_2'}})]+[('quader',-38+i*8.4,.05,6,0,[3.6,.03,.3],{'m':{'wall':'bemalt'}}) for i in range(10)]+[('quader',0,0,-9,0,[16,4.2,5.4],{'m':{'wall':'bemalt'}}),('quader',0,1,-6.28,0,[14.6,2.4,.1],{'m':{'wall':'glas'}}),('quader',0,4.2,-9,0,[17,.35,6.4],{'m':{'wall':'metall_7'}}),('quader',11,0,-9.4,0,[2.6,9,2.6],{'m':{'wall':'beton_2'}}),('quader',11,9,-9.4,0,[4,2.1,4],{'m':{'wall':'glas'}}),('quader',11,11.1,-9.4,0,[4.6,.3,4.6],{'m':{'wall':'metall_7'}}),('tonnendach',-15,3,-9,90,[8,2.4,9],{'e':99}),('quader',-19.4,0,-9,0,[.3,3,8],{'m':{'wall':'metall_4'}}),('quader',-10.6,0,-9,0,[.3,3,8],{'m':{'wall':'metall_4'}}),('quader',-15,0,-12.8,0,[9,3,.3],{'m':{'wall':'metall_4'}})],zeitalter=3)
# Trage, Karre, Särge, Gräber
Q=lambda x,y,z,d,m,f=None,r=0,**k:('quader',x,y,z,r,d,{'m':{'wall':m},**({'f':{'wall':f}} if f else {}),**k})
Z=lambda x,y,z,d,m,f=None,r=0,**k:('zylinder',x,y,z,r,d,{'m':{'wall':m},**({'f':{'wall':f}} if f else {}),**k})
holme=lambda m='balken':[Q(q*.27,.0,0,[.06,.06,2.55],m) for q in(-1,1)]
A('trage_a',None,holme('holz_6')+[Q(0,.02,z,[.62,.05,.06],'holz_6') for z in(-.85,.85)]+[('fellbett',0,.05,0,0,[.52,.1,1.8])],zeitalter=0,alter=0)
A('trage_b',None,holme('balken')+[Q(0,.03,0,[.5,.04,1.85],'stoff','#cdbf9c')],zeitalter=1,alter=0)
A('trage_c',None,holme('metall_4')+[Q(0,.03,0,[.52,.09,1.95],'stoff','#d9641e'),Q(0,.1,.75,[.4,.08,.35],'stoff','#f2f2ee')],zeitalter=3,alter=0)
A('karre',None,[Q(0,.68,0,[.72,.08,2.1],'bretter'),Q(-.36,.76,0,[.05,.18,2.1],'balken'),Q(.36,.76,0,[.05,.18,2.1],'balken')]+[Q(q*.28,.62,0,[.06,.06,3.3],'balken') for q in(-1,1)]+[Q(0,.5,0,[1.0,.08,.08],'balken')]+[('rad',q*.5,0,0,90,[1.05,1.05,.09]) for q in(-1,1)],zeitalter=2,alter=0)
A('sarg_a',None,[Q(0,.0,0,[.62,.36,1.95],'bretter'),Q(0,.36,0,[.68,.05,2.02],'bretter'),Q(0,.41,0,[.42,.07,1.8],'bretter')],zeitalter=1,alter=0)
A('sarg_b',None,[Q(0,.0,0,[.64,.36,1.98],'holz_7','#6b4a35'),Q(0,.36,0,[.72,.05,2.06],'holz_7','#5a3c2a'),Q(0,.41,0,[.5,.09,1.86],'holz_7','#6b4a35'),Q(0,.5,.3,[.07,.02,.9],'gold'),Q(0,.5,.5,[.36,.02,.07],'gold')]+[Q(q*.35,.17,z,[.03,.05,.28],'gold') for q in(-1,1) for z in(-.6,0,.6)],zeitalter=3,alter=0)
A('buendel',None,[('kugel',0,0,0,0,[.56,.4,1.95],{'m':{'wall':'zelthaut_2'}})]+[('kugel',0,-.01,z,0,[w,h,.09],{'m':{'wall':'leder'}}) for z,w,h in((-.5,.52,.38),(0,.6,.44),(.5,.52,.38))],zeitalter=0,alter=0)
A('grab_a',None,[('fels',.0,0,-.95,20,[.62,.75,.42]),('fels',-.35,0,-.8,70,[.4,.32,.36]),('fels',.36,0,-.82,130,[.42,.3,.34])]+[('fels',q*.52,0,-.45+i*.42,i*50,[.28,.2,.3]) for q in(-1,1) for i in range(4)]+[('fels',0,0,1.12,10,[.5,.22,.3])],zeitalter=0)
A('grab_b',None,[('pfosten',0,0,-1.02,0,[.12,1.25,.1]),Q(0,.82,-1.0,[.72,.12,.08],'balken')]+[Q(q*.5,0,.05,[.08,.12,2.0],'balken') for q in(-1,1)]+[Q(0,0,1.05,[1.08,.12,.08],'balken')],zeitalter=1)
A('grab_c',None,[Q(0,0,-1.05,[.86,.16,.4],'stein_7'),Q(0,.16,-1.05,[.7,.82,.17],'stein_7'),Z(0,.63,-1.05,[.7,.17,.7],'stein_7',q=[90,0]),Q(0,.42,-.955,[.46,.3,.02],'stein_8')]+[Q(q*.52,0,.05,[.1,.14,2.0],'stein_8') for q in(-1,1)]+[Q(0,0,1.05,[1.14,.14,.1],'stein_8')],zeitalter=2)
A('grab_d',None,[Q(0,0,-1.05,[1.0,.18,.42],'marmor_2'),Q(0,.18,-1.05,[.84,1.0,.16],'marmor_2'),Q(0,1.18,-1.05,[.1,.42,.1],'marmor_2'),Q(0,1.36,-1.05,[.34,.1,.1],'marmor_2'),Q(0,.5,-.96,[.56,.36,.02],'marmor')]+[Q(q*.54,0,.05,[.1,.16,2.0],'marmor_2') for q in(-1,1)]+[Q(0,0,1.05,[1.18,.16,.1],'marmor_2')],zeitalter=2)
A('grab_e',None,[Q(0,0,-1.05,[1.05,.12,.4],'beton_2'),Q(0,.12,-1.05,[.92,.78,.14],'metall_7','#5a5e66'),Q(0,.42,-.97,[.6,.28,.02],'marmor')]+[Q(q*.54,0,.05,[.07,.1,2.0],'beton_2') for q in(-1,1)]+[Q(0,0,1.05,[1.14,.1,.07],'beton_2'),Z(.36,.0,.8,[.12,.2,.12],'glas','#c22a22')],zeitalter=3)
A('grab_gross',None,[Q(0,0,-1.15,[1.5,.28,.95],'stein_7'),Q(0,.28,-1.15,[1.1,.3,.7],'stein_8'),Q(0,.58,-1.15,[.62,1.9,.5],'stein_7'),Q(0,2.48,-1.15,[.78,.14,.64],'stein_8'),('kugel',0,2.6,-1.15,0,[.46,.46,.46],{'m':{'wall':'gold'}}),Q(0,1.2,-.89,[.42,.6,.03],'marmor')]+[Q(q*.62,0,.05,[.12,.2,2.1],'stein_7') for q in(-1,1)]+[Q(0,0,1.1,[1.36,.2,.12],'stein_7')],zeitalter=2)
A('tor_a',None,[('pfosten',-1.0,0,0,0,[.2,2.3,.2]),('pfosten',1.0,0,0,0,[.2,2.3,.2]),('traeger',0,2.3,0,0,[2.6,.16,.2]),Q(0,1.95,.0,[.9,.3,.06],'bretter')],zeitalter=1)
A('tor_b',None,[Q(q*1.15,0,0,[.5,2.2,.5],'stein_7') for q in(-1,1)]+[Q(q*1.15,2.2,0,[.66,.16,.66],'stein_8') for q in(-1,1)]+[('kugel',q*1.15,2.32,0,0,[.4,.4,.4],{'m':{'wall':'stein_7'}}) for q in(-1,1)],zeitalter=2)
A('strauss',None,[('blumen',0,-.17,0,0,[.55,.36,.26])],zeitalter=1)
# Gärten: 1 Beete und Büsche, 2 Zaun oder Hecke, 3 Bäumchen und Sitzplatz
import random
GD={0:(5,4.4),1:(5.8,5),2:(6.2,5.2),3:(8.2,6.2),4:(8.2,6.2)}
GP=[(['beere','strauch','farn'],['kraeuter','farn'],['birke','hasel']),(['beere','rose','strauch'],['lavendel','kraeuter','margerite'],['apfel','birke']),(['flieder','rosenst','strauch'],['tulpe','hosta','lavendel'],['kirsche','ahorn']),(['rosenst','strauch','flieder'],['lavendel','hosta','tulpe'],['ahorn','kiefer']),(['pampas','strauch','rosenst'],['hosta','lavendel','margerite'],['palme','kiefer'])]
def pf(a,x,z,w=.7,s=1,**k):return ('pfl',round(x,2),0,round(z,2),0,None,{'s':s,'v':{'a':a,'w':w,**k}})
for z in range(5):
    w,d=GD[z];X=w/2+1.55;ZB=-d/2-1.6;ZF=d/2+2.1;bu,bl,ba=GP[z]
    for v in(0,1):
        r=random.Random(z*10+v);sd=1 if v==0 else -1;sn=lambda:r.randrange(9999);GL=[[],[],[]]
        for i in range(3):GL[0].append(pf(bu[(i+v)%3],sd*(w/2+.85+r.random()*.25),-d/2+.8+i*1.35,.5+r.random()*.2,sn(),d=40))
        for i in range(3):GL[0].append(pf(bl[(i+v)%len(bl)],-w/2+1.1+i*(w-1.8)/2.5,-d/2-.8,.7,sn(),n=3,d=40))
        for i in range(2):GL[0].append(pf(bl[(i+1+v)%len(bl)],sd*(w/2-.7-i*1.4),d/2+1.0,.65,sn(),n=3,d=40))
        if z<3:GL[0].append(('fels',-sd*(w/2+.9),0,d/2+.6,40,[.6,.45,.55]))
        else:GL[0]+=[('kuebel',-sd*(w/2+.75),0,d/2+.7,0,[.5,1,.5],{'s':sn()})]
        he=v and z>1;t='lattenz' if z==1 and v else 'zaun';h=1.05
        def reihe(x0,z0,x1,z1):
            D=math.hypot(x1-x0,z1-z0);n=max(1,round(D/1.9));ro=round(math.degrees(math.atan2(-(z1-z0),x1-x0)))
            for i in range(n):
                f=(i+.5)/n;x,zz=x0+(x1-x0)*f,z0+(z1-z0)*f
                GL[1].append(('quader',x,0,zz,ro,[D/n,.95,.42],{'m':{'wall':'laub'},'f':{'wall':'#cfe6a8'}}) if he else (t,x,0,zz,ro,[D/n,h,.14]))
        reihe(-X,ZB,X,ZB);reihe(-X,ZB,-X,ZF);reihe(X,ZB,X,ZF);reihe(-X,ZF,-X+w*.22+.4,ZF);reihe(X-w*.22-.4,ZF,X,ZF)
        GL[2]+=[pf(ba[v],-sd*(X-.7),ZB+.8,.34,sn(),d=42),pf(ba[1-v],sd*(X-.6),ZF-.8,.26,sn(),d=42),('bank',-sd*(w/2+.75),0,.2,90 if sd<0 else 270,[1.4,.48,.42])]
        for t2 in(('gestell',) if z==0 else ('holzstapel','fass') if z==1 else ('kuebel','fass') if z==2 else ('kuebel','kuebel')):GL[2].append((t2,-sd*(w/2+.7),0,(-d/2+.6+r.random()*.8) if t2!='kuebel' else d/2+.7,90,{'gestell':[1.4,1.2,.5],'holzstapel':[1.4,.9,.5],'fass':[.55,.75,.55],'kuebel':[.5,1,.5]}[t2]))
        for k in range(3):A(f'g{z}{"ab"[v]}{k+1}',None,GL[k],zeitalter=z,stufe=2,alter=.05)
# Drehende Teile: Mühlenflügel und Windradrotor, Drehachse z durch den Nullpunkt
def arm(w,r0,r1,b,t,m,f=None,z=0,u=0):
    a=math.radians(w);x=math.sin(a)*r0+math.cos(a)*u;y=math.cos(a)*r0-math.sin(a)*u
    return ('quader',round(x,3),round(y,3),z,0,[b,r1-r0,t],{'m':{'wall':m},**({'f':{'wall':f}} if f else {}),'q':[0,-w]})
A('fluegel',None,[p for w in(0,90,180,270) for p in([arm(w,.1,3.6,.16,.12,'balken'),arm(w,.9,3.5,.62,.03,'stoff','#e4dcc4',.05,.36)]+[arm(w,.9+i*.52,.96+i*.52,.72,.07,'holz_6',None,.03,.34) for i in range(6)])]+[('zylinder',0,0,-.2,0,[.5,.5,.5],{'m':{'wall':'balken'},'q':[90,0]})],zeitalter=1,alter=0)
A('rotor',None,[p for w in(0,120,240) for p in(arm(w,.3,2.4,.42,.14,'bemalt'),arm(w,2.3,4.6,.3,.09,'bemalt'),arm(w,4.5,6.2,.18,.06,'bemalt'))]+[('kugel',0,-.4,.1,0,[.8,.8,.9],{'m':{'wall':'bemalt'}})],zeitalter=3,alter=0)
A('ampelpfosten',None,[('pfosten',-.4,0,0,0,[.12,2.3,.12]),('traeger',0,2.2,0,0,[1.0,.1,.1]),('quader',.32,1.62,0,0,[.02,.6,.02],{'m':{'wall':'balken'}}),('blumen',.32,1.3,0,0,[.6,.42,.34])],zeitalter=1)
A('rundbeet',None,[('zylinder',0,0,0,0,[2.3,.16,2.3],{'m':{'wall':'stein_7'}}),('zylinder',0,.02,0,0,[2.0,.2,2.0],{'m':{'wall':'erde'}})]+[('pfl',round(math.cos(i*2.4)*r,2),.16,round(math.sin(i*2.4)*r,2),0,None,{'s':i*37+3,'v':{'a':a,'w':.7,'n':n,'d':40}}) for i,(a,r,n) in enumerate((('tulpe',.0,4),('lavendel',.6,2),('margerite',.62,3),('tulpe',.65,3),('lavendel',.62,2),('mohn',.6,3)))],zeitalter=1)
A('baumkuebel',None,[('quader',0,0,0,0,[1.1,.55,1.1],{'m':{'wall':'bretter'}}),('quader',0,.5,0,0,[.98,.08,.98],{'m':{'wall':'erde'}})]+[('quader',q*.56,0,w*.56,0,[.1,.6,.1],{'m':{'wall':'balken'}}) for q in(-1,1) for w in(-1,1)]+[('pfl',0,.55,0,0,None,{'s':77,'v':{'a':'ahorn','w':.3,'d':45}})],zeitalter=2)
A('hecke',None,[('quader',0,0,0,0,[2.2,1.0,.62],{'m':{'wall':'laub'},'f':{'wall':'#cfe6a8'}})],zeitalter=1)
A('festbaum',None,[('pfl',0,0,0,0,None,{'s':5,'v':{'a':'wtanne','w':1,'d':80}})],zeitalter=1,alter=0)
if __name__=='__main__':
    f=sys.argv[1];M=[q for q in L if len(sys.argv)<3 or any(q['datei'].startswith(x) for x in sys.argv[2:])];json.dump(M,open(f,'w'));print(len(M))
