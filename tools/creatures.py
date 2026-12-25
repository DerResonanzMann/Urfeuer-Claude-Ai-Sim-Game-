from lib import *
import os
# Teile-Nummern (Sichtbarkeit je Mensch), Farbregionen: 1 Haut 2 Hemd 3 Hose 4 Haar 5 Leder 6 Umhang/Schuerze 0 feste Farbe
PN='base torsoM torsoF trousers dress tunic sleeve cloak fur belt apron short messy long bun braid fringe beard stubble longbeard strawhat cap crown scarf axe pick hammer spear bow hoe bucket basket rod sword shield clog cstone ccoal cmeat chide csheaf csack cbaby cplank torch boots broom quiver club xbow musket rifle kettle mail mhelm wflag pike vest hood jacket skirt ballcap hardhat hivis tophat flatcap csaw jack hose flute phone polcap shovel mantel schal pudel handschuh pelzhut'.split()
P={n:i for i,n in enumerate(PN)}
HIP,CH,HD,UL,FL,HL,UR,FR,HR,TL,SL,OL,TR,SR,OR,CAPE=range(16)
def human():
    m=M('human',skin=1,parts=P,pivots=[[0,.95,0],[0,1.1,0],[0,1.46,.0],[.175,1.4,0],[.2,1.13,0],[.21,.88,0],[-.175,1.4,0],[-.2,1.13,0],[-.21,.88,0],[.09,.92,0],[.095,.49,0],[.095,.09,0],[-.09,.92,0],[-.095,.49,0],[-.095,.09,0],[0,1.38,-.13]])
    W='#ffffff'
    def falten(part,inner=False):
        # Stofffalten: quer an Ellbogen, Knie und Taille, senkrecht an Röcken
        def f(G):
            c=G[:,:-1].mean(1,keepdims=True);d=G-c;l=np.maximum(np.linalg.norm(d,axis=2,keepdims=True),1e-6);u=d/l;y=G[:,:,1];an=np.arctan2(d[:,:,0],d[:,:,2]);sd=np.sign(c[:,:,0]+1e-9)
            if part in('dress','tunic','skirt','apron','cloak','fur','mantel'):
                t=np.clip((.9-y)/.5,0,1);o=.011*t*(np.sin(an*8+y*3)+.5*np.sin(an*13-y*4+1))
            else:
                def b(m,w):return np.exp(-((y-m)/w)**2)
                am=np.abs(c[:,:,0])>.14
                q=np.where(am,.35+b(1.13,.07)+.7*b(.94,.05),.3+b(.48,.08)+.9*b(.17,.06)+.6*b(.86,.06)) if part!='rumpf' else .35+b(1.05,.08)+.4*b(1.3,.06)
                fq=np.where(am,150,115) if part!='rumpf' else 95
                o=.0024*q*(np.sin(y*fq+an*1.3*sd)+.6*np.sin(y*fq*.57-an*2.1+1.7))+.0015*np.sin(an*3+y*21)
                A_=.0024*1.6*q+.0015;o=o-A_ if part=='rumpf' and inner else o+A_*.8
                if part=='rumpf' and not inner:o=o*(1-np.exp(-(G[:,:,0]/.085)**2)*(d[:,:,2]>0))+.006*np.exp(-((y-.93)/.05)**2)
                elif part=='hose':o=o*np.where(am,np.clip((1.385-y)/.1,0,1),1)+np.where(am&(y>1.28),.0035,0)
            v=np.zeros(G.shape[0]);v[2:-2]=1;return G+u*(o*v[:,None])[:,:,None]
        return f
    ST={'torsoM':'rumpf','torsoF':'rumpf','trousers':'hose','sleeve':'hose','jacket':'rumpf','vest':'rumpf','hoodie':'rumpf'}
    STOFF={'torsoM':20,'torsoF':20,'tunic':20,'dress':20,'sleeve':20,'apron':20,'scarf':20,'trousers':23,'skirt':22,'cloak':22,'jacket':22,'mantel':22,'hood':21,'schal':21,'pudel':21,'handschuh':21,'boots':24,'belt':24,'vest':24,'cap':22,'flatcap':22,'ballcap':23,'hivis':23}
    def L(r,part,reg,**k):
        k.setdefault('layer',STOFF.get(part,0))
        if FEIN and part in ST and len(r)>5 and 'xf' not in k:k.update(xf=falten(ST[part],part.startswith('torso')),kr=6)
        m.loft(r,W if 'col' not in k else k.pop('col'),slot=reg,ext=P[part],jit=0,**k)
    b=lambda *a:list(a)
    # Kopf
    H=[(-.0,1.40,-.005,.052,.056,b((CH,.8),(HD,.2))),(0,1.47,0,.05,.055,b((HD,1))),(0,1.495,.012,.058,.075,b((HD,1))),(0,1.515,.022,.082,.098,b((HD,1))),(0,1.56,.018,.107,.117,b((HD,1))),(0,1.61,.012,.119,.126,b((HD,1))),(0,1.66,.006,.122,.13,b((HD,1))),(0,1.71,0,.114,.124,b((HD,1))),(0,1.755,-.004,.088,.098,b((HD,1))),(0,1.782,-.006,.048,.055,b((HD,1))),(0,1.792,-.006,.005,.005,b((HD,1)))]
    def kopf():
        # Modellierter Kopf für die hohen Stufen: eigenes dichtes Gitter, vorn am feinsten
        hy=np.array([q[1] for q in H]);hz=np.array([q[2] for q in H]);hr=np.array([q[3] for q in H]);hf=np.array([q[4] for q in H]);hw=[dict(q[5]) for q in H]
        ys=np.concatenate([np.linspace(1.40,1.497,7)[:-1],np.linspace(1.497,1.69,58)[:-1],np.linspace(1.69,1.77,12)[:-1],1.77+.0225*np.sin(np.linspace(0,1,9)*math.pi/2)]);n=len(ys);sg=100
        def cr(y,a):
            i=int(np.clip(np.searchsorted(hy,y)-1,0,len(hy)-2));t=(y-hy[i])/(hy[i+1]-hy[i]);p=[a[max(0,i-1)],a[i],a[i+1],a[min(len(a)-1,i+2)]];h=hy[i+1]-hy[i]
            m1=(p[2]-p[0])/max(1e-6,hy[i+1]-hy[max(0,i-1)])*h;m2=(p[3]-p[1])/max(1e-6,hy[min(len(a)-1,i+2)]-hy[i])*h
            return (2*t**3-3*t*t+1)*p[1]+(t**3-2*t*t+t)*m1+(-2*t**3+3*t*t)*p[2]+(t**3-t*t)*m2
        rx=np.array([max(.003,cr(y,hr)) for y in ys]);rz=np.array([max(.003,cr(y,hf)) for y in ys]);cz=np.array([cr(y,hz) for y in ys])
        top=ys>1.765;q_=np.sqrt(np.clip(1-((ys-1.755)/.0385)**2,0,1));k0=np.argmax(top);rx[top]=np.maximum(.003,rx[k0]*q_[top]/q_[k0]);rz[top]=np.maximum(.003,rz[k0]*q_[top]/q_[k0])
        # Kiefer etwas schmaler, Schläfen eingezogen
        rx=rx-.006*np.exp(-((ys-1.535)/.03)**2)-.003*np.exp(-((ys-1.665)/.02)**2)
        t=np.linspace(-1,1,sg+1);ph=np.sign(t)*math.pi*(.42*np.abs(t)+.58*np.abs(t)**2.3)
        Y=np.repeat(ys[:,None],sg+1,1);X=rx[:,None]*np.sin(ph);Z=rz[:,None]*np.cos(ph);v=np.clip((np.cos(ph)-.1)/.35,0,1)[None]*1.
        g=lambda x,y,sx,sy:np.exp(-((np.abs(X)-x)/sx)**2-((Y-y)/sy)**2)
        nz=np.interp(ys,[1.578,1.587,1.597,1.606,1.63,1.655,1.675],[0,.012,.031,.029,.017,.0085,.0])[:,None];nb=np.interp(ys,[1.58,1.6,1.66],[.0125,.0115,.0085])[:,None]
        D=nz*np.exp(-(X/nb)**2)
        D+=-.0165*g(.045,1.641,.021,.0145)-.004*g(.022,1.645,.008,.012)+.0065*g(.040,1.671,.028,.009)+.003*g(0,1.672,.012,.01)
        D+=.0095*g(.0150,1.5955,.0062,.0065)-.0035*g(.0065,1.5865,.0045,.003)
        D+=.0050*g(.070,1.612,.022,.016)-.0045*g(.062,1.568,.018,.018)-.0025*g(.030,1.578,.007,.015)
        D+=.0070*g(0,1.555,.030,.020)+.0050*g(.007,1.5635,.0135,.0042)+.0062*g(0,1.5485,.0165,.0050)-.0062*g(0,1.5560,.0235,.0019)-.0030*g(.0275,1.5558,.005,.004)-.0045*g(0,1.5365,.017,.0055)+.0105*g(0,1.5190,.021,.0110)-.0020*g(0,1.573,.0035,.006)
        D+=.0030*g(.05,1.703,.04,.02)
        D*=v;L0=np.sqrt(np.sin(ph)**2+np.cos(ph)**2);PX=X+D*np.sin(ph)*.25;PZ=Z+D;G1=np.stack([PX,Y,PZ+cz[:,None]],2)
        G1=G1[:,::-1]
        def w(y):
            i=int(np.clip(np.searchsorted(hy,y)-1,0,len(hy)-2));tt=(y-hy[i])/(hy[i+1]-hy[i]);c=hw[i].get(CH,0)*(1-tt)+hw[i+1].get(CH,0)*tt;return b((HD,1-c),(CH,c)) if c>.01 else b((HD,1))
        m.loft([(0,float(y),0,.05,.05,w(y)) for y in ys],W,slot=1,ext=0,seg=sg,ks=1,kr=1,jit=0,vc=None,xf=lambda G:G1)
        i=len(m.C)-1;C=np.array(m.C[i],float).reshape(n,sg+1,-1);Xa=np.abs(X[:,::-1]);Ya=Y
        lip=np.clip(1.5*np.exp(-(Xa/.0235)**4-((Ya-1.5555)/(.0115*np.sqrt(np.clip(1-(Xa/.029)**2,.02,1))))**4),0,1)[:,:,None]*(v[:,::-1,None]>.2)
        cr_=np.exp(-(Xa/.025)**4-((Ya-1.5560)/.0015)**2)[:,:,None];ro=(np.exp(-((Xa-.066)/.024)**2-((Ya-1.598)/.02)**2)+.8*np.exp(-(Xa/.013)**2-((Ya-1.598)/.01)**2))[:,:,None]*v[:,::-1,None]
        nl=np.exp(-((Xa-.0072)/.0036)**2-((Ya-1.5862)/.0026)**2)[:,:,None]
        mul=(1-lip*np.array([.10,.36,.34]))*(1-cr_*np.array([.45,.55,.55]))*(1-ro*np.array([.0,.11,.10]))*(1-nl*.62)
        C[:,:,:3]*=mul;m.C[i]=C.reshape(n*(sg+1),-1)
        m.kopfgitter=(PX,Y,PZ+cz[:,None],ph,ys)
        def zf(x,y):
            i=int(np.argmin(np.abs(ys-y)));return float(np.interp(x,PX[i][20:-20],PZ[i][20:-20])+cz[i])
        for s in(1,-1):
            ex,ey=s*.0445,1.6405;R_=.0172;ez=zf(ex,ey)-R_+.0072
            def cap(e0,e1,r_,col,slot,k=7,sg_=16,sc=1.):
                q=[]
                for i in range(k+1):e=math.radians(e0+(e1-e0)*i/k);q.append((ex,ey+math.sin(e)*r_*sc,ez,max(.0004,math.cos(e)*r_*1.12),max(.0004,math.cos(e)*r_),b((HD,1))))
                m.loft(q,col,slot=slot,ext=0,seg=sg_,ks=1,kr=1,jit=0,vc=None)
            cap(-89,89,R_,'#f3efe9',0,10);cap(15,89,R_+.0016,W,1);cap(-89,-34,R_+.0014,W,1)
            cap(11,16,R_+.0021,'#2a1f1a',0,2)
            # Iris und Pupille leicht nach vorn gewölbt
            o=m.xf;M3=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
            for rr,dz,c_ in((.0083,.0,'#6b4a2c'),(.0088,-.0006,'#2b1d14'),(.0041,.0007,'#0d0a09')):m.cyl((ex*.985,ey-.0008,ez+R_-.0022+dz),(ex*.985,ey-.0008,ez+R_-.0002+dz),rr,rr*.86,seg=9,col=c_,layer=0,cap=0,capcol=c_,ext=0,jit=0,skin=[[HD,0,255,0]])
            m.box((ex*.985+.0026,ey+.0026,ez+R_+.0009),(.0022,.0022,.0008),col='#ffffff',layer=0,ext=0,skin=[[HD,0,255,0]]*24,jit=0,bev=.0004)
            # Braue folgt dem Knochen
            br=[]
            for i,xq in enumerate((.018,.026,.036,.047,.058,.067)):yq=1.6675+(.0065,.0085,.0098,.0095,.006,.0005)[i]*.8;br.append((s*xq,yq,zf(s*xq,yq)+.0006,.0022,(.0030,.0048,.0052,.0045,.0034,.0008)[i],b((HD,1))))
            A_=np.array([q[:3] for q in br]);
            P_=[];N_=[]
            for i,q in enumerate(br):
                h=q[4]*1.15
                for dy,dz in((h,-.0012),(h*.5,.0028),(-h*.5,.0028),(-h,-.0012)):P_.append((q[0],q[1]+dy,q[2]+dz));N_.append((s*.3,dy/h*.6,1))
            N_=np.array(N_,float);N_/=np.linalg.norm(N_,axis=1)[:,None];F_=[]
            for i in range(len(br)-1):
                for j in range(3):q=[i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1];F_+=[[q[0],q[2],q[1]],[q[0],q[3],q[2]]] if s>0 else [[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
            m.add(P_,N_,[[p[0]*4,p[1]*4] for p in P_],F_,W,0,4,0,skin=np.tile([HD,0,255,0],(len(P_),1)),jit=0)
            # Ohr: Muschel mit Rand und Vertiefung
            q=[]
            for i in range(15):a=math.radians(-120+i*17.5);q.append((s*(.1235+.006*math.sin(a*.5+.6)),1.622+.030*math.sin(a)*(1 if math.sin(a)>0 else .85),-.006-.0165*math.cos(a)*1.0))
            for i in range(14):m.cyl(np.array(q[i])+(np.array(q[i])-q[i+1])*.15,np.array(q[i+1])+(np.array(q[i+1])-q[i])*.15,.0050 if i<11 else .0062,seg=6,col=W,layer=0,cap=None,slot=1,ext=0,jit=0,skin=[[HD,0,255,0]])
            ell((s*.1205,1.6215,-.0065),(.0095,.0285,.0165),'base',1,HD,seg=10)
    if FEIN:pass
    else:L(H,'base',1,seg=18)
    if not FEIN:m.loft([(0,1.665,.128,.012,.01,b((HD,1))),(0,1.63,.142,.016,.016,b((HD,1))),(0,1.6,.15,.021,.022,b((HD,1))),(0,1.586,.138,.018,.014,b((HD,1))),(0,1.583,.13,.004,.004,b((HD,1)))],W,slot=1,ext=0,seg=8,jit=0,vc=None)
    def ell(c,r,part,reg,bone,col=W,seg=8,n=5):
        q=[]
        for i in range(n+1):t=-math.pi/2+math.pi*i/n;q.append((c[0],c[1]+math.sin(t)*r[1],c[2],max(.001,math.cos(t)*r[0]),max(.001,math.cos(t)*r[2]),b((bone,1))))
        m.loft(q,col,slot=reg,ext=P[part],seg=seg,jit=0)
    if FEIN:kopf()
    else:
        for s in(1,-1):
            ell((s*.122,1.625,-.005),(.016,.034,.022),'base',1,HD);ell((s*.046,1.642,.112),(.023,.019,.016),'base',0,HD,'#faf7f2');ell((s*.046,1.642,.1225),(.0135,.0165,.008),'base',0,HD,'#33261d')
            m.box((s*.047,1.677,.123),(.044,.010,.012),(0,s*.25,s*-.06),col=W,slot=4,ext=0,skin=[[HD,0,255,0]]*24,jit=0,bev=.003)
        m.loft([(x_,1.549+(x_/.03)**2*.009,.129-(x_/.03)**2*.007,.0062*(1-(abs(x_)/.033)**3)+.0005,.005,b((HD,1))) for x_ in(-.03,-.022,-.012,0,.012,.022,.03)],'#9c4f46',slot=0,ext=0,seg=6,ax='z',jit=0) if False else [m.beam((s_*.0,1.549,.1315),(s_*.026,1.5575,.1255),.008,.006,col='#9c4f46',layer=0,ext=0,bev=.002,skin=[[HD,0,255,0]]*24,jit=0) for s_ in(1,-1)]

    # Haare: Kopfschale, Bereiche ausserhalb der Frisur liegen im Kopf
    def hair(part,fn,n=12,seg=22,reg=4):
        if GROB[0]:n=6
        q=[]
        for i in range(n+1):
            t=-math.pi*.42+math.pi*.92*i/n;q.append((0,1.65+math.sin(t)*.142,0,math.cos(t)*.124,math.cos(t)*.133,b((HD,1))))
        def xf(G):
            c=np.array([0,1.65,0])
            for i in range(G.shape[0]):
                for j in range(G.shape[1]):
                    d=G[i,j]-c;l=np.linalg.norm(d);u=d/max(l,1e-9);g=fn(u[0],u[1],u[2],j*22/(G.shape[1]-1) if FEIN else j)
                    if FEIN and g>-.05:az=math.atan2(u[0],u[2]);g+=(.013*math.sin(az*21+u[1]*2.5)+.009*math.sin(az*34-u[1]*4+1))*min(1,(1-abs(u[1]))*4)
                    G[i,j]=c+d*(1+max(-.35,g))
            return G
        m.loft(q,W,slot=reg,ext=P[part],seg=seg,xf=xf,jit=0,vc=None,kr=1 if part!='messy' else 2,ks=4)
        if FEIN:
            i=len(m.C)-1;p=m.P[i]-np.array([0,1.65,0]);az=np.arctan2(p[:,0],p[:,2]);m.C[i][:,:3]=m.C[i][:,:3]*np.clip(.86+.13*np.sin(az*21+p[:,1]*17)+.10*np.sin(az*34-p[:,1]*28+1),.6,1.05)[:,None]
    sm=lambda a,b_,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b_-a))))
    face=lambda x,y,z,line=.42:sm(.0,.12,max(y-line-(0.0),-z*.9+.05-max(0,-y-.35)*1.5))   # 1 = Haar
    hair('short',lambda x,y,z,j:-.3+face(x,y,z)*.36)
    hair('messy',lambda x,y,z,j:-.3+face(x,y,z,.36)*(.42+.07*math.sin(j*4.1+y*9)))
    hair('long',lambda x,y,z,j:-.3+max(face(x,y,z,.42),sm(.55,.75,abs(x))*sm(.5,.1,z))*.41)
    hair('bun',lambda x,y,z,j:-.3+face(x,y,z,.4)*.36);ell((0,1.76,-.13),(.058,.055,.055),'bun',4,HD,seg=9)
    hair('braid',lambda x,y,z,j:-.3+face(x,y,z,.4)*.37)
    hair('fringe',lambda x,y,z,j:-.3+sm(.05,.2,-z*.6+.12-max(0,y-.25)*1.6-max(0,-y-.35))*.36)
    L([(0,1.72,-.09,.09,.05,b((HD,1))),(0,1.6,-.12,.118,.05,b((HD,1))),(0,1.46,-.12,.13,.045,b((HD,.6),(CH,.4))),(0,1.32,-.135,.11,.035,b((HD,.25),(CH,.75))),(0,1.27,-.13,.05,.01,b((HD,.2),(CH,.8)))],'long',4,seg=10)
    q=[]
    for i in range(9):q.append((0,1.62-i*.045,-.135-.012*math.sin(i),.03+.012*(i%2) if i<8 else .008,.028+.01*(i%2),b((HD,max(0,1-i*.12)),(CH,min(1,i*.12)))))
    L(q,'braid',4,seg=8)
    def bart(part,oben,dick,backe):
        PX,Y,PZ,ph,ys=m.kopfgitter;sel=[i for i in range(len(ys)) if 1.485<ys[i]<1.65][::2];n=len(sel);X=PX[sel][:,::2];Z=PZ[sel][:,::2];Yy=Y[sel][:,::2];pp=np.abs(ph[::2])[None];sg=X.shape[1]-1
        ob=oben+.055*np.clip((pp-.45)/1.1,0,1)*backe;mk=np.clip((ob-Yy)/.006,0,1)*np.clip((1.75-pp)/.12,0,1)
        lip=np.exp(-(np.abs(X)/.026)**4-((Yy-1.5555)/.0125)**4);mk=mk*(1-np.clip(lip*1.6,0,1))
        st=.0016*np.sin(X*420+Yy*90)+.0012*np.sin(X*260-Yy*200);o=np.where(mk>.02,dick*mk+st*min(1,dick*150),-.012)-.012*(1-mk)
        G=np.stack([X+np.sin(ph[::2])*o,Yy-np.clip((1.53-Yy)/.04,0,1)*mk*dick*1.2,Z+np.cos(ph[::2])*o],2)[:,::-1]
        m.loft([(0,float(ys[i]),0,.05,.05,b((HD,1))) for i in sel],W,slot=4,ext=P[part],seg=sg,ks=1,kr=1,jit=0,vc=None,xf=lambda _:G)
    def beard(part,lo,th):bart(part,1.585,{'stubble':.0016,'beard':.009,'longbeard':.011}[part],1) if FEIN else hair(part,lambda x,y,z,j:-.3+sm(.35,.55,z+abs(x)*.25)*sm(lo,lo-.12,y)*(1-sm(.0,.1,.24-math.hypot(x*1.0,(y+.62)*2.2))*0)*th)
    beard('beard',-.36,.46);beard('stubble',-.4,.335)
    beard('longbeard',-.36,.44);L([(0,1.56,.11,.08,.03,b((HD,1))),(0,1.48,.125,.082,.045,b((HD,1))),(0,1.38,.13,.058,.035,b((HD,1))),(0,1.29,.125,.012,.01,b((HD,1)))],'longbeard',4,seg=10)
    # Rumpf
    TM=[(0,.90,0,.15,.105,b((HIP,1))),(0,.97,0,.156,.112,b((HIP,1))),(0,1.05,0,.146,.105,b((HIP,.6),(CH,.4))),(0,1.14,.004,.158,.112,b((CH,.8),(HIP,.2))),(0,1.25,.006,.182,.126,b((CH,1))),(0,1.34,.002,.19,.122,b((CH,1))),(0,1.405,-.004,.165,.1,b((CH,1))),(0,1.44,-.004,.1,.075,b((CH,1))),(0,1.455,-.002,.064,.064,b((CH,1)))]
    TF=[(0,.90,0,.158,.115,b((HIP,1))),(0,.96,0,.162,.12,b((HIP,1))),(0,1.06,0,.124,.095,b((HIP,.6),(CH,.4))),(0,1.13,.002,.128,.098,b((CH,.8),(HIP,.2))),(0,1.23,.018,.15,.128,b((CH,1))),(0,1.30,.016,.158,.128,b((CH,1))),(0,1.38,-.002,.15,.095,b((CH,1))),(0,1.43,-.004,.09,.07,b((CH,1))),(0,1.45,-.002,.06,.06,b((CH,1)))]
    L(TM,'torsoM',2,seg=16,pw=.88);L(TF,'torsoF',2,seg=16,pw=.92)
    for s,U,F,Hd,T,S,O in((1,UL,FL,HL,TL,SL,OL),(-1,UR,FR,HR,TR,SR,OR)):
        arm=lambda e:[(s*.1,1.415,0,.03+e,.05+e,b((CH,1))),(s*.15,1.412,0,.052+e,.062+e,b((CH,.7),(U,.3))),(s*.188,1.385,0,.053+e,.06+e,b((U,.8),(CH,.2))),(s*.197,1.31,0,.049+e,.054+e,b((U,1))),(s*.2,1.21,0,.044+e,.047+e,b((U,1))),(s*.202,1.155,0,.041+e,.044+e,b((U,.75),(F,.25))),(s*.203,1.105,0,.041+e,.044+e,b((F,.75),(U,.25))),(s*.206,1.04,.002,.04+e,.042+e,b((F,1))),(s*.21,.93,.006,.03+e,.032+e,b((F,1))),(s*.211,.885,.008,.026+e,.03+e,b((F,.5),(Hd,.5)))]
        L(arm(0),'base',1,seg=10);L(arm(.011)[:5]+[(s*.201,1.18,0,.06,.062,b((U,1))),(s*.201,1.178,0,.045,.045,b((U,1)))],'base',2,seg=10)
        L(arm(.012)[3:]+[(s*.211,.875,.008,.028,.03,b((F,.5),(Hd,.5)))],'sleeve',2,seg=10)
        L([(s*.211,.89,.008,.024,.028,b((Hd,1))),(s*.212,.86,.012,.021,.036,b((Hd,1))),(s*.212,.825,.014,.0205,.041,b((Hd,1))),(s*.210,.797,.014,.017,.038,b((Hd,1))),(s*.209,.789,.014,.008,.026,b((Hd,1)))] if FEIN else [(s*.211,.89,.008,.024,.028,b((Hd,1))),(s*.212,.86,.012,.026,.04,b((Hd,1))),(s*.212,.82,.018,.026,.044,b((Hd,1))),(s*.207,.78,.024,.022,.036,b((Hd,1))),(s*.2,.755,.028,.01,.016,b((Hd,1)))],'base',1,seg=9);ell((s*.198,.835,.055),(.012,.032,.014),'base',1,Hd,seg=6,n=4)
        if FEIN:
            for k_ in range(4):   # Finger liegen vor der Hand und krümmen sich leicht
                z_=-.012+k_*.0165;l_=(.034,.043,.045,.036)[k_]
                m.loft([(s*.209,.795,z_,.0085,.0088,b((Hd,1))),(s*.206,.775,z_+.002,.0088,.009,b((Hd,1))),(s*.197,.758-l_*.35,z_+.004,.0082,.0084,b((Hd,1))),(s*.186,.752-l_*.62,z_+.006,.0074,.0076,b((Hd,1))),(s*.18,.75-l_*.75,z_+.007,.002,.002,b((Hd,1)))],W,slot=1,ext=0,seg=5,jit=0,vc=None)
        leg=lambda e:[(s*.075,.95,0,.075+e,.095+e,b((HIP,.8),(T,.2))),(s*.085,.89,0,.082+e,.095+e,b((HIP,.35),(T,.65))),(s*.09,.78,.004,.078+e,.086+e,b((T,1))),(s*.093,.63,.004,.063+e,.07+e,b((T,1))),(s*.094,.53,.004,.053+e,.058+e,b((T,.75),(S,.25))),(s*.095,.46,.002,.051+e,.056+e,b((S,.75),(T,.25))),(s*.096,.36,-.008,.052+e,.058+e,b((S,1))),(s*.096,.2,-.006,.038+e,.043+e,b((S,1))),(s*.096,.1,0,.032+e,.038+e,b((S,.6),(O,.4)))]
        L(leg(0),'base',1,seg=11);L(leg(.012)[:-1]+[(s*.096,.13,-.002,.05,.056,b((S,1))),(s*.096,.125,-.002,.036,.04,b((S,1)))],'trousers',3,seg=12)
        L([(s*.096,.05,-.075,.02,.03,b((O,1))),(s*.097,.052,-.055,.042,.05,b((O,1))),(s*.099,.056,.0,.045,.055,b((O,1))),(s*.102,.045,.08,.05,.044,b((O,1))),(s*.104,.032,.14,.044,.031,b((O,1))),(s*.104,.026,.172,.018,.014,b((O,1)))],'base',5,seg=10,ax='z')
        L([(s*.096,.08,0,.048,.058,b((O,.7),(S,.3))),(s*.096,.18,-.004,.05,.055,b((S,1))),(s*.096,.3,-.006,.064,.068,b((S,1))),(s*.096,.31,-.006,.05,.056,b((S,1)))],'boots',5,seg=11)
    sk=lambda t,l:b((HIP,1-t),(TL if l>0 else TR,t))
    def skirt(part,rows,reg):
        q=[(0,y,z,rx,rz,b((HIP,1))) for y,z,rx,rz,t in rows];sg=18;i0=len(m.B);m.loft(q,W,slot=reg,ext=P[part],seg=sg,jit=0,pw=.95,layer=STOFF.get(part,20),xf=falten(part) if FEIN else None,kr=3,ks=3 if FEIN else 1.6)
        sg=sg*3 if FEIN else 7 if GROB[0] else sg;nr=len(m.B[i0])//(sg+1);B=m.B[i0].reshape(nr,sg+1,4);PP=m.P[i0].reshape(nr,sg+1,3);yr=[-r_[0] for r_ in rows]
        for i in range(nr):
            y_=-PP[i,0,1];rx_=rows[i][2] if not FEIN else max(.01,np.abs(PP[i,:,0]).max());t_=rows[i][4] if not FEIN else float(np.interp(y_,yr,[r_[4] for r_ in rows]))
            for j in range(sg+1):
                x=PP[i,j,0]/max(.01,rx_);t=t_*min(1,abs(x)*1.8 if FEIN else abs(x)*1.6+.15);B[i,j]=[HIP,TL if x>0 else TR,round(255*(1-t)),255-round(255*(1-t))]
        m.B[i0]=B.reshape(-1,4)
    skirt('dress',[(1.05,0,.13,.1,0),(.96,0,.17,.128,0),(.8,0,.2,.16,.35),(.55,0,.235,.2,.5),(.3,0,.262,.235,.5),(.16,0,.275,.25,.5),(.155,0,.24,.22,.5)],3)
    skirt('tunic',[(1.03,0,.152,.112,0),(.95,0,.172,.13,.05),(.82,0,.192,.155,.45),(.68,0,.205,.17,.7),(.675,0,.18,.15,.7)],2)
    skirt('apron',[(1.06,.012,.136,.108,0),(.95,.014,.168,.13,0),(.8,.02,.195,.165,.35),(.5,.022,.225,.198,.5),(.495,.022,.15,.12,.5)],6)
    i=len(m.P)-1;m.P[i][:,2]=np.where(m.P[i][:,2]<.03,m.P[i][:,2]*.55,m.P[i][:,2])   # Schuerze nur vorn
    L([(0,1.0,0,.168,.124,b((HIP,1))),(0,1.045,0,.166,.122,b((HIP,.8),(CH,.2)))],'belt',5,seg=16,pw=.9);m.box((0,1.02,.122),(.05,.05,.02),col='#c9a24a',ext=P['belt'],skin=[[HIP,0,255,0]]*24,jit=0,bev=.006)
    # Umhang & Fell
    def cape(G):
        for i in range(G.shape[0]):
            for j in range(G.shape[1]):
                if G[i,j,2]>-.02:G[i,j,2]=-.02+(G[i,j,2]+.02)*(.75 if i<2 else .12);
        return G
    L([(0,1.45,-.01,.085,.09,b((CH,1))),(0,1.4,-.01,.2,.135,b((CH,1))),(0,1.25,-.03,.235,.15,b((CH,.7),(CAPE,.3))),(0,1.0,-.05,.25,.17,b((CAPE,.8),(CH,.2))),(0,.7,-.07,.27,.19,b((CAPE,1))),(0,.42,-.09,.29,.2,b((CAPE,1))),(0,.415,-.09,.25,.17,b((CAPE,1)))],'cloak',6,seg=16,xf=cape)
    L([(0,1.46,0,.075,.08,b((CH,1))),(0,1.45,0,.13,.115,b((CH,1))),(0,1.41,-.004,.2,.145,b((CH,1))),(0,1.36,-.004,.215,.145,b((CH,1))),(0,1.33,-.002,.185,.12,b((CH,1)))],'fur',0,seg=16,col='#c9b394',layer=11)
    # Huete
    L([(0,1.705,-.005,.27,.28,b((HD,1))),(0,1.725,-.005,.15,.158,b((HD,1))),(0,1.73,-.005,.132,.14,b((HD,1))),(0,1.82,-.005,.11,.118,b((HD,1))),(0,1.845,-.005,.05,.05,b((HD,1))),(0,1.85,-.005,.004,.004,b((HD,1)))],'strawhat',0,seg=16,col='#dcbc6e',layer=7,us=3);L([(0,1.728,-.005,.139,.147,b((HD,1))),(0,1.755,-.005,.133,.141,b((HD,1)))],'strawhat',5,seg=16)
    L([(0,1.685,-.01,.137,.145,b((HD,1))),(0,1.72,-.01,.14,.148,b((HD,1))),(0,1.79,-.015,.115,.12,b((HD,1))),(0,1.835,-.03,.05,.055,b((HD,1))),(0,1.84,-.035,.004,.004,b((HD,1)))],'cap',6,seg=14)
    L([(0,1.715,-.006,.132,.142,b((HD,1))),(0,1.765,-.006,.134,.144,b((HD,1)))],'crown',0,seg=16,col='#e8bc48')
    for k in range(8):a=k/8*6.283;m.box((math.cos(a)*.134,1.79,-.006+math.sin(a)*.143),(.022,.075,.034),(0,-a,0),col='#f0c85a',ext=P['crown'],skin=[[HD,0,255,0]]*24,jit=0,bev=.006);ell((math.cos(a)*.136,1.742,-.006+math.sin(a)*.146),(.013,.013,.013),'crown',0,HD,'#c23a3a' if k%2 else '#3f78b8',seg=6,n=3)
    hair('scarf',lambda x,y,z,j:-.3+face(x,y,z,.4)*.39,reg=6)
    def BM(p0,p1,w,h,ext=0,**k):
        if FEIN:p0=(p0[0],p0[1],p0[2]+.007);p1=(p1[0],p1[1],p1[2]+.007)
        i0=len(m.E);m.beam(p0,p1,w,h,**k)
        for i in range(i0,len(m.E)):m.E[i][:,3]=ext
    # Neuzeit: Kapuze, Jacke, Rock, Kappe, Helm, Warnweste, Zylinder, Schiebermütze, Dienstmütze
    L([(0,1.47,-.03,.085,.085,b((CH,.8),(HD,.2))),(0,1.44,-.05,.125,.1,b((CH,1))),(0,1.39,-.075,.12,.09,b((CH,1))),(0,1.33,-.1,.075,.05,b((CH,1))),(0,1.31,-.1,.02,.02,b((CH,1)))],'hood',2,seg=14)
    for s in(1,-1):BM((s*.035,1.42,.082),(s*.04,1.3,.138),.012,.012,col='#f2efe6',layer=0,ext=P['hood'],skin=[[CH,0,255,0]]*24,jit=0,bev=.003)
    L([(0,.86,0,.178,.13,b((HIP,1))),(0,.95,0,.174,.128,b((HIP,1))),(0,1.06,0,.158,.12,b((HIP,.5),(CH,.5))),(0,1.2,.008,.182,.142,b((CH,1))),(0,1.33,.004,.196,.134,b((CH,1))),(0,1.41,-.004,.172,.11,b((CH,1))),(0,1.45,-.004,.1,.085,b((CH,1)))],'jacket',6,seg=16,pw=.9)
    for s in(1,-1):BM((s*.02,1.04,.128),(s*.075,1.42,.1),.05,.016,col=W,slot=6,layer=0,ext=P['jacket'],skin=[[CH,0,255,0]]*24,jit=0,bev=.004)
    BM((0,1.22,.15),(0,1.425,.104),.075,.02,col='#f2efe6',layer=0,ext=P['jacket'],skin=[[CH,0,255,0]]*24,jit=0,bev=.003)
    skirt('skirt',[(1.05,0,.132,.102,0),(.96,0,.17,.126,0),(.84,0,.188,.15,.3),(.66,0,.205,.17,.6),(.655,0,.18,.15,.6)],3)
    L([(0,1.69,-.006,.135,.145,b((HD,1))),(0,1.74,-.006,.134,.144,b((HD,1))),(0,1.79,-.012,.105,.112,b((HD,1))),(0,1.822,-.014,.05,.055,b((HD,1))),(0,1.826,-.014,.004,.004,b((HD,1)))],'ballcap',6,seg=14);m.box((0,1.697,.175),(.16,.014,.13),(.12,0,0),col=W,slot=6,layer=0,ext=P['ballcap'],skin=[[HD,0,255,0]]*24,jit=0,bev=.006)
    L([(0,1.7,-.004,.168,.186,b((HD,1))),(0,1.712,-.004,.15,.162,b((HD,1))),(0,1.76,-.006,.148,.158,b((HD,1))),(0,1.82,-.008,.115,.125,b((HD,1))),(0,1.86,-.01,.055,.06,b((HD,1))),(0,1.865,-.01,.004,.004,b((HD,1)))],'hardhat',6,seg=16);m.box((0,1.845,-.01),(.045,.03,.2),col=W,slot=6,layer=0,ext=P['hardhat'],skin=[[HD,0,255,0]]*24,jit=0,bev=.01)
    L([(0,.93,0,.177,.131,b((HIP,1))),(0,1.06,0,.161,.122,b((HIP,.5),(CH,.5))),(0,1.2,.008,.185,.145,b((CH,1))),(0,1.33,.004,.199,.137,b((CH,1))),(0,1.41,-.004,.168,.108,b((CH,1)))],'hivis',0,seg=16,pw=.9,col='#f08a24')
    for y in(1.02,1.16):L([(0,y,.003,.181 if y>1.1 else .172,.14 if y>1.1 else .131,b((CH,.7),(HIP,.3))),(0,y+.035,.003,.185 if y>1.1 else .172,.144 if y>1.1 else .131,b((CH,.7),(HIP,.3)))],'hivis',0,seg=16,pw=.9,col='#f4f1c4')
    L([(0,1.72,-.004,.205,.215,b((HD,1))),(0,1.732,-.004,.13,.138,b((HD,1))),(0,1.74,-.004,.126,.134,b((HD,1))),(0,1.96,-.004,.132,.14,b((HD,1))),(0,1.965,-.004,.004,.004,b((HD,1)))],'tophat',0,seg=18,col='#26262b')
    L([(0,1.71,.0,.142,.158,b((HD,1))),(0,1.745,.012,.158,.182,b((HD,1))),(0,1.785,.0,.13,.145,b((HD,1))),(0,1.8,-.01,.004,.004,b((HD,1)))],'flatcap',5,seg=14);m.box((0,1.712,.165),(.17,.014,.08),(.1,0,0),col=W,slot=5,layer=0,ext=P['flatcap'],skin=[[HD,0,255,0]]*24,jit=0,bev=.005)
    L([(0,1.7,-.004,.136,.146,b((HD,1))),(0,1.75,-.004,.136,.146,b((HD,1))),(0,1.79,.0,.176,.186,b((HD,1))),(0,1.815,-.004,.12,.13,b((HD,1))),(0,1.82,-.004,.004,.004,b((HD,1)))],'polcap',0,seg=16,col='#1e2f55');m.box((0,1.703,.168),(.16,.014,.09),(.25,0,0),col='#15181c',layer=0,ext=P['polcap'],skin=[[HD,0,255,0]]*24,jit=0,bev=.004);m.box((0,1.755,.146),(.045,.045,.016),col='#e8c24a',layer=0,ext=P['polcap'],skin=[[HD,0,255,0]]*24,jit=0,bev=.005)
    # Wintersachen: langer Mantel, Strickschal, Pudelmütze, Fäustlinge, Pelzmütze
    skirt('mantel',[(.99,0,.186,.147,0),(.95,0,.2,.158,.05),(.82,0,.222,.182,.4),(.66,0,.245,.205,.52),(.53,0,.264,.226,.52),(.525,0,.23,.19,.52)],6)
    L([(0,.965,0,.19,.148,b((HIP,1))),(0,1.06,0,.188,.146,b((HIP,.5),(CH,.5))),(0,1.2,.008,.206,.166,b((CH,1))),(0,1.33,.004,.216,.156,b((CH,1))),(0,1.41,-.004,.192,.13,b((CH,1))),(0,1.455,-.004,.115,.1,b((CH,1))),(0,1.475,-.006,.1,.092,b((CH,1)))],'mantel',6,seg=18,pw=.92)
    BM((0,.97,.156),(0,1.40,.142),.03,.016,col='#d9d2c4',slot=6,layer=22,ext=P['mantel'],skin=[[CH,0,255,0]]*24,jit=0,bev=.004)
    for y,z in((1.02,.158),(1.13,.163),(1.24,.17),(1.35,.164)):m.rock((.045,y,z),(.014,.014,.009),sub=1,layer=0,col='#c9a24a',ext=P['mantel'],skin=(CH if y>1 else HIP),jit=0) if 0 else BM((.035,y,z),(.057,y,z),.022,.012,col='#c9a24a',layer=0,ext=P['mantel'],skin=[[CH if y>1 else HIP,0,255,0]]*24,jit=0,bev=.005)
    L([(0,1.395,.002,.10,.098,b((CH,1))),(0,1.405,.002,.128,.12,b((CH,1))),(0,1.44,.002,.134,.126,b((CH,1))),(0,1.475,.004,.116,.114,b((CH,.6),(HD,.4))),(0,1.49,.004,.09,.09,b((HD,1)))],'schal',7,seg=16)
    for x,l,dz in((.045,.26,.012),(.085,.19,.0)):BM((x,1.42,.118+dz),(x+.012,1.42-l,.165+dz),.062,.022,col=W,slot=7,layer=21,ext=P['schal'],skin=[[CH,0,255,0]]*24,jit=0,bev=.008)
    L([(0,1.665,-.006,.136,.146,b((HD,1))),(0,1.672,-.006,.147,.157,b((HD,1))),(0,1.715,-.006,.146,.156,b((HD,1))),(0,1.722,-.006,.136,.146,b((HD,1))),(0,1.79,-.01,.112,.12,b((HD,1))),(0,1.835,-.014,.06,.065,b((HD,1))),(0,1.85,-.014,.01,.01,b((HD,1)))],'pudel',7,seg=16)
    L([(0,1.835,-.014,.004,.004,b((HD,1))),(0,1.85,-.014,.036,.036,b((HD,1))),(0,1.878,-.014,.046,.046,b((HD,1))),(0,1.905,-.014,.034,.034,b((HD,1))),(0,1.918,-.014,.004,.004,b((HD,1)))],'pudel',0,seg=10,col='#efe9dc',layer=11)
    for s,Hd in((1,HL),(-1,HR)):
        L([(s*.21,.905,.008,.03,.032,b((Hd,1))),(s*.21,.9,.008,.043,.045,b((Hd,1))),(s*.212,.86,.012,.042,.05,b((Hd,1))),(s*.212,.80,.018,.042,.058,b((Hd,1))),(s*.212,.75,.02,.036,.05,b((Hd,1))),(s*.212,.715,.02,.02,.03,b((Hd,1))),(s*.212,.708,.02,.003,.003,b((Hd,1)))],'handschuh',7,seg=10)
        L([(s*.2,.86,.045,.016,.016,b((Hd,1))),(s*.195,.83,.062,.021,.021,b((Hd,1))),(s*.193,.79,.07,.018,.018,b((Hd,1))),(s*.193,.775,.07,.003,.003,b((Hd,1)))],'handschuh',7,seg=8)
    L([(0,1.60,-.02,.142,.13,b((HD,1))),(0,1.61,-.018,.156,.146,b((HD,1))),(0,1.70,-.006,.158,.168,b((HD,1))),(0,1.745,-.004,.16,.172,b((HD,1))),(0,1.752,-.006,.138,.148,b((HD,1))),(0,1.82,-.01,.115,.124,b((HD,1))),(0,1.85,-.01,.05,.055,b((HD,1))),(0,1.855,-.01,.004,.004,b((HD,1)))],'pelzhut',5,seg=18,layer=11,xf=lambda G:G+np.stack([0*G[:,:,0],np.where((G[:,:,2]>.05)&(G[:,:,1]<1.69),(1.70-G[:,:,1])*.95,0),0*G[:,:,0]],2))
    # Werkzeuge: Griff in der rechten Hand, Stiel zeigt nach vorn (+z)
    X=-.212;Y=.815;Z=.02
    def T(part,bone,fn):
        i0=len(m.P);fn()
        for i in range(i0,len(m.P)):m.B[i]=np.tile([bone,0,255,0],(len(m.P[i]),1));m.E[i][:,3]=P[part];m.E[i][:,2]=0
    st=lambda a,b_,r=.016,x=X,y=Y:m.cyl((x,y,Z+a),(x,y,Z+b_),r,seg=6,col='#8a6240',layer=1,cap=1,capcol='#a57c52')
    ME,MD='#aab0b8','#6a6f78'
    T('axe',HR,lambda:(st(-.18,.56),m.box((X,Y-.05,Z+.49),(.028,.17,.085),col=MD),m.box((X,Y-.15,Z+.49),(.014,.07,.15),col=ME,bev=.006)))
    T('pick',HR,lambda:(st(-.18,.58),m.beam((X,Y+.02,Z+.56),(X,Y-.24,Z+.47),.035,col=MD,layer=0),m.beam((X,Y-.02,Z+.56),(X,Y+.24,Z+.47),.035,col=MD,layer=0),m.box((X,Y,Z+.555),(.05,.09,.06),col=MD)))
    T('hammer',HR,lambda:(st(-.1,.3),m.box((X,Y-.01,Z+.3),(.055,.17,.07),col=MD)))
    T('spear',HR,lambda:(st(-.85,.95,.015),m.cyl((X,Y,Z+.93),(X,Y,Z+1.2),.045,.002,seg=6,col=ME,layer=0,cap=None),m.cyl((X,Y,Z+.86),(X,Y,Z+.95),.024,seg=6,col='#5a3f2a',layer=0,cap=None)))
    T('hoe',HR,lambda:(st(-.5,.85),m.box((X,Y-.08,Z+.83),(.14,.18,.02),(-.25,0,0),col=ME,bev=.006)))
    T('sword',HR,lambda:(st(-.08,.08,.017),m.box((X,Y,Z+.095),(.03,.19,.03),col='#c9a24a'),m.box((X,Y,Z+.46),(.012,.055,.72),col='#c9ced6',bev=.005),m.rock((X,Y,Z-.1),(.028,.028,.028),sub=1,layer=0,col='#c9a24a')))
    T('torch',HR,lambda:(m.cyl((X,Y,Z-.12),(X,Y+.05,Z+.34),.018,.024,6,col='#6b4a30'),m.rock((X,Y+.06,Z+.4),(.05,.05,.075),sub=1,layer=0,col='#ff9a40')))
    T('rod',HR,lambda:(st(-.25,.9,.014),m.cyl((X,Y,Z+.9),(X,Y+.08,Z+2.0),.012,.004,5,col='#a57c52',layer=0,cap=None)))
    T('shovel',HR,lambda:(st(-.55,.7),m.box((X,Y-.0,Z+.86),(.2,.025,.32),(.12,0,0),col=ME,bev=.012),m.box((X,Y+.0,Z-.56),(.16,.03,.035),col='#8f5f3a')))
    T('broom',HR,lambda:(st(-.7,.75),))
    xl=-X
    def bow():
        for s in(1,-1):
            p=[(xl,Y-.0,Z+s*.06),(xl,Y-.05,Z+s*.3),(xl,Y+.02,Z+s*.52),(xl,Y+.1,Z+s*.62)]
            for i in range(3):m.cyl(p[i],p[i+1],.017-.004*i,.014-.004*i,6,col='#7a5534',layer=1,cap=None)
        m.cyl((xl,Y+.1,Z-.62),(xl,Y+.1,Z+.62),.004,seg=4,col='#efe6d6',layer=0,cap=None);m.cyl((xl,Y,Z-.07),(xl,Y,Z+.07),.021,seg=7,col='#4a3324',layer=0,cap=None)
    T('bow',HL,bow)
    T('csaw',HR,lambda:(m.box((X,Y-.05,Z+.1),(.13,.17,.3),col='#e07a22',bev=.03),m.box((X,Y+.08,Z+.06),(.03,.03,.24),col='#26282b'),m.box((X,Y-.07,Z+.52),(.02,.085,.56),col='#c3c7ca',bev=.006),m.box((X,Y-.07,Z+.52),(.012,.105,.58),col='#3a3d40',bev=.004)))
    T('jack',HR,lambda:(m.cyl((X,Y,Z-.02),(X,Y,Z+.42),.055,seg=9,col='#e0b022',layer=0),m.cyl((X,Y,Z+.42),(X,Y,Z+.92),.02,.012,7,col='#9aa1a9',layer=0),m.box((X,Y,Z-.05),(.34,.04,.04),col='#26282b')))
    T('hose',HR,lambda:(m.cyl((X,Y,Z-.1),(X,Y,Z+.38),.035,.022,9,col='#c23a2c',layer=0),m.cyl((X,Y,Z+.38),(X,Y,Z+.46),.03,seg=9,col='#c9a24a',layer=0),m.cyl((X,Y,Z-.1),(X+.02,Y-.3,Z-.5),.032,seg=7,col='#d8cfa8',layer=0),m.cyl((X+.02,Y-.3,Z-.5),(X+.04,Y-.78,Z-1.2),.032,seg=7,col='#d8cfa8',layer=0)))
    T('flute',HR,lambda:m.cyl((X-.05,Y-.02,Z+.05),(X+.34,Y-.02,Z+.05),.014,seg=7,col='#a57c52',layer=1))
    T('phone',HR,lambda:(m.box((X,Y-.02,Z+.06),(.075,.014,.15),(-.5,0,0),col='#1c1e22',bev=.006),m.box((X,Y-.012,Z+.058),(.064,.012,.13),(-.5,0,0),col='#9fd0ff',bev=.002)))
    T('quiver',CH,lambda:(m.cyl((.12,1.0,-.16),(-.1,1.42,-.19),.05,.055,8,col='#7a5534',layer=0,cap=0,capcol='#3a2a1e'),[m.beam((-.1+k*.02,1.4,-.19+k*.012),(-.17+k*.025,1.55,-.2+k*.012),.022,.006,col='#efe6d6',layer=0,bev=.002) for k in(-1,0,1)]))
    T('shield',HL,lambda:(m.cyl((xl+.03,Y+.12,Z),(xl+.07,Y+.12,Z),.3,.27,14,col='#8a6240',layer=1,cap=1,capcol='#a34a3a'),m.rock((xl+.08,Y+.12,Z),(.05,.08,.08),sub=2,rough=0,flat=False,layer=0,col=MD)))
    T('bucket',HR,lambda:(m.loft([(X,.44,Z,.095,.095),(X,.66,Z,.13,.13),(X,.665,Z,.112,.112),(X,.625,Z,.11,.11),(X,.624,Z,.002,.002)],col='#94683f',layer=1,seg=10),m.cyl((X,.5,Z),(X,.53,Z),.109,.112,10,col=MD,layer=0,cap=None),m.cyl((X,.62,Z),(X,.628,Z),.11,seg=10,layer=0,cap=0,capcol='#4f9ab4',col='#4f9ab4'),m.beam((X-.12,.66,Z),(X,.81,Z),.014,col=MD,layer=0),m.beam((X+.12,.66,Z),(X,.81,Z),.014,col=MD,layer=0)))
    def bask():
        m.loft([(xl,.5,Z,.11,.11),(xl,.66,Z,.15,.15),(xl,.665,Z,.13,.13),(xl,.62,Z,.12,.12),(xl,.62,Z,.002,.002)],col='#b98d52',layer=7,seg=10,us=3);m.beam((xl-.14,.66,Z),(xl,.82,Z),.018,col='#94683f',layer=0);m.beam((xl+.14,.66,Z),(xl,.82,Z),.018,col='#94683f',layer=0)
        for i in range(8):a=i*2.4;q=.036*math.sqrt(i)*1.2;m.rock((xl+math.cos(a)*q,.655,Z+math.sin(a)*q),(.045,.04,.045),sub=1,layer=0,col=['#c23b30','#d9a53a','#7a9a3a'][i%3])
    T('basket',HL,bask)
    # Kriegsgeraet je Zeitalter
    T('club',HR,lambda:(m.cyl((X,Y,Z-.12),(X,Y,Z+.62),.02,.055,8,col='#6b4a30'),[m.cyl((X+math.cos(a)*.05,Y+math.sin(a)*.05,Z+.5),(X+math.cos(a)*.1,Y+math.sin(a)*.1,Z+.52),.016,.003,5,col='#cfc6b4',layer=0,cap=None) for a in(0,1.57,3.14,4.71)]))
    T('pike',HR,lambda:(st(-1.0,1.5,.017),m.cyl((X,Y,Z+1.48),(X,Y,Z+1.85),.05,.003,seg=6,col=ME,layer=0,cap=None),m.box((X,Y-.1,Z+1.4),(.015,.24,.2),col=ME,bev=.005)))
    T('xbow',HR,lambda:(m.box((X,Y,Z+.2),(.05,.06,.7),col='#7a5534',layer=1),m.beam((X-.36,Y,Z+.38),(X,Y+.01,Z+.52),.03,col='#4a4a4c',layer=0),m.beam((X+.36,Y,Z+.38),(X,Y+.01,Z+.52),.03,col='#4a4a4c',layer=0),m.beam((X-.36,Y+.02,Z+.38),(X+.36,Y+.02,Z+.38),.008,col='#efe6d6',layer=0)))
    T('musket',HR,lambda:(m.beam((X,Y-.03,Z-.42),(X,Y,Z+.1),.05,.1,col='#6e4b30'),m.cyl((X,Y+.02,Z-.05),(X,Y+.03,Z+1.05),.02,.018,7,col='#6a6f78',layer=0),m.box((X,Y-.01,Z+.35),(.045,.05,.75),col='#6e4b30',layer=1),m.cyl((X,Y+.03,Z+1.02),(X,Y+.02,Z+1.4),.012,.003,5,col=ME,layer=0,cap=None)))
    T('rifle',HR,lambda:(m.box((X,Y-.02,Z-.22),(.045,.1,.32),col='#3a4036'),m.box((X,Y,Z+.1),(.05,.09,.4),col='#2e3136'),m.cyl((X,Y+.015,Z+.28),(X,Y+.015,Z+.72),.014,seg=6,col='#24272b',layer=0),m.box((X,Y-.1,Z+.14),(.035,.17,.06),(.2,0,0),col='#24272b'),m.cyl((X,Y+.07,Z-.02),(X,Y+.07,Z+.2),.02,seg=7,col='#24272b',layer=0)))
    T('wflag',HR,lambda:(st(-.9,1.9,.018),m.box((X,Y-.42,Z+1.45),(.015,.8,.75),col='#ffffff',layer=7)))
    for i in range(len(m.P)):
        if m.E[i][0,3]==P['wflag'] and m.C[i][0,0]>240:m.E[i][:,2]=6
    L([(0,1.69,-.005,.2,.21,b((HD,1))),(0,1.7,-.005,.145,.153,b((HD,1))),(0,1.76,-.006,.13,.138,b((HD,1))),(0,1.82,-.006,.08,.085,b((HD,1))),(0,1.845,-.006,.01,.01,b((HD,1)))],'kettle',0,seg=16,col='#9aa1aa')
    L([(0,1.6,-.02,.142,.152,b((HD,1))),(0,1.68,-.01,.15,.162,b((HD,1))),(0,1.77,-.008,.128,.138,b((HD,1))),(0,1.83,-.008,.06,.065,b((HD,1))),(0,1.84,-.008,.005,.005,b((HD,1)))],'mhelm',0,seg=14,col='#5d6650')
    L([(0,.86,0,.185,.15,b((HIP,1))),(0,.97,0,.175,.13,b((HIP,1))),(0,1.06,0,.165,.122,b((HIP,.6),(CH,.4))),(0,1.14,.004,.178,.13,b((CH,.8),(HIP,.2))),(0,1.26,.006,.2,.142,b((CH,1))),(0,1.36,.002,.205,.136,b((CH,1))),(0,1.42,-.004,.17,.11,b((CH,1))),(0,1.45,-.004,.1,.08,b((CH,1)))],'mail',0,seg=16,col='#8d949d',layer=7,us=6)
    L([(0,1.04,0,.172,.13,b((HIP,.6),(CH,.4))),(0,1.14,.004,.186,.14,b((CH,.8),(HIP,.2))),(0,1.27,.006,.205,.152,b((CH,1))),(0,1.38,.002,.185,.135,b((CH,1))),(0,1.43,-.004,.13,.1,b((CH,1)))],'vest',0,seg=14,col='#5d6650',layer=7,us=3)
    # Traglasten
    T('clog',CH,lambda:m.cyl((-.23,1.53,-.72),(-.23,1.53,.72),.1,.095,9))
    T('cplank',CH,lambda:[m.box((-.2,1.47+i*.05,0),(.17,.04,1.7),col='#b98d5c',layer=1,jit=.1) for i in range(3)])
    T('cstone',CH,lambda:m.rock((0,1.14,.3),(.19,.16,.16),sub=2,col='#9b958b'))
    T('ccoal',CH,lambda:(m.loft([(0,.98,.28,.12,.1),(0,1.1,.29,.17,.14),(0,1.24,.28,.15,.12),(0,1.245,.28,.1,.08)],col='#7a6248',layer=7,seg=10),[m.rock((.06*math.cos(i*1.6),1.25,.28+.05*math.sin(i*1.6)),(.06,.05,.06),sub=1,col='#232327') for i in range(5)]))
    T('cmeat',CH,lambda:(m.loft([(-.22,1.5,-.32,.03,.03),(-.22,1.51,-.18,.11,.09),(-.22,1.51,.0,.12,.1),(-.22,1.5,.14,.05,.05)],col='#a8443a',seg=9,ax='z'),m.cyl((-.22,1.5,.1),(-.22,1.48,.32),.025,seg=6,col='#efe6d6',layer=0,cap=0,capcol='#efe6d6')))
    T('chide',CH,lambda:m.cyl((-.2,1.5,-.36),(-.2,1.5,.36),.085,seg=9,col='#9c6b42',layer=11,cap=11,capcol='#c49a6a'))
    T('csheaf',CH,lambda:m.loft([(0,1.02,.26,.12,.1),(0,1.2,.27,.07,.07),(.02,1.45,.3,.16,.12),(.03,1.62,.32,.04,.04)],col='#d9b657',layer=3,seg=9))
    T('csack',CH,lambda:m.loft([(0,.98,-.2,.1,.07),(0,1.08,-.24,.18,.13),(0,1.25,-.24,.19,.13),(0,1.4,-.2,.09,.07),(0,1.46,-.19,.06,.05),(0,1.52,-.19,.09,.07)],col='#c9b083',layer=7,seg=10,us=2))
    T('cbaby',CH,lambda:(m.loft([(-.16,1.16,.2,.03,.03),(-.1,1.17,.22,.075,.07),(.05,1.19,.22,.085,.08),(.13,1.21,.2,.06,.06)],col='#e9dcc4',layer=7,seg=9,xf=None),m.rock((.17,1.24,.2),(.07,.075,.07),sub=2,rough=0,flat=False,layer=0,col='#eebf9d')))
    m.fin(ao=.5,rays=14,ground=False);
    # AO nur sanft: wechselnde Teile sollen keine Flecken werfen
    c=m.r[3];part=m.r[4][:,3];y=m.r[0][:,1]
    c[:,3]=np.where(part==0,np.maximum(c[:,3],205),np.maximum(c[:,3],190))
    return m
