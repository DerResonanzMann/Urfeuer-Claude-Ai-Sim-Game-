# Fahrzeuge für die hohen Grafikstufen: Karosserie als durchgehende Fläche aus Querschnitten, Radläufe, Scheiben, Leuchten, Felgen
from lib import *
from more import WH,RD,BL,YL
LACK,GLAS,FEST,CHROM=6,7,8,9
def spl(P,x):
    X=np.array([p[0] for p in P],float);Y=np.array([p[1] for p in P],float);o=np.argsort(X);X=X[o];Y=Y[o];n=len(X);h=np.diff(X);d=np.diff(Y)/h;m=np.zeros(n);m[0]=d[0];m[-1]=d[-1]
    for i in range(1,n-1):m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    i=np.clip(np.searchsorted(X,x)-1,0,n-2);t=np.clip((x-X[i])/h[i],0,1);return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*Y[i+1]+(t**3-t*t)*h[i]*m[i+1]
def smo(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def box(m,c,d,col,slot=0,r=(0,0,0),bev=.02):m.box(c,d,r,col=col,slot=slot,bev=bev,jit=0)
def karosse(m,S,farbe='#ffffff',slot=LACK,streifen=None):
    zf,zb=S['z'];W=S['W'];R=S['R'];rz=S['rad'];wsb,wst=S['front'];hsb,hst=S['heck'];kast=S.get('kasten',0)
    fix=sorted(set([zf,zb,wsb,wst,hsb,hst]+[q for a in S['seite'] for q in a]+[q for a in S.get('fugen',[]) for q in(a-.006,a+.006)]))
    z=[zb]
    for a,b_ in zip(fix[:-1],fix[1:]):
        k=max(1,int(math.ceil((b_-a)/.07)));z+=list(np.linspace(a,b_,k+1)[1:])
    en=np.array([0,.012,.035,.07,.12,.18]);z=np.array(sorted(set([round(float(q),4) for q in z if zb+.2<q<zf-.2]+[round(float(zb+q),4) for q in en]+[round(float(zf-q),4) for q in en])));n=len(z)
    top=spl(S['dach'],z);belt=np.minimum(spl(S['guertel'],z),top-.012)
    e=np.minimum((zf-z)/S.get('rf',.38),(z-zb)/S.get('rb',.26));e=np.clip(e,0,1);hb=W/2*(S.get('nase',.80)+(1-S.get('nase',.80))*np.sqrt(1-(1-e)**2))
    bot=np.full(n,S['unten'])+.10*(1-np.clip(np.minimum((zf-z)/.3,(z-zb)/.3),0,1))**2
    for c in rz:bot=np.maximum(bot,np.where(np.abs(z-c)<R*1.17,R+np.sqrt(np.maximum(0,(R*1.17)**2-(z-c)**2)),0))
    kf=np.clip((top-belt)/S['kabine'],0,1);rw=S['dachbreite']/2
    rows=[]  # halber Querschnitt: Schweller bis Dachmitte
    low=[(0,.945),(.10,.972),(.28,.992),(.46,1.),(.62,1.002),(.66,.990),(.80,.985),(.92,.972)]
    sch=np.clip((np.minimum((zf-z)/.10,(z-zb)/.10)),0,1)
    for t,x in low:rows.append((hb*x-(1-kast)*.0,bot+(belt-.045-bot)*t))
    rows.append((hb*.957,belt-.020));rows.append((hb*.925,belt-.002));rows.append((hb*.895,belt+.004))
    xb=hb*.895;xg=xb+(np.minimum(rw,xb*.97)-xb)*kf;gy=belt+.004+(top-.075-belt)*kf+(top-belt)*.35*(1-kf)
    FB=len(rows)-1
    for t in(.03,.35,.68,.97):rows.append((xb+(xg-xb)*(t+.10*math.sin(t*math.pi)*(1-t)),belt+.004+(gy-belt-.004)*t))
    FT=len(rows)-1
    xr=xg-.055*kf-.02;yr=gy+(top-.018-gy)*.80;rows.append(((xg+xr)/2+.013,gy+(yr-gy)*.55));rows.append((xr,yr));RB=len(rows)-1
    for t in(.86,.66,.44,.22,0):rows.append((xr*t,yr+(top-yr)*(1-t*t)))
    X=np.stack([r_[0] for r_ in rows],1);Y=np.stack([r_[1] for r_ in rows],1);k=X.shape[1]
    # Bug und Heck runden: Endringe nach innen ziehen
    ez=np.minimum(zf-z,z-zb);zz=np.repeat(z[:,None],k,1);yn=(Y-(bot[:,None]+top[:,None])/2)/np.maximum(.05,(top-bot)[:,None]/2)
    sh=np.where((zf-z)<(z-zb),-1,1)[:,None]*S.get('woelb',.10)*np.clip(1-ez/.45,0,1)[:,None]*(np.abs(yn)**2.6*.75+(X/(W/2))**2*.55);zz=zz+sh
    G=np.stack([np.concatenate([X,-X[:,-2::-1]],1),np.concatenate([Y,Y[:,-2::-1]],1),np.concatenate([zz,zz[:,-2::-1]],1)],2);K=G.shape[1]
    di=np.gradient(G,axis=0);dj=np.gradient(G,axis=1);N=np.cross(di,dj);N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9)
    if (N[:,:,0]*G[:,:,0]).sum()<0:N=-N
    def klasse(i,j):
        a,b_=z[i],z[i+1];c=(a+b_)/2;q=j if j<k-1 else K-2-j
        if FB+1<=q<FT and kf[i]>.25 and kf[i+1]>.25 and any(s0<=c<=s1 for s0,s1 in S['seite']):return 1
        if q>=RB and (min(wsb,wst)<=c<=max(wsb,wst) or min(hsb,hst)<=c<=max(hsb,hst)):return 1
        if q<FB+1 and q>=0 and any(abs(c-f)<.0065 for f in S.get('fugen',[])):return 2
        if q<1:return 3
        if streifen and 3<=q<5 and zb+.22<c<zf-.3:return 4
        return 0
    F={}
    for i in range(n-1):
        for j in range(K-1):F.setdefault(klasse(i,j),[]).append((i,j))
    fl=lambda f:[[f[0]*K+f[1],f[0]*K+f[1]+1,(f[0]+1)*K+f[1]+1],[f[0]*K+f[1],(f[0]+1)*K+f[1]+1,(f[0]+1)*K+f[1]]]
    P=G.reshape(-1,3);NN=N.reshape(-1,3)
    for kl,L in F.items():
        T=np.array([t for f in L for t in fl(f)]);u,iv=np.unique(T,return_inverse=True);T=iv.reshape(T.shape);p=P[u].copy();nn=NN[u]
        fn=np.cross(p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]);T=T[:,::-1] if (fn*nn[T[:,0]]).sum()<0 else T
        if kl==1:p=p-nn*.006
        if kl==2:p=p-nn*.004
        c,s_={0:(farbe,slot),1:('#0d1216',GLAS),2:('#101214',0),3:('#1c1e20',0),4:(streifen,FEST)}[kl];m.add(p,nn,np.zeros((len(p),2)),T,c,0,s_,jit=0)
    # Bug- und Heckfläche schließen, Unterboden, Radkästen
    for i,sg in((0,-1),(n-1,1)):
        nr=5;P=[];nn=[];ab=np.linspace(0,1,10)[1:-1,None];RG=np.vstack([G[i],G[i][-1]*(1-ab)+G[i][0]*ab,G[i][:1]]);NG=np.vstack([N[i],np.tile([0,-.3,sg*.95],(len(ab),1)),N[i][:1]]);KG=len(RG);c=G[i].mean(0);c[0]=0;c[2]=(zf if sg>0 else zb)+sg*.004   # leicht gewölbt aus mehreren Ringen
        for h in range(nr+1):
            t=h/nr;q=RG*(1-t)+c*t;q[:,2]=RG[:,2]*(1-t)**2+c[2]*(1-(1-t)**2);P.append(q)
        P=np.array(P);dj=np.gradient(P,axis=1);di=np.gradient(P,axis=0);nn=np.cross(di,dj);nn/=np.maximum(np.linalg.norm(nn,axis=2,keepdims=True),1e-9);nn*=np.sign(nn[:,:,2:3]*sg+1e-9);nn[0]=(nn[0]+NG)/2;nn[-1]=[0,0,sg]
        T=[]
        for h in range(nr):
            for j in range(KG-1):a,b_,d,e_=h*KG+j,h*KG+j+1,(h+1)*KG+j+1,(h+1)*KG+j;T+=[[a,b_,d],[a,d,e_]]
        T=np.array(T);p=P.reshape(-1,3);nn=nn.reshape(-1,3);fn=np.cross(p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]);fl_=fn[:,2]*sg<0;T[fl_]=T[fl_][:,::-1];m.add(p,nn,np.zeros((len(p),2)),T,farbe,0,slot,jit=0)
    m.box((0,S['unten']+.03,(zf+zb)/2),(W*.80,.06,(zf-zb)*.93),col='#15171a',bev=.02,jit=0)
    for c in rz:
        for s in(-1,1):
            q=[];r_=R*1.17
            for a in np.linspace(-.12,math.pi+.12,15):q.append((math.cos(a)*r_+c,R+math.sin(a)*r_))
            p=[];nn=[]
            for z_,y in q:
                for x in(W/2*.965,W/2*.965-S.get('radb',.26)-.05):p.append((s*x,y,z_));nn.append((0,-(y-R)/r_,-(z_-c)/r_))
            f=[]
            for i in range(14):f+=[[i*2,i*2+1,i*2+3],[i*2,i*2+3,i*2+2],[i*2,i*2+3,i*2+1],[i*2,i*2+2,i*2+3]]
            m.add(p,nn,np.zeros((len(p),2)),f,'#0c0d0f',0,0,jit=0)
    return z,G,FB
