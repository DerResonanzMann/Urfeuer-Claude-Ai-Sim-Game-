from lib import *
MODELS=[]
def tiered(t):
    def w(fn):
        def g(m,*a,**k):
            o=m.tier;m.tier=t;r=fn(m,*a,**k);m.tier=o;return r
        return g
    return w
def comp(m,x):
    return x if m.xf is None else (m.xf[0]@x[0],m.xf[0]@x[1]+m.xf[1])
W1,W2,W3='#8a6240','#6e4b30','#a57c52'
STONE='#a39d92'
def firering(m,r=.55):
    for i in range(10):
        a=i/10*6.283;m.rock((math.cos(a)*r,.07,math.sin(a)*r),(.15,.12,.13),sub=1,col='#8b867d')
# ---------- Zusatzdetails der feinen Fassung
def offen(m,w,h,y0=0):   # Öffnung merken, damit das Mauerwerk sie freilässt
    if FEIN and m.xf is not None:m.__dict__.setdefault('oeff',[]).append((m.xf[0]@np.array([0,y0,0.])+m.xf[1],m.xf[0]@np.array([0,0,1.]),w,h))
def mauer(m,w,d,y0,h,hell=1.,rs=(.17,.27),bs=(.20,.46),raus=.035,ecken=True):
    if FEIN:m.__dict__.setdefault('mauern',[]).append((w,d,y0,h,hell,rs,bs,raus,ecken,m.xf))
def mauern_setzen(m):
    for w,d,y0,h,hell,rs,bs,raus,ecken,xf in m.__dict__.get('mauern',[]):
        o=m.xf;ot=m.tier;m.tier=1 if y0>.1 else 0
        for face,b,t in((0,w,d),(math.pi,w,d),(math.pi/2,d,w),(-math.pi/2,d,w)):
            m.xf=comp(type('q',(),{'xf':xf})(),(rot(0,face,0),np.zeros(3)));y=y0;reihe=0
            while y<y0+h-.06:
                rh=min(R2.uniform(*rs),y0+h-y);rh=rh if y0+h-y-rh>.08 else y0+h-y;rand=.30 if ecken else -.02;x=-b/2+rand
                while x<b/2-rand-.03:
                    bb=min(R2.uniform(*bs),b/2-rand-x);bb=bb if b/2-rand-x-bb>.10 else b/2-rand-x;c=np.array([x+bb/2,y+rh/2,t/2]);x+=bb;cw=m.xf[0]@c+m.xf[1];nw=m.xf[0]@np.array([0,0,1.]);tw=m.xf[0]@np.array([1.,0,0]);zu=False
                    for p,n,ow,oh in m.__dict__.get('oeff',[]):
                        if n@nw>.9 and abs((cw-p)@nw)<.55 and abs((cw-p)@tw)<(ow+bb)/2-.03 and abs(cw[1]-p[1])<(oh+rh)/2-.03:zu=True;break
                    if zu:continue
                    g=R2.uniform(.80,1.12)*hell;wa=R2.uniform(-.03,.05);col=np.clip(hexc('#a59c8e')*g*np.array([1+wa,1,1-wa]),0,255)
                    m.box(c+np.array([0,0,R2.uniform(-.012,.012)]),(bb-.022,rh-.022,raus*2),(R2.uniform(-.05,.05),R2.uniform(-.05,.05),R2.uniform(-.04,.04)),col=[float(q) for q in col],layer=8,bev=.028,jit=0);m.hold=True
                y+=rh;reihe+=1;m.hold=False
        m.xf=o;m.tier=ot
@tiered(3)
def door(m,x,z,w=.95,h=1.95,face=0,y=0,col=W2):
    r=rot(0,face,0);m.xf_old=m.xf;m.xf=comp(m,(r,np.array([x,y,z])))
    m.box((0,h/2,.015),(w,h,.02),col='#17110c');mt=m.xf[1];fz=m.xf[0]@np.array([0,0,1.]);m.meta.setdefault('doors',[]).append([round(float(v),3) for v in(mt[0],mt[1],mt[2],math.atan2(fz[0],fz[2]),w,h)]+[0])
    for s in(-1,1):m.box((s*(w/2+.07),h/2+.03,.05),(.14,h+.06,.16),col=W1,layer=1)
    m.box((0,h+.1,.06),(w+.4,.17,.2),col=W1,layer=1);m.box((0,h+.005,.05),(w,.02,.08),col=W1)
    m.box((0,.05,.35),(w+.3,.12,.55),col=STONE,layer=4);offen(m,w+.36,h+.26,h/2+.08)
    if FEIN:
        m.beam((-w/2-.16,h+.24,.09),(w/2+.16,h+.24,.09),.05,.10,col=W3)
        for s in(-1,1):
            for q in(.12,h-.05):m.cyl((s*(w/2+.07),q,.12),(s*(w/2+.07),q,.142),.018,seg=5,col='#4a3524',layer=0,capcol='#4a3524',cap=0)
    m.xf=m.xf_old
@tiered(3)
def window(m,x,y,z,w=.7,h=.8,face=0,shut=True,flower=False,cross=True,sc='#ffffff'):
    r=rot(0,face,0);o=m.xf;m.xf=comp(m,(r,np.array([x,y,z])))
    m.quad([(-w/2,-h/2,.03),(w/2,-h/2,.03),(w/2,h/2,.03),(-w/2,h/2,.03)],'#ffd89a',slot=3)
    for s in(-1,1):
        m.box((s*w/2,0,.04),(.09,h+.1,.12),col=W1,layer=1);m.box((0,s*h/2,.05),(w+.16,.09,.14),col=W1,layer=1)
        if shut:m.box((s*(w/2+.24),0,.04),(.36,h*.98,.05),col=sc,layer=1,slot=5)
    m.box((0,-h/2-.07,.1),(w+.3,.06,.2),col=W3,layer=1);m.box((0,h/2+.1,.07),(w+.26,.1,.14),col=W2,layer=1);offen(m,w+(.90 if shut else .22),h+.34,0)
    if FEIN:
        # Flügelrahmen, Bleisprossen, Läden mit Lamellen, Bändern und Haken
        for s in(-1,1):
            m.box((s*(w/2-.065),0,.055),(.045,h-.06,.04),col=W3,layer=1,bev=.008);m.box((0,s*(h/2-.065),.055),(w-.1,.045,.04),col=W3,layer=1,bev=.008)
            m.box((s*w*.25,0,.045),(.014,h-.1,.018),col='#3b3027',bev=.003)
            if shut:
                n=max(5,int(h/.085))
                for i in range(n):m.box((s*(w/2+.24),-h*.41+h*.82*(i+.5)/n,.070),(.27,h*.82/n*.86,.018),(.42,0,0),col=sc,layer=1,slot=5,bev=.004);m.hold=i<n-1
                m.hold=False
                for q in(-1,1):m.box((s*(w/2+.24),q*h*.455,.072),(.36,.055,.03),col=sc,layer=1,slot=5,bev=.008);m.box((s*(w/2+.13),q*h*.36,.092),(.16,.028,.012),col='#25272a',bev=.004)
                m.box((s*(w/2+.40),0,.072),(.045,h*.96,.03),col=sc,layer=1,slot=5,bev=.008);m.box((s*(w/2+.08),0,.072),(.045,h*.96,.03),col=sc,layer=1,slot=5,bev=.008)
        m.box((0,-h*.25,.05),(w-.12,.014,.018),col='#3b3027',bev=.003);m.box((0,h*.25,.05),(w-.12,.014,.018),col='#3b3027',bev=.003);m.box((.035,-.02,.085),(.02,.09,.02),col='#25272a',bev=.006)
    if cross:m.box((0,0,.05),(.05,h,.05),col=W1,layer=1);m.box((0,0,.05),(w,.05,.05),col=W1,layer=1)
    if flower:
        m.box((0,-h/2-.14,.17),(w+.1,.16,.2),col=W2,layer=1)
        for i in range(7):m.rock((-w/2+i*w/6,-h/2-.02+R.random()*.06,.18),(.08,.08,.08),sub=1,**(lambda q:dict(col=q,layer=13 if FEIN and q=='#5f8f3c' else 0))(R.choice(['#d8504a','#e7b23c','#5f8f3c','#5f8f3c','#d77fa0'])))
    m.xf=o
TILE='#b8ada2'
def tiles(m,wt,y0,run,sl,kind,c,slot,lay):
    # viele kleine Schindeln: Deckflaeche + Kante, leicht unregelmaessig
    tw,rows,th,jit={'thatch':(.34,7,.13,.1),'shingle':(.3,10,.045,.13),'slate':(.34,11,.035,.13),'plank':(.3,5,.045,.12),'hide':(1.0,2,.05,.06)}[kind]
    L=math.hypot(run,run*sl);rows=max(3,round(rows*L/3.6));P=[];N=[];U=[];F=[];VC=[];O=[];n=round(wt/tw);tw=wt/n
    for sg in(1,-1):
        d=np.array([0,-sl,sg*1.0]);d/=np.linalg.norm(d);nn=np.array([0,1.0,sg*sl]);nn/=np.linalg.norm(nn)
        for r in range(rows):
            for i in range(n+(r%2)):
                x0=-wt/2+(i-.5*(r%2))*tw;x1=min(wt/2,x0+tw*.96);x0=max(-wt/2,x0)
                if x1-x0<.05:continue
                t1=L*(1-(r+1.55)/rows) if r<rows-1 else 0;t0=L*(1-r/rows)+R.uniform(-.05,.07)*(3 if kind=='thatch' else 1)*.8;t1=max(0,t1)
                top=np.array([0,y0+run*sl,0]);lift=th*(1.0+R.uniform(-.25,.35));a=top+d*t0+nn*(lift+.03);b=top+d*t1+nn*(.03+th*.25);g=R.uniform(-.012,.012)
                X=np.array([1.0,0,0]);q=[a+X*x0,a+X*x1+nn*g,b+X*x1,b+X*x0];e=[q[0]-nn*(lift+.02)-d*.015,q[1]-nn*(lift+.02)-d*.015]
                k=len(P);P+=[*q,q[0],q[1],e[1],e[0]];N+=[(nn*.95+d*.12+X*-.1),(nn*.95+d*.12+X*.1),nn,nn]+[(d+nn*.2)]*4;us=.55 if kind=='thatch' else .5;of=R.random()
                if kind in('shingle','slate'):uv=[[0,.02],[.166,.02],[.166,.115],[0,.115]];ou=[int(R.random()*6)/6,int(R.random()*8)/8]
                else:uv=[[x0*us,0],[x1*us,0],[x1*us,(t0-t1)*us],[x0*us,(t0-t1)*us]];ou=[of,of]
                U+=[[u[0]+ou[0],u[1]+ou[1]] for u in uv]+[[ou[0],ou[1]+.0],[ou[0]+.1,ou[1]],[ou[0]+.1,ou[1]+.05],[ou[0],ou[1]+.05]]
                fl=[[0,1,2],[0,2,3],[5,4,7],[5,7,6]] if sg>0 else [[1,0,3],[1,3,2],[4,5,6],[4,6,7]]
                F+=[[k+z for z in f] for f in fl];v=1+R.uniform(-jit,jit);VC+=[v]*4+[v*.72]*4;O+=[r]*8
    # reihenweise einfuegen, damit das Dach sichtbar Reihe fuer Reihe waechst
    P,N,U,F,VC,O=map(np.array,(P,N,U,F,VC,O));N=N/np.linalg.norm(N,axis=1)[:,None]
    for r in range(rows):
        ix=np.where(O==r)[0];mp=-np.ones(len(P),int);mp[ix]=range(len(ix));f=F[np.isin(F[:,0],ix)];m.add(P[ix],N[ix],U[ix],mp[f],c,lay,slot,vc=VC[ix],jit=.02)
@tiered(2)
def roof(m,w,d,y,rise,over=.45,gover=.4,kind='thatch',rows=None,x=0,z=0,raft=True,col=None,face=0,slot=2):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([x,0,z])))
    run=d/2+over;sl=rise/(d/2);y0=y-over*sl;an=math.atan(sl);wt=w+2*gover;L=math.hypot(run,run*sl)
    lay,c,sl2={'thatch':(3,'#b89d6b',0),'shingle':(6,TILE,2),'plank':(1,'#7d6147',0),'slate':(6,TILE,2),'hide':(11,'#a98660',0)}[kind]
    m.beam((-wt/2+.1,y+rise-.1,0),(wt/2-.1,y+rise-.1,0),.13,col=W2)
    nr=max(4,int(w/.85)+1)
    for i in range(nr):
        xx=-wt/2+.12+(wt-.24)*i/(nr-1)
        for s in(-1,1):m.beam((xx,y0-.05,s*run),(xx,y+rise-.08,0),.09,.12,col=W2)
    for s in(1,-1):m.box((0,y0+run*sl/2-.005,s*run/2),(wt-.06,.05,L),(s*an,0,0),col=W1,layer=1,grain=0,bev=.01)
    tiles(m,wt,y0,run,sl,kind,c,sl2,lay)
    if kind=='thatch':
        n=max(4,int(wt/.45))
        for i in range(n):
            xx=-wt/2+wt*(i+.5)/n;m.cyl((xx-wt/n*.54,y+rise+.09+R.uniform(-.02,.02),0),(xx+wt/n*.54,y+rise+.09,0),.17+R.uniform(-.015,.02),seg=8,col=c,layer=3,cap=3,capcol=c);m.hold=i<n-1
        m.hold=False
        for i in range(int(wt/.8)):
            xx=-wt/2+.4+i*.8
            for s in(-1,1):m.beam((xx,y+rise+.36,-s*.12),(xx+R.uniform(-.04,.04),y+rise-.2,s*.42),.05,col=W2)
    else:
        n=max(4,int(wt/.42))
        for i in range(n):
            xx=-wt/2+wt*(i+.5)/n;m.cyl((xx-wt/n*.5,y+rise+.045,0),(xx+wt/n*.56,y+rise+.07,0),.115,.125,8,col=c if kind!='plank' else W2,layer=0,slot=sl2,cap=0,capcol=c);m.hold=i<n-1
        m.hold=False
    for sx in(-1,1):
        for s in(-1,1):
            m.beam((sx*wt/2,y0-.02,s*(run+.03)),(sx*wt/2,y+rise+.09,0),.06,.2,col=W1)
        if kind!='hide':
            for s in(-1,1):m.beam((sx*wt/2,y+rise+.02,-s*.05),(sx*wt/2,y+rise+.42,s*.32),.06,.1,col=W1)   # gekreuzte Windbretter
    m.xf=o
@tiered(3)
def ivy(m,x0,x1,y0,y1,z,face=0,n=26,xo=0,zo=0):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([xo,0,zo])))
    for i in range(n):
        t=R.random();yy=y0+(y1-y0)*t**1.3;xx=x0+(x1-x0)*(.5+(R.random()-.5)*(1.15-t*.7));q=.1+R.random()*.09;m.rock((xx,yy,z+R.uniform(0,.05)),(q,q*.9,.06),sub=1,layer=13,col=R.choice(['#5c7d3a','#4c6d33','#6f8f45']),rough=.6,nr=1);m.hold=True
    m.hold=False;m.o+=1;m.xf=o
@tiered(3)
def flowers(m,x0,x1,z,n=9,y=0):
    m.box(((x0+x1)/2,y+.06,z),(abs(x1-x0)+.2,.14,.42),col='#5a4330',layer=14,bev=.05);m.hold=True
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n;h=R.uniform(.14,.34);m.rock((x,y+.13+h*.4,z+R.uniform(-.1,.1)),(.11,h*.5,.11),sub=1,layer=13,col='#5f8a3e');m.rock((x+R.uniform(-.04,.04),y+.14+h,z+R.uniform(-.08,.1)),(.065,.05,.065),sub=1,layer=0,col=R.choice(['#d9574f','#e9b840','#e8e2d4','#c06aa0','#7a86d0']))
    m.hold=False
@tiered(3)
def doorlamp(m,x,y,z):
    m.box((x,y+.16,z+.12),(.04,.04,.26),col='#3a3a3c');m.box((x,y,z+.2),(.11,.17,.11),col='#ffc46a',slot=4,bev=.01);m.box((x,y+.11,z+.2),(.17,.04,.17),col='#3a3a3c');m.box((x,y-.1,z+.2),(.14,.03,.14),col='#3a3a3c')
@tiered(3)
def canopy(m,x,y,z,w=1.7,d=.95,kind='shingle'):
    for s in(-1,1):m.beam((x+s*(w/2-.12),y-.55,z+.03),(x+s*(w/2-.12),y-.05,z+d-.15),.09,col=W1);m.beam((x+s*(w/2-.12),y+.3,z),(x+s*(w/2-.12),y-.03,z+d),.09,col=W1)
    n=int(w/.28)
    for r in range(4):
        m.hold=False
        for i in range(n):m.box((x-w/2+(i+.5)*w/n,y+.02+.33*(r+.5)/4+.05,z+d*(1-(r+.5)/4)),(w/n-.015,.035,d/4+.1),(.34,0,0),col=TILE,layer=0,slot=2,jit=.14,bev=.01);m.hold=True
    m.hold=False
@tiered(3)
def bench(m,x,z,w=1.2,face=0):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([x,0,z])))
    m.box((0,.44,0),(w,.06,.34),col=W3,layer=1);m.box((0,.72,-.17),(w,.2,.05),(-.15,0,0),col=W3,layer=1)
    for s in(-1,1):m.box((s*w*.4,.22,0),(.09,.44,.3),col=W1,layer=1);m.box((s*w*.4,.6,-.16),(.07,.45,.06),(-.15,0,0),col=W1,layer=1)
    m.xf=o
@tiered(3)
def sign(m,x,y,z,fn,face=0):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([x,y,z])));m.box((0,.32,.38),(.06,.06,.8),col='#3a3a3c');m.box((0,0,.42),(.05,.5,.6),col=W3,layer=1)
    for sx in(-1,1):o2=m.xf;fn(sx);m.xf=o2
    m.xf=o
def wallstones(m,w,d,y0,h,n=34):
    if FEIN:mauer(m,w,d,y0,h);return
    for i in range(n):
        s=R.randrange(4);t=R.uniform(-.45,.45);y=y0+R.uniform(.1,h-.1);a=.02;p,q=[((t*w,y,d/2+a),(.2,.12,.05)),((t*w,y,-d/2-a),(.2,.12,.05)),((w/2+a,y,t*d),(.05,.12,.2)),((-w/2-a,y,t*d),(.05,.12,.2))][s];m.rock(p,q,sub=1,col=R.choice(['#b7ae9f','#a59c8e','#c4bbab','#968e82']),layer=8,nr=1);m.hold=True
    m.hold=False;m.o+=1
@tiered(0)
def stonebase(m,w,d,h=.35,n=22):
    m.box((0,h/2,0),(w,h,d),col=STONE if not FEIN else '#7d766b',layer=4,bev=.05)
    if FEIN and m.xf is None:mauer(m,w,d,0,h,.95,(.13,.20),(.18,.38),.045,False);return
    for i in range(n):
        s=R.choice([0,1,2,3]);t=R.uniform(-.48,.48);p=[(t*w,d/2),(t*w,-d/2),(w/2,t*d),(-w/2,t*d)][s]
        m.rock((p[0],R.uniform(.08,h*.7),p[1]),(.2,.14,.2),sub=1,col=R.choice([STONE,'#8f897e','#b3ab9d']))
def chimney(m,x,z,y0,y1,s=.6):
    m.box((x,(y0+y1)/2,z),(s,y1-y0,s),col='#9c9184',layer=4);m.box((x,y1+.05,z),(s+.14,.14,s+.14),col='#87807a',layer=4);m.box((x,y1+.18,z),(s*.5,.16,s*.5),col='#5a4a42')
@tiered(3)
def props_barrel(m,x,z,y=0,s=1):
    m.loft([(x,y,z,.24*s,.24*s),(x,y+.3*s,z,.3*s,.3*s),(x,y+.42*s,z,.3*s,.3*s),(x,y+.75*s,z,.25*s,.25*s)],col='#94683f',layer=1,seg=10)
    for h in(.14,.6):m.cyl((x,y+h*s,z),(x,y+(h+.05)*s,z),.29*s,seg=10,col='#4a4a4c',layer=0,cap=None)
    m.cyl((x,y+.7*s,z),(x,y+.74*s,z),.24*s,seg=10,col=W3,layer=1,cap=1,capcol=W3)
