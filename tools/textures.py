# Erzeugt kachelbare Materialtexturen (R = Helligkeit, G/B = Normalen) und Laub-Texturen
import numpy as np
from PIL import Image, ImageDraw
S=256; rng=np.random.default_rng(7)
Y,X=np.mgrid[0:S,0:S]/S
def noise(fx,fy=None,seed=0,oct=4,g=.5):
    fy=fy or fx; r=np.random.default_rng(seed); out=np.zeros((S,S)); a=1;t=0
    for o in range(oct):
        nx,ny=int(fx*2**o),int(fy*2**o)
        if nx>S or ny>S: break
        G=r.random((ny,nx)); x=X*nx; y=Y*ny; xi=x.astype(int);yi=y.astype(int)
        u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v)
        f=(G[yi%ny,xi%nx]*(1-u)+G[yi%ny,(xi+1)%nx]*u)*(1-v)+(G[(yi+1)%ny,xi%nx]*(1-u)+G[(yi+1)%ny,(xi+1)%nx]*u)*v
        out+=a*f;t+=a;a*=g
    return out/t
def voro(n,seed,jx=1,ani=1):
    r=np.random.default_rng(seed); ny=n; nx=max(1,int(n/ani))
    px=(np.arange(nx)[None,:]+.5+(r.random((ny,nx))-.5)*jx)/nx; py=(np.arange(ny)[:,None]+.5+(r.random((ny,nx))-.5)*jx)/ny
    val=r.random((ny,nx)); d1=np.full((S,S),9.);d2=d1.copy();idv=np.zeros((S,S))
    for j in range(ny):
        for i in range(nx):
            dx=np.abs(X-px[j,i]);dx=np.minimum(dx,1-dx)*nx;dy=np.abs(Y-py[j,i]);dy=np.minimum(dy,1-dy)*ny
            d=np.hypot(dx,dy); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idv=np.where(m,val[j,i],idv); d1=np.where(m,d,d1)
    return d1,d2-d1,idv
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def pack(h,alb,k=1.5):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k*8; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k*8
    l=np.sqrt(dx*dx+dy*dy+1); alb=alb/alb.mean()*.5
    return np.dstack([np.clip(alb,0,1),.5-dx/l*.5,.5-dy/l*.5])