def rad(m,x,z,R,b,s,sp=5,felge='#b9bec4',dop=False):
    # Reifen mit Schulter, Felge mit Speichen, Bremsscheibe
    o=m.xf;m.xf=(np.array([[0,s*1.,0],[-s*1.,0,0],[0,0,1.]]) if False else rot(0,0,-s*math.pi/2),np.array([s*x,R,z]))
    def ring(pr,col,slot=0,seg=30):m.loft([(0,y,0,r,r) for y,r in pr],col,slot=slot,seg=seg,ks=1,kr=1,jit=0)
    ring([(-b,.62*R),(-b,.90*R),(-b*.93,.965*R),(-b*.78,R),(-b*.22,R),(-b*.07,.965*R),(0,.90*R),(.004,.80*R),(-.004,.70*R),(-.03,.665*R)],'#1b1c1e')
    for i in range(4):y=-b*(.30+.135*i);ring([(y-.004,R*1.0005),(y+.004,R*1.0005)],'#0b0c0d',seg=30)
    ring([(-.03,.672*R),(-.012,.672*R),(-.010,.625*R),(-.05,.60*R),(-b*.7,.58*R)],felge,CHROM)
    ring([(-.085,.44*R),(-.075,.44*R),(-.075,.05*R)],'#777d82',CHROM,24);ring([(-.13,.60*R),(-.125,.02*R)],'#131416',0,18)
    for i in range(sp):
        a=i/sp*2*math.pi;d=np.array([math.sin(a),0,math.cos(a)]);t=np.array([d[2],0,-d[0]])
        for q in((-1,1) if sp<8 else (0,)):
            p0=d*.10*R+t*q*.045*R+np.array([0,-.018,0]);p1=d*.62*R+t*q*.13*R+np.array([0,-.018,0]);m.cyl(p0,p1,.040*R if q else .06*R,.046*R if q else .06*R,3,col=felge,layer=0,slot=CHROM,cap=None,jit=0)
    ring([(-.03,.17*R),(-.004,.16*R),(.002,.10*R),(.004,.004)],felge,CHROM,16)
    m.xf=o