def animal(name,**a):
    # b=Rumpflaenge h=Schulterhoehe w=Breite; Knochen: 0 Rumpf 1 Brust 2 Hals 3 Kopf 4/5 VL 6/7 VR 8/9 HL 10/11 HR 12 Schwanz
    h,L,w,dp=a['h'],a['L'],a['w'],a['dp'];nk,hd=a['neck'],a['head'];col=a['col'];bel=a.get('belly',col);lg=a.get('leg',col);ly=a.get('lay',11)
    zf,zb=L*.42,-L*.42;ny=h-dp*.2;nz=zf+w*.35;hx=(nz+nk[1],ny+nk[0]);ll=h-dp*.75
    m=M(name,skin=1,h=h,L=L,pivots=[[0,h,0],[0,h,.0],[0,ny,nz-.02],[0,hx[1],hx[0]],[w*.6,h-dp*.4,zf],[w*.6,ll*.5,zf],[-w*.6,h-dp*.4,zf],[-w*.6,ll*.5,zf],[w*.6,h-dp*.3,zb],[w*.6,ll*.52,zb],[-w*.6,h-dp*.3,zb],[-w*.6,ll*.52,zb],[0,h+dp*.1,-L*.52],[0,0,0],[0,0,0],[0,0,0]])
    if FEIN:
        import tiere;hl,hw,hh=hd;H=tiere.tier(m,name,a,h,L,w,dp,ny,nz,hx,ll,zf,zb)
    else:
        b=lambda *q:list(q);cy=h-dp*.35;F=a.get('fat',1)
        rs=[(0,cy+dp*.15,-L*.55,w*.25,dp*.2,b((0,1))),(0,cy+dp*.08,-L*.5,w*.78,dp*.45,b((0,1))),(0,cy+dp*.03,-L*.36,w,dp*.54,b((0,1))),(0,cy-.01*h,-L*.1,w*.98*F,dp*.52*F,b((0,.7),(1,.3))),(0,cy-.02*h,L*.15,w*1.0*F,dp*.56*F,b((1,.7),(0,.3))),(0,cy,L*.38,w*.95,dp*.58,b((1,1))),(0,cy+dp*.1,L*.5,w*.66,dp*.46,b((1,1))),(0,cy+dp*.16,L*.56,w*.25,dp*.2,b((1,1)))]
        m.loft(rs,col,layer=ly,seg=14,ax='z',us=1.5,jit=0);i=len(m.C)-1;yy=m.P[i][:,1];t=np.clip((cy-dp*.12-yy)/(dp*.25),0,1)[:,None];m.C[i][:,:3]=m.C[i][:,:3]*(1-t)+hexc(bel)*t
        n0=np.array([0,ny,nz-w*.5]);n1=np.array([0,hx[1],hx[0]]);R_=a.get('nr',(.62,.42))
        mm,l=look(n0,n1,(0,0,1));o=m.xf;m.xf=(mm,n0);m.loft([(0,-.1*l,0,w*R_[0]*1.1,dp*R_[0]*.62,b((1,.8),(2,.2))),(0,l*.3,0,w*R_[0]*.9,dp*R_[0]*.55,b((2,.8),(1,.2))),(0,l*.75,0,w*R_[1],dp*R_[1]*.55,b((2,1))),(0,l*1.08,0,w*R_[1]*.8,dp*R_[1]*.45,b((2,.4),(3,.6)))],a.get('ncol',col),layer=ly,seg=11,us=1.5,jit=0);m.xf=o
        hl,hw,hh=hd;H=n1
        m.loft([(0,H[1]+hh*.1,H[2]-hl*.32,hw*.3,hh*.3,b((3,1))),(0,H[1]+hh*.1,H[2]-hl*.2,hw*.85,hh*.8,b((3,1))),(0,H[1]+hh*.05,H[2]+hl*.08,hw,hh*.95,b((3,1))),(0,H[1]-hh*.18,H[2]+hl*.35,hw*.66,hh*.62,b((3,1))),(0,H[1]-hh*.38,H[2]+hl*.62,hw*.46,hh*.42,b((3,1))),(0,H[1]-hh*.42,H[2]+hl*.72,hw*.36,hh*.3,b((3,1))),(0,H[1]-hh*.42,H[2]+hl*.74,.002,.002,b((3,1)))],a.get('hcol',col),layer=ly,seg=12,ax='z',us=1.5,jit=0)
    def T(bone,fn):
        i0=len(m.P);fn()
        for i in range(i0,len(m.P)):m.B[i]=np.tile([bone,0,255,0],(len(m.P[i]),1))
    if not FEIN:
        T(3,lambda:m.rock((0,H[1]-hh*.34,H[2]+hl*.73),(hw*.28,hh*.2,hl*.05),sub=2,rough=0,flat=False,layer=0,col=a.get('nose','#2a2220'),nr=1))
        for s in(1,-1):
            T(3,lambda:m.rock((s*hw*.86,H[1]+hh*.22,H[2]+hl*.14),(hw*.16,hh*.17,hh*.16),sub=2,rough=0,flat=False,layer=0,col='#1d1614',nr=1))
            ew,eh,eo=a.get('ear',(.05,.14,.6));p0=np.array([s*hw*.65,H[1]+hh*.75,H[2]-hl*.12]);p1=p0+np.array([s*eh*eo,eh*(1-eo*.4),-eh*.2]);T(3,lambda:(lambda q,l_:(setattr(m,'xf',(q,p0)),m.loft([(0,0,0,ew*.6,ew*.3),(0,l_*.45,0,ew,ew*.32),(0,l_,0,.004,.004)],a.get('hcol',col),layer=ly,seg=7,jit=0),setattr(m,'xf',None)))(*look(p0,p1,(0,0,1))))
            for z,u,f,bk in((zf,4 if s>0 else 6,5 if s>0 else 7,0),(zb,8 if s>0 else 10,9 if s>0 else 11,1)):
                r=a['lr'];y0=h-dp*(.35 if not bk else .28);kn=ll*.5;x=s*w*.58;kz=.0 if not bk else -r*1.2
                m.loft([(x*.8,y0+dp*.12,z,r*1.3,r*2.0,b((u,1))),(x,y0-dp*.12,z,r*1.7,r*2.5 if bk else r*2.0,b((u,1))),(x,ll*.8,z,r*1.35,r*1.7,b((u,1))),(x,kn+.06*h,z+kz*.6,r*1.0,r*1.15,b((u,.7),(f,.3))),(x,kn-.04*h,z+kz,r*.9,r*1.0,b((f,.8),(u,.2))),(x,h*.12,z+kz*.4,r*.72,r*.78,b((f,1))),(x,h*.06,z+r*.3,r*.95,r*1.15,b((f,1))),(x,.005,z+r*.5,r*1.05,r*1.4,b((f,1))),(x,0,z+r*.5,.003,.003,b((f,1)))],lg,layer=ly,seg=8,jit=0,us=1.5);i=len(m.C)-1;mk=m.P[i][:,1]<h*.07;m.C[i][mk,:3]=hexc(a.get('hoof','#2e2622'))
        tl=a.get('tail');
        if tl:
            p0=np.array([0,h+dp*.02,-L*.53]);T(12,lambda:(lambda q,l_:(setattr(m,'xf',(q,p0)),m.loft([(0,-.02,0,tl[1]*.7,tl[1]*.7),(0,l_*.5,0,tl[1],tl[1]),(0,l_,0,.004,.004)],tl[2],layer=ly,seg=7,jit=0),setattr(m,'xf',None)))(*look(p0,p0+np.array([0,-tl[0]*tl[3],-tl[0]*(1-tl[3])]),(1,0,0))))
    if a.get('antler'):
        def ant():
            for s in(1,-1):
                q=[np.array([s*hw*.4,H[1]+hh*.8,H[2]-hl*.1])];
                for d in((.1,.18,-.08),(.12,.18,-.04),(.02,.2,.06),(-.06,.14,.08)):q.append(q[-1]+np.array([s*d[0],d[1],d[2]]))
                for i in range(4):m.cyl(q[i],q[i+1],.026-.005*i,.021-.005*i,6,col='#b59a72',layer=0,cap=None)
                for i,d in((1,(.02,.12,.18)),(2,(.08,.15,.12)),(3,(.1,.1,-.04)),(0,(.0,.06,.14))):m.cyl(q[i],q[i]+np.array([s*d[0],d[1],d[2]]),.017,.004,5,col='#cbb28a',layer=0,cap=None)
        T(3,ant)
    if a.get('hmane') and not FEIN:
        dy,dz=hx[1]-ny,hx[0]-nz;ln=math.hypot(dy,dz);ny_,nz_=dz/ln,-dy/ln
        def mane():
            for k in range(11):
                t=k/10;r=.27*(1-t)+.13*t;y=ny+dy*(t*1.12)+ny_*r;z=nz+dz*(t*1.12)+nz_*r
                m.beam((0,y-ny_*.06,z-nz_*.06),(R.uniform(-.05,.05),y+ny_*.09-.03,z+nz_*.09),.075,.16,col='#2a1c14',layer=11)
                if k%2==0:m.beam((.02,y,z),(.1,y-.2,z+.02),.03,.13,col='#2a1c14',layer=11)
        T(2,mane);T(3,lambda:m.beam((0,H[1]+hh*.95,H[2]-hl*.12),(0,H[1]+hh*.45,H[2]+hl*.2),.07,.04,col='#2a1c14',layer=11))
    if a.get('horn'):T(3,lambda:[(m.cyl((s*hw*.6,H[1]+hh*.8,H[2]-hl*.12),(s*hw*1.7,H[1]+hh*1.1,H[2]-hl*.05),.032,.024,7,col='#e3d8c0',layer=0,cap=None),m.cyl((s*hw*1.7,H[1]+hh*1.1,H[2]-hl*.05),(s*hw*2.0,H[1]+hh*1.75,H[2]+hl*.05),.024,.004,7,col='#e3d8c0',layer=0,cap=None)) for s in(1,-1)])
    if a.get('tusk'):T(3,lambda:[m.cyl((s*hw*.4,H[1]-hh*.55,H[2]+hl*.55),(s*hw*.62,H[1]-hh*.05,H[2]+hl*.66),.014,.003,5,col='#efe6d6',layer=0,cap=None) for s in(1,-1)])
    if a.get('mane') and not FEIN:T(1,lambda:[m.beam((0,h+dp*.02,-L*.2+i*L*.1),(0,h+dp*.02+.1,-L*.24+i*L*.1),.03,.09,col=a['mane'],layer=11) for i in range(7)])
    if a.get('comb'):T(3,lambda:(m.box((0,H[1]+hh*1.1,H[2]+hl*.05),(.012,hh*.7,hl*.45),col='#c8362c'),m.cyl((0,H[1]-hh*.1,H[2]+hl*.6),(0,H[1]-hh*.2,H[2]+hl*1.2),hw*.3,.003,6,col='#e2a63a',layer=0,cap=None)))
    m.fin(ao=.35,rays=12,ground=False);m.r[3][:,3]=np.maximum(m.r[3][:,3],150);print(name,m.n);return m
