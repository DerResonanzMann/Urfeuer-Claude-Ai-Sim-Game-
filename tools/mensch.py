#!/usr/bin/env python3
"""Zwei Grundfiguren (Mann, Frau) mit allen Kleidungsstücken, Hüten und Frisuren aus dem Figurengenerator der Bauapp.
Jedes Stück wird ein schaltbares Teil im Menschen-Netz des Spiels; Werkzeuge und Lasten kommen aus dem bisherigen Netz.
Ergebnis: game/mensch.gz (Kopf JSON + Rohdaten wie fein.gz) mit mannM, mannF, frauM, frauF (M mittel, F fein)"""
import json,base64,gzip,struct,sys,os
import numpy as np
from playwright.sync_api import sync_playwright
W='/home/claude/bau';D='/home/claude/dorf'
html=open(W+'/index.html').read()
for a,b in(("function kleidung(c){","function kleidung(c){if(window.KL)return{o:JSON.parse(JSON.stringify(window.KL)),M:{},F:{}};"),("function koerper(c){","function koerper(c){if(window.KO)return{h:1.77,b:1,haut:'#fff',haar:'#fff',auge:'#5a3b22',fr:'glatze',bart:0,nase:1,augen:1,kiefer:c.g=='w'?.93:1.04,...window.KO};"),("function mitSkelett(p,frisch){","window.BF=(p,q)=>{const g=new Geo(1),q0=Q;Q=q;baueFigur(g,p);Q=q0;const o={};for(const k in g.g){const G=g.g[k];o[k]={p:G.p,n:G.n,u:G.u,b:G.b}}return o};function mitSkelett(p,frisch){")):
    assert html.count(a)==1,a;html=html.replace(a,b)