def raeder(m,S,b=.21,sp=5,**k):
    for z in S['rad']:
        for s in(-1,1):rad(m,S['W']/2-.025,z,S['R'],b,s,sp,**k)
def blase(m,c,r,col,slot,rx=0,ry=0,seg=14,n=7):
    o=m.xf;m.xf=(rot(rx,ry,0),np.array(c,float));m.loft([(0,math.sin(t)*r[1],0,max(.0005,math.cos(t)**.7*r[0]),max(.0005,math.cos(t)**.7*r[2])) for t in np.linspace(-math.pi/2,math.pi/2,n)],col,slot=slot,seg=seg,ks=1,kr=1,jit=0);m.xf=o
def leuchten(m,S,yf,yb,xf,xb,ff=(.19,.06,.10),fb=(.17,.065,.07)):
    zf,zb=S['z']
    for s in(-1,1):
        blase(m,(s*xf,yf,zf-S.get('lz',.115)),(ff[0]+.018,ff[1]+.015,ff[2]),'#17191c',FEST,ry=s*.30);blase(m,(s*xf,yf,zf-S.get('lz',.115)+.014),(ff[0]*.93,ff[1]*.80,ff[2]),'#dfe8ee',CHROM,ry=s*.30)
        for i,x in enumerate((-.42,.30)):blase(m,(s*(xf+x*ff[0]),yf,zf-S.get('lz',.115)+ff[2]+.001-abs(i)*.012-(.012 if i else 0)),(ff[1]*.62,ff[1]*.62,.012),'#fff6dc',4)
        blase(m,(s*(xf-.05),yf-.20,zf-.055),(.07,.035,.04),'#fff3cf',CHROM)
        blase(m,(s*xb,yb,zb+S.get('hz',.075)),(fb[0]+.012,fb[1]+.012,fb[2]),'#1a0707',FEST,ry=-s*.3);blase(m,(s*xb,yb,zb+S.get('hz',.075)-.010),(fb[0],fb[1],fb[2]),'#c01a14',FEST,ry=-s*.3);blase(m,(s*(xb-.05),yb,zb+S.get('hz',.075)-.018),(fb[0]*.28,fb[1]*.6,fb[2]),'#f2e6dc',FEST)