L=[]
n=noise(8,seed=1,oct=5); L.append(pack(n*.15,.9+.2*n))                                   #0 glatt
b=(X*5)%1; e=ss(0,.05,b)*ss(0,.05,1-b); idb=np.random.default_rng(3).random(5)[(X*5).astype(int)]
g=noise(40,3,seed=2,oct=3); L.append(pack(e*.6+g*.12,(.55+.45*e)*(.78+.3*idb+.35*(g-.5))))      #1 Bretter
g=noise(18,3,seed=4,oct=4); r=np.abs(g-.5)*2; L.append(pack(ss(0,.5,r)*.6,.6+.6*ss(0,.4,r)))      #2 Rinde
g=noise(64,6,seed=5,oct=2); g2=noise(10,3,seed=6); s=(Y*3)%1; L.append(pack(g*.5+(1-s)*.25,(.65+.6*g)*(.75+.35*(1-s))*(.85+.3*g2))) #3 Stroh
d,e,i=voro(5,8,.8); m=ss(.04,.22,e); n=noise(20,seed=9); L.append(pack(m*.8+n*.1,(.5+.5*m)*(.8+.35*i)*(.85+.3*n)))  #4 Bruchstein
n=noise(6,seed=10,oct=6); L.append(pack(n*.3,.85+.3*n))                                    #5 Putz
row=(Y*8).astype(int); xx=(X*6+(row%2)*.5); s=(Y*8)%1; b=xx%1; idb=np.random.default_rng(11).random((8,6))[row,(xx.astype(int))%6]
e=ss(0,.07,b)*ss(0,.07,1-b); L.append(pack(e*.3+(1-s)*.0+s*.7,(.5+.5*e)*(.55+.5*ss(0,.25,s))*(.75+.45*idb)))  #6 Schindeln
w=np.sin(X*2*np.pi*40)*np.sign(np.sin(Y*2*np.pi*40)); n=noise(6,seed=12); L.append(pack(w*.04+n*.15,.9+.06*w+.2*(n-.5)))  #7 Stoff
n=noise(5,seed=13,oct=6,g=.6); d,e,i=voro(4,14,1); L.append(pack(n*.9+ss(0,.1,e)*.15,.6+.7*n+.1*i))          #8 Fels
row=(Y*8).astype(int); xx=X*4+(row%2)*.5; s=(Y*8)%1; b=xx%1; e=ss(0,.05,b)*ss(0,.05,1-b)*ss(0,.1,s)*ss(0,.1,1-s); idb=np.random.default_rng(15).random((8,4))[row,(xx.astype(int))%4]; n=noise(24,seed=16)
L.append(pack(e*.6+n*.1,(.6+.4*e)*(.8+.3*idb)*(.9+.2*n)))                                      #9 Quader
n=noise(10,seed=17,oct=5,g=.65); f=.5+.5*np.sin(X*2*np.pi*4); L.append(pack(n*.4+f*.8,(.6+.5*f)*(.7+.6*n)))   #10 Acker
g=noise(50,14,seed=18,oct=2); n=noise(4,seed=19); L.append(pack(g*.4,.7+.5*g+.3*(n-.5)))              #11 Fell
rr=np.hypot(X-.5,Y-.5); L.append(pack(np.sin(rr*90)*.08,.85+.14*np.sin(rr*90)-.2*rr))               #12 Jahresringe
g=noise(48,seed=20,oct=3,g=.7); n=noise(5,seed=21,oct=4); L.append(pack(g*.6+n*.2,.55+.5*g+.5*n))        #13 Gras
g=noise(16,seed=22,oct=5,g=.65); d,e,i=voro(14,23,1); p=(i>.75)*ss(.45,.2,d); L.append(pack(g*.4+p*.5,.65+.5*g+.35*p))  #14 Erde
g=noise(10,40,seed=24,oct=3); n=noise(64,seed=25,oct=2); L.append(pack(g*.25+n*.15,.85+.15*g+.15*n))        #15 Sand
d,e,i=voro(6,31,1);n=noise(12,seed=32,oct=5,g=.6);cr=ss(.02,.12,e);L.append(pack(cr*.7+n*.35,(.55+.45*cr)*(.75+.4*n)*(.9+.2*i)))      #16 trockene, rissige Erde
n=noise(7,seed=33,oct=6,g=.62);n2=noise(3,seed=34,oct=3);pu=ss(.52,.62,n2);L.append(pack(n*.9*(1-pu*.8),(.6+.7*n)*(1-.35*pu)))                          #17 Matsch
d,e,i=voro(13,35,1);m=ss(.03,.2,e);n=noise(30,seed=36);L.append(pack(m*(.5+.6*i)+n*.1,(.4+.6*m)*(.65+.6*i)*(.9+.2*n)))                                      #18 Kies
# 19 Kopfsteinpflaster: Reihen kleiner, gerundeter Steine, jede Reihe leicht gewellt und versetzt
r=np.random.default_rng(77);NR=16;wl=(noise(3,seed=71,oct=2)-.5)*.055;yy=((Y+wl)%1)*NR;row=np.minimum(yy.astype(int),NR-1);fy=yy-row;hh=np.zeros((S,S));al=hh.copy();ed=hh.copy()
for j in range(NR):
    n=r.integers(11,15);w=r.uniform(.72,1.28,n);c=np.concatenate([[0],np.cumsum(w)/w.sum()]);sh=r.random();xx=(X+wl.T*.5+sh)%1;k=np.clip(np.searchsorted(c,xx,side='right')-1,0,n-1);a=c[k];b=c[k+1];fx=(xx-a)/(b-a);bw=(b-a)*NR
    top=r.uniform(.02,.09,n)[k];bot=r.uniform(.02,.09,n)[k];dx=np.minimum(fx,1-fx)*bw;dy=np.minimum(fy-top,1-bot-fy);q=.17;d=np.where((dx<q)&(dy<q),q-np.hypot(q-dx,q-dy),np.minimum(dx,dy))-.035
    M_=row==j;hh=np.where(M_,ss(0,.3,d)*(.8+.2*r.random(n)[k]),hh);al=np.where(M_,r.uniform(.8,1.14,n)[k],al);ed=np.where(M_,ss(0,.07,d),ed)