J=json.load(open(D+'/game/models.json'))['human'];PT=dict(J['meta']['parts'])
for k in('kapu','bob','schwanz'):PT[k]=len(PT)
HAUT=(255,255,255)
# Teil: (Kleidung, Körper, {Rolle:(Farbplatz,Stoff,Farbe)}, Filter)
G=(200,160,60);X=lambda **k:k
SPEC=[
('base',X(sh='leder'),{},{'haut':(1,0,HAUT),'weissA':(0,0,(236,233,226)),'iris':(0,0,(78,54,34)),'pup':(0,0,(14,12,12)),'lip':(1,0,(226,170,160)),'braue':(4,0,(205,205,205)),'sh':(5,24,HAUT),'sohle':(0,0,(44,34,28))},None),
('torsoM',X(ob=X(ae=.55,sm=.86),sh='leder'),{},{'ob':(2,20,HAUT)},None),
('sleeve',X(ob=X(ae=1.95,sm=.86),sh='leder'),{},{'ob':(2,20,HAUT)},'arm'),
('trousers',X(un=X(bis=2),ob=X(ae=0,sm=.9),sh='leder'),{},{'un':(3,23,HAUT)},None),
('dress',X(ro=X(sm=.17,fl=.24),ob=X(ae=0,sm=.9),sh='leder'),{},{'ro':(3,20,HAUT)},None),
('skirt',X(ro=X(sm=.52,fl=.2),ob=X(ae=0,sm=.9),sh='leder'),{},{'ro':(3,22,HAUT)},None),
('tunic',X(ob=X(ae=0,sm=.67),un=X(bis=2),sh='leder'),{},{'ob':(2,20,HAUT)},'unten'),
('boots',X(sh='stiefel'),{},{'sh':(5,24,HAUT)},'schaft'),
('belt',X(gu=1,ob=X(ae=0,sm=.9),un=X(bis=2),sh='leder'),{},{'ac':(5,24,HAUT),'det':(0,0,G)},None),
('apron',X(sz=1,ro=X(sm=.3,fl=.245),ob=X(ae=0,sm=.9),sh='leder'),{},{'sz':(6,20,HAUT)},None),
('cloak',X(ja=X(t='umhang',sm=.4),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(6,22,HAUT),'det':(0,0,G)},None),
('fur',X(ja=X(t='umhang',sm=1.16),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(0,11,(150,118,88))},None),
('hood',X(hu='kapuze',sh='leder'),{},{'hu':(2,21,HAUT)},None),
('kapu',X(ja=X(t='kapujacke',sm=.86,ae=1.95),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(2,21,HAUT)},None),
('jacket',X(ja=X(t='jacke',sm=.84,ae=1.95),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(6,22,HAUT),'det':(0,0,(60,56,52))},None),
('mantel',X(ja=X(t='mantel',sm=.46,ae=1.95),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(6,22,HAUT),'det':(0,0,(70,60,50))},None),
('vest',X(ja=X(t='daune',sm=.95,ae=.02),ob=X(ae=0,sm=.9),sh='leder'),{},{'ja':(0,23,(92,100,76))},None),
('mail',X(we=1,ob=X(ae=0,sm=.9),sh='leder'),{},{'we':(0,7,(150,154,160))},None),
('hivis',X(we=1,ob=X(ae=0,sm=.9),sh='leder'),{},{'we':(0,23,(236,226,60)),'det':(0,0,(230,230,225))},None),
('schal',X(sc=1,ob=X(ae=0,sm=.9),ja=X(t='jacke',sm=.84,ae=.02),sh='leder'),{},{'ac':(7,21,HAUT)},None),
('handschuh',X(hs=1,sh='leder'),{},{'hs':(7,21,HAUT)},None),
('pudel',X(hu='muetze',sh='leder'),{},{'hu':(7,21,HAUT)},None),
('pelzhut',X(hu='fellmuetze',sh='leder'),{},{'hu':(5,11,(230,210,190))},None),
('strawhat',X(hu='strohhut',sh='leder'),{},{'hu':(0,7,(214,184,112)),'ac':(5,0,HAUT)},None),
('cap',X(hu='filzhut',sh='leder'),{},{'hu':(6,22,HAUT),'ac':(5,0,HAUT)},None),
('flatcap',X(hu='schieber',sh='leder'),{},{'hu':(5,22,HAUT)},None),
('ballcap',X(hu='kappe',sh='leder'),{},{'hu':(6,23,HAUT)},None),
('tophat',X(hu='melone',sh='leder'),{},{'hu':(0,0,(40,38,42)),'ac':(0,0,(88,40,40))},None),
('scarf',X(hu='kopftuch',sh='leder'),{},{'hu':(6,20,HAUT)},None),
('short',X(sh='leder'),X(fr='kurz'),{'haar':(4,0,HAUT)},None),('messy',X(sh='leder'),X(fr='locken'),{'haar':(4,0,HAUT)},None),('long',X(sh='leder'),X(fr='lang'),{'haar':(4,0,HAUT)},None),
('bun',X(sh='leder'),X(fr='dutt'),{'haar':(4,0,HAUT)},None),('braid',X(sh='leder'),X(fr='zopf'),{'haar':(4,0,HAUT)},None),('fringe',X(sh='leder'),X(fr='seite'),{'haar':(4,0,HAUT)},None),('bob',X(sh='leder'),X(fr='bob'),{'haar':(4,0,HAUT)},None),('schwanz',X(sh='leder'),X(fr='schwanz'),{'haar':(4,0,HAUT)},None),
('beard',X(sh='leder'),X(bart='voll'),{'haar':(4,0,HAUT)},None),('stubble',X(sh='leder'),X(bart='schnauz'),{'haar':(4,0,HAUT)},None),('longbeard',X(sh='leder'),X(bart='voll'),{'haar':(4,0,HAUT)},'lang')]
BM={0:[(0,1)],1:[(0,.5),(1,.5)],2:[(1,1)],3:[(1,.5),(2,.5)],4:[(2,1)],5:[(3,1)],6:[(4,1)],7:[(5,1)],8:[(6,1)],9:[(7,1)],10:[(8,1)],11:[(9,1)],12:[(10,1)],13:[(11,1)],14:[(12,1)],15:[(13,1)],16:[(14,1)]}
A0=[np.array(v) for v in([.166,1.402,-.01],[.2134,1.1261,-.012],[.2472,.8797,.033])];A1=[np.array(v) for v in([.175,1.4,0],[.2,1.13,0],[.21,.88,.012])]
def dreh(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def arme(P,N,B):
    """Arme aus der leicht abgespreizten Haltung der Bauapp auf die Gelenke des Spiels drehen"""
    for s,(o,u,h) in((1,(3,4,5)),(-1,(6,7,8))):
        m=np.array([s,1,1]);R1=dreh((A0[1]-A0[0])*m,(A1[1]-A1[0])*m);R2=dreh((A0[2]-A0[1])*m,(A1[2]-A1[1])*m);w1=B[:,o:o+1];w2=B[:,u:u+1]+B[:,h:h+1]
        P1=(P-A0[0]*m)@R1.T+A1[0]*m;P2=(P-A0[1]*m)@R2.T+A1[1]*m;P=P*(1-w1-w2)+P1*w1+P2*w2;N=N*(1-w1-w2)+N@R1.T*w1+N@R2.T*w2
    return P,N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
def alt():
    n=J['n'];b=lambda k:base64.b64decode(J[k]);P=np.frombuffer(b('p'),'<i2').reshape(-1,4)[:,:3]/32767*J['s'];N=np.frombuffer(b('nr'),'i1').reshape(-1,4)[:,:3]/127.;U=np.frombuffer(b('uv'),'<i2').reshape(-1,2)/32767*J['us'];return P,N,U,np.frombuffer(b('c'),'u1').reshape(-1,4),np.frombuffer(b('e'),'u1').reshape(-1,4),np.frombuffer(b('b'),'u1').reshape(-1,4),np.frombuffer(b('i'),'<u2').astype(int).reshape(-1,3)
ALT=alt();NEU={s[0] for s in SPEC}|{'torsoF'}
def bauen(pg,g,q):
    V=[[] for _ in range(6)];I=[];o=0
    for name,kl,ko,rollen,fil in SPEC:
        if g=='w' and name in('beard','stubble','longbeard'):continue
        R=pg.evaluate("([kl,ko,g,q])=>{window.KL=kl;window.KO=ko;const p={t:'figur',p:[0,0,0],r:0,s:1,d:[.62,1.77,.4],fg:{g,a:1,z:3,j:1,s:1,k:1}};return BF(p,q)}",[kl,ko,g,q]);pid=PT[name]
        for ro,(slot,tex,col) in rollen.items():
            if ro not in R:
                if ro!='det':print('fehlt',g,name,ro)
                continue
            r=R[ro];P=np.array(r['p']).reshape(-1,3);N=np.array(r['n']).reshape(-1,3);U=np.array(r['u']).reshape(-1,2);B=np.zeros((len(P),16))
            for i,b in enumerate(r['b']):
                for k,w in b:
                    for k2,w2 in BM[k]:B[i,k2]+=w*w2
            B/=np.maximum(B.sum(1,keepdims=True),1e-6)
            if ro=='ja' and name in('cloak',):
                t=np.clip((1.36-P[:,1])/.3,0,1)*np.clip((-P[:,2]+.02)/.08,0,1);B*=(1-t)[:,None];B[:,15]+=t
            T=np.arange(len(P)).reshape(-1,3);Y=P[:,1][T]
            if fil=='arm':T=T[(B[:,3:9].sum(1)[T].min(1)>.3)&(np.abs(P[:,0])[T].min(1)>.1)]
            elif name=='base' and ro=='haut':arm_=B[:,3:9].sum(1)[T].max(1)>.3;T=T[~((Y.min(1)>.88)&(Y.max(1)<1.447)&~(arm_&(Y.max(1)<1.31)))]
            elif fil=='unten':T=T[Y.min(1)<1.03]
            elif fil=='schaft':T=T[Y.max(1)>.11]
            elif fil=='lang':d=np.maximum(0,1.565-P[:,1]);P[:,1]-=d*2.6;P[:,2]+=d*.25
            P,N=arme(P,N,B);top=np.argsort(-B,1)[:,:2];wa=np.take_along_axis(B,top,1);w=wa[:,0]/np.maximum(wa.sum(1),1e-6)
            sk=np.stack([top[:,0],top[:,1],np.round(w*255),np.zeros(len(P))],1)
            # gleiche Ecken zusammenlegen
            K=np.round(np.hstack([P*2500,N*24,U*400,sk/[1,1,16,1]])).astype(np.int64);K=K[T.ravel()];_,fi,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);fi=T.ravel()[fi];inv=inv.reshape(-1,3);inv=inv[(inv[:,0]!=inv[:,1])&(inv[:,1]!=inv[:,2])&(inv[:,0]!=inv[:,2])]
            n=len(fi);ao=np.clip(212+43*(N[fi][:,1]*.5+.5),0,255);V[0].append(P[fi]);V[1].append(N[fi]);V[2].append(U[fi]*(3 if tex>=20 else 1));V[3].append(np.hstack([np.tile(col,(n,1)),ao[:,None]]));V[4].append(np.tile([tex,0,slot,pid],(n,1)));V[5].append(sk[fi]);I.append(inv+o);o+=n
    P,N,U,C,E,B,F=ALT;keep=[i for k,i in PT.items() if k not in NEU and i<78];m=np.isin(E[:,3],keep);mp=np.cumsum(m)-1;V[0].append(P[m]);V[1].append(N[m]);V[2].append(U[m]);V[3].append(C[m]);V[4].append(E[m]);V[5].append(B[m]);I.append(mp[F[m[F].all(1)]]+o);o+=m.sum()
    return [np.vstack(v) for v in V],np.vstack(I)