def front(m,S,yg,hg,bg,n=5,emblem=True):
    zf,zb=S['z'];blase(m,(0,yg,zf-.035),(bg/2,hg/2,.05),'#0e1012',0,seg=20)
    for i in range(n):y=yg+hg*(-.32+.64*i/max(1,n-1));box(m,(0,y,zf+.008),(bg*.84*math.sqrt(max(.1,1-((y-yg)/(hg*.52))**2)),.010,.012),'#9ea5ab',CHROM,bev=.003)
    for z,s in((zf+.018,1),(zb-.012,-1)):
        y=S['unten']+.20 if s>0 else S['unten']+.30;box(m,(0,y,z),(.52,.115,.014),'#f2f3f0',0);box(m,(-.235,y,z+s*.004),(.045,.105,.012),'#2a4fa8',0)
        for i,x in enumerate((-.16,-.10,.0,.06,.12,.18)):box(m,(x,y,z+s*.008),(.034,.062,.004),'#16181a',0,bev=.001)
    if emblem:m.xf=(rot(math.pi/2,0,0),np.array([0,yg+hg*.5+.055,zf-.004]));m.loft([(0,-.012,0,.045,.045),(0,.010,0,.042,.042),(0,.012,0,.03,.03),(0,.013,0,.002,.002)],'#c8cdd2',slot=CHROM,seg=16,ks=1,kr=1,jit=0);m.xf=None
def anbau(m,S,griffe,spz,spy,farbe='#ffffff',slot=LACK,wisch=True):
    W=S['W']
    for s in(-1,1):
        for z,y in griffe:box(m,(s*(W/2+.008),y,z),(.022,.026,.15),'#c3c8cc',CHROM,bev=.009)
        m.beam((s*(W/2-.07),spy-.02,spz),(s*(W/2+.06),spy+.02,spz+.01),.035,.05,col='#17191b',layer=0,jit=0);blase(m,(s*(W/2+.13),spy+.055,spz+.015),(.095,.065,.065),farbe,slot,ry=s*.2);box(m,(s*(W/2+.13),spy+.055,spz-.052),(.145,.092,.012),'#aeb9c2',CHROM,(0,s*.12,0),bev=.004)