n=noise(24,seed=72,oct=3);L.append(pack(hh*.95+n*.12,(.34+.66*ed)*np.where(ed>.3,al,.9)*(.82+.36*n)*(.8+.2*hh)))
# 20 Leinen, 21 Strick, 22 Wollstoff, 23 Köper (Hosen), 24 genarbtes Leder
f=32;xx=X*f;yy=Y*f;ix=xx.astype(int);iy=yy.astype(int);u=xx%1;v=yy%1;o=(ix+iy)%2;r1=np.random.default_rng(81);fx=r1.uniform(.82,1.12,f)[ix];fy=r1.uniform(.82,1.12,f)[iy];w1=np.sin(np.pi*u)**.6*(.75+.25*np.sin(np.pi*v));w2=np.sin(np.pi*v)**.6*(.75+.25*np.sin(np.pi*u));hh=np.where(o==0,w1,w2);n=noise(40,seed=82,oct=2)
L.append(pack(hh*.32+n*.06,(.55+.5*hh)*np.where(o==0,fx,fy)*(.88+.24*n)))
f=14;xx=X*f;yy=Y*18;u=xx%1-.5;d=yy+np.abs(u)*1.15;v=d%1;id_=(np.floor(d).astype(int)%18);hh=np.sqrt(np.clip(1-((np.abs(u)-.25)/.25)**2,0,1))*np.sin(np.pi*v)**.45;st=.5+.5*np.sin((v*3+np.abs(u)*6)*np.pi*2);L.append(pack(hh*.95+st*.05,(.38+.62*hh)*(.9+.1*st)*(.92+.16*noise(18,seed=83,oct=2))))
n=noise(48,seed=84,oct=3,g=.8);n2=noise(60,14,seed=85,oct=2);tw=.5+.5*np.sin((X*30+Y*30)*np.pi*2);L.append(pack(n*.38+n2*.2+tw*.10,(.72+.42*n)*(.9+.2*n2)*(.93+.1*tw)))
tw=((X*40+Y*40)%1);hh=np.sin(np.pi*tw)**.5;n=noise(56,8,seed=86,oct=3);n3=noise(5,seed=87,oct=3);L.append(pack(hh*.34+n*.12,(.6+.42*hh)*(.8+.4*n)*(.82+.36*n3)))
d,e,i=voro(22,88,1);hh=ss(.02,.34,e);n=noise(5,seed=89,oct=5);cr=ss(.46,.5,noise(6,seed=90,oct=4))*ss(.54,.5,noise(6,seed=90,oct=4));L.append(pack(hh*.42+n*.3-cr*.25,(.62+.38*hh)*(.72+.5*n)*(1-.25*cr)))
A=np.concatenate([np.clip(l*255,0,255).astype(np.uint8) for l in L],0)
Image.fromarray(A).save('../game/materials.png')
# Laub: 4 Kacheln (Eiche, Birke, Nadel, Busch/Gras), RGBA, mit Zufallshelligkeit
import math
def leaf(kind,seed):
    r=np.random.default_rng(seed); K=512; im=Image.new('RGBA',(K,K),(150,150,150,0)); d=ImageDraw.Draw(im)
    if kind=='needle':
        for k in range(26):
            y0=60+k*15; w=(1-(k/27)**1.5)*215+20
            for s in(-1,1):
                n=int(w/5)
                for j in range(n):
                    t=j/n; x=256+s*w*t; y=y0+t*70+r.normal(0,3); ln=26*(1-t*.6); c=int(120+90*t+r.normal(0,14))
                    d.line([(x,y),(x+s*ln*.6+r.normal(0,4),y+ln)],fill=(c,c,c,255),width=6)
    elif kind=='grass':
        for k in range(46):
            x=60+r.random()*392; h=180+r.random()*300; b=(r.random()-.5)*170; w=9+r.random()*7; c0=int(95+r.random()*40)
            pts=[(x+b*(t/8)**2,508-h*t/8) for t in range(9)]
            for t in range(8):
                ww=w*(1-t/8.5); c=min(255,int(c0+t*13)); a,bb=pts[t],pts[t+1]; w2=w*(1-(t+1)/8.5)
                d.polygon([(a[0]-ww,a[1]),(a[0]+ww,a[1]),(bb[0]+w2,bb[1]),(bb[0]-w2,bb[1])],fill=(c,c,c,255))
    else:
        ls={'oak':44,'birch':33,'bush':36}[kind];breit={'oak':.5,'birch':.44,'bush':.44}[kind];B=[]
        def zweig(x,y,a,L,t0):
            n=max(3,int(L/(ls*.62)));nx=L/n
            for i in range(n):
                t=(i+1)/n;a2=a+math.sin(t*2+t0)*.35;x+=math.cos(a2)*nx;y+=math.sin(a2)*nx
                for s in(-1,1):
                    if r.random()<.62+.3*t:B.append((x,y,a2+s*(.75+r.random()*.45),ls*(.72+.5*r.random())*(1.05-.35*t),t))
                yield (x,y)
            B.append((x,y,a2,ls*.95,1))
        Z=[];w=[(i*6.283/11+.2,[205,150,215,175,208,140,212,165,205,150,190][i]) for i in range(11)]
        for k,(a,L) in enumerate(w):Z.append([(256,256)]+list(zweig(256,256,a+r.normal(0,.12),L*(.92+.16*r.random()),k)))
        for P in Z:d.line(P,fill=(88,88,88,255),width=4)
        B.sort(key=lambda q:q[4]+r.random()*.35)
        for x,y,th,l,t in B:
            c=int(np.clip(104+62*t+r.normal(0,17),62,225));u=(math.cos(th),math.sin(th));v=(-u[1],u[0])
            def rand(s):
                P=[]
                for i in range(9):
                    q=i/8;lap=1+(.16*math.sin(q*3*2*math.pi) if kind=='oak' else .05*math.sin(q*6*2*math.pi));o=l*breit*math.sin(math.pi*min(1,q**.78))*lap;P.append((x+u[0]*l*q+v[0]*o*s,y+u[1]*l*q+v[1]*o*s))
                return P
            m1=[(x+u[0]*l*q/4,y+u[1]*l*q/4) for q in range(4,-1,-1)]
            for s,f in((1,1.12),(-1,.86)):h_=int(min(255,c*f));d.polygon(rand(s)+m1,fill=(h_,)*3+(255,))
            d.line([(x,y),(x+u[0]*l*.95,y+u[1]*l*.95)],fill=(min(255,c+36),)*3+(255,),width=2)
            for q in(.3,.5,.7):
                for s in(-1,1):p=(x+u[0]*l*q,y+u[1]*l*q);o=l*breit*.62;d.line([p,(p[0]+u[0]*l*.14+v[0]*o*s,p[1]+u[1]*l*.14+v[1]*o*s)],fill=(min(255,c+18),)*3+(255,),width=1)
    return im
At=Image.new('RGBA',(2048,512))
for i,k in enumerate(['oak','birch','needle','grass']): At.paste(leaf(k,30+i),(i*512,0))
At.save('../game/leaves.png')