@tiered(3)
def crate(m,x,z,y=0,s=.55,r=0):
    m.box((x,y+s/2,z),(s*.94,s*.94,s*.94),(0,r,0),col=W3,layer=1)
    for a in(-1,1):
        for b in(-1,1):
            q=rot(0,r,0)@np.array([a*s*.47,0,b*s*.47]);m.box((x+q[0],y+s/2,z+q[2]),(.07,s,.07),(0,r,0),col=W2,layer=1)
@tiered(3)
def woodstack(m,x,z,n=4,l=1,r=.09,rows=3,face=0):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([x,0,z])))
    for j in range(rows):
        for i in range(n-j%2):m.cyl((-l/2+R.uniform(-.04,.04),r+j*r*1.75,(i+.5*(j%2))*r*2.05),(l/2,r+j*r*1.75,(i+.5*(j%2))*r*2.05),r,seg=7,col='#6b4a30')
    m.xf=o
# ---------- Kleinteile an den Häusern: alles aus Einzelteilen, wird beim Bauen zuletzt angebracht
def pot(m,x,z,y=0,s=1,col='#b0694a'):
    m.loft([(x,y,z,.13*s,.13*s),(x,y+.26*s,z,.19*s,.19*s),(x,y+.3*s,z,.2*s,.2*s),(x,y+.3*s,z,.15*s,.15*s),(x,y+.25*s,z,.01,.01)],col=col,seg=9);m.hold=True
    for i in range(5):
        a=i*2.4;q=.06*s*math.sqrt(i);m.rock((x+math.cos(a)*q,y+.4*s+R.random()*.09,z+math.sin(a)*q),(.1*s,.13*s,.1*s),sub=1,layer=13,col=R.choice(['#5f8a3e','#6f9a45']),nr=1)
        m.rock((x+math.cos(a)*q*1.3,y+.52*s+R.random()*.08,z+math.sin(a)*q*1.3),(.05*s,.045*s,.05*s),sub=1,layer=0,col=R.choice(['#e2574c','#f0c040','#efe6da','#cc6aa8']),nr=1)
    m.hold=False;m.o+=1
def lean(m,x,y,z,kind,s=1,ax='z'):
    f=lambda a,b,c:(x+a,y+b,z+c*s) if ax=='z' else (x+c*s,y+b,z+a)
    m.beam(f(0,.03,.32),f(0,1.35,.06),.035,.035,col=W3,layer=1)
    if kind=='besen':
        for i in range(5):m.beam(f(-.08+i*.04,.0,.36),f(-.02+i*.01,.36,.26),.03,.03,col='#b89a55',layer=3)
    elif kind=='schaufel':m.box(f(0,.16,.3),(.2,.28,.03) if ax=='z' else (.03,.28,.2),col='#8a9099')
    else:
        m.box(f(0,.1,.31),(.3,.05,.05) if ax=='z' else (.05,.05,.3),col=W2,layer=1)
        for i in range(5):m.box(f(-.12+i*.06,.04,.33),(.02,.1,.02),col='#8a9099')
def ladder(m,x,z0,z1,y1):
    for s in(-1,1):m.beam((x+s*.2,.02,z0),(x+s*.2,y1,z1),.05,.05,col=W3)
    n=int(y1/.36)
    for i in range(1,n):t=i/n;m.beam((x-.2,.02+(y1-.02)*t,z0+(z1-z0)*t),(x+.2,.02+(y1-.02)*t,z0+(z1-z0)*t),.035,.035,col=W3)
def kranz(m,x,y,z,r=.17):
    for i in range(12):a=i/12*6.283;m.rock((x+math.cos(a)*r,y+math.sin(a)*r,z),(.055,.055,.04),sub=1,layer=13,col=R.choice(['#4f7a35','#6f9a45']),nr=1);m.hold=True
    for i in range(5):a=i/5*6.283;m.rock((x+math.cos(a)*r,y+math.sin(a)*r,z+.04),(.035,.035,.025),sub=1,layer=0,col=R.choice(['#d9574f','#f0c040']),nr=1)
    m.hold=False;m.o+=1
def zopf(m,x,y,z,col='#d9b36a'):
    for i in range(5):m.rock((x+(.03 if i%2 else -.03),y-.08*i,z),(.055,.05,.05),sub=1,layer=0,col=col,nr=1);m.hold=True
    m.hold=False;m.o+=1
def fahne_(m,x,y,z):
    m.beam((x,y-.3,z),(x,y+.75,z),.04,.04,col='#33353a',layer=0);m.box((x,y+.45,z),(.7,.03,.03),col='#33353a');m.box((x+.36,y+.45,z),(.14,.14,.02),(0,0,.785),col='#33353a');m.box((x-.3,y+.45,z),(.16,.18,.02),col='#33353a')
    m.box((x+.02,y+.76,z),(.3,.13,.03),col='#c9a24a');m.box((x-.13,y+.87,z),(.12,.18,.03),(0,0,.4),col='#c9a24a');m.box((x+.17,y+.86,z),(.09,.16,.03),(0,0,-.3),col='#c9a24a')
def moss(m,w,d,y,rise,n):
    sl=rise/(d/2);a=math.atan(sl)
    for i in range(n):
        s=R.choice([-1,1]);z=R.uniform(.12,.46)*d;x=R.uniform(-.44,.44)*w;o=m.xf;m.xf=(rot(s*a,0,0),np.array([x,y+rise-z*sl+.13,s*z]))
        for k in range(4):m.rock((R.uniform(-.16,.16),0,R.uniform(-.12,.12)),(R.uniform(.07,.17),.05,R.uniform(.07,.14)),sub=1,rough=.7,layer=13,col=R.choice(['#56702f','#4c662b','#647d38']),nr=1);m.hold=True
        m.xf=o
        m.hold=True
    m.hold=False;m.o+=1
def rose(m,x,z,h,s=1):
    for i in range(16):
        t=i/15;xx=x+s*.12*math.sin(i*1.7);m.rock((xx,.3+h*t,z+.06),(.12,.13,.07),sub=1,layer=13,col=R.choice(['#4f7a35','#5f8a3e','#47702f']),nr=1);m.hold=True
        if i%2:m.rock((xx+.05,.34+h*t,z+.13),(.055,.05,.04),sub=1,layer=0,col=R.choice(['#d9455a','#e8879a','#d9455a']),nr=1)
    m.hold=False;m.o+=1
def mdet(m,W0,D0,h,w,d,y,rise,jet=False,wing=False,shed=False,seed=1):
    R.seed(seed*77+5);m.tier=3;f=D0/2+.12;st=.42
    # X-Balken unter den Fenstern, Vordächer, Haustürschmuck
    for s in(-1,1):
        x=s*W0*.31
        if not(wing and s<0) and not m.name.endswith('_c') and m.name!='town_a':
            for t in(-1,1):m.beam((x-t*.36,st+.12,D0/2+.0),(x+t*.36,st+h*.56-.52,D0/2+.0),.07,.05,col=W2)
        window(m,x,st+h*.56,-D0/2,.58,.7,face=math.pi,sc='#ffffff',flower=s>0)
        window(m,s*W0/2,st+h*.56,D0*.24 if s<0 else -D0*.38 if False else D0*.24,.42,.6,face=s*math.pi/2,shut=False) if s<0 else None
    kranz(m,0,1.75,D0/2+.13);pot(m,-.82,f+.32,0,1);pot(m,1.28,f+.3,0,.85,'#8d7a68')
    for i in range(3):zopf(m,W0*.31-.62-.0+i*.13 if False else .72+i*.12,2.36,D0/2+.12,['#d9b36a','#8fa86a','#c96a4a'][i])
    # Regentonne mit Rinne, Leiter, Werkzeug, Kisten
    X=W0/2+.42;props_barrel(m,X,D0*.02,0,1.05);m.cyl((X,.74,D0*.02),(X,.76,D0*.02),.23,seg=10,col='#4f7f95',layer=0,cap=0,capcol='#4f8fa8')
    yE=y-.12;zg=d/2+.42
    for s in(-1,1):m.beam((-w/2-.3,yE,s*zg),(w/2+.32,yE-.06,s*zg),.12,.1,col='#6a5038')
    m.beam((w/2+.3,yE-.05,zg),(w/2+.32,yE-.5,D0*.1),.07,.07,col='#4a4a4c',layer=0);m.beam((w/2+.32,yE-.5,D0*.1),(X,1.0,D0*.04),.07,.07,col='#4a4a4c',layer=0)
    lean(m,W0/2+.1,0,-D0*.12,'besen',1,'x');lean(m,W0/2+.1,0,-D0*.2,'schaufel',1,'x');lean(m,W0/2+.1,0,-D0*.29,'harke',1,'x')
    ladder(m,-W0*.12,-D0/2-.75,-D0/2-.12,st+h-.1);crate(m,W0*.36,-D0/2-.42,0,.5,.3);crate(m,W0*.36+.05,-D0/2-.4,.5,.38,-.2);props_barrel(m,W0*.36-.62,-D0/2-.42,0,.85)
    m.loft([(W0*.36-1.15,0,-D0/2-.4,.2,.16),(W0*.36-1.15,.2,-D0/2-.4,.25,.2),(W0*.36-1.15,.42,-D0/2-.4,.17,.14),(W0*.36-1.15,.52,-D0/2-.4,.05,.05)],col='#c9b48a',layer=7,seg=8)
    if not wing:rose(m,-1.18 if W0>4.9 else -1.05,D0/2+.02,h*.78,1) if False else None
    ivy(m,-.4,.4,.4,h*1.15,.03,face=-math.pi/2,n=22,xo=-W0/2,zo=-D0*.3) if not shed else None
    # Giebel: Vogelhaus, Balkenköpfe, Lüftungsluke; Dach: Moos, Dachluke, Wetterfahne, Schornsteinsteine
    gx=w/2+.02;m.box((gx+.12,y+rise*.68,0),(.24,.3,.26),col=W3,layer=1);m.box((gx+.13,y+rise*.68+.2,0),(.34,.05,.38),(0,0,-.2),col='#8a4a3a',layer=1);m.cyl((gx+.23,y+rise*.68,0),(gx+.25,y+rise*.68,0),.05,seg=8,col='#1a1410',layer=0,cap=0,capcol='#1a1410')
    for s in(-1,1):
        for i in range(3):m.box((s*(w/2+.16),y-.02,-d*.32+i*d*.32),(.36,.13,.13),col=W1,layer=1)
    moss(m,w,d,y,rise,9);sl=rise/(d/2);a=math.atan(sl);z=-d*.24;m.box((-w*.22,y+rise+z*sl+.2,z),(.66,.09,.62),(-a,0,0),col=W2,layer=1);m.box((-w*.22,y+rise+z*sl+.26,z-.02),(.5,.05,.46),(-a,0,0),col='#22313c')
    if m.name[:4]=='town' or m.name=='house_c':fahne_(m,-w/2+.35,y+rise+.4,0)
    cx,cz=w*.28,-d*.2
    for i in range(14):
        s=i%4;q=.29;yy=R.uniform(y+rise-abs(cz)*sl+.25,y+rise+.5);t=R.uniform(-.2,.2);m.rock([(cx+q,yy,cz+t),(cx-q,yy,cz+t),(cx+t,yy,cz+q),(cx+t,yy,cz-q)][s],(.12,.08,.12),sub=1,col=R.choice(['#a59c8e','#8a8276','#b7ae9f']),layer=8,nr=1);m.hold=True
    m.hold=False;m.o+=1
    if jet:
        for s in(-1,1):
            for i in range(5):m.box((s*(w/2-.3-i*.17),st+h+.02,d/2+.03),(.09,.16,.06),(0,0,.785),col='#b98a4a',layer=1)
        m.box((w*.5-.02,st+h*.86,D0/2+.55),(.05,.05,.9),col='#33353a');m.box((w*.5-.02,st+h*.86-.32,D0/2+.62),(.05,.44,.52),col='#8a5a34',layer=1);m.box((w*.5-.02,st+h*.86-.32,D0/2+.62),(.07,.2,.24),(.785,0,0),col='#d8b04a')
        for i in range(9):m.box((w*.15-.0+i*.0,0,0),(.01,.01,.01),col=W1) if False else None
    R.seed(seed*131+9)
def cdet(m,w,d,h,rise,top,kind,porch,seed):
    R.seed(seed*59+3);m.tier=3;zf=d/2+.05
    window(m,-w*.22,1.35,-d/2,.5,.5,face=math.pi,shut=True);kranz(m,0,1.72,d/2+.12,.14);props_barrel(m,w/2+.62,d*.28);lean(m,w/2+.3,0,.75,'besen',1,'x');lean(m,w/2+.3,0,-.75,'schaufel',1,'x')
    for i in range(3):zopf(m,.72+i*.13,1.95,d/2+.16,['#d9b36a','#8fa86a','#b8603f'][i])
    for i in range(4):m.cyl((-w*.3+i*.16,1.92,d/2+.2),(-w*.3+i*.16,1.72,d/2+.2),.03,.012,5,col='#b06a4a',layer=0)
    m.beam((-w*.36,1.95,d/2+.2),(-w*.1,1.95,d/2+.2),.03,.03,col=W3)
    ladder(m,w*.2,-d/2-.8,-d/2-.25,top);crate(m,-w*.34,-d/2-.5,0,.48,.2);m.loft([(-w*.34+.6,0,-d/2-.5,.19,.19),(-w*.34+.6,.26,-d/2-.5,.24,.24),(-w*.34+.6,.27,-d/2-.5,.2,.2),(-w*.34+.6,.2,-d/2-.5,.01,.01)],col='#b98f56',layer=3,seg=10)
    moss(m,w,d,top,rise,8);m.box((w/2+.3,top+rise*.5,0),(.1,.5,.62),col='#d9cdb4',layer=8);[m.beam((w/2+.36,top+rise*.62,s*.05),(w/2+.42,top+rise*.62+.32,s*.4),.045,.045,col='#e8dfc9',layer=0) for s in(-1,1)];[m.beam((w/2+.4,top+rise*.62+.2,s*.26),(w/2+.42,top+rise*.62+.42,s*.18),.035,.035,col='#e8dfc9',layer=0) for s in(-1,1)]
    m.cyl((-w*.5-.9,0,d*.42),(-w*.5-.9,.44,d*.42),.27,seg=10,col='#6b4a30');m.beam((-w*.5-.9,.43,d*.42),(-w*.5-.55,1.0,d*.5),.04,.04,col=W3);m.box((-w*.5-.86,.5,d*.42),(.07,.18,.24),(0,.2,.5),col='#9aa1a9')
    pot(m,-.8,d/2+(1.05 if porch else .42),.19 if porch else 0,.9)
    if porch:
        for s in(-1,1):
            m.beam((s*w*.42,.95,d/2+1.3),(s*w*.16,.95,d/2+1.3),.07,.07,col=W3)
            for i in range(5):m.beam((s*w*(.2+i*.045),.2,d/2+1.3),(s*w*(.2+i*.045),.95,d/2+1.3),.04,.04,col=W3)
        bench(m,w*.3,d/2+.35,1.0);m.box((.0,1.85,d/2+1.3),(.14,.2,.14),col='#ffc46a',slot=4,bev=.01);m.box((.0,1.98,d/2+1.3),(.2,.04,.2),col='#33353a')
    R.seed(seed*41+7)