def scheibenwischer(m,y,z,W,nei):
    for x in(-.42,.12):m.beam((x,y,z),(x+.44,y+nei[0]*.36,z+nei[1]*.36),.014,col='#0d0e10',layer=0,jit=0)
def blaulicht(m,y,z,w):
    box(m,(0,y,z),(w,.045,.24),'#22262a',FEST);
    for s in(-1,1):m.box((s*w*.27,y+.075,z),(w*.40,.105,.20),col='#2f6fff',slot=4,bev=.045,jit=0)
    box(m,(0,y+.07,z),(w*.11,.09,.20),'#dfe6ea',CHROM)
def auspuff(m,x,y,z):m.xf=(rot(math.pi/2,0,0),np.array([x,y,z]));m.loft([(0,-.10,0,.034,.034),(0,.03,0,.034,.034),(0,.03,0,.026,.026),(0,-.05,0,.026,.026)],'#a9afb4',slot=CHROM,seg=12,ks=1,kr=1,jit=0);m.xf=None
PKW=dict(z=(2.06,-2.05),W=1.78,R=.335,rad=(1.27,-1.27),unten=.20,front=(.98,.22),heck=(-1.62,-.98),kabine=.44,dachbreite=1.14,
 dach=[(2.06,.66),(2.0,.735),(1.8,.80),(1.4,.875),(.98,.945),(.22,1.395),(-.1,1.445),(-.5,1.445),(-.98,1.37),(-1.62,1.035),(-1.85,1.02),(-2.0,.98),(-2.05,.86)],
 guertel=[(2.06,.58),(1.9,.70),(1.4,.80),(.9,.855),(0,.885),(-1.0,.92),(-1.7,.935),(-1.95,.90),(-2.05,.78)],seite=[(-1.02,-.36),(-.27,.56)],fugen=[.70,-.315,-1.13])
def pkw(name,farbe='#ffffff',slot=LACK,streifen=None):
    m=M(name,w=1.8,d=4.1);S=PKW;karosse(m,S,farbe,slot,streifen);raeder(m,S);leuchten(m,S,.655,.80,.60,.62);front(m,S,.50,.20,.92);anbau(m,S,[(-.13,.80),(-.95,.83)],.66,.90,farbe,slot);scheibenwischer(m,.945,1.0,1.5,(.50,-.80));auspuff(m,-.52,.25,-2.02)
    box(m,(0,.265,2.0),(1.36,.05,.10),'#17191b');box(m,(0,.27,-2.0),(1.30,.07,.10),'#17191b');box(m,(0,1.33,-1.02),(.24,.018,.03),'#b3130f',FEST);m.cyl((0,1.44,-.75),(0,1.56,-.86),.008,.004,5,col='#17191b',layer=0,jit=0)
    [m.beam((s*.60,1.405,.12),(s*.60,1.385,-.85),.022,col='#22262a',layer=0,jit=0) for s in(-1,1)];return m
def polizei():
    m=pkw('policecar',WH,FEST,BL);blaulicht(m,1.475,-.28,1.05);box(m,(0,.935,1.25),(.95,.012,.36),BL,FEST,(.10,0,0),bev=.004);return m
KA=dict(z=(2.42,-2.38),W=1.92,R=.36,rad=(1.52,-1.42),unten=.26,front=(1.86,1.16),heck=(-2.36,-2.379),kabine=.95,dachbreite=1.62,rf=.34,rb=.12,nase=.86,woelb=.09,
 dach=[(2.42,.78),(2.34,.93),(2.1,1.05),(1.86,1.14),(1.16,1.98),(.9,2.20),(.4,2.27),(-2.2,2.27),(-2.38,2.20)],guertel=[(2.42,.70),(2.2,.90),(1.8,1.02),(1.2,1.06),(-2.38,1.06)],seite=[(.62,1.34)],fugen=[1.42,.52,-.62])
