# Texturen für Effekte: 8x4 Kacheln zu 256 Pixeln. R = Helligkeit bzw. Hitze, A = Deckkraft
import numpy as np, math
from PIL import Image
S=256;Y,X=np.mgrid[0:S,0:S];U=(X+.5)/S*2-1;V=1-(Y+.5)/S*2;rng=np.random.default_rng(5)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def vn(x,y,z,seed,pz=None):
    G=np.random.default_rng(seed).random((64,64,32));xi,yi,zi=np.floor(x).astype(int),np.floor(y).astype(int),np.floor(np.broadcast_to(z,x.shape)).astype(int);u,v,w=x-xi,y-yi,z-zi;u,v,w=[t*t*(3-2*t) for t in(u,v,w)];m=pz or 32
    g=lambda a,b,c:G[(xi+a)%64,(yi+b)%64,(zi+c)%m]
    return ((g(0,0,0)*(1-u)+g(1,0,0)*u)*(1-v)+(g(0,1,0)*(1-u)+g(1,1,0)*u)*v)*(1-w)+((g(0,0,1)*(1-u)+g(1,0,1)*u)*(1-v)+(g(0,1,1)*(1-u)+g(1,1,1)*u)*v)*w
def fbm(x,y,z=0.,seed=1,o=5,g=.55,pz=None):
    r=0;a=1;t=0
    for i in range(o):r=r+a*vn(x*2**i,y*2**i,z*(1 if pz is None else 1),seed+i,pz);t+=a;a*=g
    return r/t
T=[]
def kachel(l,a):
    rand=ss(1,.93,np.maximum(np.abs(U),np.abs(V)));T.append(np.dstack([np.clip(l,0,1)]*3+[np.clip(a,0,1)*rand]))
# 0-15 Flammen: Zungen, die nach oben reißen. Das Rauschen läuft einmal im Kreis, damit die Schleife schließt
N=16
for f in range(N):
    t=f/N;h=(V+1)/2;out=0;hot=0
    def feld(tt):
        n=fbm(U*2.1+7,V*1.55-tt*6.2+20,0.,11,5,.56);n2=fbm(U*4.4+3,V*2.6-tt*9.5+30,0.,31,4,.55);return n,n2
    n,n2=feld(t);m,m2=feld(t-1);n=n*(1-t)+m*t;n2=n2*(1-t)+m2*t;c=.5/math.sqrt((1-t)**2+t**2);n=.5+(n-.5)*c*2;n2=.5+(n2-.5)*c*2
    x=U+(n-.5)*1.1*h+(n2-.5)*.42*h;b=.60*(1-h)**.62*(1-np.exp(-h*9))+.03;d=1-np.abs(x)/np.maximum(b,.02);d=d+(n2-.5)*1.5*h*1.1-ss(.45,1,h)*.75;a=ss(.0,.5,d);hot=np.clip(d*1.05-.42*h+.12,0,1);kachel(hot,a*ss(0,.05,h))
# 16-19 Rauch, 20-21 Staub: Wolkenballen mit Licht von oben
def ballen(seed,hart,o=6,kn=2.1):
    r=np.hypot(U,V);n=fbm(U*kn+seed,V*kn+seed*2,0.,seed*13,o,.6);n2=fbm(U*4+seed,V*4,0.,seed*17+3,4,.6);h=1-r*1.04+(n-.5)*1.7+(n2-.5)*.35;a=ss(.12,hart,h)*ss(1,.72,r);hs=1-r*1.04+(fbm(U*kn+seed,V*kn+seed*2,0.,seed*13,3,.5)-.5)*1.7;dy=np.gradient(hs,axis=0)*S/9;dx=np.gradient(hs,axis=1)*S/9;l=.62+.30*np.clip(dy*.9-dx*.35,-1,1)+.35*(n-.5);return l,a
