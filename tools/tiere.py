# Tiere für die hohen Grafikstufen: Körper als weich verschmolzene Muskelformen (Abstandsfeld), daraus ein Netz mit denselben Knochen wie die einfachen Tiere
from lib import *
from skimage.measure import marching_cubes
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell(p,c,r):
    r=np.array(r,float);q=(p-np.array(c,float));k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-9)
def cone(p,a,b_,r0,r1,sx=1.):
    # Kegelstumpf mit runden Enden, in x um sx gestaucht
    s=np.array([1/sx,1,1]);p=p*s;a=np.array(a,float)*s;b_=np.array(b_,float)*s;d=b_-a;t=np.clip(((p-a)@d)/(d@d),0,1);return (np.linalg.norm(p-a-t[...,None]*d,axis=-1)-(r0+(r1-r0)*t))*min(1,sx**.5)
def nz(p,f):
    x,y,z=p[...,0]*f,p[...,1]*f,p[...,2]*f;return (np.sin(x+1.3*np.sin(y*.9))*np.sin(y*1.1+np.sin(z*1.2))*np.sin(z+1.1*np.sin(x*.8)))
def sm(a,b_,x):t=np.clip((x-a)/(b_-a),0,1);return t*t*(3-2*t)
FORM={ # Kopfneigung, Schnauze (Anfang,Ende), Fettnacken, Zielflächen, Wolle
 'horse':dict(nick=.44,sk=.66,mz=(.74,.54),fl=11000,hals=1.0,wid=.10),'cow':dict(nick=.36,sk=.76,mz=(.78,.64),fl=11000,hals=1.0,wid=.05,wamme=1),
 'deer':dict(nick=.30,mz=(.62,.36),fl=9000,hals=.8,wid=.04),'sheep':dict(nick=.38,mz=(.74,.50),fl=10000,hals=1.0,wid=.02,wolle=1),
 'boar':dict(nick=.24,mz=(.72,.36),fl=9000,hals=1.2,wid=.12),'wolf':dict(nick=.10,mz=(.46,.30),fl=9000,hals=1.15,wid=.05,hund=1),
 'fox':dict(nick=.10,mz=(.42,.22),fl=8000,hals=1.1,wid=.03,hund=1),'rabbit':dict(nick=.16,mz=(.76,.56),fl=6000,hals=1.0,wid=.02,hase=1)}