def krankenwagen():
    m=M('ambulance',w=1.9,d=4.8);S=KA;karosse(m,S,WH,FEST,RD);raeder(m,S,.23,6);S2=dict(S);leuchten(m,S2,.80,.95,.66,.80,(.17,.085,.10),(.07,.16,.05));front(m,S,.60,.24,1.0);anbau(m,S,[(.66,.92),(-.50,.95)],1.36,1.12,'#1d2023',FEST);scheibenwischer(m,1.13,1.88,1.6,(.76,-.64));blaulicht(m,2.30,.45,1.2)
    for s in(-1,1):
        box(m,(s*.945,1.66,-1.25),(.03,.60,.19),RD,FEST);box(m,(s*.945,1.66,-1.25),(.03,.19,.60),RD,FEST);box(m,(s*.905,1.66,.03),(.03,.46,.80),'#0d1216',GLAS,(0,0,s*.10));box(m,(s*.40,1.62,-2.385),(.62,.62,.03),'#0d1216',GLAS);box(m,(s*.06,1.05,-2.395),(.03,.18,.03),'#c3c8cc',CHROM)
    box(m,(0,1.2,-2.39),(.012,1.85,.02),'#101214');box(m,(0,.38,-2.42),(1.7,.10,.16),'#2a2d30');return m
BU=dict(z=(4.2,-4.2),W=2.42,R=.46,rad=(2.72,-2.55),unten=.30,front=(4.19,3.86),heck=(-4.10,-4.19),kabine=1.35,dachbreite=2.10,rf=.30,rb=.20,nase=.90,woelb=.10,radb=.32,
 dach=[(4.2,1.12),(4.17,1.30),(4.05,2.1),(3.86,2.78),(3.6,2.88),(3,2.92),(-3.9,2.92),(-4.1,2.80),(-4.2,2.40)],guertel=[(4.2,1.04),(4.1,1.18),(3.8,1.20),(-4.0,1.20),(-4.2,1.18)],seite=[(-3.9+i*1.10,-3.9+i*1.10+1.02) for i in range(7)],fugen=[])
def bus():
    m=M('bus',w=2.4,d=8.4);S=BU;karosse(m,S,YL,FEST,'#2f8f4a');raeder(m,S,.28,10,felge='#c9ced2');S=dict(S,lz=.10,hz=.05);leuchten(m,S,.80,.95,.88,.95,(.17,.08,.10),(.08,.16,.05));front(m,S,.70,.14,1.1,3)
    for z in(3.36,-.15):   # Türen rechts
        box(m,(-1.205,1.42,z),(.04,1.98,1.10),'#17191c',FEST)
        for a in(-1,1):box(m,(-1.225,1.50,z+a*.27),(.03,1.66,.46),'#0d1216',GLAS);box(m,(-1.245,1.35,z+a*.06),(.03,.7,.028),'#d8b23a',CHROM)
    for z in(-2.6,.6,2.4):box(m,(0,2.96,z),(1.55,.16,1.25),'#e4e7e8',FEST,bev=.06);[box(m,(0,3.045,z-.45+i*.15),(1.2,.012,.05),'#8b9298') for i in range(7)]
    box(m,(0,2.66,4.02),(1.45,.24,.06),'#16181a',GLAS,(-.28,0,0));box(m,(0,2.66,4.055),(1.2,.15,.02),'#ffb03a',4,(-.28,0,0));box(m,(-1.22,2.62,1.9),(.03,.2,.9),'#ffb03a',4)
    for s in(-1,1):m.beam((s*1.1,2.62,4.0),(s*1.30,2.45,4.30),.035,col='#17191b',layer=0,jit=0);blase(m,(s*1.30,2.22,4.30),(.085,.20,.06),'#17191b',FEST);box(m,(s*1.30,2.22,4.245),(.12,.32,.012),'#aeb9c2',CHROM)
    scheibenwischer(m,1.30,4.19,1.9,(.95,-.2));box(m,(0,1.75,-4.23),(1.7,.05,.02),'#3a3d40');[box(m,(0,.62+i*.07,-4.235),(1.3,.025,.02),'#1c1e20') for i in range(6)];return m