for i in range(4):kachel(*ballen(i+2,.75))
for i in range(2):
    l,a=ballen(i+9,.5,6,3.);k=rng.random((S//3+1,S//3+1)).repeat(3,0).repeat(3,1)[:S,:S];kachel(l*(.85+.3*k),a*(.55+.45*ss(.25,.6,k)))
# 22 Spritzer als Krone, 23 Tropfen
a=np.zeros((S,S));l=np.full((S,S),.8)
for i in range(13):
    q=(i-6)/6*1.15;sp=rng.uniform(.65,1.15)
    for k in range(26):
        t=k/25;px=math.sin(q)*t*.78*sp;py=-.75+math.cos(q)*t*1.35*sp-t*t*.62;r=.05*(1-t)+.018+(.022 if k>22 else 0);a=np.maximum(a,ss(r,r*.45,np.hypot(U-px,V-py))*(.95-.35*t))
a=np.maximum(a,.7*ss(.12,.0,np.abs(np.hypot(U/.72,(V+.78)/.16)-1)*.35));kachel(.75+.3*(V*.5+.5),a)
r=np.hypot(U,V*.8);kachel(.55+.6*ss(.35,.0,np.hypot(U+.18,V-.25)),ss(.55,.4,np.hypot(U*(1+.55*np.clip(V,0,1)),V*.72)))
# 24 Funke: heller Kern mit vier Strahlen, 25 Glut, 26 Blatt, 27 Schneeflocke, 28 Schneeball-Klumpen, 29 Splitter, 30 Lichthof, 31 Blütenblatt
r=np.hypot(U,V);k=np.exp(-(r/.10)**2)+.55*np.exp(-np.abs(U)*42)*ss(.95,.0,np.abs(V))**2+.55*np.exp(-np.abs(V)*42)*ss(.95,.0,np.abs(U))**2+.22*np.exp(-(r/.33)**2);kachel(np.clip(k,0,1),k)
n=fbm(U*3+4,V*3,0.,77,4);kachel(.4+.6*ss(.5,0,r)+.3*(n-.5),ss(.62+(n-.5)*.5,.12,r))
b=.44*np.clip(1-np.abs(V*.98)**2.1,0,1)**.85*(1+.12*np.sin(V*26));ad=np.exp(-np.abs(U)*30)*.45+.2*np.exp(-np.abs(((V*4-np.abs(U)*5)%1)-.5)*14)*ss(.0,.1,np.abs(U));kachel(.72+.22*fbm(U*4,V*4,0.,91,3)-ad*.6,np.maximum(ss(.0,.03,b-np.abs(U)),(np.abs(U+.02)<.022)*(V<-.8)*1.))
an=np.arctan2(V,U);s6=np.abs(((an/(math.pi/3))%1)-.5)*math.pi/3;s6=math.pi/6-s6;px=r*np.cos(s6);py=r*np.sin(s6);a=ss(.045,.02,py)*(px<.86)
for c,ln in((.3,.2),(.5,.24),(.7,.15)):
    dd=np.abs((px-c)*math.sin(math.pi/3)-py*math.cos(math.pi/3));al=(px-c)*math.cos(math.pi/3)+py*math.sin(math.pi/3);a=np.maximum(a,ss(.036,.014,dd)*(al>0)*(al<ln))
kachel(np.full((S,S),1.),np.maximum(a,ss(.17,.1,r)))
l,a=ballen(23,.3,5,2.6);kachel(.78+.35*(l-.5),ss(.78+(a-.5)*.25,.6,r))
b=.13*(1-np.abs(V)**3)+.05*(fbm(U*3,V*6,0.,55,3)-.5);kachel(.55+.5*fbm(U*24,V*2.5,0.,56,3),ss(0,.03,b-np.abs(U+.05*np.sin(V*3)))*(np.abs(V)<.93-.12*fbm(U*22,V*0,0.,57,2)))
kachel(np.ones((S,S)),np.exp(-(r/.3)**2)*.75+.25*ss(1,0,r)**2)
b=.5*np.clip(1-((V+.1)/.95)**2,0,1)**.6*(1-.25*np.clip(V,0,1));kachel(.8+.2*V-.12*np.exp(-np.abs(U)*18),ss(0,.05,b-np.abs(U)))
A=np.concatenate([np.concatenate(T[i*8:i*8+8],1) for i in range(4)],0);im=Image.fromarray((A*255+.5).astype(np.uint8),'RGBA');im.save('../game/fx.webp',quality=88,alpha_quality=88,method=6,exact=True)
bg=Image.new('RGBA',im.size,(40,60,90,255));bg.alpha_composite(im);bg.convert('RGB').resize((1536,768)).save('/tmp/fx.jpg',quality=90)
import os;print(len(T),os.path.getsize('../game/fx.webp')//1000,'kB')