def fern():
    GROB[0]=True;st=R.getstate();h=human();R.setstate(st);GROB[0]=False;h.name='human_l';print('human_l',h.n,len(h.r[6]));return h
def allc():
    if FEIN and os.environ.get('NUR') and os.environ['NUR']!='human':
        N=os.environ['NUR'].split(',');global animal;an=animal;animal=lambda n,**k:an(n,**k) if n in N else None;return [q for q in tierliste() if q]
    if FEIN and os.environ.get('NUR')=='human':return [human()]
    h=human();print('human',h.n)
    return [h]+([] if FEIN else [fern()])+tierliste()
def tierliste():
    return [
     animal('deer',h=1.12,L=1.25,w=.2,dp=.46,neck=(.42,.2),head=(.34,.085,.1),lr=.034,col='#a5713f',belly='#d8bb8f',tail=(.16,.04,'#e9dcc4',.6),antler=1,ear=(.045,.17,.75)),
     animal('boar',h=.78,L=1.15,w=.23,dp=.52,neck=(-.04,.14),head=(.5,.12,.15),lr=.042,col='#5b4638',belly='#4a382d',tail=(.22,.015,'#4a382d',.8),tusk=1,ear=(.045,.11,.4),nr=(.85,.62),mane='#3a2b22',nose='#8a6a5c'),
     animal('rabbit',h=.24,L=.34,w=.085,dp=.17,neck=(.06,.03),head=(.13,.05,.055),lr=.016,col='#9a8064',belly='#d9ccb4',tail=(.06,.03,'#f2ebdc',.2),ear=(.022,.15,.15),nr=(.7,.55),nose='#c98a80'),
     animal('wolf',h=.8,L=1.05,w=.15,dp=.36,neck=(.2,.17),head=(.36,.085,.1),lr=.034,col='#75726e',belly='#b9b2a6',tail=(.5,.06,'#66625e',.65),ear=(.04,.12,.15),nr=(.95,.7)),
     animal('sheep',h=.8,L=.8,w=.28,dp=.56,neck=(.14,.12),head=(.3,.075,.095),lr=.034,col='#ece5d6',belly='#ddd3c0',leg='#4c4038',hcol='#51453d',ncol='#e6decd',tail=(.16,.05,'#ece5d6',.8),ear=(.035,.12,.95),nr=(.75,.6),fat=1.16,nose='#2a2220'),
     animal('horse',h=1.5,L=1.55,w=.3,dp=.7,neck=(.56,.42),head=(.56,.11,.145),lr=.05,col='#8a6248',belly='#7a553e',leg='#4a3122',tail=(.8,.085,'#2a1c14',.93),ear=(.035,.12,.15),nr=(.84,.55),nose='#3a2a22',hmane=1),
     animal('cow',h=1.25,L=1.6,w=.33,dp=.72,neck=(.06,.26),head=(.46,.13,.16),lr=.055,col='#6e4a33',belly='#8a6548',tail=(.7,.022,'#4a3224',.92),ear=(.05,.17,.95),nr=(.75,.55),nose='#c9a08e',horn=1),
     animal('fox',h=.4,L=.6,w=.085,dp=.2,neck=(.12,.1),head=(.24,.055,.06),lr=.019,col='#c4622d',belly='#efe2cf',leg='#3a2a22',tail=(.42,.065,'#d2743a',.35),ear=(.03,.09,.2),nr=(.85,.65),nose='#1d1614')]