def lkwkabine(m,S,farbe,slot):
    karosse(m,S,farbe,slot);S=dict(S,lz=.09,hz=.05);zf=S['z'][0]
    for s in(-1,1):
        blase(m,(s*S['W']*.37,.80,zf-.05),(.17,.10,.09),'#17191c',FEST);blase(m,(s*S['W']*.37,.80,zf-.035),(.15,.075,.09),'#dfe8ee',CHROM);blase(m,(s*S['W']*.37,.80,zf+.046),(.055,.055,.012),'#fff6dc',4)
        m.beam((s*(S['W']/2-.04),1.95,zf-.35),(s*(S['W']/2+.16),1.9,zf-.22),.035,col='#17191b',layer=0,jit=0);blase(m,(s*(S['W']/2+.18),1.68,zf-.22),(.08,.21,.06),'#17191b',FEST);box(m,(s*(S['W']/2+.18),1.68,zf-.275),(.12,.34,.012),'#aeb9c2',CHROM)
        box(m,(s*(S['W']/2+.0),1.10,S['z'][1]+.35),(.03,.03,.17),'#c3c8cc',CHROM);box(m,(s*(S['W']/2-.05),.52,zf-.85),(.18,.05,.42),'#2a2d30')
    front(m,S,.98,.30,1.2,6);box(m,(0,.50,zf-.02),(S['W']*.96,.22,.14),'#24272a',FEST,bev=.05);scheibenwischer(m,1.30,zf-.03,1.6,(.95,-.25))
def LK(z0,z1,W,H,R,rz):return dict(z=(z1,z0),W=W,R=R,rad=(rz,),unten=.50,front=(z1-.03,z1-.36),heck=(z0+.012,z0+.001),kabine=.95,dachbreite=W*.86,rf=.26,rb=.10,nase=.90,woelb=.09,radb=.30,
 dach=[(z1,1.16),(z1-.03,1.30),(z1-.2,1.95),(z1-.36,H-.12),(z1-.6,H),(z0+.1,H),(z0,H-.03)],guertel=[(z1,1.10),(z1-.12,1.22),(z1-.4,1.25),(z0,1.25)],seite=[(z0+.42,z1-.42)],fugen=[z0+.34,z1-.34])
def lkw():
    m=M('truck',w=2.1,d=5.6);lkwkabine(m,LK(.92,2.72,2.02,2.55,.43,1.80),'#ffffff',LACK)
    for s in(-1,1):
        rad(m,.985,1.80,.43,.27,s,8);[rad(m,1.0,z,.43,.42,s,8) for z in(-1.0,-1.93)];box(m,(s*.42,.62,-.9),(.09,.20,3.6),'#1f2225',FEST);m.xf=(rot(math.pi/2,0,0),np.array([s*.78,.56,.32]));m.loft([(0,-.36,0,.002,.002),(0,-.36,0,.19,.19),(0,-.34,0,.21,.21),(0,.34,0,.21,.21),(0,.36,0,.19,.19),(0,.36,0,.002,.002)],'#b9bec4',slot=CHROM,seg=18,ks=1,kr=1,jit=0);m.xf=None
        for z in(-1.0,-1.93):
            q=[(math.cos(a)*.52+z,.43+math.sin(a)*.52) for a in np.linspace(.35,math.pi-.35,10)]
            for (z0,y0),(z1,y1) in zip(q,q[1:]):m.box((s*.80,(y0+y1)/2,(z0+z1)/2),(.46,.018,math.hypot(z1-z0,y1-y0)*1.1),(math.atan2(y1-y0,-(z1-z0)) if False else -math.atan2(y1-y0,z1-z0),0,0),col='#1f2225',slot=FEST,bev=.004,jit=0)
        for i in range(3):m.box((s*1.0,1.03+i*.175,-.95),(.045,.16,3.5),col='#9aa2a9',slot=FEST,bev=.012,jit=0)
        for i in range(6):box(m,(s*1.03,1.17,-2.65+i*.68),(.03,.56,.06),'#7e868d',FEST)
        blase(m,(s*.80,.68,-2.73),(.13,.055,.03),'#c01a14',FEST);[box(m,(s*1.02,.83,z),(.02,.05,.10),'#ff9a2e',CHROM) for z in(.3,-.7,-1.9)]
    for i in range(12):m.box((-.92+i*.167,.90,-.95),(.155,.06,3.5),col='#7a5a3c',layer=1)
    box(m,(0,1.45,.80),(2.0,1.15,.06),'#9aa2a9',FEST);[box(m,(-.75+i*.3,1.45,.765),(.04,1.1,.04),'#7e868d',FEST) for i in range(6)];[m.box((0,1.03+i*.175,-2.70),(2.0,.16,.045),col='#9aa2a9',slot=FEST,bev=.012,jit=0) for i in range(3)];box(m,(0,.55,-2.70),(1.9,.10,.07),'#c4281f',FEST);return m
