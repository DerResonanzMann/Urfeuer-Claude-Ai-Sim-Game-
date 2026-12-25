# Kleine Modellier-Bibliothek auf Basis von Blender (bmesh, mathutils)
import numpy as np, math, random, json, base64
import bpy, bmesh
from mathutils import noise as bnoise, Vector
from mathutils.bvhtree import BVHTree
R=random.Random(5)
import os
FEIN=os.environ.get('FEIN')=='1'   # zweiter Durchgang mit viel feineren Netzen für den PC
GROB=[False]                       # einfache Fassung der Menschen für die Ferne
R2=random.Random(77)               # eigener Zufall für Zusatzteile, damit beide Durchgänge gleich bauen
def verfeinern(rg,k=2):
    # Ringe eines Lofts weich dazwischenrechnen (Catmull-Rom, ohne Überschwingen)
    n=len(rg);A=np.array([[float(v) for v in q[:5]] for q in rg]);out=[]
    wd=[dict((int(b),float(w)) for b,w in (q[5] if len(q)>5 else [(0,1)])) for q in rg]
    for i in range(n-1):
        p0,p1,p2,p3=A[max(0,i-1)],A[i],A[i+1],A[min(n-1,i+2)];lo,hi=np.minimum(p1,p2),np.maximum(p1,p2);mg=(hi-lo)*.12
        kk=k if np.abs(p2-p1).sum()>.012 else 1
        for j in range(kk):
            t=j/kk;v=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3);v=np.clip(v,lo-mg,hi+mg);v[3:]=np.maximum(v[3:],.0005);w={}
            for b in set(wd[i])|set(wd[i+1]):w[b]=wd[i].get(b,0)*(1-t)+wd[i+1].get(b,0)*t
            top=sorted(w.items(),key=lambda q:-q[1])[:2];sm=sum(q[1] for q in top) or 1;out.append((*v,[(b,x/sm) for b,x in top]))
    out.append((*A[-1],rg[-1][5] if len(rg[-1])>5 else [(0,1)]));return out
BLUM={'#e2574c','#f0c040','#efe6da','#cc6aa8','#d9574f','#e9b840','#e8e2d4','#c06aa0','#7a86d0','#d8504a','#e7b23c','#d77fa0','#d9455a','#e8879a','#e8b04a','#c86aa0'}
def hexc(h):
    if not isinstance(h,str):return np.array(h,float)
    h=h.lstrip('#');h=''.join(c*2 for c in h) if len(h)==3 else h; return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    X=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Y=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Z=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return Y@X@Z
def look(p0,p1,up=(0,1,0)):
    d=np.array(p1,float)-p0; l=np.linalg.norm(d); y=d/l; u=np.array(up,float)
    if abs(y@u)>.98: u=np.array([0,0,1.])
    x=np.cross(y,u);x/=np.linalg.norm(x); z=np.cross(x,y)
    return np.stack([x,y,z],1),l