def bdet(m,w,d,y,fl,cols,fh,col,seed,flat=True):
    R.seed(seed*91+1);m.tier=3;AL='#b9bec3'
    for s in(-1,1):m.cyl((s*(w/2+.06),.24,d/2-.35),(s*(w/2+.06),y,d/2-.35),.055,seg=7,col='#8f949a',layer=0,cap=None);[m.box((s*(w/2+.05),.9+i*fh,d/2-.35),(.14,.05,.18),col='#6f767e') for i in range(fl)]
    for f in range(fl):
        yy=.24+f*fh+fh*.52
        for i in range(cols):
            x=-w/2+w*(i+.5)/cols
            m.box((x,yy-fh*.25-.06,-d/2-.07),(min(1.3,w/cols*.5)+.16,.05,.16),col=AL)
            if f:m.box((x,yy-fh*.26-.06,d/2+.07),(min(1.5,w/cols*.6)+.16,.05,.16),col=AL)
            if R.random()<.34:xx=x+(-1)**i*w/cols*.42;m.box((xx,yy-.45,-d/2-.2),(.62,.5,.34),col='#e3e5e6');m.cyl((xx+.08,yy-.45,-d/2-.37),(xx+.08,yy-.45,-d/2-.39),.18,seg=12,col='#5b626b',layer=0,cap=0,capcol='#6f767e')
        for s in(-1,1):
            for j in range(max(1,int(d/2.6))):
                z=-d/2+d*(j+.5)/max(1,int(d/2.6));m.box((s*(w/2+.07),yy-fh*.24-.05,z),(.16,.05,1.16),col=AL)
                if R.random()<.18:m.box((s*(w/2+.2),yy-.95,z+.3),(.34,.46,.6),col='#e3e5e6')
    x0=-w/2+w*(cols//2+.5)/cols;m.box((x0+.86,1.55,d/2+.03),(.26,.4,.05),col='#2b3137');[m.box((x0+.86,1.67-i*.08,d/2+.06),(.18,.035,.02),col='#e8eaeb') for i in range(4)];m.box((x0,2.6,d/2+.25),(.7,.12,.05),col='#ffe9c0',slot=4)
    m.box((x0-1.15,1.25,d/2+.08),(.55,.62,.16),col='#7f868d');[m.box((x0-1.15,1.45-i*.19,d/2+.17),(.42,.025,.02),col='#2b3137') for i in range(3)]
    for s in(-1,1):pot(m,x0+s*1.15,d/2+.75,.24 if False else 0,1.45,'#5b626b')
    for s in(-1,1):
        for i in range(4):m.rock((x0+s*(1.9+i*.42),.46,d/2+.55),(.28,.3,.24),sub=1,rough=.35,layer=13,col=R.choice(['#4f7534','#577d38','#476b2f']),nr=1);m.hold=True
        m.hold=False;m.o+=1
    for i,c in enumerate(('#3d6b45','#2f4f8a','#3a3f45')):m.box((-w/2-.42,.55,-d*.3+i*.62),(.55,.95,.5),col=c,bev=.05);m.box((-w/2-.42,1.05,-d*.3+i*.62),(.6,.08,.54),col='#26282b')
    if flat:
        for i in range(3):q=(-w*.36+i*w*.17,d*.27);m.cyl((q[0],y,q[1]),(q[0],y+.55,q[1]),.12,seg=8,col=AL,layer=0);m.cyl((q[0],y+.55,q[1]),(q[0],y+.7,q[1]),.2,seg=8,col='#8f949a',layer=0)
        m.box((-w*.33,y+.45,-d*.33),(1.3,.9,1.0),col='#cdd1d4');m.cyl((-w*.33,y+.9,-d*.33),(-w*.33,y+.94,-d*.33),.36,seg=14,col='#4b5157',layer=0,cap=0,capcol='#5b626b');m.box((-w*.33+.0,y+.45,-d*.33+.51),(1.1,.6,.03),col='#6f767e')
        for k in range(2):
            xx=w*.36+k*.5;zz=d*.33;m.cyl((xx,y,zz),(xx,y+.75,zz),.03,seg=5,col=ST,layer=0);m.loft([(xx,y+.8,zz+.04,.04,.04),(xx,y+.84,zz+.14,.22,.22),(xx,y+.86,zz+.18,.3,.3)],col='#e3e5e6',seg=12) if False else m.box((xx,y+.85,zz+.08),(.5,.5,.06),(-.5,0,0),col='#e3e5e6',bev=.03)
    R.seed(seed*23+11)
NOSUP=('tblades','blades','loco','wagon','coach','rail','trestle','arrow','spear')
def reg(m,**k):
    if FEIN:mauern_setzen(m)
    if m.name not in NOSUP:m.support()
    m.fin(**k);MODELS.append(m);print(m.name,m.n,flush=True);return m
# ---------- Lagerfeuerzeit
m=M('campfire',w=1.4,d=1.4);firering(m)
for i in range(5):a=i*1.257;m.cyl((math.cos(a)*.42,.06,math.sin(a)*.42),(-math.cos(a)*.05,.38,-math.sin(a)*.05),.055,.045,6,col='#4a3324')
m.rock((0,.06,0),(.32,.07,.32),sub=1,col='#ff8a3c',layer=0,slot=4)
for i in range(3):a=i*2.1+.5;m.cyl((math.cos(a)*1.5-.45*math.sin(a),.17,math.sin(a)*1.5+.45*math.cos(a)),(math.cos(a)*1.5+.45*math.sin(a),.17,math.sin(a)*1.5-.45*math.cos(a)),.17,seg=8)
reg(m)
def tipi(name,r,h,col,n=10):
    m=M(name,w=r*2,d=r*2);
    for i in range(n):
        a=(i+.5)/n*6.283;m.cyl((math.cos(a)*r,0,math.sin(a)*r),(-math.cos(a)*.16,h+.45+R.uniform(-.1,.15),-math.sin(a)*.16),.045,.03,6,col=W1)
    k=n*2
    for i in range(k):
        a0=i/k*6.283+math.pi/2+.0;a1=(i+1)/k*6.283+math.pi/2;am=(a0+a1)/2-math.pi/2
        if min(i,k-1-i)<1:continue
        def pt(a,t):q=(r+.05)*(1-t)+.13*t;return(math.cos(a)*q,.03+t*h,math.sin(a)*q)
        for t0,t1 in((0,.36),(.34,.7),(.68,1)):m.quad([pt(a1,t0),pt(a0,t0),pt(a0,t1),pt(a1,t1)],col,11,slot=1,two=True,us=.6,jit=.09)
    for s in(-1,1):m.box((s*.42,.62,r-.12),(.26,1.35,.05),(-.4,0,s*-.22),col=col,layer=11,slot=1)
    m.box((0,.06,.2),(1.2,.1,1.7),col='#7b5a3e',layer=11)
    for i in range(6):a=i/6*6.283+.3;m.rock((math.cos(a)*(r+.12),.08,math.sin(a)*(r+.12)),(.15,.12,.15),sub=1)
    reg(m)
tipi('tent_a',1.5,2.6,'#c7a57c');tipi('tent_c',1.75,3.0,'#b58f68',12)
m=M('tent_b',w=3,d=3)
for z in(-1.3,1.3):
    for s in(-1,1):m.cyl((s*1.35,0,z),(-s*.15,2.15,z),.05,.04,6,col=W1)
m.cyl((0,2.0,-1.6),(0,2.0,1.6),.055,seg=6,col=W1)
for s in(-1,1):
    for i in range(3):
        z0=-1.5+i;f=[(s*1.4,.02,z0),(s*1.4,.02,z0+1.03),(s*.0,2.06,z0+1.03),(s*.0,2.06,z0)]
        m.quad(f if s<0 else f[::-1],'#bb9a72',11,slot=1,two=True,us=.6,jit=.1)
m.quad([(-1.3,0,-1.35),(1.3,0,-1.35),(0,1.95,-1.35),(0,1.95,-1.35)],'#a98660',11,slot=1,two=True)
m.quad([(-1.3,0,1.35),(-.45,0,1.35),(0,1.95,1.35),(0,1.95,1.35)],'#a98660',11,slot=1,two=True)
m.box((.35,.07,-.1),(.9,.1,2),col='#7b5a3e',layer=11);m.box((-.6,.07,-.1),(.8,.1,2),col='#92704e',layer=11);reg(m)
m=M('store0',w=5,d=4)   # offenes Lager
for x in(-2.2,0,2.2):
    m.cyl((x,0,-1.6),(x,2.0,-1.6),.08,.07,7);m.cyl((x,0,.2),(x,2.7,.2),.08,.07,7)
for z,y in((-1.6,2.05),(.2,2.75)):m.cyl((-2.6,y,z),(2.6,y,z),.07,seg=7)
for i in range(6):m.box((-2.2+i*.88,2.42+R.uniform(-.02,.03),-.75),(.95,.14,2.5),(-.37,0,0),col='#c4a45e',layer=3,slot=2,grain=2)
for x,z in((-2.4,1.9),(2.4,1.9)):m.cyl((x,0,z),(x,.8,z),.07,.06,6)
m.box((-1.2,.05,-.7),(1.9,.1,1.5),col=W1,layer=1);m.box((1.2,.05,-.7),(1.9,.1,1.5),col=W1,layer=1);reg(m)
# ---------- Holzzeit: Blockhütten
def cabin(name,w,d,h,rise,kind,chim=True,porch=False,face_gable=False,tint=None):
    m=M(name,w=w,d=d);stonebase(m,w+.15,d+.15,.28,14);r=.115;n=int((h-.28)/(r*1.86));y=.28+r
    for j in range(n):
        yy=y+j*r*1.86;o=.18+R.uniform(-.03,.05)
        for z in(-d/2+.1,d/2-.1):
            if z>0 and yy<2.1:
                m.cyl((-w/2-o,yy,z),(-.5,yy,z),r,r*.94,7,col='#8a6443',us=.6,slot=1);m.hold=True;m.cyl((.5,yy,z),(w/2+o,yy,z),r*.95,r,7,col='#8a6443',us=.6,slot=1);m.hold=False
            else:m.cyl((-w/2-o,yy,z),(w/2+o,yy,z),r,r*.94,7,col='#8a6443',us=.6,slot=1)
        for x in(-w/2+.1,w/2-.1):m.cyl((x,yy+r*.93,-d/2-o),(x,yy+r*.93,d/2+o),r*.94,r,7,col='#7f5b3d',us=.6,slot=1)
    top=.28+n*r*1.86
    m.box((0,.24,0),(w-.2,.1,d-.2),col='#7d5c40',layer=1)
    for q in(-1,1):m.box((0,top/2+.1,q*(d/2-.2)),(w-.3,top-.2,.06),col='#5a4331',layer=1);m.box((q*(w/2-.2),top/2+.1,0),(.06,top-.2,d-.45),col='#5a4331',layer=1)
    door(m,0,d/2-.08,.92,1.8,y=.16);
    for s in(-1,1):window(m,s*w*.32,1.35,d/2+.0,.5,.5,shut=False);window(m,s*(w/2+.0),1.4,0,.6,.55,face=s*math.pi/2,shut=True)
    for sx in(-1,1):m.prism(.2,d-.1,top,rise*.98,x=sx*(w/2-.12),col='#7d5c40',layer=1,slot=1)
    if chim:chimney(m,w/2-.55,-d/2+.6,0,top+rise+.35,.55)
    roof(m,w,d,top,rise,.45,.4,kind)
    if porch:
        for s in(-1,1):m.cyl((s*w*.42,0,d/2+1.3),(s*w*.42,2.05,d/2+1.3),.08,seg=7)
        m.beam((-w*.5,2.08,d/2+1.3),(w*.5,2.08,d/2+1.3),.14)
        for i in range(4):m.box((-w*.375+i*w*.25,2.28,d/2+.62),(w*.26,.07,1.75),(.2,0,0),col='#87664a',layer=1,grain=2,slot=2)
        m.box((0,.12,d/2+.7),(w*.95,.14,1.4),col=W3,layer=1)
    woodstack(m,-w/2-.75,-.4,5,.7,.08,3,face=math.pi/2);cdet(m,w,d,h,rise,top,kind,porch,sum(map(ord,name)));reg(m)
cabin('hut_a',4.2,3.8,2.45,1.7,'thatch');cabin('hut_b',4.8,3.6,2.3,1.45,'thatch',porch=True);cabin('hut_c',3.7,4.2,2.45,1.9,'plank',chim=True)
# ---------- Fachwerk
def timber(m,w,d,y,h,z=0,x=0,col='#e6d9bd',studs=1.1,brace=True,back=True,dx=0,open_=None):
    b=.15;c=W2
    for sx in(-1,1):
        for sz in(-1,1):m.box((x+sx*(w/2-b/2),y+h/2,z+sz*(d/2-b/2)),(b*1.25,h,b*1.25),col=c,layer=1)
    for yy in(y+b/2,y+h-b/2):
        for s in(-1,1):m.box((x,yy,z+s*(d/2-b/2)),(w,b,b*1.15),col=c,layer=1);m.box((x+s*(w/2-b/2),yy,z),(b*1.15,b,d),col=c,layer=1)
    for s in(-1,1):m.box((x,y+h/2,z+s*(d/2-.1)),(w-.12,h-.1,.1),col=col,layer=5,slot=1);m.box((x+s*(w/2-.1),y+h/2,z),(.1,h-.1,d-.12),col=col,layer=5,slot=1)
    for s in(-1,1):
        k=max(2,round(w/studs))
        for i in range(1,k):
            xx=-w/2+w*i/k
            if s>0 and abs(xx)<.62 and dx==0:continue
            m.box((x+xx,y+h/2,z+s*(d/2-.055)),(b*.85,h-b,b*.7),col=c,layer=1)
        k=max(2,round(d/studs))
        for i in range(1,k):m.box((x+s*(w/2-.055),y+h/2,z-d/2+d*i/k),(b*.7,h-b,b*.85),col=c,layer=1)
        if brace:
            for t in(-1,1):
                m.beam((x+t*(w/2-.1),y+h*.12,z+s*(d/2-.045)),(x+t*(w/2-.85),y+h-.15,z+s*(d/2-.045)),.11,.1,col=c,up=None) if False else m.beam((x+t*(w/2-.1),y+h*.55,z+s*(d/2-.04)),(x+t*(w/2-.8),y+h-.15,z+s*(d/2-.04)),.09,col=c)
                m.beam((x+s*(w/2-.04),y+h*.55,z+t*(d/2-.1)),(x+s*(w/2-.04),y+h-.15,z+t*(d/2-.8)),.09,col=c)
def gables(m,w,d,y,rise,col='#e6d9bd',z=0):
    for s in(-1,1):
        m.prism(.12,d-.1,y,rise*.98,z=z,x=s*(w/2-.1),col=col,layer=5,slot=1)
        m.box((s*(w/2-.05),y+.08,z),(.14,.16,d),col=W2,layer=1);m.box((s*(w/2-.05),y+rise*.47,z),(.12,rise*.9,.13),col=W2,layer=1);m.box((s*(w/2-.05),y+rise*.45,z),(.12,.12,d*.52),col=W2,layer=1)
@tiered(2)
def dormer(m,x,y,z,w=1.15,h=.95,s=1):
    o=m.xf;m.xf=comp(m,(rot(0,0 if s>0 else math.pi,0),np.array([x,0,z*0])));zz=abs(z)
    m.box((0,y+h/2,zz-.55),(w,h,1.3),col='#e6d9bd',layer=5,slot=1);window(m,0,y+h*.5,zz+.1,.55,.6,shut=False)
    for a in(-1,1):m.box((a*(w/2-.04),y+h/2,zz+.09),(.1,h,.1),col=W2,layer=1)
    m.quad([(-w/2,y+h,zz+.1),(w/2,y+h,zz+.1),(0,y+h+.55,zz+.1),(0,y+h+.55,zz+.1)],'#e6d9bd',5,slot=1)
    roof(m,1.7,w,y+h,.55,.18,.12,'shingle',face=math.pi/2,z=zz-.55);m.xf=o
def house(name,w,d,h,rise,kind,jet=False,wing=False,h2=2.2,stonefloor=False,flowers_=True,dorm=0,shed=False):
    m=M(name,w=w,d=d);stonebase(m,w+.2,d+.2,.42,26);y=.42;W0,D0=w,d
    if stonefloor:
        for s in(-1,1):m.box((0,y+h/2,s*(d/2-.15)),(w,h,.3),col='#b0a797',layer=4);m.box((s*(w/2-.15),y+h/2,0),(.3,h,d-.5),col='#a89f90',layer=4)
        for sx in(-1,1):
            for sz in(-1,1):
                for j in range(int(h/.36)):m.box((sx*(w/2-.17),y+.18+j*.36,sz*(d/2-.17)),(.42+.12*(j%2),.33,.54-.12*(j%2)),col='#c2b9a8',layer=8,bev=.045,jit=.1)
        wallstones(m,w,d,y,h)
    else:timber(m,w,d,y,h)
    door(m,0,d/2,.95,1.95,y=.3);canopy(m,0,2.62 if not jet else 2.5,d/2)
    if not jet:pass
    doorlamp(m,.85,1.95,d/2)
    for s in(-1,1):window(m,s*w*.31,y+h*.56,d/2,.62,.75,flower=flowers_,sc='#ffffff');window(m,s*w/2,y+h*.56,-d*.15,.62,.75,face=s*math.pi/2,sc='#ffffff')
    window(m,0,y+h*.56,-d/2,.62,.75,face=math.pi,sc='#ffffff');y+=h
    if jet:
        for i in range(int(w/.6)+1):m.box((-w/2+.1+i*(w-.2)/int(w/.6),y+.07,0),(.13,.16,d+.75),col=W1,layer=1)
        for s in(-1,1):m.beam((s*(w/2-.1),y-.5,d/2),(s*(w/2-.1),y+.02,d/2+.3),.1,col=W1)
        y+=.15;d+=.5;w+=.1;timber(m,w,d,y,h2,dx=1)
        for t in(-.3,0,.3):window(m,t*w,y+h2*.55,d/2,.6,.8,flower=t!=0,sc='#ffffff')
        for s in(-1,1):window(m,s*w/2,y+h2*.55,0,.6,.8,face=s*math.pi/2,sc='#ffffff')
        y+=h2
    gables(m,w,d,y,rise)
    for s in(-1,1):window(m,s*(w/2-.03),y+rise*.36,0,.42,.5,face=s*math.pi/2,shut=False)
    chimney(m,w*.28,-d*.2,.4,y+rise+.6,.55);roof(m,w,d,y,rise,.45,.38,kind)
    sl=rise/(d/2)
    if dorm:
        for k in range(dorm):
            x=(k-(dorm-1)/2)*w*.46;zz=d*.33;dormer(m,x,y+rise-zz*sl-.05,zz)
    if wing:
        ww=w*.46;o=m.xf;xw=-w*.25;m.xf=(np.eye(3),np.array([xw,0,d/2+.75]));stonebase(m,ww,1.6,.42,6);timber(m,ww,1.5,.42,h*.92,brace=False,dx=1);window(m,0,1.75,.75,.8,.85,flower=True,sc='#ffffff',shut=False);yy=.42+h*.92;hh=1.35
        m.quad([(-ww/2,yy,.7),(ww/2,yy,.7),(0,yy+hh,.7),(0,yy+hh,.7)],'#e6d9bd',5,slot=1);m.box((0,yy+hh*.45,.72),(.11,hh*.85,.1),col=W2,layer=1);m.xf=o
        roof(m,1.9,ww,yy,hh,.28,.25,kind,face=math.pi/2,x=xw,z=d/2+.45)
    if shed:
        for a in(-1,1):m.box((-W0/2-1.05,.95,a*1.1-.4),(.12,1.9,.12),col=W2,layer=1)
        for i in range(9):m.box((-W0/2-.6,2.06,-1.6+i*.3),(1.35,.045,.32),(0,0,.24),col='#7d6147',layer=1,jit=.13)
        woodstack(m,-W0/2-.55,-1.35,5,.75,.085,5,face=math.pi/2)
    ivy(m,-.5,.45,.4,h*.95,.03,face=math.pi/2,n=30,xo=W0/2,zo=D0*.28)
    m.meta['smoke']=[w*.28,y+rise+.85,-d*.2]
    mdet(m,W0,D0,h,w,d,y,rise,jet,wing,shed,sum(map(ord,name)))
    reg(m,rays=20)
house('house_a',5,4.2,2.45,2.4,'shingle',shed=True);house('house_b',5.6,4.2,2.45,2.4,'shingle',wing=True);house('house_c',4.8,4.6,2.5,2.5,'shingle',stonefloor=True,dorm=1)
house('town_a',5.2,4.4,2.5,2.6,'shingle',jet=True,stonefloor=True,dorm=1);house('town_b',6,4.4,2.5,2.6,'shingle',jet=True,dorm=2);house('town_c',4.6,4.6,2.5,3.0,'shingle',jet=True,stonefloor=True)
# ---------- Funktionsgebäude
m=M('store1',w=6.4,d=5);stonebase(m,6.5,5.1,.4,20)
for x in(-3,-1,1,3):
    for z in(-2.3,2.3):m.box((x,1.6,z),(.22,2.5,.22),col=W2,layer=1)
for s in(-1,1):
    for i in range(9):m.box((s*3.05,.62+i*.27,0),(.08,.28,4.5),col='#94704c',layer=1,jit=.1)
for i in range(9):m.box((0,.62+i*.27,-2.38),(6,.28,.08),col='#94704c',layer=1,jit=.1)
for i in range(3):m.box((0,.62+i*.27,2.38) if i<0 else (2.05,.62+i*.27,2.38),(2,.28,.08),col='#94704c',layer=1);m.box((-2.05,.62+i*.27,2.38),(2,.28,.08),col='#94704c',layer=1)
m.box((0,.45,0),(6,.1,4.6),col=W3,layer=1)
for x in(-2.3,-1.5,2.2):props_barrel(m,x,-1.6,.5)
crate(m,1.2,-1.6,.5,.7);crate(m,.4,-1.7,.5,.6,.2);crate(m,1.0,-1.6,1.2,.5,.3)
for s in(-1,1):m.beam((-3.1,2.85,s*2.3),(3.1,2.85,s*2.3),.2);m.prism(.1,4.7,2.9,1.95,x=s*3.05,col='#94704c',layer=1)
roof(m,6.2,4.8,2.9,2.0,.55,.45,'plank',rows=5);reg(m)
m=M('well',w=2,d=2)
for j in range(3):
    for i in range(11):a=(i+.5*(j%2))/11*6.283;m.box((math.cos(a)*.82,.17+j*.3,math.sin(a)*.82),(.24,.3,.46),(0,-a,0),col='#a9a297',layer=0,jit=.14,bev=.05)
m.cyl((0,.3,0),(0,.5,0),.7,seg=14,col='#3f7f96',layer=0,cap=0,capcol='#2f6f8a')
for s in(-1,1):m.box((s*.95,1.1,0),(.16,2.2,.16),col=W2,layer=1)
m.cyl((-1.05,1.75,0),(1.05,1.75,0),.08,seg=8,col=W1);m.cyl((.0,1.05,0),(0,1.7,0),.02,seg=5,col='#c9b48a',layer=0);m.loft([(0,.8,0,.12,.12),(0,1.08,0,.16,.16)],col=W1,layer=1,seg=9)
roof(m,1.9,1.3,2.15,.6,.25,.15,'shingle',rows=3,raft=False);reg(m)
m=M('hunter',w=5,d=4);stonebase(m,3.3,3.4,.25,8)
for i in range(8):m.beam((-1.6+i*.0,.35+i*.27,-1.6),(1.6,.35+i*.27,-1.6),.26,.1,col='#8a6443');m.beam((-1.6,.35+i*.27,-1.6),(-1.6,.35+i*.27,1.5),.1,.27,col='#8a6443');m.beam((1.6,.35+i*.27,-1.6),(1.6,.35+i*.27,1.5),.1,.27,col='#8a6443')
for x in(-1.55,1.55):m.cyl((x,0,1.55),(x,2.5,1.55),.09,seg=7)
m.box((0,.3,0),(3.1,.1,3.1),col=W3,layer=1);roof(m,3.3,3.3,2.45,1.3,.5,.35,'hide',rows=2)
m.box((0,.8,-1.0),(2.2,.1,.7),col=W3,layer=1)
for x in(-.9,.9):m.box((x,.55,-1),(.1,.5,.6),col=W2,layer=1)
for z in(-1.3,.0,1.3):
    m.cyl((2.9,0,z),(2.9,1.7,z),.05,seg=6)
m.cyl((2.9,1.65,-1.45),(2.9,1.65,1.45),.045,seg=6)
for z,c in((-.65,'#9c6b42'),(.65,'#b98a5c')):m.box((2.9,1.02,z),(.03,1.15,.95),col=c,layer=11)
for s in(-1,1):m.beam((s*.1,2.75,1.95),(s*.55,3.25,2.0),.05,col='#e0d4bc',layer=0);m.beam((s*.35,3.0,1.97),(s*.25,3.35,2.05),.04,col='#e0d4bc',layer=0)
reg(m)
m=M('smithy',w=6,d=5);stonebase(m,5.6,4.6,.3,16)
for s in(-1,):
    m.box((-1.3,1.55,0),(2.7,2.5,4.3),col='#a89f90',layer=4)
door(m,-1.3,2.15,.95,1.95,y=.25);window(m,-2.65,1.7,0,.6,.7,face=-math.pi/2)
for z in(-2,2):m.box((2.5,1.55,z),(.22,2.5,.22),col=W2,layer=1);m.box((.3,1.55,z),(.22,2.5,.22),col=W2,layer=1)
for z in(-2.05,2.05):m.box((0,2.85,z),(5.4,.22,.22),col=W2,layer=1)
m.box((.75,.75,-1.3),(1.3,.95,1.2),col='#7d766d',layer=4);m.box((.75,1.25,-1.3),(.9,.1,.8),col='#ff7a30',slot=4)
chimney(m,.75,-1.55,.2,5.6,.8)
m.cyl((1.7,.3,.5),(1.7,.75,.5),.26,seg=9);m.box((1.7,.88,.5),(.62,.18,.24),col='#4b4e54');m.box((1.7,.8,.5),(.26,.14,.2),col='#3f4248')
m.loft([(2.4,.3,-1.2,.3,.3),(2.4,.8,-1.2,.34,.34)],col=W1,layer=1,seg=10);m.cyl((2.4,.72,-1.2),(2.4,.76,-1.2),.3,seg=10,col='#3f7f96',layer=0,cap=0,capcol='#3f7f96')
for i in range(3):m.beam((.4+i*.3,.3,1.7),(.35+i*.3,1.4,1.95),.05);m.box((.35+i*.3,1.42,1.95),(.22,.1,.06),col='#5a5e66')
gables(m,5.4,4.3,2.95,1.8);roof(m,5.5,4.4,2.95,1.8,.5,.4,'shingle');m.meta['smoke']=[.75,5.9,-1.55];reg(m)
m=M('tailor',w=6,d=4.6);stonebase(m,4.7,4.3,.42,14);o=m.xf;timber(m,4.5,4.1,.42,2.4);door(m,0,2.05,.95,1.95,y=.3);window(m,-1.4,1.8,2.05,.7,.8,flower=True);window(m,1.4,1.8,2.05,.7,.8,flower=True)
gables(m,4.5,4.1,2.82,2.0);chimney(m,-1.2,-1,.4,5.3,.55);roof(m,4.5,4.1,2.82,2.0,.45,.35,'shingle')
for z in(-1.4,1.4):m.cyl((3.3,0,z),(3.3,1.9,z),.06,seg=6)
m.cyl((3.3,1.85,-1.6),(3.3,1.85,1.6),.045,seg=6)
for i,c in enumerate(['#b4523f','#d9b45a','#4f7f8f']):m.box((3.3,1.25,-.95+i*.95),(.04,1.15,.8),col=c,layer=7)
m.meta['smoke']=[-1.2,5.6,-1];reg(m)
m=M('barn',w=8,d=5.4);stonebase(m,7.7,5.3,.4,22);n=14
for s in(-1,1):
    for i in range(n):
        x=-3.6+7.2*(i+.5)/n
        if s>0 and abs(x)<1.2:continue
        m.box((x,1.8,s*2.5),(7.2/n-.02,2.8,.1),col='#9a4b38',layer=1,slot=1,jit=.1)
    for i in range(9):m.box((s*3.65,1.8,-2.2+4.4*i/8),(.1,2.8,.53),col='#9a4b38',layer=1,slot=1,jit=.1)
    m.prism(.12,5,3.2,2.5,x=s*3.62,col='#9a4b38',layer=1,slot=1)
for s in(-1,1):
    m.box((s*1.75,1.55,2.62),(1.15,2.3,.09),col='#8a3f2f',layer=1,slot=1);m.beam((s*1.25,.5,2.7),(s*2.25,2.6,2.7),.1,col='#e8dfcd');m.box((s*1.75,2.65,2.69),(1.2,.12,.06),col='#e8dfcd',layer=1);m.box((s*1.75,.45,2.69),(1.2,.12,.06),col='#e8dfcd',layer=1);m.box((s*1.25,1.7,2.55),(.16,2.6,.2),col=W2,layer=1)
m.box((0,3.0,2.55),(2.7,.2,.2),col=W2,layer=1);m.box((0,.46,0),(7,.1,4.8),col='#c9a961',layer=3)
for i in range(5):m.box((-2.6+i*1.25,.85,-1.5),(1.1,.75,.8),(0,R.uniform(-.1,.1),0),col='#d4b25c',layer=3)
for i in range(3):m.box((-2.0+i*1.25,1.6,-1.5),(1.1,.75,.8),(0,R.uniform(-.1,.1),0),col='#d4b25c',layer=3)
roof(m,7.3,5.1,3.2,2.55,.5,.45,'thatch',rows=5);reg(m)
m=M('hall',w=9,d=6);stonebase(m,9,6,.55,30);y=.55
for s in(-1,1):m.box((0,y+1.4,s*2.7),(8.6,2.8,.35),col='#b3aa9a',layer=9);m.box((s*4.2,y+1.4,0),(.35,2.8,5.3),col='#aaa191',layer=9)
door(m,0,2.9,1.6,2.35,y=.5)
for x in(-3.2,-1.8,1.8,3.2):window(m,x,2.2,2.88,.6,1.2,shut=False);window(m,x,2.2,-2.88,.6,1.2,face=math.pi,shut=False)
for s in(-1,1):window(m,s*4.38,2.2,0,.7,1.2,face=s*math.pi/2,shut=False);m.cyl((s*1.5,.3,4.2),(s*1.5,3.1,4.2),.16,.14,10,col=W1)
m.box((0,.3,3.8),(4,.35,1.6),col=STONE,layer=9);m.box((0,.14,4.75),(3.2,.26,.5),col=STONE,layer=9)
gables(m,8.6,5.6,3.35,3.0);roof(m,8.6,5.6,3.35,3.0,.55,.5,'shingle')
roof(m,2.6,3.2,3.1,1.35,.25,.3,'shingle',rows=3,face=math.pi/2,z=3.7)
for s in(-1,1):m.cyl((s*3.2,0,3.6),(s*3.2,4.4,3.6),.06,seg=7);m.box((s*3.2+.42,3.55,3.6),(.8,1.5,.03),col='#b8413a',layer=7,slot=5)
m.box((0,7.0,0),(1.2,1.2,1.2),col='#e6d9bd',layer=5,slot=1);
for a in(-1,1):
    for b in(-1,1):m.box((a*.6,7.0,b*.6),(.14,1.3,.14),col=W2,layer=1)
for i in range(4):
    q=[(-.85,.85),(.85,.85),(.85,-.85),(-.85,-.85)];a,b=q[i],q[(i+1)%4];m.quad([(a[0],7.6,a[1]),(b[0],7.6,b[1]),(0,9.1,0),(0,9.1,0)],TILE,6,slot=2)
reg(m)
m=M('mine',w=4.6,d=4)
for p,s_ in(((-1.6,.9,-.9),(1.3,1.5,1.5)),((1.6,.9,-.9),(1.3,1.6,1.5)),((0,1.5,-1.6),(2.0,1.9,1.2)),((0,2.7,-.7),(1.5,.7,1.1)),((-2,.4,.5),(.7,.6,.7)),((2,.4,.6),(.7,.7,.7))):m.rock(p,s_,col='#6f6c69',sub=2,rough=.4)
m.box((0,1.05,-.45),(1.5,2.1,.5),col='#15110f')
for s in(-1,1):m.box((s*.85,1.1,.05),(.24,2.2,.26),col=W1,layer=1);m.box((s*.85,1.05,.9),(.2,2.1,.2),col=W1,layer=1)
for z in(.05,.9):m.box((0,2.25,z),(2.2,.24,.26),col=W1,layer=1)
for i in range(6):m.box((0,.05,.3+i*.35),(.95,.06,.14),col=W2,layer=1)
for s in(-1,1):m.box((s*.32,.11,1.2),(.06,.07,2.4),col='#5a5a5c')
m.box((0,.5,1.7),(.75,.5,1),col=W1,layer=1)
for i in range(6):m.rock((R.uniform(-.25,.25),.78,1.7+R.uniform(-.35,.35)),(.18,.15,.18),sub=1,col='#2b2b2e')
for s in(-1,1):
    for z in(1.4,2.0):m.cyl((s*.33,.2,z),(s*.42,.2,z),.17,seg=10,col='#4a4a4c',layer=0,cap=0,capcol='#4a4a4c')
reg(m)
m=M('market',w=7,d=5)
for k,(x,z,c1) in enumerate(((-2.2,-.8,'#c4473c'),(1.0,-1.1,'#d9a53a'),(2.2,1.6,'#3f7f8f'),(-1.4,1.8,'#6d8f4a'))):
    for a in(-1,1):m.box((x+a*1.0,1.05,z-.6),(.09,2.1,.09),col=W1,layer=1);m.box((x+a*1.0,.95,z+.6),(.09,1.9,.09),col=W1,layer=1)
    for i in range(6):m.box((x-.95+i*.38,2.1,z),(.39,.05,1.6),(.18,0,0),col=c1 if i%2 else '#efe6d2',layer=7)
    m.box((x,.75,z+.2),(2.0,.08,.8),col=W3,layer=1);m.box((x,.4,z+.55),(2.0,.65,.05),col=W1,layer=1)
    for i in range(9):m.rock((x-.8+i*.2,.86,z+.2+R.uniform(-.2,.2)),(.1,.09,.1),sub=1,layer=0,col=R.choice([['#c23b30','#d9a53a','#7a9a3a'],['#e0c070','#c98f4a','#b9743a'],['#a9b4b8','#7f9aa3','#c9d0d2'],['#7a5a8f','#5f8f3c','#d77f3a']][k]))
crate(m,3.0,-.6,0,.55,.3);props_barrel(m,-3.2,1.0);reg(m)
m=M('mill',w=5,d=5);stonebase(m,4.6,4.6,.4,18)
pr=[(0,.4,0,2.0,2.0),(0,2.4,0,1.85,1.85)];m.loft(pr,col='#a89f90',layer=4,seg=10,caps=False);m.loft([(0,2.4,0,1.9,1.9),(0,6.4,0,1.4,1.4),(0,6.45,0,.01,.01)],col='#e9dfc8',layer=5,slot=1,seg=10)
m.cyl((0,2.35,0),(0,2.5,0),2.0,seg=10,col=W2,layer=1,cap=1,capcol=W2)
for i in range(10):a=i/10*6.283+math.pi/2;m.beam((math.cos(a)*1.9,2.5,math.sin(a)*1.9),(math.cos(a)*1.42,6.4,math.sin(a)*1.42),.12,col=W2)
m.loft([(0,6.35,0,1.75,1.75),(0,7.2,0,1.2,1.2),(0,8.1,0,.02,.02)],col=TILE,layer=6,seg=10,slot=2);door(m,0,1.98,.95,1.95,y=.25);window(m,0,4.3,1.66,.5,.7,shut=False);m.cyl((0,6.7,.8),(0,6.7,2.1),.14,seg=8,col=W2)
m.meta['blades']=[0,6.7,2.1];reg(m)
m=M('blades',w=1,d=1);m.cyl((0,0,-.1),(0,0,.25),.22,seg=8,col=W2)
for k in range(4):
    r=rot(0,0,k*math.pi/2);m.xf=(r,np.zeros(3));m.box((0,1.75,.05),(.12,3.5,.1),col=W1,layer=1)
    for i in range(8):m.box((.38,.75+i*.38,.05),(.75,.05,.05),col=W2,layer=1)
    m.box((.4,2.05,.08),(.68,2.7,.02),col='#efe6d2',layer=7,slot=5);m.box((.76,2.05,.05),(.05,2.75,.05),col=W2,layer=1)
reg(m,ground=False)
m=M('keep',w=11,d=9);stonebase(m,10.4,8.4,.6,34);C='#b0a89a'
def tower(x,z,r,h,capc='#b8ada2'):
    m.loft([(x,0,z,r*1.12,r*1.12),(x,.7,z,r,r),(x,h,z,r*.95,r*.95)],col=C,layer=9,seg=12,caps=False);m.loft([(x,h-.35,z,r*.95,r*.95),(x,h-.05,z,r*1.2,r*1.2),(x,h+.35,z,r*1.2,r*1.2),(x,h+.36,z,.02,.02)],col=C,layer=9,seg=12)
    for i in range(10):a=i/10*6.283;m.box((x+math.cos(a)*r*1.12,h+.6,z+math.sin(a)*r*1.12),(.22,.55,r*.38),(0,-a,0),col=C,layer=0)
    m.loft([(x,h+.5,z,r*1.02,r*1.02),(x,h+1.5,z,r*.55,r*.55),(x,h+2.9,z,.02,.02)],col=capc,layer=6,seg=12,slot=2)
    m.cyl((x,h+2.8,z),(x,h+4.0,z),.04,seg=6,col=W2);m.box((x+.42,h+3.65,z),(.8,.5,.03),col='#b8413a',layer=7,slot=5)
    for hh in(h*.45,h*.75):window(m,x,hh,z+r*.97,.3,.8,shut=False,cross=False)
m.box((0,2.9,0),(7.2,4.8,5.6),col=C,layer=9)
for i in range(7):
    for s in(-1,1):m.box((-3.3+i*1.1,5.6,s*2.65),(.6,.65,.35),col=C)
for i in range(5):
    for s in(-1,1):m.box((s*3.45,5.6,-2.2+i*1.1),(.35,.65,.6),col=C)
roof(m,6.2,4.4,5.3,1.9,.1,.1,'shingle');door(m,0,2.85,1.8,2.7,y=.45)
for x in(-2.2,2.2):window(m,x,3.6,2.82,.7,1.5,shut=False)
window(m,0,4.25,2.82,1.0,1.1,shut=False)
for s in(-1,1):window(m,s*3.62,3.6,0,.7,1.5,face=s*math.pi/2,shut=False);m.box((s*1.5,2.6,2.9),(.7,2.3,.04),col='#b8413a',layer=7,slot=5)
tower(-4,2.9,1.15,6.2);tower(4,2.9,1.15,6.2);tower(-4,-2.9,1.15,6.2);tower(4,-2.9,1.35,8.4);m.box((0,.2,3.7),(3,.4,1.6),col=STONE,layer=9);reg(m,rays=20)
m=M('school',w=6,d=4.8);stonebase(m,5.8,4.6,.42,16);timber(m,5.6,4.4,.42,2.6,col='#e9d2a4');door(m,0,2.2,1.05,2.05,y=.3)
for x in(-1.8,1.8):window(m,x,1.95,2.2,.9,1.0,shut=False,flower=True)
for s in(-1,1):window(m,s*2.8,1.95,0,.9,1.0,face=s*math.pi/2,shut=False)
gables(m,5.6,4.4,3.02,2.1,col='#e9d2a4');roof(m,5.6,4.4,3.02,2.1,.45,.4,'shingle')
for a in(-1,1):
    for b in(-1,1):m.box((a*.42,5.6,b*.42),(.12,1.3,.12),col=W2,layer=1)
m.loft([(0,5.45,0,.26,.26),(0,5.75,0,.16,.16),(0,5.85,0,.03,.03)],col='#c9a24a',seg=9)
for i in range(4):q=[(-.65,.65),(.65,.65),(.65,-.65),(-.65,-.65)];a,b=q[i],q[(i+1)%4];m.quad([(a[0],6.2,a[1]),(b[0],6.2,b[1]),(0,7.1,0),(0,7.1,0)],TILE,6,slot=2)
reg(m)
m=M('statue',w=2,d=2);m.box((0,.2,0),(2,.4,2),col='#b9b2a5',layer=9);m.box((0,.8,0),(1.2,.9,1.2),col='#c5beb0',layer=9);m.box((0,1.3,0),(1.4,.15,1.4),col='#b9b2a5')
G='#d8b04a'
m.loft([(0,1.38,0,.42,.34),(0,2.1,0,.32,.26),(0,2.6,0,.36,.25),(0,2.95,0,.3,.2),(0,3.02,0,.1,.1)],col=G,seg=12);m.loft([(0,3.0,0,.08,.08),(0,3.1,0,.16,.17),(0,3.28,0,.17,.18),(0,3.42,0,.1,.1),(0,3.44,0,.01,.01)],col=G,seg=10)
for i in range(6):a=i*1.047;m.box((math.cos(a)*.15,3.48,math.sin(a)*.15),(.05,.18,.05),col=G)
m.cyl((.34,2.8,0),(.75,3.3,.25),.09,.07,8,col=G,layer=0,cap=0,capcol=G);m.cyl((.75,2.7,.25),(.78,4.1,.27),.035,seg=6,col=G,layer=0,cap=0,capcol=G);m.cyl((-.34,2.8,0),(-.42,2.1,.12),.09,.08,8,col=G,layer=0,cap=0,capcol=G);reg(m)
# ---------- Kleinteile
m=M('lantern',w=.4,d=.4);m.box((0,1.6,0),(.13,3.2,.13),col=W2,layer=1);m.box((.24,3.1,0),(.62,.09,.09),col=W2,layer=1);m.beam((.03,2.72,0),(.36,3.06,0),.06,.06,col=W2)
m.box((.42,2.76,0),(.2,.30,.2),col='#ffc46a',slot=4);m.box((.42,2.95,0),(.28,.07,.28),col='#3c3c3e');m.box((.42,2.58,0),(.26,.06,.26),col='#3c3c3e');m.rock((0,.05,0),(.22,.12,.22),sub=1)
if FEIN:
    for a in(-1,1):
        for b in(-1,1):m.box((.42+a*.112,2.76,b*.112),(.022,.34,.022),col='#2c2d30',bev=.004)
    m.loft([(.42,2.98,0,.13,.13),(.42,3.03,0,.07,.07),(.42,3.06,0,.02,.02)],col='#2c2d30',seg=8)
    for y in(.35,2.4):m.box((0,y,0),(.15,.04,.15),col='#2c2d30',bev=.006)
reg(m)
m=M('grave',w=.8,d=.5);m.box((0,.42,-.6),(.62,.85,.15),(.05,0,.03),col='#9c978c',layer=8,bev=.07);m.box((0,.5,-.51),(.3,.06,.04),(.05,0,.03),col='#6f6b63');m.box((0,.55,-.51),(.06,.3,.04),(.05,0,.03),col='#6f6b63');m.rock((0,.02,.25),(.42,.18,.85),sub=2,rough=.12,col='#6d543a',layer=14,nr=1);reg(m)
m=M('fence',w=2,d=.2)
for x in(-.95,0):m.cyl((x,0,0),(x,1.0,0),.06,.05,6,col=W1)
for y in(.4,.75):m.beam((-1.0,y+R.uniform(-.03,.03),.05),(1.0,y+R.uniform(-.03,.03),.05),.06,.05,col=W3)
reg(m)
m=M('logpile1',w=1,d=1);m.cyl((-.7,.11,0),(.7,.11,0),.11,.1,8);reg(m)
m=M('stone1',w=.4,d=.4);m.rock((0,.13,0),(.2,.16,.18),sub=1,col='#9b958b');reg(m)
m=M('coal1',w=.4,d=.4);m.rock((0,.12,0),(.19,.15,.17),sub=1,col='#2c2c30');m.rock((.2,.07,.05),(.1,.08,.1),sub=1,col='#37373c');reg(m)
m=M('basket1',w=.4,d=.4);m.loft([(0,0,0,.17,.17),(0,.24,0,.23,.23),(0,.25,0,.2,.2),(0,.18,0,.01,.01)],col='#b98d52',layer=7,seg=10)
for i in range(9):a=i*2.4;q=.045*math.sqrt(i)*1.3;m.rock((math.cos(a)*q,.25+R.random()*.03,math.sin(a)*q),(.06,.055,.06),sub=1,layer=0,col=R.choice(['#c23b30','#a8324a','#d9a53a','#7a9a3a']))
reg(m)
m=M('meat1',w=.4,d=.4);m.loft([(0,.1,-.22,.05,.05),(0,.1,-.12,.13,.1),(0,.1,.05,.14,.11),(0,.1,.16,.06,.06)],col='#a8443a',seg=9,ax='z');m.cyl((0,.1,.12),(0,.1,.32),.03,seg=6,col='#efe6d6',layer=0,cap=0,capcol='#efe6d6');reg(m)
m=M('hide1',w=.4,d=.4);m.cyl((-.3,.1,0),(.3,.1,0),.1,seg=9,col='#9c6b42',layer=11,cap=11,capcol='#c49a6a');m.cyl((-.02,.1,0),(.04,.1,0),.108,seg=9,col='#5a3f2a',layer=0,cap=None);reg(m)
m=M('sheaf1',w=.4,d=.4);m.loft([(0,0,0,.17,.17),(0,.3,0,.09,.09),(0,.62,0,.2,.2),(0,.8,0,.05,.05)],col='#d9b657',layer=3,seg=9);m.cyl((0,.27,0),(0,.34,0),.105,seg=9,col='#8a6a34',layer=0,cap=None);reg(m)
m=M('barrel1',w=.6,d=.6);props_barrel(m,0,0);reg(m)
m=M('crate1',w=.6,d=.6);crate(m,0,0);reg(m)
m=M('coin1',w=.4,d=.4);m.loft([(0,0,0,.17,.17),(0,.14,0,.2,.2),(0,.27,0,.1,.1),(0,.32,0,.06,.06),(0,.38,0,.1,.1)],col='#a07a4a',layer=7,seg=9);m.cyl((0,.29,0),(0,.32,0),.075,seg=8,col='#d8b04a',layer=0,cap=None)
for i in range(5):a=i*1.3;m.cyl((.25*math.cos(a),0,.25*math.sin(a)),(.25*math.cos(a),.03,.25*math.sin(a)),.05,seg=8,col='#e3b94a',layer=0,cap=0,capcol='#f0cb5e')
reg(m)
m=M('cart',w=1.4,d=2.2);m.box((0,.7,0),(1.2,.1,2),col=W3,layer=1)
for s in(-1,1):
    m.box((s*.6,.95,0),(.07,.45,2),col=W1,layer=1);m.cyl((s*.7,.5,.2),(s*.8,.5,.2),.5,seg=16,col=W2,layer=1,cap=1,capcol=W1);m.cyl((s*.69,.5,.2),(s*.83,.5,.2),.1,seg=8,col='#4a4a4c',layer=0,cap=0,capcol='#4a4a4c');m.box((s*.45,.7,1.6),(.08,.08,1.4),col=W1,layer=1)
m.box((0,.95,-1),(1.2,.45,.07),col=W1,layer=1);reg(m)
for i in range(3):
    m=M('rock%d'%i,w=1.6,d=1.6);m.rock((0,.42,0),(1.0,.75,.85),sub=3,rough=.55,seed=11+i*7);m.rock((.85,.2,.4),(.45,.36,.4),sub=2,rough=.5);m.rock((-.6,.15,.75),(.33,.25,.36),sub=2,rough=.5);reg(m)
m=M('coalrock',w=1.6,d=1.6);m.rock((0,.42,0),(1.0,.7,.85),sub=3,rough=.55,seed=41,col='#55534f')
for i in range(14):a=i*2.4;q=.35+.5*R.random();m.rock((math.cos(a)*q,.95-q*.65+R.uniform(-.1,.05),math.sin(a)*q*.85),(.2,.18,.2),sub=1,col='#232327',rough=.5)
m.rock((.85,.2,.4),(.4,.32,.36),sub=2,col='#2a2a2e');reg(m)
m=M('stump',w=.5,d=.5);m.loft([(0,-.1,0,.34,.34),(0,.06,0,.24,.24),(0,.32,0,.2,.2)],col='#6b4a30',layer=2,seg=9);m.cyl((0,.3,0),(0,.33,0),.2,seg=9,cap=12,capcol='#d6ae78');reg(m)
m=M('arrow',w=.1,d=.1);m.cyl((0,0,-.4),(0,0,.4),.012,seg=5,col=W3,layer=0,cap=None);m.cyl((0,0,.4),(0,0,.5),.025,.001,seg=5,col='#6a6e74',layer=0,cap=None)
for k in range(2):m.box((0,0,-.36),(.09 if k else .008,.008 if k else .09,.14),col='#efe6d6',bev=.001)
reg(m,ao=0)
m=M('spear',w=.1,d=.1);m.cyl((0,0,-.95),(0,0,.95),.02,seg=6,col=W1,layer=1,cap=None);m.cyl((0,0,.9),(0,0,1.2),.05,.002,seg=6,col='#8a8f96',layer=0,cap=None);reg(m,ao=0)
m=M('scaffold',w=4,d=4)
for x in(-1,1):
    for z in(-1,1):m.cyl((x*1.05,0,z*1.05),(x*1.05,1.0,z*1.05),.035,.03,5,col=W3)
reg(m)
m=M('boat',w=1.2,d=3);m.loft([(0,.42,-1.4,.05,.05),(0,.28,-1.0,.36,.26),(0,.24,0,.5,.3),(0,.28,1.0,.36,.26),(0,.45,1.45,.04,.05)],col=W1,layer=1,seg=12,ax='z')
m.box((0,.5,-.4),(.9,.06,.25),col=W3,layer=1);m.box((0,.5,.5),(.85,.06,.25),col=W3,layer=1);reg(m)
# ---------- Werkstaetten
m=M('sawmill',w=8,d=5);stonebase(m,7.8,4.8,.22,20);m.box((0,.24,0),(7.6,.08,4.6),col=W3,layer=1)
for x in(-3.6,0,3.6):
    for z in(-2.1,2.1):m.box((x,1.7,z),(.22,2.9,.22),col=W2,layer=1);[m.beam((x+a*.05,2.4,z),(x+a*.75,3.05,z),.1,col=W1) for a in(-1,1) if abs(x+a*.75)<3.7]
for z in(-2.1,2.1):m.box((0,3.15,z),(7.6,.22,.22),col=W2,layer=1)
for i in range(8):m.box((0,.45+i*.29,-2.12),(7.2,.27,.07),col='#94704c',layer=1,jit=.12)
for i in range(7):m.box((-3.62,.45+i*.29,-.6),(.07,.27,2.9),col='#94704c',layer=1,jit=.12)
m.box((0,.8,.2),(6.4,.14,.5),col=W1,layer=1)
for x in(-2.8,-1,1,2.8):m.box((x,.5,.2),(.14,.55,.6),col=W2,layer=1)
m.cyl((-2.9,1.02,.2),(.3,1.02,.2),.17,.16,9);m.cyl((.75,1.0,.12),(.75,1.0,.17),.62,seg=26,col='#b9bfc6',layer=0,cap=0,capcol='#c6ccd3')
for i in range(26):a=i/26*6.283;m.box((.75+math.cos(a)*.63,1.0+math.sin(a)*.63,.145),(.07,.05,.04),(0,0,a),col='#9aa1a9',bev=.005);m.hold=True
m.hold=False;m.box((.75,.5,.6),(.5,.5,.5),col=W1,layer=1);m.box((1.9,.93,.2),(1.8,.07,.34),col='#d2aa70',layer=1)
for j in range(5):
    for i in range(3):m.box((2.2,.33+j*.085,-1.5+i*.3),(2.3,.065,.27),(0,R.uniform(-.02,.02),0),col='#d2aa70',layer=1,jit=.1)
m.rock((.9,.3,.95),(.75,.22,.5),sub=2,rough=.15,layer=15,col='#d9b878');woodstack(m,-3.2,-1.35,5,1.7,.14,3);roof(m,7.6,4.6,3.25,1.7,.5,.4,'shingle')
for i in range(3):m.cyl((-3.4,.17+i*.0,3.0+i*.36),(-.6,.17,3.0+i*.36),.17,.15,9)
sign(m,3.75,2.3,2.0,lambda sx:(m.cyl((sx*.03,0,.42),(sx*.045,0,.42),.17,seg=14,col='#c6ccd3',layer=0,cap=0,capcol='#c6ccd3')),0);reg(m)
m=M('mason',w=6.4,d=5);o=m.xf;m.xf=(np.eye(3),np.array([-1.5,0,0]));stonebase(m,3.4,4.4,.3,12)
for s in(-1,1):m.box((0,1.42,s*2.0),(3.2,2.24,.3),col='#b0a797',layer=4);m.box((s*1.45,1.5,0),(.3,2.4,3.7),col='#a89f90',layer=4)
wallstones(m,3.2,4.1,.3,2.4,24);window(m,-.0,1.8,2.15,.7,.8,sc='#ffffff');m.xf=o;door(m,.12,.6,.95,1.95,face=math.pi/2,y=.25);
s_=m.xf;m.xf=(np.eye(3),np.array([-1.5,0,0]));gables(m,3.2,4.0,2.8,1.8);roof(m,3.2,4.0,2.8,1.8,.4,.3,'shingle');m.xf=s_
for x,z,h_ in((1.2,-1.6,.5),(2.1,-1.6,.5),(1.65,-1.6,1.0),(2.7,-.7,.5)):m.box((x,h_-.25,z),(.85,.48,.6),(0,R.uniform(-.05,.05),0),col='#c9c1b2',layer=8,bev=.03)
m.box((1.7,.35,.9),(1.0,.6,.7),col=W1,layer=1);m.box((1.7,.82,.9),(.75,.38,.5),(0,.1,0),col='#cfc7b8',layer=8,bev=.03)
for a in(0,2.09,4.19):m.beam((2.1+math.cos(a)*1.2,0,-.9+math.sin(a)*1.2),(2.1,3.2,-.9),.09,col=W1)
m.cyl((2.1,1.5,-.9),(2.1,3.1,-.9),.015,seg=5,col='#c9b48a',layer=0,cap=None);m.box((2.1,1.35,-.9),(.6,.34,.42),col='#c9c1b2',layer=8,bev=.03)
for i in range(16):m.rock((R.uniform(.6,2.9),.05,R.uniform(.3,2.0)),(.1,.07,.1),sub=1,col='#c4bbab');m.hold=True
m.hold=False;reg(m)
m=M('bakery',w=6.4,d=5);stonebase(m,4.8,4.4,.42,18);timber(m,4.6,4.2,.42,2.45);door(m,-.9,2.1,.95,1.95,y=.3);canopy(m,-.9,2.62,2.1);doorlamp(m,-.05,1.95,2.1)
m.box((1.15,1.75,2.12),(1.5,1.1,.08),col='#3a2a1e');m.box((1.15,1.12,2.35),(1.8,.07,.6),col=W3,layer=1)
for i in range(7):m.rock((.5+i*.22,1.24,2.35+R.uniform(-.12,.12)),(.13,.08,.09),sub=2,rough=.05,layer=0,col=R.choice(['#c98f4a','#b9743a','#d9a860']));m.hold=True
m.hold=False
for i in range(6):m.box((.4+i*.3,2.45,2.5),(.31,.04,.9),(.45,0,0),col='#efe6d2' if i%2 else '#ffffff',layer=7,slot=0 if i%2 else 5)
gables(m,4.6,4.2,2.87,2.1);roof(m,4.6,4.2,2.87,2.1,.45,.35,'shingle')
m.loft([(2.95,0,-.4,.95,1.0),(2.95,.8,-.4,.95,1.0),(2.95,1.3,-.4,.8,.85),(2.95,1.65,-.4,.45,.5),(2.95,1.75,-.4,.02,.02)],col='#b5835f',layer=4,seg=14);m.box((2.95,.85,.58),(.55,.45,.12),col='#ff8a3a',slot=4);m.box((2.95,1.13,.62),(.8,.12,.16),col='#8f8478',layer=8);m.box((2.95,.58,.7),(.9,.1,.35),col='#9c9184',layer=8);chimney(m,2.75,-.95,0,4.4,.5);m.meta['smoke']=[2.75,4.7,-.95]
sign(m,-2.0,2.35,2.0,lambda sx:[m.cyl((sx*.03,math.sin(a)*.11,.42+math.cos(a)*.11),(sx*.05,math.sin(a+.7)*.11,.42+math.cos(a+.7)*.11),.03,seg=6,col='#c98f4a',layer=0) for a in(0,.9,1.8,2.7,3.6,4.5,5.4)]);props_barrel(m,-2.7,1.3);reg(m)
m=M('smoker',w=5,d=4);stonebase(m,2.8,2.8,.3,10);m.xf=(np.eye(3),np.array([-.8,0,0]))
for s in(-1,1):m.box((0,1.3,s*1.15),(2.6,2.0,.3),col='#a89f90',layer=4);m.box((s*1.15,1.3,0),(.3,2.0,2.1),col='#a89f90',layer=4)
wallstones(m,2.6,2.6,.3,1.9,18);door(m,0,1.3,.85,1.75,y=.2);m.xf=None
m.xf=(np.eye(3),np.array([-.8,0,0]));roof(m,2.6,2.6,2.3,2.0,.4,.3,'plank');m.box((0,4.35,0),(.8,.5,.6),col=W2,layer=1);m.box((0,4.7,0),(1.1,.1,.9),col=W1,layer=1);m.xf=None;m.meta['smoke']=[-.8,4.9,0]
for x in(1.3,2.4):
    for z in(-1.3,1.3):m.cyl((x,0,z),(x,1.9,z),.055,seg=6)
for z in(-1.3,1.3):m.cyl((1.1,1.85,z),(2.6,1.85,z),.05,seg=6)
for x in(1.45,1.85,2.25):
    m.cyl((x,1.82,-1.45),(x,1.82,1.45),.025,seg=5);
    for i in range(5):m.loft([(x,1.75,-1.05+i*.5,.02,.02),(x,1.5,-1.05+i*.5,.1,.07),(x,1.2,-1.05+i*.5,.11,.08),(x,1.05,-1.05+i*.5,.03,.03)],col=R.choice(['#8f3f33','#a8553f','#9c4a3a']),seg=7);m.hold=True
    m.hold=False
props_barrel(m,.9,1.5,0,.9);reg(m)
m=M('smelter',w=6,d=5);stonebase(m,5.6,4.6,.3,20);m.loft([(-1.2,.2,0,1.5,1.5),(-1.2,1.6,0,1.3,1.3),(-1.2,3.6,0,.85,.85),(-1.2,4.6,0,.8,.8),(-1.2,4.65,0,.95,.95),(-1.2,4.9,0,.95,.95),(-1.2,4.95,0,.6,.6)],col='#9a7a66',layer=9,seg=14)
for yy in(1.2,2.4,3.6):q=1.42-(yy-1.0)*.24;m.cyl((-1.2,yy,0),(-1.2,yy+.12,0),q,q-.02,16,col='#4b4e54',layer=0,cap=None)
m.box((-1.2,.65,1.38),(.8,.8,.3),col='#ff7a2a',slot=4);m.box((-1.2,1.15,1.45),(1.1,.2,.4),col='#8f8478',layer=8);m.box((-1.2,.34,2.0),(.3,.08,1.1),col='#ff9a40',slot=4);m.meta['smoke']=[-1.2,5.1,0]
for x in(.7,2.6):
    for z in(-1.9,1.9):m.box((x,1.45,z),(.2,2.5,.2),col=W2,layer=1)
for z in(-1.9,1.9):m.box((1.65,2.75,z),(2.3,.2,.2),col=W2,layer=1)
m.xf=(np.eye(3),np.array([1.65,0,0]));roof(m,2.2,4.0,2.8,1.1,.35,.3,'shingle');m.xf=None
for j in range(3):
    for i in range(3-j%2):m.box((1.3+i*.34,.37+j*.13,-1.0),(.3,.12,.62),(0,R.uniform(-.05,.05),0),col='#8d949c',jit=.1,bev=.03)
for i in range(12):m.rock((2.1+R.uniform(-.4,.4),.35+R.random()*.2,.9+R.uniform(-.4,.4)),(.2,.16,.2),sub=1,col='#2c2c30');m.hold=True
m.hold=False;reg(m)
m=M('station',w=12,d=6);m.box((0,.25,1.9),(12,.5,1.9),col='#b3aa9a',layer=9);m.box((0,.52,2.78),(12,.06,.16),col='#e8dfcd')
m.xf=(np.eye(3),np.array([0,0,-.9]));stonebase(m,7.4,3.7,.5,20)
for s in(-1,1):m.box((0,1.85,s*1.65),(7,2.7,.3),col='#a9694f',layer=9);m.box((s*3.4,1.85,0),(.3,2.7,3.2),col='#a9694f',layer=9)
for sx in(-1,1):
    for sz in(-1,1):
        for j in range(8):m.box((sx*3.4,.65+j*.34,sz*1.65),(.4+.1*(j%2),.3,.4+.1*(1-j%2)),col='#d8cfbd',bev=.03)
m.box((0,3.2,0),(7.3,.16,3.7),col='#d8cfbd');door(m,0,1.8,1.3,2.2,y=.45)
for x in(-2.4,2.4):window(m,x,1.95,1.8,1.0,1.4,shut=False);window(m,x,1.95,-1.8,1.0,1.4,face=math.pi,shut=False)
gables(m,7,3.3,3.28,1.7);roof(m,7,3.3,3.28,1.7,.4,.35,'shingle');dormer(m,0,3.75,1.35,1.4,1.0)
m.cyl((0,3.15,1.85),(0,3.15,1.93),.36,seg=18,col='#3a3a3c',layer=0,cap=0,capcol='#f4eedf');m.box((0,3.25,1.95),(.035,.22,.02),col='#222');m.box((.07,3.15,1.95),(.16,.035,.02),col='#222');m.xf=None
for x in(-5,-2.5,2.5,5):m.cyl((x,.5,2.3),(x,3.0,2.3),.07,seg=8,col='#3f5a52',layer=0);[m.beam((x+a*.05,2.5,2.3),(x+a*.5,2.95,2.3),.05,col='#3f5a52',layer=0) for a in(-1,1)]
m.box((0,3.05,2.3),(11.6,.14,.14),col='#3f5a52');
for i in range(29):m.box((-5.6+i*.4,3.22,1.75),(.4,.05,2.3),(.13,0,0),col=TILE if i%2 else '#a89d92',layer=1,slot=2,grain=2)
bench(m,-3.6,1.55);bench(m,3.6,1.55);crate(m,5.2,1.6,.5,.6,.2);crate(m,4.6,1.5,.5,.5);props_barrel(m,-5.3,1.6,.5)
for x in(-4.6,4.6):m.cyl((x,.5,2.55),(x,2.5,2.55),.04,seg=6,col='#3a3a3c',layer=0);m.box((x,2.62,2.55),(.2,.28,.2),col='#ffc46a',slot=4);m.box((x,2.8,2.55),(.28,.06,.28),col='#3a3a3c')
reg(m)
# ---------- Bahn
m=M('rail',w=1.6,d=2)
for i in range(4):m.box((0,.1,-.75+i*.5),(1.75,.12,.24),(0,R.uniform(-.03,.03),0),col='#6a4e36',layer=1,jit=.15)
for i in range(26):m.rock((R.uniform(-.95,.95),.03,R.uniform(-1,1)),(.13,.08,.13),sub=1,col=R.choice(['#8d867c','#a09a8f','#77716a']));m.hold=True
m.hold=False
for s in(-1,1):m.box((s*.56,.19,0),(.1,.05,2.02),col='#6d727a',bev=.01);m.box((s*.56,.245,0),(.045,.08,2.02),col='#8e959e',bev=.008);m.box((s*.56,.29,0),(.075,.035,2.02),col='#c3cad2',bev=.008)
reg(m)
m=M('trestle',w=1.6,d=2)
for s in(-1,1):m.beam((s*.62,-.05,0),(s*1.0,-3.4,0),.2,col=W1);m.box((s*.6,-.12,0),(.2,.2,2.0),col=W1,layer=1)
m.beam((-.8,-1.4,0),(.8,-1.4,0),.13,col=W2);m.beam((-.75,-.4,.03),(.95,-2.6,.03),.1,col=W2);m.beam((.75,-.4,-.03),(-.95,-2.6,-.03),.1,col=W2);reg(m,ground=False)
def wheel(m,x,z,r,c='#7d2f28'):
    m.cyl((x-.05,r+.3,z),(x+.05,r+.3,z),r,seg=16,col='#4b4e54',layer=0,cap=0,capcol='#5a5e66');sg=1 if x>0 else -1
    for i in range(8):a=i*.785;m.box((x+sg*.055,r+.3+math.sin(a)*r*.45,z+math.cos(a)*r*.45),(.03,.06,r*.85),(-a,0,0),col=c);m.hold=True
    m.hold=False;m.cyl((x+sg*.04,r+.3,z),(x+sg*.1,r+.3,z),r*.22,seg=8,col='#c9a24a',layer=0,cap=0,capcol='#c9a24a')
m=M('loco',w=1.6,d=4.6);RD,BK,BR='#8f3a30','#2f3338','#c9a24a'
m.box((0,.85,-.1),(1.15,.2,4.2),col=RD)
for s in(-1,1):
    for z in(1.35,.75):wheel(m,s*.6,z,.26)
    for z in(-.1,-1.05):wheel(m,s*.6,z,.42)
    m.box((s*.72,.62,-.55),(.05,.08,1.15),col='#c3cad2');m.box((s*.72,.62,.5),(.05,.06,1.2),col='#c3cad2');m.cyl((s*.68,.68,1.25),(s*.68,.68,1.75),.14,seg=10,col=BK,layer=0,cap=0,capcol=BR)
m.cyl((0,1.42,-.7),(0,1.42,1.7),.5,seg=18,col='#35594f',layer=0,cap=0,capcol=BK)
for z in(-.4,.25,.9,1.55):m.cyl((0,1.42,z),(0,1.42,z+.06),.515,seg=18,col=BR,layer=0,cap=None)
m.cyl((0,1.42,1.7),(0,1.42,1.78),.44,.4,16,col=BK,layer=0,cap=0,capcol='#3d4248');m.cyl((0,1.42,1.77),(0,1.42,1.84),.09,seg=8,col=BR,layer=0,cap=0,capcol=BR)
m.cyl((0,1.8,1.35),(0,2.5,1.35),.14,.15,12,col=BK,layer=0,cap=None);m.cyl((0,2.45,1.35),(0,2.75,1.35),.17,.3,12,col=BK,layer=0,cap=0,capcol='#111');m.cyl((0,2.75,1.35),(0,2.82,1.35),.32,seg=12,col=BR,layer=0,cap=None)
m.loft([(0,1.85,.55,.2,.2),(0,2.1,.55,.19,.19),(0,2.24,.55,.1,.1),(0,2.27,.55,.01,.01)],col=BR,seg=12);m.loft([(0,1.85,-.2,.15,.15),(0,2.05,-.2,.14,.14),(0,2.15,-.2,.02,.02)],col=BR,seg=10)
m.box((0,2.02,1.72),(.24,.26,.2),col='#ffd98a',slot=4);m.box((0,2.18,1.72),(.3,.05,.26),col=BK)
for s in(-1,1):m.box((s*.6,1.35,-1.4),(.06,.85,1.3),col=RD);m.box((s*.6,2.3,-1.4),(.06,.12,1.3),col=RD);[m.box((s*.6,2.0,z),(.07,.55,.09),col=RD) for z in(-.8,-1.4,-2.0)]
m.box((0,1.35,-.78),(1.2,.85,.06),col=RD);m.box((0,1.05,-1.4),(1.2,.08,1.3),col=W1,layer=1);m.loft([(0,2.36,-2.25,.75,.02),(0,2.38,-2.2,.78,.16),(0,2.38,-.55,.78,.16),(0,2.36,-.5,.75,.02)],col=BK,seg=16,ax='z');m.box((0,.75,2.1),(1.3,.22,.12),col=RD)
for s in(-1,1):m.cyl((s*.42,.78,2.14),(s*.42,.78,2.32),.1,.12,10,col=BK,layer=0,cap=0,capcol='#5a5e66')
for i in range(5):m.beam((-.5+i*.25,.62,2.1),(-.3+i*.15,.18,2.42),.05,col=BK,layer=0)
reg(m)
m=M('wagon',w=1.5,d=3.4);m.box((0,.78,0),(1.2,.16,3.2),col=W2,layer=1)
for s in(-1,1):
    for z in(-1.0,1.0):wheel(m,s*.58,z,.27,'#5a5e66')
    for j in range(3):m.box((s*.62,1.0+j*.19,0),(.06,.17,3.2),col='#7a4a34',layer=1,jit=.12)
    for z in(-1.5,-.5,.5,1.5):m.box((s*.67,1.18,z),(.05,.62,.1),col='#4b4e54')
    for j in range(3):m.box((0,1.0+j*.19,s*1.6),(1.2,.17,.06),col='#7a4a34',layer=1,jit=.12)
m.cyl((0,.78,1.6),(0,.78,1.95),.05,seg=6,col='#3a3a3c',layer=0);m.cyl((0,.78,-1.95),(0,.78,-1.6),.05,seg=6,col='#3a3a3c',layer=0);reg(m)
m=M('coach',w=1.5,d=3.8);m.box((0,.78,0),(1.2,.16,3.6),col=W2,layer=1)
for s in(-1,1):
    for z in(-1.2,1.2):wheel(m,s*.58,z,.27,'#5a5e66')
    m.box((s*.62,1.2,0),(.06,.7,3.5),col='#35594f');m.box((s*.62,2.15,0),(.06,.16,3.5),col='#35594f');m.box((s*.66,1.55,0),(.03,.05,3.5),col=BR)
    for i in range(6):m.box((s*.62,1.85,-1.72+i*.688),(.07,.6,.12),col='#35594f')
    m.quad([(s*.6,1.55,-1.7*s),(s*.6,1.55,1.7*s),(s*.6,2.1,1.7*s),(s*.6,2.1,-1.7*s)][::-1],'#ffd89a',slot=3);m.box((0,1.5,s*1.75),(1.2,1.4,.06),col='#35594f')
m.loft([(0,2.24,-1.95,.72,.02),(0,2.26,-1.9,.74,.15),(0,2.26,1.9,.74,.15),(0,2.24,1.95,.72,.02)],col='#d8cfbd',seg=16,ax='z');reg(m)
# ---------- Anbauten, mit denen Bewohner ihr Haus verschoenern
m=M('dec_wood',w=2,d=1);woodstack(m,-.1,-.35,5,.6,.08,4,face=math.pi/2);m.cyl((.75,0,.2),(.75,.4,.2),.22,seg=9);m.beam((.75,.42,.2),(1.1,.85,.3),.035);m.box((.77,.46,.2),(.05,.12,.16),(0,0,.5),col='#8d949c');reg(m)
m=M('dec_flower',w=2,d=.5);flowers(m,-.8,.8,0,10);[m.rock((-.95+i*.27,.06,.26),(.12,.08,.09),sub=1,col='#b7ae9f') for i in range(8)];reg(m)
m=M('dec_bench',w=1.4,d=.6);bench(m,0,0);m.loft([(.95,0,0,.17,.17),(.95,.32,0,.22,.22),(.95,.33,0,.17,.17),(.95,.28,0,.01,.01)],col='#b0694a',seg=10);[m.rock((.95+math.cos(a)*.1,.45,math.sin(a)*.1),(.12,.14,.12),sub=1,layer=13,col='#5f8a3e') for a in(0,2,4)];reg(m)
m=M('dec_garden',w=2.6,d=2);m.box((0,.05,0),(2.3,.14,1.7),col='#5a4330',layer=10,bev=.05)
for z in(-.95,.95):
    for i in range(12):
        if z>0 and 4<i<8:continue
        m.box((-1.2+i*.218,.32,z),(.09,.64+R.uniform(-.05,.05),.035),col='#d8cfbd',layer=1,jit=.08);m.hold=True
    m.hold=False;m.box((0,.42,z-.03),(2.45,.05,.03),col='#c9bfac',layer=1) if z<0 else None
for x in(-1.24,1.24):
    for i in range(8):m.box((x,.32,-.85+i*.24),(.035,.64+R.uniform(-.05,.05),.09),col='#d8cfbd',layer=1,jit=.08);m.hold=True
    m.hold=False;m.box((x,.42,0),(.03,.05,1.9),col='#c9bfac',layer=1)
for j in range(3):
    for i in range(6):
        c=[('#7fa03f',.13),('#4f7a35',.11),('#e08a2e',.12)][j];m.rock((-.95+i*.38,.18,-.5+j*.5),(c[1],c[1]*.85,c[1]),sub=1,layer=13 if j<2 else 0,col=c[0])
reg(m)
m=M('dec_line',w=2.4,d=.3)
for x in(-1.2,1.2):m.cyl((x,0,0),(x,1.8,0),.045,seg=6);m.box((x,1.75,0),(.06,.06,.5),col=W1,layer=1)
m.cyl((-1.2,1.75,.1),(1.2,1.75,.1),.01,seg=4,col='#e6ddca',layer=0,cap=None)
for x,c,w_,h_ in((-.8,'#efe6d2',.45,.65),(-.2,'#a8553f',.4,.5),(.35,'#5d7a8c',.42,.6),(.85,'#efe6d2',.4,.45)):m.box((x,1.74-h_/2,.1),(w_,h_,.03),(R.uniform(-.06,.06),0,0),col=c,layer=7)
reg(m)
m=M('fountain',w=4,d=4)
for i in range(16):a=(i+.5)/16*6.283;m.box((math.cos(a)*1.75,.32,math.sin(a)*1.75),(.34,.64,.7),(0,-a,0),col='#c2baa9',layer=8,bev=.05,jit=.1)
m.cyl((0,.1,0),(0,.5,0),1.65,seg=20,col='#3f7f96',layer=0,cap=0,capcol='#4f9ab8');m.loft([(0,.1,0,.34,.34),(0,.9,0,.22,.22),(0,1.2,0,.2,.2),(0,1.3,0,.85,.85),(0,1.45,0,.95,.95),(0,1.46,0,.8,.8),(0,1.4,0,.02,.02)],col='#c9c1b0',layer=8,seg=14);m.cyl((0,1.38,0),(0,1.42,0),.8,seg=14,col='#4f9ab8',layer=0,cap=0,capcol='#66b0cc');m.loft([(0,1.35,0,.12,.12),(0,1.9,0,.1,.1),(0,2.0,0,.3,.3),(0,2.08,0,.32,.32),(0,2.09,0,.02,.02)],col='#c9c1b0',layer=8,seg=12);reg(m)
m=M('planter',w=.9,d=.9);m.loft([(0,0,0,.26,.26),(0,.08,0,.3,.3),(0,.4,0,.38,.38),(0,.5,0,.42,.42),(0,.51,0,.34,.34),(0,.46,0,.02,.02)],col='#a8674a',layer=8,seg=12)
for i in range(11):a=i*2.4;q=.09*math.sqrt(i);m.rock((math.cos(a)*q,.62+R.random()*.14,math.sin(a)*q),(.13,.15,.13),sub=1,layer=13,col='#5f8a3e');m.hold=True;m.rock((math.cos(a)*q,.8+R.random()*.1,math.sin(a)*q),(.075,.06,.075),sub=1,layer=0,col=R.choice(['#e2574c','#f0c040','#efe6da','#cc6aa8']))
m.hold=False;reg(m)
m=M('hedge',w=2.2,d=.7)
for i in range(9):m.rock((-.95+i*.24,.36+R.uniform(-.03,.03),R.uniform(-.05,.05)),(.27,.4,.3),sub=2,rough=.35,layer=13,col=R.choice(['#4f7534','#577d38','#476b2f']))
reg(m)
m=M('banner',w=.6,d=.6);m.rock((0,.08,0),(.3,.16,.3),sub=1);m.cyl((0,0,0),(0,4.2,0),.055,.04,7,col=W2);m.rock((0,4.26,0),(.08,.08,.08),sub=1,layer=0,col='#d8b04a');m.beam((-.05,3.85,0),(.95,3.85,0),.05,col=W2);m.box((.5,3.0,0),(.8,1.65,.03),col='#ffffff',layer=7,slot=5);m.box((.5,3.0,.02),(.3,.3,.02),(0,0,.785),col='#efe0b0');reg(m)
m=M('arch',w=2.4,d=.6)
for s_ in(-1,1):
    for z in(-.2,.2):m.box((s_*1.0,1.1,z),(.08,2.2,.08),col='#d8cfbd',layer=1)
    for j in range(5):m.box((s_*1.0,.35+j*.42,0),(.05,.05,.42),col='#d8cfbd',layer=1)
for z in(-.2,.2):m.box((0,2.24,z),(2.4,.09,.09),col='#d8cfbd',layer=1)
for j in range(7):m.box((-1.05+j*.35,2.3,0),(.06,.05,.6),col='#d8cfbd',layer=1)
m.tier=3
for i in range(34):
    t=i/33*3.0-1.5;x=max(-1.05,min(1.05,t*1.0));y=2.35 if abs(t)<1.0 else 2.3-(abs(t)-1.0)*4.0;m.rock((x+R.uniform(-.08,.08),max(.15,y+R.uniform(-.1,.12)),R.uniform(-.24,.24)),(.15,.13,.14),sub=1,layer=13,col='#5a8238');m.hold=True
    if i%2:m.rock((x+R.uniform(-.1,.1),max(.2,y+.12),R.uniform(-.28,.28)),(.07,.06,.07),sub=1,layer=0,col=R.choice(['#e58fb0','#f3e6ea','#d9577f']))
m.hold=False;reg(m)
m=M('pavilion',w=4.4,d=4.4);m.cyl((0,0,0),(0,.3,0),2.1,seg=8,col='#b7ae9f',layer=8,cap=8,capcol='#c2baa9')
for i in range(8):a=(i+.5)/8*6.283;m.cyl((math.cos(a)*1.75,.25,math.sin(a)*1.75),(math.cos(a)*1.75,2.6,math.sin(a)*1.75),.09,.075,8,col='#e2dac8',layer=0)
for i in range(8):a=(i+.5)/8*6.283;b=a+.785;m.beam((math.cos(a)*1.78,2.62,math.sin(a)*1.78),(math.cos(b)*1.78,2.62,math.sin(b)*1.78),.14,col=W1)
m.tier=2;m.loft([(0,2.6,0,2.3,2.3),(0,3.2,0,1.3,1.3),(0,4.0,0,.12,.12),(0,4.25,0,.02,.02)],col=TILE,layer=6,seg=8,slot=2);m.rock((0,4.3,0),(.12,.16,.12),sub=1,layer=0,col='#d8b04a');reg(m)
m=M('bretter1',w=.4,d=1.6)
for j in range(2):
    for i in range(2):m.box((-.13+i*.26,.035+j*.065,0),(.24,.055,1.5),(0,R.uniform(-.03,.03),0),col='#d2aa70',layer=1,jit=.1)
reg(m)
m=M('ball1',w=.3,d=.3);m.rock((0,0,0),(.16,.16,.16),sub=2,rough=0,flat=False,layer=11,col='#b5563f',nr=1);m.cyl((-.03,0,0),(.03,0,0),.163,seg=14,col='#efe2c4',layer=0,cap=None);reg(m,ao=0)
m=M('quader1',w=.5,d=.4);m.box((0,.15,0),(.5,.29,.34),col='#c9c1b2',layer=8,bev=.03);reg(m)
m=M('korn1',w=.4,d=.4);m.loft([(0,0,0,.15,.15),(0,.12,0,.19,.19),(0,.32,0,.17,.17),(0,.42,0,.06,.06),(0,.47,0,.1,.1)],col='#cdb583',layer=7,seg=10,us=2);reg(m)
m=M('eisen1',w=.4,d=.3)
for x,y in((-.12,.05),(.12,.05),(0,.14)):m.box((x,y,0),(.2,.09,.42),col='#8d949c',bev=.03)
reg(m)
# ---------- Pferde und Kutschen
m=M('stable',w=8,d=5.4);stonebase(m,7.8,5.2,.25,18);m.box((0,.27,0),(7.4,.06,4.8),col='#c9b27a',layer=3)
for x in(-3.6,-1.2,1.2,3.6):
    for z in(-2.3,2.3):m.box((x,1.5,z),(.2,2.6,.2),col=W2,layer=1)
for i in range(9):m.box((0,.42+i*.28,-2.35),(7.2,.26,.08),col='#8a6847',layer=1,jit=.12)
for s in(-1,1):
    for i in range(9):m.box((s*3.62,.42+i*.28,0),(.08,.26,4.6),col='#8a6847',layer=1,jit=.12)
for x in(-1.2,1.2):
    for i in range(5):m.box((x,.42+i*.28,-.7),(.07,.25,3.1),col='#97744f',layer=1,jit=.12)
for x in(-2.4,0,2.4):
    for i in range(3):m.box((x,.5+i*.32,2.35),(2.1,.14,.07),col=W3,layer=1,jit=.1)
for z in(-2.3,2.3):m.box((0,2.85,z),(7.5,.2,.2),col=W2,layer=1)
for x in(-2.4,0,2.4):m.box((x,.75,-1.85),(1.7,.35,.5),col=W1,layer=1);m.box((x,.95,-1.85),(1.5,.12,.4),col='#d4b25c',layer=3)
for s in(-1,1):m.prism(.1,4.6,2.95,1.9,x=s*3.62,col='#8a6847',layer=1)
roof(m,7.4,4.7,2.95,2.0,.55,.45,'shingle')
for i in range(3):m.box((3.0+.0*i,.6+i*.0,3.1),(.9,.7,.7),(0,.2,0),col='#d4b25c',layer=3) if i==0 else None
m.box((-3.2,.35,3.1),(1.7,.5,.6),col=W1,layer=1);m.box((-3.2,.57,3.1),(1.5,.05,.42),col='#4f9ab4');reg(m)
def cwheel(m,x,z,r):
    for i in range(14):
        a=i/14*6.283;b=(i+1)/14*6.283;m.beam((x,r+math.sin(a)*r*.94,z+math.cos(a)*r*.94),(x,r+math.sin(b)*r*.94,z+math.cos(b)*r*.94),.07,.09,col=W1);m.hold=True
    for i in range(8):a=i/8*6.283;m.beam((x,r,z),(x,r+math.sin(a)*r*.9,z+math.cos(a)*r*.9),.045,col=W3)
    m.hold=False;m.cyl((x-.09,r,z),(x+.09,r,z),.1,seg=8,col='#4a4a4c',layer=0,cap=0,capcol='#6a6a6c')
m=M('coachcart',w=1.7,d=3.2);m.box((0,.85,0),(1.35,.1,2.9),col=W3,layer=1)
for s in(-1,1):
    for z,r in((.95,.42),(-.9,.55)):cwheel(m,s*.82,z,r)
    for j in range(3):m.box((s*.68,1.02+j*.2,-.2),(.06,.18,2.5),col=W1,layer=1,jit=.12)
    m.beam((s*.38,.8,1.45),(s*.42,.95,3.7),.07,col=W1)
for j in range(3):m.box((0,1.02+j*.2,-1.42),(1.35,.18,.06),col=W1,layer=1)
m.box((0,1.35,1.15),(1.25,.08,.45),col=W3,layer=1);m.box((0,1.1,1.4),(1.25,.5,.06),(.2,0,0),col=W1,layer=1);reg(m)
m=M('cover',w=1.5,d=2.4)
for i in range(8):
    a=i/8*math.pi;b=(i+1)/8*math.pi;m.quad([(math.cos(a)*.76,1.4+math.sin(a)*1.0,-1.4),(math.cos(a)*.76,1.4+math.sin(a)*1.0,.75),(math.cos(b)*.76,1.4+math.sin(b)*1.0,.75),(math.cos(b)*.76,1.4+math.sin(b)*1.0,-1.4)],'#e6dcc4',7,two=True,us=1);m.hold=True
m.hold=False;reg(m)
# ---------- Krieg
m=M('cannon',w=1.4,d=2.4)
for s in(-1,1):cwheel(m,s*.6,0,.55);m.beam((s*.32,.62,.4),(s*.2,.12,-1.7),.14,.22,col=W1)
m.loft([(0,.78,-.75,.03,.03),(0,.78,-.7,.17,.17),(0,.84,-.2,.17,.17),(0,.9,.5,.14,.14),(0,.98,1.25,.12,.12),(0,.985,1.35,.15,.15),(0,.99,1.42,.14,.14),(0,.985,1.38,.07,.07)],col='#5a5e66',seg=14,ax='z');m.box((0,.6,0),(1.1,.12,.12),col='#4a4a4c');reg(m)
m=M('armory',w=6,d=5);stonebase(m,5.6,4.6,.4,18)
for s in(-1,1):m.box((0,1.75,s*2.05),(5.2,2.7,.35),col='#a89f90',layer=9);m.box((s*2.45,1.75,0),(.35,2.7,3.8),col='#a29888',layer=9)
wallstones(m,5.2,4.3,.4,2.6,20);door(m,0,2.2,1.2,2.1,y=.3)
for x in(-1.7,1.7):window(m,x,2.0,2.22,.4,.8,shut=False)
gables(m,5.1,4.2,3.1,1.9);roof(m,5.1,4.2,3.1,1.9,.45,.4,'shingle')
m.box((-2.0,.75,2.75),(1.5,.08,.1),col=W1,layer=1);m.box((-2.0,1.35,2.75),(1.5,.08,.1),col=W1,layer=1)
for x in(-2.7,-1.3):m.box((x,.75,2.75),(.09,1.5,.12),col=W1,layer=1)
for i in range(5):m.cyl((-2.6+i*.3,.05,2.85),(-2.6+i*.3,2.1,2.78),.022,seg=5,col=W3,layer=0,cap=None);m.cyl((-2.6+i*.3,2.1,2.78),(-2.6+i*.3,2.4,2.77),.045,.004,5,col='#aab0b8',layer=0,cap=None)
for x in(1.6,2.3):m.cyl((x,1.2,2.42),(x,1.2,2.48),.34,seg=14,col='#8a6240',layer=1,cap=1,capcol='#a34a3a')
for x in(3.3,):m.cyl((x,0,1),(x,1.7,1),.07,seg=6);m.box((x,1.25,1),(.9,.09,.09),col=W1,layer=1);m.loft([(x,.7,1,.16,.13),(x,1.1,1,.24,.17),(x,1.45,1,.2,.15),(x,1.5,1,.05,.05)],col='#c9a961',layer=3,seg=9);m.rock((x,1.68,1),(.14,.16,.14),sub=2,rough=.05,layer=7,col='#d8c08a')
reg(m)
# ---------- Moderne
GL,CN,ST='#ffd89a','#d9d5cc','#5b626b'
def mwin(m,x,y,z,w,h,face=0,fr=ST):
    o=m.xf;m.xf=comp(m,(rot(0,face,0),np.array([x,y,z])));m.quad([(-w/2,-h/2,.02),(w/2,-h/2,.02),(w/2,h/2,.02),(-w/2,h/2,.02)],GL,slot=3)
    for s in(-1,1):m.box((s*w/2,0,.03),(.06,h+.06,.08),col=fr);m.box((0,s*h/2,.03),(w+.06,.06,.08),col=fr)
    if w>1.1:m.box((0,0,.03),(.04,h,.05),col=fr)
    if FEIN:
        T_=m.name=='tower'
        if not T_:
            k=2 if w>1.1 else 1;fw=w/k
            for i in range(k):
                x_=-w/2+fw*(i+.5)
                for s in(-1,1):m.box((x_+s*(fw/2-.055),0,.035),(.05,h-.07,.045),col='#dfe2e3',bev=.008);m.box((x_,s*(h/2-.055),.035),(fw-.1,.05,.045),col='#dfe2e3',bev=.008)
                m.box((x_+(fw/2-.055)*(1 if i else -1 if k>1 else 1)*(-1 if k>1 else 1),-.05,.068),(.022,.12,.02),col='#8f969c',bev=.006)
        for s in(-1,1):m.box((s*(w/2+.055),0,.012),(.05,h+.14,.03),col='#c9c5bb',layer=5,bev=.006)
        m.box((0,h/2+.075,.02),(w+.16,.07,.05),col='#c9c5bb',layer=5,bev=.01);m.box((0,-h/2-.055,.06),(w+.18,.035,.15),(.10,0,0),col='#aeb4b9',bev=.008)
        if not T_ and R2.random()<.45:   # Rollladen, unterschiedlich weit herunter
            t=R2.uniform(.12,.6)*h;n=max(2,int(t/.055))
            for i in range(n):m.box((0,h/2-.03-(i+.5)*t/n,.052),(w-.05,t/n*.88,.014),col='#d5d6d2',bev=.005);m.hold=i<n-1
            m.hold=False
    m.xf=o
mwin=tiered(3)(mwin)
def block(name,w,d,fl,col,cols=4,fh=2.6,bal=True,acc='#c9774f',top='flat',shop=False):
    m=M(name,w=w,d=d);m.tier=0;m.box((0,.12,0),(w+.5,.24,d+.5),col='#b5b2aa',layer=5);m.tier=1;y=.24
    for f in range(fl):
        for s in(-1,1):m.box((0,y+fh/2,s*(d/2-.1)),(w,fh-.12,.2),col=col,layer=5,slot=1);m.box((s*(w/2-.1),y+fh/2,0),(.2,fh-.12,d-.4),col=col,layer=5,slot=1)
        m.box((0,y+fh-.06,0),(w+.12,.14,d+.12),col='#c6c2b8',layer=5)
        for i in range(cols):
            x=-w/2+w*(i+.5)/cols
            if f==0 and shop:mwin(m,x,y+fh*.47,d/2,w/cols-.35,fh*.72) if i!=cols//2 else None
            elif not(f==0 and i==cols//2):mwin(m,x,y+fh*.52,d/2,min(1.5,w/cols*.6),fh*.52)
            mwin(m,x,y+fh*.52,-d/2,min(1.3,w/cols*.5),fh*.5,face=math.pi)
            if bal and f and i%2==0:
                m.tier=3;m.box((x,y+.06,d/2+.5),(w/cols*.86,.1,1.0),col='#c6c2b8',layer=5)
                
                if FEIN:
                    bw=w/cols*.86;n_=int(bw/.105)
                    for i_ in range(n_+1):m.box((x-bw/2+bw*i_/n_,y+.52,d/2+.98),(.022,.78,.022),col='#3f464c',bev=.005);m.hold=i_<n_
                    m.hold=False;m.box((x,y+.93,d/2+.98),(bw+.06,.045,.06),col='#5b636a',bev=.015);m.box((x,y+.15,d/2+.98),(bw,.03,.035),col='#3f464c',bev=.006);m.box((x,y+.50,d/2+1.005),(bw*.92,.58,.012),col=acc,bev=.004)
                    for a in(-1,1):
                        m.box((x+a*bw/2,y+.93,d/2+.5),(.05,.045,.98),col='#5b636a',bev=.015)
                        for i_ in range(8):m.box((x+a*bw/2,y+.52,d/2+.08+i_*.115),(.022,.78,.022),col='#3f464c',bev=.005);m.hold=i_<7
                        m.hold=False
                    m.box((x-bw*.22,y+.36,d/2+.62),(.52,.03,.40),col='#8a6a4a',layer=1);[m.beam((x-bw*.22+q_*.2,y+.1,d/2+.62+p_*.14),(x-bw*.22+q_*.2,y+.36,d/2+.62+p_*.14),.025,col='#5b636a',layer=0) for q_ in(-1,1) for p_ in(-1,1)]
                    for i_ in range(5):m.rock((x+bw*(-.38+i_*.19),y+.98+R2.uniform(-.02,.04),d/2+1.10),(.11,.10,.09),sub=1,layer=13,col=R2.choice(['#5f8a3e','#4f7534']),nr=1);m.hold=True;m.rock((x+bw*(-.34+i_*.17),y+1.05+R2.uniform(-.02,.04),d/2+1.13),(.06,.05,.06),sub=1,layer=0,col=R2.choice(['#d9455a','#e8b04a','#c86aa0']),nr=1);m.hold=i_<4
                    m.hold=False;m.box((x,y+.86,d/2+1.10),(bw*.92,.13,.16),col='#7a4a34',bev=.02)
                else:m.box((x,y+.55,d/2+.98),(w/cols*.86,.8,.05),col=acc);[m.box((x+a*w/cols*.42,y+.55,d/2+.5),(.05,.8,.95),col=acc) for a in(-1,1)]
                m.rock((x+w/cols*.25,y+.95,d/2+.85),(.16,.14,.12),sub=1,layer=13,col='#5f8a3e');m.tier=1
        for s in(-1,1):
            for j in range(max(1,int(d/2.6))):mwin(m,s*w/2,y+fh*.52,-d/2+d*(j+.5)/max(1,int(d/2.6)),1.0,fh*.48,face=s*math.pi/2)
        y+=fh
    m.tier=3;x0=-w/2+w*(cols//2+.5)/cols;[m.box((x0+a*.62,1.3,d/2+.05),(.16,2.1,.12),col='#3f4a54') for a in(-1,1)];m.box((x0,2.33,d/2+.05),(1.4,.12,.12),col='#3f4a54');m.box((x0,1.3,d/2+.015),(1.1,2.05,.02),col='#14181b');m.meta.setdefault('doors',[]).append([x0,.28,d/2+.02,0,1.08,2.0,1]);m.box((x0,2.42,d/2+.6),(2.1,.12,1.2),col=ST);m.box((x0,.3,d/2+.7),(1.9,.12,.8),col='#b5b2aa',layer=5)
    m.tier=2
    if top=='flat':
        for s in(-1,1):m.box((0,y+.22,s*(d/2)),(w+.16,.45,.16),col='#c6c2b8',layer=5);m.box((s*(w/2),y+.22,0),(.16,.45,d+.1),col='#c6c2b8',layer=5)
        m.box((w*.25,y+.6,-d*.15),(1.8,1.2,1.6),col='#aeb0b0',layer=5)
        for i in range(3):m.box((-w*.28+i*1.3,y+.45,0),(1.1,.06,1.8),(-.45,0,0),col='#24344f');m.beam((-w*.28+i*1.3,y,-.6),(-w*.28+i*1.3,y+.8,-.65),.05,col=ST,layer=0)
        m.cyl((w*.25,y+1.2,-d*.15),(w*.25,y+3.0,-d*.15),.03,seg=5,col=ST,layer=0)
    if FEIN:   # Fassadenfugen, Sockel, Klingel und Kabel, Attikablech, Entlüfter
        for f in range(fl):
            yy=.24+f*fh
            for s in(-1,1):
                for i in range(1,cols):m.box((-w/2+w*i/cols,yy+fh/2-.05,s*(d/2+.001)),(.016,fh-.16,.006),col='#6f6d68',bev=.001);m.hold=i<cols-1
                m.hold=False;m.box((0,yy+fh*.90,s*(d/2+.004)),(w,.014,.008),col='#6f6d68',bev=.001);m.box((s*(w/2+.004),yy+fh*.90,0),(.008,.014,d),col='#6f6d68',bev=.001)
        for s in(-1,1):m.box((0,.42,s*(d/2+.012)),(w+.02,.36,.03),col='#77756f',layer=5,bev=.01);m.box((s*(w/2+.012),.42,0),(.03,.36,d+.02),col='#77756f',layer=5,bev=.01)
        if top=='flat':
            for s in(-1,1):m.box((0,y+.47,s*(d/2)),(w+.26,.04,.26),col='#8d949a',bev=.012);m.box((s*(w/2),y+.47,0),(.26,.04,d+.1),col='#8d949a',bev=.012)
    if name!='cafe':bdet(m,w,d,y,fl,cols,fh,col,sum(map(ord,name)))
    m.tier=1;return m,y
m,y=block('flats_a',9,6.4,4,'#e2ddd2');reg(m,rays=14);m,y=block('flats_b',8,6.6,5,'#d8c9b2',cols=3,acc='#5f7f8a');reg(m,rays=14)
m,y=block('tower',9,8.4,11,'#c3ccd3',cols=5,bal=False);reg(m,rays=8)
m,y=block('market2',11,8,1,'#e6e2da',cols=5,fh=3.6,bal=False,shop=True);m.tier=3;m.box((0,4.35,4.15),(8,.9,.2),col='#c4473c');m.box((0,4.35,4.27),(5.6,.4,.05),col='#ffe9c0',slot=4);[m.box((-4+i*.55,.55,5.1),(.06,.6,.8),col='#9aa1a9') for i in range(5)];reg(m,rays=14)
m,y=block('clinic',11,7,3,'#f0eee8',cols=5,bal=False,acc='#c4473c');m.tier=3;m.box((-3.3,y+1.2,3.4),(.45,1.6,.2),col='#d23b34',slot=0);m.box((-3.3,y+1.2,3.4),(1.6,.45,.2),col='#d23b34');m.box((-3.3,y+.4,3.3),(.1,.9,.1),col=ST);reg(m,rays=12)
m,y=block('office',10,7,4,'#cfd4d6',cols=5,bal=False);m.tier=3;reg(m,rays=12)
def villa(name,c):
    m=M(name,w=8,d=6);m.tier=0;m.box((0,.12,0),(8,.24,6),col='#b5b2aa',layer=5);m.tier=1
    [m.box((-.8,1.6,-.3+q*2.3),(5.6,2.7,.2),col=c,layer=5,slot=1) for q in(-1,1)];[m.box((-.8+q*2.7,1.6,-.3),(.2,2.7,4.4),col=c,layer=5,slot=1) for q in(-1,1)];m.box((2.9,1.45,.2),(2.2,2.4,3.8),col='#8a6a4c',layer=1);m.box((0,3.05,-.2),(8.2,.2,5.8),col='#8f949a',layer=5);m.box((-1.6,4.3,-.6),(4.2,2.3,3.8),col=c,layer=5,slot=1);m.tier=2;m.box((-1.6,5.55,-.6),(4.8,.2,4.4),col='#8f949a',layer=5)
    mwin(m,-2.3,1.7,2.1,2.0,1.8);mwin(m,-1.6,4.35,1.3,3.0,1.4);mwin(m,-3.6,1.7,-.4,1.8,1.3,face=-math.pi/2);mwin(m,-.8,1.7,-2.7,2.4,1.4,face=math.pi);mwin(m,.5,4.3,-.6,1.4,1.2,face=math.pi/2)
    m.tier=3;door(m,.4,2.1,1.0,2.0,y=.24);doorlamp(m,1.15,1.7,2.1);m.box((2.9,1.2,2.12),(1.9,1.9,.08),col='#c6c9cc');[m.box((2.9,.55+i*.4,2.17),(1.85,.03,.03),col='#9aa1a9') for i in range(5)];flowers(m,-3.4,-1.0,2.6,8,.24)
    for i in range(3):m.box((-2.6+i*1.2,5.8,-.6),(1.05,.05,1.7),(-.35,0,0),col='#24344f')
    R.seed(sum(map(ord,name)));m.box((1.6,3.62,1.6),(3.4,.9,.05),col='#9fc4cf');[m.box((.0+i*.85,3.62,1.6),(.05,.95,.07),col='#5b626b') for i in range(5)];m.box((1.6,4.09,1.6),(3.5,.05,.09),col='#5b626b')
    m.box((1.4,3.6,.4),(1.1,.06,.7),col=W3,layer=1);[m.box((1.4+a*.45,3.37,.4+b*.25),(.06,.45,.06),col=W2,layer=1) for a in(-1,1) for b in(-1,1)];m.cyl((1.4,3.6,.4),(1.4,5.3,.4),.03,seg=6,col=ST,layer=0);m.loft([(1.4,5.05,.4,1.15,1.15),(1.4,5.35,.4,.6,.6),(1.4,5.5,.4,.03,.03)],col='#d8695a',seg=8,layer=7)
    for x in(3.3,.35):pot(m,x,1.0,3.15,1.3,'#5b626b')
    [m.box((-3.5+i*.0,.0,0),(.01,.01,.01),col=ST) for i in range(0)];m.box((.0,2.42,2.62),(2.0,.1,1.1),col='#5b626b');[m.cyl((-.85+i*1.7,.24,3.0),(-.85+i*1.7,2.4,3.0),.05,seg=7,col=ST,layer=0) for i in range(2)]
    for i in range(12):m.box((-3.58,.5+i*.2,1.3-.0),(.05,.14,1.5),col='#8a6a4c',layer=1)
    m.box((1.35,1.3,2.15),(.36,.5,.14),col='#3a3f45');m.box((1.35,1.4,2.23),(.26,.03,.02),col='#e8eaeb');[m.rock((-3.6+i*.38,.44,2.95),(.26,.26,.2),sub=1,rough=.3,layer=13,col='#4f7534') for i in range(5)]
    for i,c in enumerate(('#3d6b45','#3a3f45')):m.box((3.75,.72,-2.2+i*.6),(.5,.95,.5),col=c,bev=.05)
    m.cyl((2.9,3.15,-1.6),(2.9,3.7,-1.6),.12,seg=8,col='#b9bec3',layer=0);m.box((3.3,3.45,-.4),(1.0,.6,.6),col='#e3e5e6');m.cyl((.3,5.6,-1.9),(.3,7.0,-1.9),.025,seg=5,col=ST,layer=0);[m.box((.3,6.5+i*.18,-1.9),(.7-i*.15,.025,.025),col=ST) for i in range(3)]
    reg(m,rays=16)
villa('villa_a','#ece8e0');villa('villa_b','#dcd3c4')
m=M('factory',w=13,d=8);m.tier=0;m.box((0,.15,0),(12.8,.3,7.8),col='#a9a69e',layer=5);m.tier=1
for s in(-1,1):m.box((0,2.3,s*3.5),(12,4.0,.3),col='#a9694f',layer=9);m.box((s*5.85,2.3,0),(.3,4.0,6.8),col='#a9694f',layer=9)
for i in range(6):m.box((-5.0+i*2.0,2.3,3.68),(.3,4.0,.12),col='#8d5540',layer=9);mwin(m,-4.0+i*2.0,2.6,3.66,1.3,1.7) if i not in(2,5) else None
m.tier=2;m.box((0,4.35,0),(12.2,.16,7.2),col='#8f949a',layer=5)
for i in range(4):
    x=-4.5+i*3;m.box((x,5.0,0),(3.1,.1,6.6),(0,0,.42),col='#6f767e');m.box((x-1.4,5.0,0),(.1,1.3,6.6),col='#8f949a');m.quad([(x-1.47,4.5,3),(x-1.47,4.5,-3),(x-1.47,5.55,-3),(x-1.47,5.55,3)],GL,slot=3)
for x in(4.4,5.3):m.cyl((x,.3,-2.6),(x,9.5,-2.6),.42,.32,12,col='#9a5f48',layer=9,cap=0,capcol='#2a2a2c');m.cyl((x,8.7,-2.6),(x,9.1,-2.6),.37,seg=12,col='#e8e2d4',layer=0,cap=None)
m.tier=3;m.box((0,1.6,3.7),(1.8,2.6,.12),col='#5b626b');m.meta['smoke']=[4.4,9.8,-2.6];reg(m,rays=12)
m=M('turbine',w=2.4,d=2.4);m.tier=0;m.cyl((0,0,0),(0,.35,0),1.2,seg=16,col='#b5b2aa',layer=5,cap=5,capcol='#b5b2aa');m.tier=1;m.cyl((0,.3,0),(0,13,0),.42,.22,14,col='#eceff1',layer=0,cap=0,capcol='#eceff1');m.tier=2;m.box((0,13.1,.2),(.6,.6,1.5),col='#eceff1');m.meta['blades']=[0,13.1,1.1];reg(m)
m=M('tblades',w=1,d=1);m.rock((0,0,.05),(.28,.28,.35),sub=2,rough=0,flat=False,layer=0,col='#eceff1',nr=1)
for k in range(3):
    m.xf=(rot(0,0,k*2.0944),np.zeros(3));m.loft([(0,.1,.05,.12,.09),(.08,1.0,.05,.26,.06),(.05,3.0,.05,.17,.04),(0,5.2,.05,.03,.02)],col='#f4f6f7',seg=8)
m.xf=None;m.fin(ground=False,ao=0);MODELS.append(m)
m=M('mlamp',w=.4,d=.4);m.cyl((0,0,0),(0,.9,0),.11,.09,8,col='#4b525a',layer=0);m.cyl((0,.85,0),(0,5.8,0),.075,.05,8,col='#5b626b',layer=0);m.beam((0,5.75,0),(1.0,5.95,0),.06,col='#5b626b',layer=0);m.box((1.05,5.92,0),(.6,.08,.22),col='#5b626b');m.box((1.05,5.86,0),(.5,.04,.17),col='#fff0c8',slot=4);reg(m)
m=M('car',w=1.7,d=3.8)
for s in(-1,1):
    for z in(1.15,-1.15):m.cyl((s*.66,.32,z),(s*.84,.32,z),.32,seg=14,col='#26282b',layer=0,cap=0,capcol='#9aa1a9')
m.loft([(0,.62,-1.85,.55,.18),(0,.62,-1.75,.8,.3),(0,.64,-.6,.84,.32),(0,.64,1.0,.84,.31),(0,.58,1.75,.78,.24),(0,.55,1.88,.5,.14)],col='#ffffff',seg=14,ax='z',slot=5,pw=.6);m.loft([(0,1.08,-1.25,.6,.1),(0,1.2,-.95,.68,.26),(0,1.22,.1,.68,.27),(0,1.06,.75,.6,.08)],col='#25303a',seg=12,ax='z',pw=.6);m.box((0,1.45,-.4),(1.15,.05,1.1),col='#ffffff',slot=5)
for s in(-1,1):m.box((s*.52,.66,1.82),(.26,.12,.08),col='#fff3cf',slot=4);m.box((s*.55,.7,-1.84),(.24,.1,.06),col='#d2382c')
reg(m,ground=False)
m=M('barrier',w=2,d=.5)
for s in(-1,1):m.box((s*.8,.35,0),(.1,.7,.5),col=W1,layer=1)
for i in range(5):m.cyl((-.8+i*.4,0,-.35),(-.8+i*.4,1.25,.45),.05,.01,6,col=W1)
m.cyl((-1,.6,0),(1,.6,0),.07,seg=6,col=W1);reg(m)
# ---------- Pflanzen
def card(m,c,s,n,tile,col,ao,up=False,vn=None):
    n=np.array(n,float);n/=np.linalg.norm(n)+1e-9
    if up:t=np.array([n[2],0,-n[0]]);t/=np.linalg.norm(t)+1e-9;b=np.array([0,1.,0])
    else:
        a=np.array([R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)]);t=np.cross(n,a);t/=np.linalg.norm(t);b=np.cross(n,t)
    c=np.array(c,float);P=[c-t*s-b*s,c+t*s-b*s,c+t*s+b*s,c-t*s+b*s];N=[]
    for p in P:
        q=np.array(vn if vn is not None else n,float)+ (p-c)*.35/s;N.append(q/np.linalg.norm(q))
    u0=tile/4;m.add(P,N,[[u0+.002,1],[u0+.248,1],[u0+.248,0],[u0+.002,0]],[[0,1,2],[0,2,3]],col,0,jit=.1);m.C[-1][:,3]=255*ao
def trunk(name,h,r,br,col,seg=9,lay=2,lean=.15):
    m=M(name,w=r*2,d=r*2);a=R.random()*6;pts=[(lean*math.sin(a)*(t**2)*h*.2,t*h,lean*math.cos(a)*(t**2)*h*.2) for t in(0,.04,.2,.5,.8,1)];rr=[r*1.7,r*1.2,r,r*.8,r*.5,r*.12]
    m.loft([(p[0],p[1]-.1,p[2],q,q) for p,q in zip(pts,rr)],col=col,layer=lay,seg=seg,us=.7)
    ends=[]
    for i in range(br):
        t=.42+.45*i/max(1,br);a=i*2.4+R.random();y=t*h;l=h*(.34-.18*(t-.4));p0=(0,y,0);p1=(math.cos(a)*l,y+l*.75,math.sin(a)*l);m.cyl(p0,p1,r*.42,r*.12,6,col=col,layer=lay,cap=None);ends.append(p1)
    if FEIN:
        for i,p1 in enumerate(ends):   # Zweige und Wurzelanläufe
            t=.42+.45*i/max(1,br);p0=np.array([0,t*h,0]);p1=np.array(p1)
            for j in range(4):
                u=.45+.16*j;q=p0+(p1-p0)*u;d=(p1-p0)+np.array([R2.uniform(-1,1),R2.uniform(.1,.9),R2.uniform(-1,1)])*np.linalg.norm(p1-p0)*.8;d/=np.linalg.norm(d);L_=h*R2.uniform(.08,.15);m.cyl(q,q+d*L_,r*.2,r*.05,5,col=col,layer=lay,cap=None)
        for i in range(6):a2=i/6*6.283+R2.uniform(-.3,.3);m.cyl((math.cos(a2)*r*.7,r*.9,math.sin(a2)*r*.7),(math.cos(a2)*r*2.5,-.08,math.sin(a2)*r*2.5),r*.5,r*.2,6,col=col,layer=lay,cap=None)
    m.fin(rays=16);MODELS.append(m);return ends
def crown(name,blobs,tile,col,k,size,squash=.8):
    crown0(name,blobs,tile,col,k,size,squash)
    if name.endswith('_l') and name[:-2] in('oak','maple','birch'):
        ex=[]
        for (x,y,z,r) in blobs:
            for i in range(2):a=R.random()*6.28;ex.append((x+math.cos(a)*r*.62,y+R.uniform(-.2,.45)*r,z+math.sin(a)*r*.62,r*.5))
        crown0(name[:-1]+'h',blobs+ex,tile,col,k*1.9,size*.66,squash)
def crown0(name,blobs,tile,col,k,size,squash=.8):
    if FEIN:k*=3.4 if name.endswith('_h') else 1;size*=.6 if name.endswith('_h') else 1
    m=M(name,foliage=1);cy=np.mean([b[1] for b in blobs]);rmax=max(math.hypot(b[0],b[2])+b[3] for b in blobs);y0=min(b[1]-b[3] for b in blobs);y1=max(b[1]+b[3] for b in blobs);cen=np.array([0,cy-.5,0])
    for (x,y,z,r) in blobs:
        n=max(6,int(k*r*r))
        for i in range(n):
            q=1-2*(i+.5)/n;s=math.sqrt(1-q*q);a=i*2.4+R.random()*.6;d=np.array([s*math.cos(a),q,s*math.sin(a)]);rr=r*R.uniform(.72,1.0);p=np.array([x,y,z])+d*rr*np.array([1,squash,1])
            if any(np.linalg.norm((p-np.array(b[:3]))/np.array([1,squash,1]))<b[3]*.62 for b in blobs if b[:3]!=(x,y,z)):continue
            out=(p-cen);out/=np.linalg.norm(out);vn=out*.75+d*.45+np.array([0,.25,0]);hh=(p[1]-y0)/(y1-y0)
            card(m,p,size*R.uniform(.8,1.2),d+np.array([R.gauss(0,.35) for _ in range(3)]),tile,col,.42+.58*(.55*hh+.45*min(1,math.hypot(p[0],p[2])/rmax)),vn=vn)
    m.fin(ao=0);MODELS.append(m);print(name,m.n)
# Laubbaum: Der Stamm teilt sich in Äste, die sich biegen und verzweigen; die Krone sitzt auf den Astenden
def laubbaum(name,h,r,forks,spread,col,lay,seed,flare=1.9,top=.62,wob=.12):
    q=random.Random(seed);m=M(name+'_t',w=r*2,d=r*2);ends=[];S_=10 if FEIN else 7
    def ast(p,d,L,r0,r1,tiefe,seg,n):
        pts=[p];rr=[r0]
        for i in range(n):
            t=(i+1)/n;d=d+np.array([q.gauss(0,wob),.10 if tiefe else .02,q.gauss(0,wob)]);d/=np.linalg.norm(d);p=p+d*L/n;pts.append(p);rr.append(r0+(r1-r0)*t)
        for i in range(n):
            m.cyl(tuple(pts[i]-(pts[i+1]-pts[i])*.06),tuple(pts[i+1]),rr[i],rr[i+1],seg,col=col,layer=lay,cap=None);m.hold=True
        m.hold=False;return p,d,pts
    m.loft([(0,-.12,0,r*flare,r*flare*.94),(0,.1,0,r*1.35,r*1.3),(0,.42,0,r*1.08,r*1.06),(0,.8,0,r,r)],col=col,layer=lay,seg=S_+2,us=.7,caps=False)
    if FEIN or True:
        for i in range(5):
            a=i/5*6.283+q.uniform(-.3,.3);m.cyl((math.cos(a)*r*.7,r*1.0,math.sin(a)*r*.7),(math.cos(a)*r*2.7,-.1,math.sin(a)*r*2.7),r*.5,r*.14,5,col=col,layer=lay,cap=None)
    p,d,st=ast(np.array([0,.72,0]),np.array([q.gauss(0,.05),1,q.gauss(0,.05)]),h*top-.72,r*1.0,r*.72,0,S_,4)
    a0=q.random()*6.28
    for i in range(forks):
        a=a0+i*6.283/forks+q.uniform(-.25,.25);b=st[-1] if i<forks-1 else st[-2];up=q.uniform(.75,1.15);dd=np.array([math.cos(a)*spread,up,math.sin(a)*spread]);dd/=np.linalg.norm(dd);L=h*q.uniform(.30,.40);e,d1,pl=ast(b,dd,L,r*.55,r*.2,1,max(5,S_-3),4 if FEIN else 3);ends.append((e,1.0))
        for j in range(3 if FEIN else 2):
            k=1+j%(len(pl)-2);a2=a+(-1)**j*q.uniform(.7,1.2);d2=np.array([math.cos(a2)*spread*1.1,q.uniform(.35,.9),math.sin(a2)*spread*1.1]);d2/=np.linalg.norm(d2);e2,_,_=ast(pl[k],d2,L*q.uniform(.5,.75),r*.26,r*.07,1,4 if not FEIN else 5,2);ends.append((e2,.72))
    e,_,_=ast(st[-1],np.array([q.gauss(0,.1),1,q.gauss(0,.1)]),h*.34,r*.5,r*.14,1,max(5,S_-3),3);ends.append((e,1.0));m.fin(rays=16);MODELS.append(m);return ends
def krone(name,ends,rad,tile,col,k,size,squash,extra=()):
    B_=[(float(e[0]),float(e[1])+.12,float(e[2]),rad*w) for e,w in ends]+list(extra);crown(name+'_l',B_,tile,col,k,size,squash)
    crown0(name+'_f',B_,tile,col,k*(.42/3.4*1 if False else .42),size*1.5,squash)
import random
e=laubbaum('oak',5.4,.25,4,.95,'#5b4a38',2,11);krone('oak',e,1.22,0,'#64853a',10,.74,.78,[(0,4.7,0,1.25)])
e=laubbaum('maple',5.0,.2,4,.8,'#66564a',2,23);krone('maple',e,1.12,0,'#76913f',11,.7,.84,[(0,4.5,0,1.2)])
e=laubbaum('birch',6.1,.135,3,.5,'#dcd8cc',5,37,flare=1.5,top=.6,wob=.08);krone('birch',e,.82,1,'#8aa646',16,.56,1.02,[(0,5.2,0,.8)])
def fir(name,h,r,layers,col):
    if FEIN:layers=int(layers*1.7)
    m=M(name,foliage=1)
    for j in range(layers):
        t=j/(layers-1);y=h*(.2+.8*t);rr=r*(1-t)**.85+.12;n=max(4,int((11*(1-t)+4)*(1.7 if FEIN else 1)))
        for i in range(n):
            a=(i+.5*(j%2))/n*6.283+R.uniform(-.15,.15);d=np.array([math.cos(a),0,math.sin(a)]);L=rr*R.uniform(.88,1.1);w=max(.32,L*.5)*(.66 if FEIN else 1);dr=.42+.25*(1-t)
            b=np.array([0,y,0]);e_=b+d*L+np.array([0,-L*dr,0]);tt=np.cross(d,[0,1,0]);vn=d*.75+np.array([0,.75,0]);P=[b-tt*w*.5+[0,.12,0],b+tt*w*.5+[0,.12,0],e_+tt*w,e_-tt*w];nn=vn/np.linalg.norm(vn)
            u0=2/4;m.add(P,[nn,nn,(nn+tt*.4),(nn-tt*.4)],[[u0+.03,.08],[u0+.22,.08],[u0+.246,.99],[u0+.004,.99]],[[0,1,2],[0,2,3]],col,0,jit=.1);m.C[-1][:,3]=[95,95,235,235]
    for a in(0,1.05,2.1):card(m,(0,h+.12,0),.42,(math.cos(a),0,math.sin(a)),2,col,.95,up=True,vn=(math.cos(a)*.3,.9,0))
    m.fin(ao=0);MODELS.append(m);print(name,m.n)
trunk('fir_t',5.4,.17,0,'#584839',lean=0);fir('fir_l',6.0,1.9,13,'#4a7442');trunk('pine_t',5.0,.18,3,'#7a5d47',lean=.1);
def needles(name,blobs,col,k):
    m=M(name,foliage=1);y0=min(b[1]-b[3]*.6 for b in blobs);y1=max(b[1]+b[3]*.6 for b in blobs)
    for x,y,z,r in blobs:
        n=int(k*r*r)
        for i in range(n):
            q=1-1.75*(i+.5)/n;s_=math.sqrt(max(0,1-q*q));a=i*2.4;d=np.array([s_*math.cos(a),q*.9+.15,s_*math.sin(a)]);d/=np.linalg.norm(d);p=np.array([x,y,z])+d*r*np.array([1,.55,1])*R.uniform(.45,.7);hh=(p[1]-y0)/(y1-y0)
            for j in range(5):
                e=d+np.array([R.gauss(0,.45),R.gauss(.1,.3),R.gauss(0,.45)]);e/=np.linalg.norm(e);t=np.cross(e,[R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)]);t/=np.linalg.norm(t);L_=.6*R.uniform(.8,1.2);w=.06;b=p-e*.1;c=p+e*L_;vn=d*.8+np.array([0,.45,0]);vn/=np.linalg.norm(vn);u0=2/4
                m.add([b-t*w*.7,b+t*w*.7,c+t*w,c-t*w],[vn]*4,[[u0+.05,.05],[u0+.2,.05],[u0+.246,.97],[u0+.004,.97]],[[0,1,2],[0,2,3]],col,0,jit=.1);m.C[-1][:,3]=[90,90,140+110*hh,140+110*hh]
    m.fin(ao=0);MODELS.append(m);print(name,m.n)
needles('pine_l',[(0,5.2,0,1.35),(.85,4.4,.3,1.05),(-.75,4.5,-.5,1.05),(-.2,4.0,.95,.95)],'#5b8a44',13)
m=M('bush_l',foliage=1)
for i in range(110 if FEIN else 30):q=R.random();a=i*2.4;s=math.sqrt(q)*.62;y=.18+.5*math.sqrt(max(0,1-q))*R.uniform(.7,1.05);d=np.array([math.cos(a)*s,y,math.sin(a)*s]);card(m,d,.21 if FEIN else .36,d+[R.gauss(0,.2) for _ in range(3)],1,'#5f8a3e',.4+.6*min(1,y/.7),vn=d*1.2+[0,.5,0])
m.fin(ao=0);MODELS.append(m)
m=M('berries',w=1,d=1)
for i in range(26):a=i*2.4;q=.72*math.sqrt((i+.5)/26);m.rock((math.cos(a)*q,.2+.62*math.sqrt(max(0,1-(q/.8)**2)),math.sin(a)*q),(.05,.05,.05),sub=1,layer=0,col='#c22f3f')
reg(m,ao=0)
m=M('grass_l',foliage=1)
for i in range(4):a=i*.79+R.random()*.3;card(m,(R.uniform(-.12,.12),.3,R.uniform(-.12,.12)),.34,(math.cos(a),0,math.sin(a)),3,'#7fa24a',.9,up=True,vn=(0,1,0));m.C[-1][:2,3]=100
m.fin(ao=0);MODELS.append(m)
m=M('flower',w=.1,d=.1)
for i in range(3):
    x,z,h=R.uniform(-.16,.16),R.uniform(-.16,.16),R.uniform(.24,.38);m.cyl((x,0,z),(x,h,z),.012,.009,4,col='#5f8f3c',layer=0,cap=None)
    for k in range(5):a=k*1.257;m.box((x+math.cos(a)*.045,h,z+math.sin(a)*.045),(.07,.015,.045),(0,-a,.3),col='#ffffff',slot=5,bev=.004)
    m.rock((x,h+.01,z),(.028,.022,.028),sub=1,layer=0,col='#f0c03a')
reg(m,ao=0)
m=M('wheat_l',foliage=1)
for i in range(5):a=i*1.257+.2;card(m,(math.cos(a)*.13,.42,math.sin(a)*.13),.42,(math.cos(a),0,math.sin(a)),3,'#dcb850',.95,up=True,vn=(0,1,0));m.C[-1][:2,3]=110
m.fin(ao=0);MODELS.append(m)
m=M('reed_l',foliage=1)
for i in range(4):a=i*.79;card(m,(R.uniform(-.2,.2),.62,R.uniform(-.2,.2)),.66,(math.cos(a),0,math.sin(a)),3,'#8fa058',.9,up=True,vn=(0,1,0));m.C[-1][:2,3]=90
m.fin(ao=0);MODELS.append(m)
m=M('fern_l',foliage=1)
if FEIN:
    for i in range(17):   # gebogene Wedel aus vier Abschnitten, zwei Kränze
        a=i*.7+R2.uniform(-.2,.2);d=np.array([math.cos(a),0,math.sin(a)]);t=np.array([-d[2],0,d[0]]);u0=2/4;L_=R2.uniform(.55,.74)*(1 if i<9 else .7);H_=.46 if i<9 else .62;pr=None;P=[];U_=[]
        for k in range(5):
            q=k/4;c=np.array([0,.05,0])+d*L_*q+np.array([0,H_*math.sin(q*2.25)*.8,0]);w=.035+.15*math.sin(min(1,q*1.15)*2.6)**1.0*(.8 if i<9 else .65);dr=np.array([0,-.035*math.sin(q*3),0]);P+=[c-t*w+dr,c+t*w+dr];U_+=[[u0+.02,.05+.92*q],[u0+.23,.05+.92*q]]
        nn=np.array([d[0]*.45,.88,d[2]*.45]);m.add(P,[nn]*10,U_,[f_ for k in range(4) for f_ in([k*2,k*2+1,k*2+3],[k*2,k*2+3,k*2+2])],'#628f3e',0,jit=.12);m.C[-1][:,3]=[130,130,175,175,215,215,245,245,255,255]
else:
    for i in range(9):a=i*.7;d=np.array([math.cos(a),0,math.sin(a)]);t=np.array([-d[2],0,d[0]]);b=np.array([0,.08,0]);e=b+d*.62+np.array([0,.34,0]);nn=np.array([d[0]*.4,.9,d[2]*.4]);u0=2/4;m.add([b-t*.1,b+t*.1,e+t*.26,e-t*.26],[nn]*4,[[u0+.06,.05],[u0+.19,.05],[u0+.24,.95],[u0+.01,.95]],[[0,1,2],[0,2,3]],'#628f3e',0,jit=.12);m.C[-1][:,3]=[150,150,250,250]
m.fin(ao=0);MODELS.append(m)
m=M('heather_l',foliage=1)
for i in range(40 if FEIN else 11):q=R.random();a=i*2.4;s_=math.sqrt(q)*.45;c=(math.cos(a)*s_,.12+.2*R.random(),math.sin(a)*s_);card(m,c,.12 if FEIN else .22,np.array([math.cos(a)*.6,.8,math.sin(a)*.6]),1,'#9a5f96' if i%3 else '#6f8a4a',.6+.4*R.random(),vn=(math.cos(a)*.4,.9,math.sin(a)*.4))
m.fin(ao=0);MODELS.append(m)
m=M('mush',w=.3,d=.3)
for x,z,h,r in((0,0,.2,.11),(.16,.09,.13,.075),(-.11,.13,.1,.06)):m.cyl((x,0,z),(x,h,z),.03,.022,7,col='#efe6d2',layer=0,cap=None);m.loft([(x,h-.02,z,r,r),(x,h+.03,z,r*.95,r*.95),(x,h+r*.6,z,r*.55,r*.55),(x,h+r*.75,z,.004,.004)],col='#b5402f',seg=9)
reg(m,ao=0)
m=M('deadlog',w=2.4,d=.5);m.cyl((-1.2,.17,0),(1.15,.2,.12),.2,.15,9,col='#5c4a38');m.cyl((.3,.25,.05),(.75,.62,.4),.06,.02,6,col='#5c4a38')
for i in range(5):m.rock((-.8+i*.38,.34,.02),(.2,.05,.14),sub=1,layer=13,col='#64843a')
reg(m)
m=M('pebbles',w=1,d=1)
for i in range(6):a=i*2.4;q=.16*math.sqrt(i+.3);m.rock((math.cos(a)*q*1.6,.05,math.sin(a)*q*1.6),(R.uniform(.09,.22),R.uniform(.07,.15),R.uniform(.09,.2)),sub=1)
reg(m)
# ---------- Ferne Baeume: wenige grosse Blattflaechen, gleiche Silhouette
def far(name,blobs,tile,col,n,size,tr):
    m=M(name,foliage=1);y0=min(b[1]-b[3] for b in blobs);y1=max(b[1]+b[3] for b in blobs)
    for x,y,z,r in blobs:
        for i in range(n):
            q=1-2*(i+.5)/n;s=math.sqrt(1-q*q);a=i*2.4+x*3;d=np.array([s*math.cos(a),q,s*math.sin(a)]);p=np.array([x,y,z])+d*r*.55*np.array([1,.8,1]);hh=(p[1]-y0)/(y1-y0);card(m,p,size*r,d+np.array([R.gauss(0,.25) for _ in range(3)]),tile,col,.55+.45*hh,vn=d*.8+np.array([0,.4,0]))
    m.fin(ao=0);MODELS.append(m);print(name,m.n)
needles('pine_f',[(0,5.2,0,1.4),(.85,4.4,.3,1.1),(-.75,4.5,-.5,1.1)],'#5b8a44',2);fir('fir_f',6.0,1.95,6,'#4a7442')