H={};BB=bytearray()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=b.new_page();pg.set_default_timeout(300000);pg.on('pageerror',lambda e:print('FEHLER',e))
    def r(rt):
        u=rt.request.url
        if 'three@0.180.0' in u:return rt.fulfill(path=W+'/node_modules/three'+u.split('three@0.180.0')[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
        f=u.split('x.test/')[1].split('?')[0] if 'x.test' in u else ''
        if 'x.test' in u and not f:return rt.fulfill(body=html,content_type='text/html')
        if f and os.path.exists(W+'/'+f):return rt.fulfill(path=W+'/'+f)
        rt.abort()
    pg.route('**/*',r);pg.goto('http://x.test/');pg.wait_for_selector('#wait',state='detached',timeout=180000)
    for nm,g,q in(('mannM','m',.42),('frauM','w',.42),('mannF','m',1.25),('frauF','w',1.25)):
        (P,N,U,C,E,B),I=bauen(pg,g,q);assert len(P)<65536,len(P);sc=float(np.abs(P).max());us=float(max(1,np.abs(U).max()));h=dict(n=len(P),s=sc,us=us,meta=dict(skin=1,parts=PT,pivots=J['meta']['pivots']));z=np.zeros((len(P),1))
        for k,a,t in(('p',np.hstack([np.round(P/sc*32767),z]),'<i2'),('nr',np.hstack([np.round(np.clip(N,-1,1)*127),z]),'i1'),('uv',np.round(U/us*32767),'<i2'),('c',np.clip(C,0,255),'u1'),('e',np.clip(E,0,255),'u1'),('b',np.clip(B,0,255),'u1'),('i',I,'<u2')):
            x=np.ascontiguousarray(a.astype(t)).tobytes();h[k]=[len(BB),len(x)];BB+=x
            while len(BB)%4:BB.append(0)
        H[nm]=h;body=I[np.isin(E[I[:,0],3],[0])];print(nm,len(P),'Ecken',len(I),'Dreiecke, davon Körper',len(body))
    b.close()
j=json.dumps(H,separators=(',',':')).encode();z=gzip.compress(struct.pack('<I',len(j))+j+bytes(BB),9,mtime=0);open(D+'/game/mensch.gz','wb').write(z);print(len(z)//1000,'kB')