def feuerwehr():
    m=M('firetruck',w=2.2,d=6.2);lkwkabine(m,LK(1.10,2.98,2.12,2.72,.47,2.02),RD,FEST)
    for s in(-1,1):
        rad(m,1.03,2.02,.47,.28,s,8);rad(m,1.05,-1.40,.47,.44,s,8);box(m,(s*.42,.66,-1.0),(.1,.22,4.0),'#1f2225',FEST)
        for k in range(3):
            z=.42-k*1.18;y0=1.02 if k!=1 else 1.12;h=1.35 if k!=1 else 1.15;box(m,(s*1.06,y0+h/2+.02,z),(.04,h+.08,1.12),'#7c0f0c',FEST);
            for i in range(int(h/.085)):box(m,(s*1.085,y0+.06+i*.085,z),(.022,.074,1.02),'#c5cacf',CHROM,bev=.012)
            box(m,(s*1.10,y0+.05,z),(.03,.03,.5),'#4a5056',FEST)
        box(m,(s*1.085,.90,-.95),(.02,.13,4.0),'#f3f4f2',FEST);[box(m,(s*1.10,.90,.8-i*.32),(.012,.11,.14),'#e0c21f',FEST,(0,0,0)) for i in range(12)]
        m.beam((s*.32,2.76,1.0),(s*.32,2.76,-3.1),.07,.09,col='#d2d6d9',layer=0,slot=CHROM,jit=0);blase(m,(s*.86,1.0,-3.06),(.08,.16,.03),'#c01a14',FEST);m.beam((s*.95,2.62,-3.0),(s*.95,2.62,.95),.04,col='#c5cacf',layer=0,slot=CHROM,jit=0)
    box(m,(0,1.68,-1.02),(2.08,1.72,4.06),RD,FEST,bev=.07);box(m,(0,1.55,-3.06),(1.3,1.35,.03),'#c5cacf',CHROM);[box(m,(0,.95+i*.09,-3.085),(1.24,.075,.02),'#aeb4ba',CHROM,bev=.012) for i in range(14)];box(m,(0,.52,-3.05),(2.05,.14,.16),'#2a2d30',FEST)
    for i in range(14):m.cyl((-.32,2.76,.85-i*.29),(.32,2.76,.85-i*.29),.018,seg=5,col='#d2d6d9',layer=0,slot=CHROM,cap=None,jit=0)
    for s in(-1,1):   # Schlauchhaspel und Monitor
        m.cyl((s*.62,2.68,-.5),(s*.88,2.68,-.5),.17,seg=12,col='#b9a36a',layer=0,cap=0,capcol='#8a1510')
    m.cyl((0,2.55,-.0),(0,2.95,-.0),.05,seg=8,col='#c5cacf',layer=0);blaulicht(m,2.76,2.35,1.6);return m
def alle():
    L=[pkw('car'),polizei(),krankenwagen(),bus(),lkw(),feuerwehr()]
    for m in L:m.fin(ground=False,ao=.7,rays=18);print(m.name,m.n,flush=True)
    return L