def tier(m,name,a,h,L,w,dp,ny,nz_,hx,ll,zf,zb):
    f=FORM[name];col=hexc(a['col']);bel=hexc(a.get('belly',a['col']));lg=hexc(a.get('leg',a['col']));hc=hexc(a.get('hcol',a['col']));hl,hw,hh=a['head'];F=a.get('fat',1);r=a['lr'];R_=a.get('nr',(.62,.42));X=np.array
    H=X([0,hx[1],hx[0]],float);Mz=H+X([0,-hl*f['nick'],hl*.70]);N0=X([0,ny-dp*.10,nz_-w*.55]);N1=H+X([0,0,-hl*.10]);sx=w/(dp*.55);hs=hw/hh;woll=f.get('wolle');hund=f.get('hund')
    def torso(p):
        d=ell(p,(0,h-dp*.44,L*.20),(w*.90*F,dp*.52*F,L*.33));d=smin(d,ell(p,(0,h-dp*.40,-L*.10),(w*.90*F,dp*(.47 if not hund else .37)*F,L*.32)),dp*.14)
        d=smin(d,ell(p,(0,h-dp*.25,-L*.36),(w*.80,dp*.36,L*.19)),dp*.14);d=smin(d,ell(p,(0,h-dp*.12+f['wid']*dp*.6,L*.27),(w*.34,dp*.20,L*.20)),dp*.12)
        d=smin(d,ell(p,(0,h-dp*.50,L*.45),(w*.58,dp*.33,L*.11)),dp*.12);q=p.copy();q[...,0]=np.abs(q[...,0])
        d=smin(d,ell(q,(w*.56,h-dp*.42,zf),(w*.36,dp*.42,L*.105)),dp*.05);d=smin(d,ell(q,(w*.52,h-dp*.42,zb-L*.01),(w*.42,dp*.42,L*.15)),dp*.06)
        # Rippenbogen, Flanke, Rückenlinie
        if not woll:d=d+dp*.012*np.exp(-((p[...,2]+L*.27)/(L*.05))**2)*np.exp(-((p[...,1]-(h-dp*.62))/(dp*.2))**2)
        if woll:d=d-.018-.017*nz(p,30)-.007*nz(p+3,63)
        return d
    def hals(p):
        d=cone(p,N0,N1,dp*R_[0]*.56*f['hals'],max(hh*.85,dp*R_[1]*.50),min(.85,max(.5,sx*.8)))
        if f.get('wamme'):d=smin(d,ell(p,(0,(N0[1]+H[1])/2-dp*.36,(N0[2]+H[2])/2-.02),(w*.16,dp*.24,L*.12)),dp*.12)
        if name=='horse':d=smin(d,cone(p,N0+X([0,dp*.27,.0]),N1+X([0,hh*.55,-.05]),.055,.045,.7),.07)
        if woll:d=d-.014-.013*nz(p,32)
        if hund:d=d-dp*.035*(1+nz(p,60/h*.8))
        return d
    def kopf(p):
        q=p.copy();q[...,0]=np.abs(q[...,0])
        d=ell(p,H+X([0,hh*.18,-hl*.03]),(hw*.92,hh*f.get('sk',.80),hl*.25));k=hh*.35
        d=smin(d,cone(p,H+X([0,-hh*.02,hl*.08]),Mz,hh*f['mz'][0],hh*f['mz'][1],hs*(.86 if name!='cow' else .95)),k)
        d=smin(d,ell(q,H+X([hw*.38,-hh*.34,hl*.05]),(hw*.50,hh*.62,hl*.18)),k*.8)
        d=smin(d,ell(p,Mz+X([0,-hh*.02,hl*.005]),(hw*(.60 if name=='cow' else .50 if name=='horse' else .42),hh*(f['mz'][1]+(-.02 if name=='horse' else .05)),hl*.085)),k*.4)
        d=smin(d,ell(q,H+X([hw*.62,hh*.36,hl*.10]),(hw*.30,hh*.26,hl*.12)),k*.35)
        return d
    def beine(p):
        q=p.copy();sd=np.sign(q[...,0]);q[...,0]=np.abs(q[...,0]);x=w*.58;kn=ll*.50;o=[]
        huf=name not in('wolf','fox','rabbit');fe=h*.115
        for z,hi in((zf,0),(zb,1)):
            if hi:st=X([x*1.0,ll*.98,z+h*.045]);hk=X([x*.95,ll*.56,z-r*2.1]);fz=z-r*.9;d=cone(q,(x*.9,h-dp*.5,z),st,r*3.0,r*2.35);d=smin(d,cone(q,st,hk,r*2.05,r*1.08),r*1.3);d=smin(d,ell(q,hk+X([0,r*.1,-r*.25]),(r*.85,r*1.25,r*1.15)),r*.5)
            else:st=X([x*1.0,h-dp*.78,z-r*.5]);hk=X([x*.96,kn,z+r*.12]);fz=z+r*.05;d=cone(q,(x*.9,h-dp*.5,z),st,r*2.7,r*2.0);d=smin(d,cone(q,st,hk,r*1.75,r*1.02),r*1.2);d=smin(d,ell(q,hk+X([0,0,r*.12]),(r*1.05,r*1.35,r*1.05)),r*.4)
            fp=X([x*.95,fe,fz]);d=smin(d,cone(q,hk,fp,r*.86,r*.70),r*.5);d=smin(d,ell(q,fp,(r*.92,r*.98,r*1.05)),r*.45)
            if huf:c=X([x*.95,h*.045,fz+r*.75]);d=smin(d,cone(q,fp,c,r*.70,r*.86),r*.4);d2=cone(q,c+X([0,.0,0]),X([x*.95,r*.35,fz+r*1.05]),r*.95,r*1.28);d=np.minimum(d,np.maximum(d2,-q[...,1]+.001))
            else:c=X([x*.95,r*.75,fz+r*1.4]);d=smin(d,cone(q,fp,c,r*.85,r*.95),r*.5);d=smin(d,ell(q,c+X([0,-r*.05,r*.7]),(r*1.15,r*.72,r*1.35)),r*.4)
            if f.get('hase') and hi:d=smin(d,cone(q,(x*.95,r*.8,z-r*2.2),(x*.95,r*.8,z+r*4.),r*.95,r*.9),r*.6);d=smin(d,ell(q,(x*.95,h*.42,z+L*.04),(w*.45,h*.32,L*.18)),r*1.2)
            o.append(d)
        return o,sd
    def ganz(p):
        t=torso(p);n=hals(p);k=kopf(p);b_,_=beine(p);d=smin(t,n,dp*.16);d=smin(d,k,hh*.42)
        for q in b_:d=smin(d,q,r*1.1)
        return d
    # Achsen mit engerem Raster an Kopf und Beinen
    v=h/62.
    def achse(a0,a1,dicht):
        q=[a0]
        while q[-1]<a1:q.append(q[-1]+v*(dicht(q[-1])))
        return np.array(q)
    zk0,zk1=H[2]-hl*.4,Mz[2]+hl*.2;yk0,yk1=Mz[1]-hh,H[1]+hh*1.2;fk=min(1,max(.35,hh/v/9.5))
    ax=achse(-w*F*1.25-v,w*F*1.25+v,lambda x:max(.42,fk) if abs(x)<hw*1.2 else .62)
    ay=achse(-v*1.5,max(h,H[1]+hh)+dp*.35+2*v,lambda y:fk if yk0<y<yk1 else (.72 if y<h*.16 else 1.))
    az=achse(-L*.62-2*v,max(Mz[2],L*.6)+hl*.25+2*v,lambda z:fk if zk0<z<zk1 else (.7 if abs(z-zf)<r*3.5 or abs(z-zb)<r*4 else 1.))
    G=np.stack(np.meshgrid(ax,ay,az,indexing='ij'),-1);D=ganz(G);V,Fc,_,_=marching_cubes(D,0.)
    P=np.stack([np.interp(V[:,0],np.arange(len(ax)),ax),np.interp(V[:,1],np.arange(len(ay)),ay),np.interp(V[:,2],np.arange(len(az)),az)],1)
    # Netz ausdünnen
    me=bpy.data.meshes.new('t');me.from_pydata([tuple(q) for q in P],[],[tuple(map(int,q)) for q in Fc]);me.update();ob=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(ob)
    md=ob.modifiers.new('d','DECIMATE');md.ratio=min(1,f['fl']/len(Fc));dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg).to_mesh();e.calc_loop_triangles();P=np.array([q.co[:] for q in e.vertices]);Fc=np.array([t.vertices[:] for t in e.loop_triangles]);bpy.data.objects.remove(ob)
    ep=v*.45;g=np.stack([ganz(P+X(q)*ep)-ganz(P-X(q)*ep) for q in((1,0,0),(0,1,0),(0,0,1))],1);N=g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9);P=P-N*ganz(P)[:,None]*.9;P[:,1]=np.maximum(P[:,1],0)
    a_=P[Fc];fn=np.cross(a_[:,1]-a_[:,0],a_[:,2]-a_[:,0]);
    if (fn*N[Fc[:,0]]).sum()<0:Fc=Fc[:,::-1]
    # Knochengewichte
    n=len(P);W=np.zeros((n,13));t=torso(P);nk=np.minimum(hals(P),kopf(P));bs,sd=beine(P);ch=sm(-L*.14,L*.26,P[:,2]);sN=((P-N0)@(H-N0))/((H-N0)@(H-N0));wn=sm(-dp*.10,dp*.10,t-nk)*sm(-.10,.30,sN)+sm(.28,.5,sN)*(nk<t);wn=np.clip(wn,0,1);wh=sm(.80,1.06,sN)*wn
    W[:,3]=wh;W[:,2]=wn-wh;rest=1-wn
    lb=np.zeros(n)
    for j,hi in((0,0),(1,1)):
        wl=sm(-r*1.6,r*1.2,t-bs[j])*sm(h-dp*.28,h-dp*.80,P[:,1]);wl=np.maximum(wl,(P[:,1]<ll*.8)*(bs[j]<bs[1-j]))*rest*(bs[j]<=bs[1-j]);lo=sm(ll*.5+h*.045,ll*.5-h*.045,P[:,1]);lb+=wl
        for sg,(u,l_) in((1,((4,5),(8,9))[hi]),(-1,((6,7),(10,11))[hi])):q=wl*((P[:,0]>0) if sg>0 else (P[:,0]<=0));W[:,u]+=q*(1-lo);W[:,l_]+=q*lo
    rest=np.clip(rest-lb,0,1);W[:,1]+=rest*ch;W[:,0]+=rest*(1-ch)
    o=np.argsort(-W,axis=1)[:,:2];w1=np.take_along_axis(W,o,1);w1=w1/np.maximum(w1.sum(1,keepdims=True),1e-9);q=np.round(w1[:,0]*255).astype(int);SK=np.stack([o[:,0],o[:,1],q,255-q],1)
    # Farben: Bauch heller, Beine, Kopf, Maul, Fellzeichnung
    C=np.tile(col,(n,1));cy=h-dp*.35;bt=np.clip((cy-dp*.16-P[:,1])/(dp*.30),0,1)*sm(.25,-.35,N[:,1])*(1-wn);C=C*(1-bt[:,None])+bel*bt[:,None]
    lt=(sm(h-dp*.72,ll*.45,P[:,1]) if name!='sheep' else (np.minimum(*bs)<t)*sm(h-dp*.70,h-dp*.86,P[:,1]))*np.clip(lb*1.5,0,1);C=C*(1-lt[:,None])+lg*lt[:,None]
    kd=wh if not woll else sm(.88,.98,sN)*(kopf(P)<hals(P)+.012);C=C*(1-kd[:,None])+hc*kd[:,None]
    if name in('fox','wolf'):q=wn*sm(.1,-.5,N[:,1]+.0)*1.;C=C*(1-q[:,None])+bel*q[:,None]
    if name=='deer':
        q=np.exp(-((P[:,2]+L*.52)/(L*.07))**2)*sm(h-dp*.7,h-dp*.4,P[:,1]);C=C*(1-q[:,None])+hexc('#efe6d4')*q[:,None]
    mu=sm(hl*.24,hl*.08,np.linalg.norm(P-Mz-X([0,0,hl*.05]),axis=1))
    mc=dict(horse=C*.45,cow=hexc('#d9b8a4'),deer=C*.55,sheep=C*.8,boar=hexc('#a07c6c'),wolf=hexc('#b9b2a6'),fox=hexc('#efe2cf'),rabbit=C*1.08)[name];C=C*(1-mu[:,None]*.85)+mc*mu[:,None]*.85
    C*=(1+.055*nz(P,22/h)+.035*nz(P+5,61/h))[:,None]
    U_=np.stack([P[:,2]*1.5+P[:,0]*.35,P[:,1]*1.5+P[:,0]*1.1],1);m.add(P,N,U_,Fc,'#ffffff',a.get('lay',11),0,0,skin=SK,jit=0);C=np.clip(C,0,255)
    if name in('horse','cow'):C[:,0]=np.where((C[:,0]<=64)&(lt<.5)&(mu<.3),66,C[:,0])
    hb=(P[:,1]<h*.05)&(lb>.5)
    if name not in('wolf','fox','rabbit'):C[hb]=hexc(a.get('hoof','#2e2622'))
    m.C[-1][:,:3]=C
    def T(bone,fn):
        i0=len(m.P);fn()
        for i in range(i0,len(m.P)):m.B[i]=np.tile([bone,0,255,0],(len(m.P[i]),1))
    def seite(y,z,s):
        x=np.linspace(0,hw*2.2,140);d=kopf(np.stack([x*s,x*0+y,x*0+z],1));i=np.where(d<0)[0];return s*(x[i[-1]] if len(i) else 0)
    b=lambda *q:list(q)
    def ball(c,rr,c_,k=9,nn=6):m.loft([(c[0],c[1]+math.sin(t)*rr[1],c[2],max(.0004,math.cos(t)*rr[0]),max(.0004,math.cos(t)*rr[2])) for t in np.linspace(-math.pi/2,math.pi/2,nn+1)],c_,layer=0,seg=k,ks=1,kr=1,jit=0)
    for s in(1,-1):
        ey,ez=H[1]+hh*.26,H[2]+hl*(.13 if not hund else .15);ex=seite(ey,ez,s);er=hh*(.155 if name not in('rabbit','deer') else .20)
        def auge():
            c=(ex-s*er*.45,ey,ez);ball(c,(er,er,er*1.12),'#17100c' if not hund else '#a8762a',12,8)
            if hund:ball((c[0]+s*er*.55,ey,ez+er*.2),(er*.55,er*.55,er*.55),'#0c0806')
            ball((c[0]+s*er*.86,ey+er*.36,ez+er*.28),(er*.16,er*.16,er*.16),'#ffffff',5,4)
            for t0,t1,k_ in((0,8,1.),(8,15,.7)):   # Lidrand
                P0=[(c[0]+s*er*.62,ey+math.sin(j/15*6.283)*er*.93,ez+math.cos(j/15*6.283)*er*1.12) for j in range(t0,t1+1)]
                for q0,q1 in zip(P0,P0[1:]):m.cyl(q0,q1,er*.20*k_,seg=5,col=[float(z) for z in hc*.62],layer=0,cap=None)
        T(3,auge)
        # Nüstern
        ny0,nz0=Mz[1]+hh*.10,Mz[2]+hl*.055
        if name!='boar':T(3,lambda:ball((s*hw*(.30 if name in('horse','cow') else .15),ny0,nz0+hl*(.012 if name in('horse','cow') else .025)),(hw*.11,hh*.085,hl*.028),'#1a1210',8,5))
        # Ohrmuschel: Blatt mit heller Innenseite
        ew,eh,eo=a.get('ear',(.05,.14,.6));k_=1.3 if name=='horse' else 1.1;ew*=k_;eh*=k_;p0=X([s*hw*.55,H[1]+hh*.70,H[2]-hl*.10]);p1=p0+X([s*eh*eo,eh*(1-eo*.4),-eh*.2])
        def ohr():
            q,l_=look(p0,p1,(0,0,1));
            for f_,c_,o_ in((1.,hc,0.),(.72,hexc('#c79a86') if name!='sheep' else hc*1.5,.30)):
                m.xf=(q,p0);m.loft([(0,l_*t,ew*.30*o_*math.sin(t*3),max(.002,ew*f_*(.62+.55*math.sin(min(1,t*1.25)*2.2))*(1-t**4)),max(.0015,ew*(.26 if o_==0 else .10)*(1-t**3))) for t in np.linspace(0,1,8)],[float(z) for z in np.clip(c_,0,255)],layer=a.get('lay',11) if o_==0 else 0,seg=11,ks=1,kr=1,jit=0);m.xf=None
        T(3,ohr)
    if name=='boar':T(3,lambda:(ball(Mz+X([0,0,hl*.09]),(hw*.42,hh*.36,hl*.022),'#a87f70',12,6),[ball(Mz+X([s*hw*.16,0,hl*.111]),(hw*.08,hh*.10,hl*.01),'#2a1814',7,4) for s in(1,-1)]))
    if hund or name in('deer','rabbit'):T(3,lambda:ball(Mz+X([0,hh*.10,hl*.085]),(hw*.24,hh*.15,hl*.035),a.get('nose','#1c1614'),10,6))
    # Maulspalte
    def maul():
        for s in(1,-1):
            q=[]
            for t in np.linspace(0,1,9):
                z=Mz[2]+hl*.075-t*hl*.30;y=Mz[1]-hh*.13+t*hl*.30*f['nick']*.95;x=seite(y,z,s);q.append(X([x*.995,y,z]))
            for q0,q1 in zip(q,q[1:]):m.cyl(q0,q1,hh*.017,seg=4,col='#1c1210',layer=0,cap=None)
    T(3,maul)
    # Schweif
    tl=a['tail'];p0=X([0,h-dp*.10,0]);zq=np.linspace(-L*.8,-L*.2,300);p0[2]=zq[np.where(torso(np.stack([zq*0,zq*0+p0[1],zq],1))<0)[0][0]]+(.03*h if name!='horse' else .015);dr=X([0,-tl[0]*tl[3],-tl[0]*(1-tl[3])])
    def schweif():
        if name in('horse','cow'):
            q=[p0+X([0,0,.02])];L_=tl[0]
            if name=='cow':
                c=[p0+X([0,-L_*t,-.05*math.sin(t*3)]) for t in np.linspace(0,.8,8)]
                for q0,q1 in zip(c,c[1:]):m.cyl(q0,q1,.021,.018,seg=7,col=[float(z) for z in col],layer=11,cap=None)
            n_=26 if name=='horse' else 12
            for i in range(n_):
                a2=R2.uniform(0,6.28);sp=R2.uniform(.2,1)*tl[1]*(1 if name=='horse' else 1.4);st=0 if name=='horse' else .74;ln=L_*R2.uniform(.85,1.08);c=hexc(tl[2])*R2.uniform(.75,1.35);B_=p0 if st==0 else p0+X([0,-L_*.74,-.05*math.sin(2.2)])
                m.loft([(B_[0]+math.cos(a2)*sp*math.sin(min(1,t*1.3)*2.0),B_[1]+.02-(ln*(1-st))*t,B_[2]-.10*math.sin(t*2.6)*(st==0)+math.sin(a2)*sp*.8*math.sin(min(1,t*1.3)*2.0),.014*(1-t**3)+.002,.018*(1-t**3)+.002) for t in np.linspace(0,1,8)],[float(z) for z in np.clip(c,0,255)],layer=11,seg=5,ks=1,kr=1,jit=0)
        else:
            q,l_=look(p0,p0+dr,(1,0,0));bu=tl[1];m.xf=(q,p0-dr*.06)
            pr=[(t,bu*(.45+.85*math.sin(min(1,t*1.02)**1.2*2.6))*(1-t**7)) for t in np.linspace(0,1,14)] if hund else [(t,bu*(.75+.4*math.sin(t*3))*(1-t**5)) for t in np.linspace(0,1,8)]
            i0=len(m.C);m.loft([(0,l_*1.05*t,0,max(.003,x),max(.003,x)) for t,x in pr],tl[2],layer=a.get('lay',11),seg=14,ks=1,kr=1,us=1.5,jit=0,xf=lambda G:G*(1+0*G));m.xf=None
            if hund:
                y=np.repeat(np.linspace(0,1,14),15);c=m.C[i0];q_=sm(.74,.9,y)[:,None];e_=hexc('#f3e8d6' if name=='fox' else '#2e2b29');c[:,:3]=c[:,:3]*(1-q_)+e_*q_
    T(12,schweif)
    if a.get('hmane'):
        A0=N0+X([0,dp*.33,.04]);A1=H+X([0,hh*.95,-hl*.12]);up=X([0,(A1-A0)[2],-(A1-A0)[1]]);up/=np.linalg.norm(up)
        def strähne(P0,D_,ln,c,s,wd=.02):
            q=[]
            for t in np.linspace(0,1,8):
                y=P0[1]+D_[1]*.05*math.sin(t*3)-ln*t**1.25;z=P0[2]+D_[2]*.05*math.sin(t*3)+.05*t;x=np.linspace(0,.5,160);p=np.stack([x,x*0+y,x*0+z],1);d=np.minimum(hals(p),kopf(p));k=np.where(d<0)[0];xo=(x[k[-1]] if len(k) else 0)
                q.append((s*(max(.01,xo)+wd*.35+.012*math.sin(t*2.5)),y,z,wd*.45*(1-t**3)+.0015,wd*(1-t**2.4)+.0015))
            m.loft(q,[float(z) for z in np.clip(c,0,255)],layer=11,seg=5,ks=1,kr=1,jit=0)
        def crest(tt):
            c=A0+(A1-A0)*tt;x=np.linspace(-.05,.3,120);d=np.minimum(hals(c+up*x[:,None]),kopf(c+up*x[:,None]));i=np.where(d<0)[0];return c+up*(x[i[-1]] if len(i) else 0)
        def mane(lo,hi,n_):
            for i in range(n_):
                tt=lo+(hi-lo)*(i+R2.random())/n_;s=1 if i%4 else -1;strähne(crest(tt)-up*.012,up,R2.uniform(.22,.36)*(1 if s>0 else .55),hexc('#2a1c14')*R2.uniform(.75,1.5),s,R2.uniform(.034,.05))
        T(2,lambda:mane(.02,.86,64));T(3,lambda:(mane(.88,1.02,8),[strähne(H+X([0,hh*.92,-hl*.05]),up,R2.uniform(.12,.2),hexc('#2a1c14')*R2.uniform(.8,1.4),R2.uniform(-.7,.7),.02) for _ in range(7)]))
    if a.get('mane'):
        def borsten():
            for i in range(60):
                z=-L*.3+L*.75*R2.random();x0=np.linspace(-.1,.3,90);d=torso(np.stack([x0*0,h+x0-dp*.1,x0*0+z],1));k=np.where(d<0)[0];y=h-dp*.1+(x0[k[-1]] if len(k) else 0);x=R2.uniform(-.035,.035);m.cyl((x,y-.02,z),(x*1.6,y+R2.uniform(.045,.085),z-R2.uniform(.03,.07)),.009,.001,4,col=a['mane'],layer=11,cap=None)
        T(1,borsten)
    if name=='cow':T(0,lambda:(ball((0,h-dp*.93,-L*.27),(w*.42,dp*.13,L*.085),'#d9a693',12,7),[m.cyl((sx_*w*.2,h-dp*1.0,-L*.27+sz_*L*.035),(sx_*w*.22,h-dp*1.10,-L*.27+sz_*L*.035),.016,.011,5,col='#c98f7e',layer=0) for sx_ in(1,-1) for sz_ in(1,-1)]))
    return H
