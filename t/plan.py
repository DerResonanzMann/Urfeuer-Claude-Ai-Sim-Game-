import json,math,sys
from PIL import Image,ImageDraw
d=json.load(open('/tmp/plan.json'));vi=int(sys.argv[1]) if len(sys.argv)>1 else 0;K=float(sys.argv[2]) if len(sys.argv)>2 else 6;S=1100;v=d['V'][vi] if vi>=0 else {'x':0,'z':0};im=Image.new('RGB',(S,S));px=im.load()
def P(x,z):return ((x-v['x'])*K+S/2,(z-v['z'])*K+S/2)
for j in range(0,S,5):
    for i in range(0,S,5):
        x=(i-S/2)/K+v['x'];z=(j-S/2)/K+v['z'];a=int((x+320)/4);b=int((z+320)/4);h=d['H'][b*160+a] if 0<=a<160 and 0<=b<160 else 20
        c=(70,120,190) if h<0 else (int(120+h*5),int(165+h*2),100)
        for q in range(5):
            for w in range(5):
                if i+q<S and j+w<S:px[i+q,j+w]=c
g=ImageDraw.Draw(im)
for t in d['V']:
    for r in t['r']:
        w={'str':[3.2,3.8,6.6],'weg':[1.8,2.2,2.2],'zu':[1.4,1.5,1.6]}[r[0]][r[2]];p=[P(*q) for q in r[3]]
        if len(p)>1:g.line(p,fill=(200,170,120) if r[2]==0 else (190,190,190) if r[2]==1 else (90,90,95),width=max(1,int(w*K)));
        if r[1]<len(r[3]) and len(p)>1:g.line(p,fill=(255,240,0),width=1)
        for D in r[4] or []:g.line(p[D[0]:D[1]+1],fill=(150,60,20),width=max(2,int(5*K)))
for r in d['rails']:g.line([P(*q) for q in r],fill=(20,20,20),width=max(2,int(1.6*K)))
for t in d['V']:
    for b in t['b']:
        k,x,z,r,w,dd,ok=b;c,s=math.cos(r),math.sin(r);q=[P(x+u*c+f*s,z-u*s+f*c) for u,f in((-w/2,-dd/2),(w/2,-dd/2),(w/2,dd/2),(-w/2,dd/2))]
        g.polygon(q,fill=(150,110,50) if k=='feld' else (200,80,60) if ok else (240,210,190),outline=(40,20,10))
        if K>3 and w>2:g.text(P(x,z),k[:6],fill=(255,255,255),anchor='mm')
    for c in t['c']:x,y=P(c[0],c[1]);g.ellipse((x-6,y-6,x+6,y+6),fill=(255,220,0))
im.save(sys.argv[3] if len(sys.argv)>3 else 'plan.png')