class M:
    def __init__(s,name,**meta):
        s.name=name;s.meta=meta;s.P=[];s.N=[];s.U=[];s.C=[];s.E=[];s.B=[];s.F=[];s.n=0;s.o=0;s.hold=False;s.xf=None;s.tier=1;s.TR=[]
    def add(s,p,n,uv,f,col,layer=0,slot=0,ext=0,skin=None,jit=.07,vc=None):
        p=np.asarray(p,float);n=np.asarray(n,float);k=len(p)
        if s.xf is not None: p=p@s.xf[0].T+s.xf[1]; n=n@s.xf[0].T
        c=hexc(col) if isinstance(col,str) else np.array(col,float)
        c=np.clip(c*(1+R.uniform(-jit,jit)),0,255)
        s.P.append(p);s.N.append(n);s.U.append(np.asarray(uv,float)); cc=np.tile(c,(k,1))
        if vc is not None: cc=np.clip(cc*np.asarray(vc)[:,None],0,255)
        s.C.append(np.hstack([cc,np.full((k,1),255.)]))
        if not s.hold: s.o+=1
        s.E.append(np.tile([layer,s.o,slot,ext],(k,1)));s.TR.append((s.o,s.tier,layer,slot))
        s.B.append(np.tile([0,0,255,0],(k,1)) if skin is None else (np.asarray(skin) if len(skin)==k else np.tile(np.asarray(skin)[:1],(k,1))))
        s.F.append(np.asarray(f,int)+s.n);s.n+=k
    def box(s,c,d,r=(0,0,0),col='#888',layer=0,slot=0,bev=None,grain=None,us=1.,mat=None,**k):
        d=np.array(d,float)/2; b=min(.025 if bev is None else bev,d.min()*.45); Rm=rot(*r) if mat is None else mat
        P=[];N=[];U=[];F=[];idx={}
        off=np.array([R.random(),R.random()])
        for a in range(3):
            u,v=[(1,2),(0,2),(0,1)][a]
            if grain is not None: 
                if u==grain:u,v=v,u
            elif d[u]>d[v]*1.01: u,v=v,u
            for sg in(1,-1):
                q=[]
                for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):
                    p=np.zeros(3);p[a]=sg*d[a];p[u]=su*(d[u]-b);p[v]=sv*(d[v]-b)
                    n=np.zeros(3);n[a]=sg
                    key=(a,sg)+tuple(int(np.sign(p[i])) for i in range(3));idx[key]=len(P);q.append(len(P))
                    P.append(p);N.append(n);U.append((np.array([p[u],p[v]])+d[[u,v]])*us+off)
                nn=np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]])
                if nn[a]*sg<0:q=q[::-1]
                F+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
        def tri(a,b_,c_):
            n=np.cross(P[b_]-P[a],P[c_]-P[a]); 
            F.append([a,b_,c_] if n@(P[a]+P[b_]+P[c_])>0 else [a,c_,b_])
        S=(-1,1)
        for a in range(3):
            o1,o2=[i for i in range(3) if i!=a]
            for s1 in S:
                for s2 in S:
                    def g(ax,sgn,sa):
                        t=[0,0,0];t[a]=sa;t[o1]=s1;t[o2]=s2;return idx[(ax,sgn)+tuple(t)]
                    A,B,C,D=g(o1,s1,-1),g(o1,s1,1),g(o2,s2,1),g(o2,s2,-1); tri(A,B,C);tri(A,C,D)
        for sx in S:
            for sy in S:
                for sz in S:
                    t=(sx,sy,sz);tri(idx[(0,sx)+t],idx[(1,sy)+t],idx[(2,sz)+t])
        P=np.array(P)@Rm.T+np.array(c,float);N=np.array(N)@Rm.T
        s.add(P,N,U,F,col,layer,slot,**k)
    def beam(s,p0,p1,w=.14,h=None,col='#7a5534',layer=1,ext=0,**k):
        m,l=look(np.array(p0,float),p1); s.box((np.array(p0,float)+p1)/2,(w,l+ext,h or w),mat=m,col=col,layer=layer,grain=1,**k)
    def cyl(s,p0,p1,r0,r1=None,seg=8,col='#6b4a30',layer=2,cap=12,capcol='#c9a06a',us=1.,wob=0,**k):
        r1=r0 if r1 is None else r1;p0=np.array(p0,float);p1=np.array(p1,float);m,l=look(p0,p1)
        a=np.arange(seg+1)/seg*2*math.pi; ci=np.stack([np.cos(a),0*a,np.sin(a)],1); w=np.array([1+R.uniform(-wob,wob) for _ in range(seg)]);
        if GROB[0]:seg=min(seg,4);w=w[:seg];a=np.arange(seg+1)/seg*2*math.pi;ci=np.stack([np.cos(a),0*a,np.sin(a)],1)
        if FEIN and seg>4:w=np.repeat(w,2);seg*=2;a=np.arange(seg+1)/seg*2*math.pi;ci=np.stack([np.cos(a),0*a,np.sin(a)],1)
        w=np.append(w,w[0])[:,None]
        P=np.vstack([(ci*r0*w)@m.T+p0,(ci*r1*w)@m.T+p1]);N=np.vstack([ci@m.T]*2); of=R.random()
        circ=max(1,round(2*math.pi*max(r0,r1)*us*2)/2);U=np.vstack([np.stack([a/(2*math.pi)*circ+of,0*a+of],1),np.stack([a/(2*math.pi)*circ+of,0*a+l*us+of],1)])
        F=[];t=seg+1
        for i in range(seg):F+=[[i,t+i,i+1],[i+1,t+i,t+i+1]]
        F=np.array(F); n=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]])
        if n@N[0]<0:F=F[:,::-1]
        s.add(P,N,U,F,col,layer,**k)
        if cap is not None:
            h=s.hold;s.hold=True
            for p,r,sg,rr in((p0,r0,-1,0),(p1,r1,1,1)):
                if r<.004: continue
                Q=np.vstack([p[None],(ci[:-1]*r*w[:-1])@m.T+p]);nn=np.tile(m[:,1]*sg,(seg+1,1));uu=np.vstack([[.5,.5],.5+ci[:-1][:,[0,2]]*.48])
                f=np.array([[0,1+i,1+(i+1)%seg] for i in range(seg)]);n=np.cross(Q[f[0][1]]-Q[0],Q[f[0][2]]-Q[0])
                if n@nn[0]<0:f=f[:,::-1]
                s.add(Q,nn,uu,f,capcol,cap,**k)
            s.hold=h
    def blatt(s,c,n,u,l,b,col,g=1.,cup=.25,**k):
        # ein Blatt oder Blütenblatt: gewölbte Raute, von beiden Seiten sichtbar
        n=np.array(n,float);n/=np.linalg.norm(n)+1e-9;u=np.array(u,float);u=u-n*(u@n);u/=np.linalg.norm(u)+1e-9;v=np.cross(n,u);c=np.array(c,float)
        P=[c,c+u*l*.55+v*b*.5+n*l*cup*.5,c+u*l+n*l*cup*.35,c+u*l*.55-v*b*.5+n*l*cup*.5,c+u*l*.5+n*l*cup*.22];F=[[0,4,1],[1,4,2],[2,4,3],[3,4,0]];q=hexc(col)*g if isinstance(col,str) else np.array(col)*g
        fn=np.cross(P[4]-P[0],P[1]-P[0]);F=F if fn@n>0 else [f[::-1] for f in F]
        N=[n*.9+v*(.0,.35,0,-.35,0)[i] for i in range(5)];s.add(P+[p-n*.002 for p in P],N+[-x for x in N],np.zeros((10,2)),F+[[i+5 for i in f[::-1]] for f in F],[float(x) for x in np.clip(q,0,255)],0,jit=0,**k)
    def bluete(s,c,r,col,**k):
        w=np.array([R2.uniform(-.5,.5),1.,R2.uniform(-.2,.8)]);w/=np.linalg.norm(w);t=np.cross(w,[1,0,.2]);t/=np.linalg.norm(t);v=np.cross(w,t);c=np.array(c,float);h0=s.hold;o0=s.o
        for lage,(m,l,cu) in enumerate(((6,1.25,.35),(5,.85,.75))):
            for i in range(m):
                a=(i+.5*lage)/m*6.283;d=t*math.cos(a)+v*math.sin(a);s.blatt(c+w*r*.12*lage,w*(1-.35*cu)+d*-.45*cu,d+w*cu*.6,r*l,r*.95,col,R2.uniform(.82,1.1)*(1 if lage else .9),**k);s.hold=True
        P=[c+w*r*.38]+[c+w*r*.24+(t*math.cos(a)+v*math.sin(a))*r*.26 for a in np.linspace(0,6.283,7)[:-1]];F=[[0,1+i,1+(i+1)%6] for i in range(6)];fn=np.cross(P[1]-P[0],P[2]-P[0]);F=F if fn@w>0 else [f[::-1] for f in F]
        s.add(P,[w]*7,np.zeros((7,2)),F,'#e8b93a' if col not in('#f0c040','#e9b840','#f0c03a','#e8b04a','#e7b23c') else '#8a5a2a',0,jit=0,**k);s.hold=h0
    def laub(s,c,d,col,n,**k):
        c=np.array(c,float);d=np.array(d,float);h0=s.hold;gr=float(np.mean(d))
        for i in range(n):
            q=1-1.7*(i+.5)/n;r_=math.sqrt(max(0,1-q*q));a=i*2.4+R2.uniform(-.4,.4);e=np.array([r_*math.cos(a),q,r_*math.sin(a)]);p=c+e*d*R2.uniform(.55,.95);u=e+np.array([R2.uniform(-.5,.5),R2.uniform(-.1,.7),R2.uniform(-.5,.5)]);l=gr*R2.uniform(.55,.85) if gr<.16 else R2.uniform(.075,.12)
            s.blatt(p-e*l*.3,e*.7+np.array([0,.6,0]),u,l,l*.62,col,R2.uniform(.70,1.18)*(.75+.25*max(0,e[1]+.4)),.15,**k);s.hold=True
        s.hold=h0
    def rock(s,c,d,col='#8d8a84',layer=8,sub=2,rough=.35,seed=None,us=.6,flat=True,**k):
        if FEIN and layer in(0,13) and s.tier>=0:
            mx=max(d);kk={q:v for q,v in k.items() if q in('ext','skin')}
            if layer==0 and mx<=.11 and col in BLUM:R.random();return s.bluete(c,mx*1.25,col,**kk)
            if layer==13 and col!='#c22f3f':
                R.random()
                if mx<.085:return s.laub(c,np.array(d)*(1.7 if mx<.07 else 1.2),col,6 if mx<.07 else 9,**kk)
                h0=s.hold;s.laub(c,np.array(d)*1.05,col,int(min(80,max(9,24*(mx/.2)**2))),**kk);s.hold=True;col=[float(x)*.55 for x in hexc(col)];d=np.array(d)*.86;sub=1;k['jit']=0
                try:s.rock(c,d,col=col,layer=8,sub=0,rough=.2,flat=False,**{q:v for q,v in k.items() if q!='jit'})
                finally:s.hold=h0
                return
        seed=R.random()*99 if seed is None else seed
        if FEIN and sub<4:sub+=1
        if GROB[0]:sub=0
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        for v in bm.verts:
            f=1+rough*bnoise.noise(v.co*1.1+Vector((seed,seed*2,0)))+rough*.4*bnoise.noise(v.co*2.6+Vector((0,seed,seed)))
            v.co=v.co*f
        if flat: bmesh.ops.planar_faces(bm,faces=bm.faces[:],iterations=2)
        bm.normal_update();P=[];N=[];U=[];F=[]
        for v in bm.verts:
            P.append(np.array(v.co)*np.array(d));n=np.array(v.normal)/np.array(d);N.append(n/np.linalg.norm(n))
        P=np.array(P);N=np.array(N);F=[[v.index for v in f.verts] for f in bm.faces];bm.free()
        U=np.stack([(P[:,0]+P[:,2]*.7)*us,(P[:,1]+P[:,2]*.4)*us],1)
        r=rot(0,R.random()*6,0) if 'nr' not in k else np.eye(3);k.pop('nr',0)
        s.add(P@r.T+np.array(c,float),N@r.T,U,F,col,layer,**k)
    def quad(s,pts,col,layer=0,slot=0,us=1,n=None,two=False,**k):
        p=np.array(pts,float);nn=np.cross(p[1]-p[0],p[2]-p[0]);nn/=np.linalg.norm(nn);e=(p[1]-p[0]);w=np.linalg.norm(e);h=np.linalg.norm(p[3]-p[0])
        uv=[[0,0],[w*us,0],[w*us,h*us],[0,h*us]]
        s.add(p,np.tile(nn,(4,1)),uv,[[0,1,2],[0,2,3]],col,layer,slot,**k)
        if two:
            h_=s.hold;s.hold=True;s.add(p-nn*.01,np.tile(-nn,(4,1)),uv,[[0,2,1],[0,3,2]],col,layer,slot,**k);s.hold=h_
    def prism(s,w,d,y,h,z=0,col='#d8c7a2',layer=5,slot=0,x=0,**k):
        # Giebel: Dreieck in der ZY-Ebene, Dicke w entlang X
        a=[(x-w/2,y,z-d/2),(x-w/2,y,z+d/2),(x-w/2,y+h,z)];b=[(q[0]+w,q[1],q[2]) for q in a]
        P=np.array(a+b,float);U=np.array([[q[2],q[1]] for q in a+b]);s.add(P,[[-1,0,0]]*3+[[1,0,0]]*3,U,[[0,1,2],[3,5,4]],col,layer,slot,**k)
    def loft(s,rings,col='#fff',layer=0,slot=0,ext=0,seg=12,ax='y',us=1.,caps=True,xf=None,pw=1.,kr=2,ks=1.6,**k):
        # ring=(x,y,z,ra,rb,[(bone,w)..])
        rg=list(rings)
        if FEIN:
            if caps is not None and len(rg)>2:rg=verfeinern(rg,kr) if kr>1 else rg
            seg=int(round(seg*ks))
        if GROB[0]:seg=max(5,min(7,round(seg*.5)))
        n=len(rg);a=np.arange(seg+1)/seg*2*math.pi+math.pi/2;ca,sa=np.cos(a),np.sin(a)
        ca=np.sign(ca)*np.abs(ca)**pw;sa=np.sign(sa)*np.abs(sa)**pw
        G=np.zeros((n,seg+1,3));W=np.zeros((n,seg+1,4),int);V=np.zeros(n)
        for i,q in enumerate(rg):
            c=np.array(q[:3],float)
            G[i]=c+(np.stack([ca*q[3],0*a,sa*q[4]],1) if ax=='y' else np.stack([ca*q[3],sa*q[4],0*a],1))
            b=q[5] if len(q)>5 else [(0,1)];w1=b[0][1]*255
            W[i]=[b[0][0],b[1][0] if len(b)>1 else 0,round(w1),255-round(w1)]
            if i:V[i]=V[i-1]+np.linalg.norm(c-np.array(rg[i-1][:3]))+abs(q[3]-rg[i-1][3])*.5
        if xf is not None:G=xf(G)
        di=np.gradient(G,axis=0);dj=np.zeros_like(G);g=G[:,:-1];dj[:,:-1]=np.roll(g,-1,1)-np.roll(g,1,1);dj[:,-1]=dj[:,0]
        N=np.cross(di,dj);l=np.linalg.norm(N,axis=2,keepdims=True)
        cen=G[:,:-1].mean(1,keepdims=True);out=G-cen
        if (N*out).sum()<0:N=-N
        for e,sg in((0,-1),(n-1,1)):
            t=(cen[e]-cen[max(0,min(n-1,e-sg))])[0];tn=np.linalg.norm(t)
            for j in range(seg+1):
                if l[e,j,0]<1e-7 or rg[e][3]<.012: N[e,j]=t/tn if tn>1e-9 else out[e,j]
        N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9)
        cr=2*math.pi*max(q[3] for q in rg);U=np.stack([np.tile(a/(2*math.pi)*max(1,round(cr*us)),(n,1)),np.tile(V[:,None]*us,(1,seg+1))],2)
        t=seg+1;F=[]
        for i in range(n-1):
            for j in range(seg):q=[i*t+j,i*t+j+1,(i+1)*t+j+1,(i+1)*t+j];F+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
        P=G.reshape(-1,3);F=np.array(F);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);NN=N.reshape(-1,3)
        if (fn*NN[F[:,0]]).sum()<0:F=F[:,::-1]
        s.add(P,NN,U.reshape(-1,2),F,col,layer,slot,ext,skin=W.reshape(-1,4),**k)
    def support(s):
        # Reihenfolge so, dass jedes Bauteil auf dem Boden steht oder ein bereits verbautes beruehrt
        G={}
        for i,(o,t,l,sl) in enumerate(s.TR):G.setdefault(o,dict(ix=[],t=t,cl=0,n=0));g=G[o];g['ix'].append(i);g['t']=max(g['t'],t);k=len(s.P[i]);g['n']+=k;g['cl']+=k*(1 if l in(4,8,9) or sl==2 else 0)
        K=sorted(G);tr={}
        for o in K:
            g=G[o];P=np.vstack([s.P[i] for i in g['ix']]);g['P']=P;g['lo']=P.min(0);g['hi']=P.max(0);F=[];b=0
            for i in g['ix']:F+=[tuple(int(x)-int(s.F[i].min())+b for x in f) for f in s.F[i]];b+=len(s.P[i])
            g['T']=BVHTree.FromPolygons([tuple(p) for p in P],F)
        def touch(a,b,e=.09):
            if (a['lo']>b['hi']+e).any() or (b['lo']>a['hi']+e).any():return False
            for x,y in((a,b),(b,a)):
                Q=x['P'];Q=Q[np.all((Q>=y['lo']-e)&(Q<=y['hi']+e),axis=1)];Q=Q[::max(1,len(Q)//60)]
                for p in Q:
                    if y['T'].find_nearest(Vector(p),e)[0] is not None:return True
            return bool(a['T'].overlap(b['T']))
        nb={o:[] for o in K}
        for i,a in enumerate(K):
            for b in K[i+1:]:
                if touch(G[a],G[b]):nb[a].append(b);nb[b].append(a)
        key=lambda o:(G[o]['t'],round(float(G[o]['lo'][1]),1),o);done=[];ok=set(o for o in K if G[o]['lo'][1]<.12);st=set();bad=0;left=set(K)
        while left:
            c=[o for o in ok if o in left]
            if not c:
                for e2 in(.25,.6):
                    c=[a for a in left if any(touch(G[a],G[b],e2) for b in done)]
                    if c:break
            if not c:bad+=1;c=[min(left,key=key)]
            o=min(c,key=key);done.append(o);left.discard(o);ok.discard(o)
            for b in nb[o]:
                if b in left:ok.add(b)
        ren={o:i+1 for i,o in enumerate(done)}
        for i in range(len(s.E)):s.E[i][:,1]=ren[s.TR[i][0]]
        s.o=len(done);N=64;sm=[done[min(len(done)-1,int((i+.5)/N*len(done)))] for i in range(N)]
        s.meta['cls']=''.join('s' if G[o]['cl']*2>G[o]['n'] else 'w' for o in sm);s.meta['ctr']=[[round(float((G[o]['lo'][0]+G[o]['hi'][0])/2),1),round(float((G[o]['lo'][2]+G[o]['hi'][2])/2),1),round(float(G[o]['lo'][1]*.6+G[o]['hi'][1]*.4),1)] for o in sm]
        T=[G[o]['t'] for o in done];s.meta['ph']=[round(next((i for i,t in enumerate(T) if t>=q),len(T))/len(T),3) for q in(1,2,3)];s.meta['parts']=len(done);s.meta['lose']=bad
    def fin(s,ao=1.2,rays=28,ground=True):
        P=np.vstack(s.P);N=np.vstack(s.N);F=np.vstack(s.F);C=np.vstack(s.C)
        a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]];F=F[np.linalg.norm(np.cross(b-a,c-a),axis=1)>1e-9]
        if ao:
            T=BVHTree.FromPolygons([tuple(p) for p in P],[tuple(map(int,f)) for f in F]);D=[]
            for i in range(rays):
                z=(i+.5)/rays;q=math.sqrt(1-z*z);h=i*2.399963;D.append((q*math.cos(h),q*math.sin(h),z))
            D=np.array(D)
            cache={}
            for i in range(len(P)):
                n=N[i];key=(tuple(np.round(P[i],3)),tuple(np.round(n,2)))
                if key not in cache:
                    t=np.array([1,0,0]) if abs(n[0])<.8 else np.array([0,1,0]);u=np.cross(n,t);u/=np.linalg.norm(u);v=np.cross(n,u);o=P[i]+n*.02;occ=0
                    W=D[:,:1]*u+D[:,1:2]*v+D[:,2:]*n
                    for w in W:
                        h=T.ray_cast(Vector(o),Vector(w),ao)
                        dd=h[3] if h[0] is not None else ao
                        if ground and w[1]<-1e-3 and o[1]>=0: dd=min(dd,-o[1]/w[1] if o[1]>0 else 0)
                        occ+=1-min(1,dd/ao)
                    cache[key]=1-.85*occ/rays
                C[i,3]=max(30,255*cache[key])
        s.r=(P,N,np.vstack(s.U),C,np.vstack(s.E).astype(float),np.vstack(s.B),F);return s
def dump(models,path):
    out={}
    for m in models:
        P,N,U,C,E,B,F=m.r;sc=np.abs(P).max();e=E.copy();mo=max(1,E[:,1].max());e[:,1]=E[:,1]/mo*254
        us=max(1,np.abs(U).max());b=lambda a,t:base64.b64encode(np.ascontiguousarray(a.astype(t)).tobytes()).decode()
        d=dict(n=len(P),s=round(float(sc),5),us=round(float(us),5),p=b(np.hstack([np.round(P/sc*32767),np.zeros((len(P),1))]),'<i2'),nr=b(np.hstack([np.round(np.clip(N,-1,1)*127),np.zeros((len(P),1))]),'i1'),
          uv=b(np.round(U/us*32767),'<i2'),c=b(np.clip(C,0,255),'u1'),e=b(np.clip(np.round(e),0,255),'u1'),i=b(F,'<u2'),meta=m.meta)
        if m.meta.get('skin'):d['b']=b(np.clip(B,0,255),'u1')
        assert len(P)<65536
        out[m.name]=d
    with open(path,'w') as f:
        f.write('{\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,separators=(',',':')) for k,v in out.items())+'\n}')
    return {k:(v['n']) for k,v in out.items()}
