#!/usr/bin/env python3
"""Rohgeometrie (roh.py) ins Spielformat. Alle Gebäude teilen sich einen Texturstapel.
Schreibt game/b/<name>.gz (mittel, fern), game/b/<name>_v.gz (voll), game/b/k*.webp n*.webp (Stapel) und game/haustab.js"""
import sys,os,glob,json,gzip,struct,pickle
import numpy as np
from PIL import Image
R='/home/claude/roh';T='/home/claude/bau2/t';G='/home/claude/dorf/game';O=G+'/b';os.makedirs(O,exist_ok=True);TS=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/ts.json'));DKG=3.36
GLATT={'lack':(.34,0),'matt':(.9,0),'keramik':(.14,0),'plast':(.4,0),'wasser':(.08,0),'schirm':(.1,0),'glas':(.06,.1),'licht':(.6,0),'scheibe':(.1,0),'weiss':(.8,0)}
F=sorted(glob.glob(R+'/*.pkl'));FP=sorted(glob.glob('/home/claude/rohp/*.pkl'));Z={}
for f in F+FP:
    a=pickle.load(open(f,'rb'))
    for m in a['mats']:
        if m['n'] not in GLATT and not any(os.path.exists(f'{T}/{m["n"]}.{e}') for e in('jpg','png')):print('ohne Bild:',m['n']);GLATT[m['n']]=(.8,0)
    n=np.bincount(a['lods'][0]['M'],minlength=len(a['mats']))
    for m,c in zip(a['mats'],n):
        if m['n'] not in GLATT:Z[m['n']]=Z.get(m['n'],0)+int(c)
def mittel(n):
    i=Image.open(f'{T}/{n}.jpg').crop((0,0,512,512)).resize((8,8),Image.BOX);return (np.asarray(i).reshape(-1,3).mean(0)/255)**2.2
# Seltene Sorten nehmen die ähnlichste häufige Schwester und gleichen den Farbton aus
ERS={}
for n,c in Z.items():
    b=n.split('_')[0]
    if c<110 and os.path.exists(f'{T}/{n}.jpg'):
        S=[k for k,q in Z.items() if q>=110 and k.split('_')[0]==b and os.path.exists(f'{T}/{k}.jpg')]
        if S:e=mittel(n);k=min(S,key=lambda k:np.abs(mittel(k)-e).sum());ERS[n]=(k,np.clip(e/np.maximum(mittel(k),1e-3),.5,1.8))
LA=['weiss']+sorted(k for k in Z if k not in ERS);LI={n:i for i,n in enumerate(LA)};ME={};print(len(LA),'Schichten',list(ERS))
def stapel():
    N=len(LA);S=4
    for q in range(0,N,16):
        K=Image.new('RGBA',(2048,2048),(255,255,255,255));B=Image.new('RGB',(1024,1024),(128,128,220))
        for j,n in enumerate(LA[q:q+16]):
            x,y=j%4,j//4
            if n=='weiss':continue
            if os.path.exists(f'{T}/{n}.png'):
                i=Image.open(f'{T}/{n}.png').convert('RGBA').resize((512,512),Image.LANCZOS);a=np.asarray(i).copy();m=a[...,3]>40;c=a[m][:,:3].mean(0) if m.any() else [90,120,60];a[a[...,3]<12,:3]=c;K.paste(Image.fromarray(a),(x*512,y*512));continue
            i=Image.open(f'{T}/{n}.jpg').convert('RGB');c=np.asarray(i.crop((0,0,512,512))).astype(float);o=np.asarray(i.crop((512,256,768,512))).astype(float);nm=np.asarray(i.crop((512,0,768,256)));ao=np.asarray(Image.fromarray(o[...,0].astype(np.uint8)).resize((512,512),Image.BICUBIC)).astype(float)/255
            c=np.clip(c*(1-.45*(1-ao[...,None])),0,255).astype(np.uint8);K.paste(Image.fromarray(c),(x*512,y*512));B.paste(Image.fromarray(np.stack([nm[...,0],nm[...,1],o[...,1].astype(np.uint8)],-1)),(x*256,y*256))
        K.save(f'{O}/k{q//16}.webp',quality=86,method=5,exact=True,alpha_quality=85);B.save(f'{O}/n{q//16}.webp',quality=88,method=5)
for n in LA:
    ME[n]=float((np.asarray(Image.open(f'{T}/{n}.jpg').convert('RGB').crop((512,256,768,512)))[...,2]/255).mean()) if os.path.exists(f'{T}/{n}.jpg') else 0
if '-t' in sys.argv or not os.path.exists(O+'/k0.webp'):stapel()
def netz(a,L,v,mass=None,arten=None):
    n=L['n'];M=a['mats'];mi=L['M'].astype(int);k=np.repeat(mi,3);P=L['P'].reshape(-1,3).astype(np.float64)+[v[0],0,v[1]]
    if mass is not None:P=P*mass[0]+mass[1]
    N=L['N'].reshape(-1,3);U=L['U'].reshape(-1,2).astype(np.float64).copy();C=L['C'].reshape(-1,3).astype(np.float64);W=L['W'].ravel();Tz=L['T'].ravel()
    A=np.zeros((len(M),9))
    for i,m in enumerate(M):
        nm=m['n'];to=[1,1,1];r,me=m['r'],m['me']
        if nm in GLATT:la=0;r,me=GLATT[nm];
        else:
            if nm in ERS:nm,to=ERS[nm]
            la=LI[nm];me=me*ME[nm]
        art=2 if m['sch'] else 1 if m['cd'] else 3 if m['n']=='licht' else 4 if m['n']=='glas' else 0
        c=np.array(m['c'])*to
        if art==3:c=np.array([1.,.62,.26])
        # Die hellblauen Bretter an den Fassaden sind nur eine Vorgabe der App
        if arten:art=arten.get(i,art)
        A[i]=[la,r,me,art,*c,m['dk']*(DKG*(TS.get(m['n'],1)*.6 if m['n'] in TS else 1)/2),0]
    B=A[k];dk=B[:,7]>0;U[dk]*=B[dk,7:8];rep=(B[:,3]==0)|(B[:,3]==3)|(B[:,3]==4);u3=U.reshape(-1,3,2);sh=np.floor(u3.min(1,keepdims=True)+1e-4);u3=np.where(rep.reshape(-1,3)[:,:1,None],u3-sh,u3);U=u3.reshape(-1,2)
    sp=np.ptp(u3,axis=1).max()
    C=C*B[:,4:7];w=B[:,3]==2;S=np.repeat(L['S'],3,0);co=np.zeros((n*3,4),np.uint8);co[:,:3]=np.round(np.sqrt(np.clip(C,0,1))*255);co[w,0]=np.round(np.clip(S[w,0],0,1)*255);co[w,1]=np.round(np.clip(S[w,1],0,1)*255);co[:,3]=np.round(np.clip(W,0,1)*255)
    lo,hi=P.min(0),P.max(0);d=np.maximum(hi-lo,1e-4);q=np.round((P-lo)/d*65535).astype('<u2');z=np.round(np.clip(Tz,0,1)*65535).astype('<u2')[:,None];nn=np.hstack([np.round(np.clip(N,-1,1)*127).astype(np.int8),np.zeros((n*3,1),np.int8)]);uv=np.round(np.clip(U,-15.99,15.99)*2048).astype('<i2');mt=np.zeros((n*3,4),np.uint8);mt[:,0]=B[:,0];mt[:,1]=np.round(np.clip(B[:,1],0,1)*255);mt[:,2]=np.round(np.clip(B[:,2],0,1)*255);mt[:,3]=B[:,3]+np.repeat(L['F'],3)*16
    roh=np.hstack([q.view(np.uint8).reshape(n*3,-1),z.view(np.uint8).reshape(n*3,-1),nn.view(np.uint8),uv.view(np.uint8).reshape(n*3,-1),co,mt]);# je Ecke 8+4+4+4+4 = 24 Byte
    o=np.argsort(np.repeat(L['T'].reshape(-1,3).min(1),3).reshape(-1,3)[:,0],kind='stable');roh=roh.reshape(n,3,24)[o].reshape(-1,24);V,ix,iv=np.unique(roh.view('V24').ravel(),return_index=True,return_inverse=True);g=np.argsort(ix);r=np.empty_like(g);r[g]=np.arange(len(g));I=r[iv.ravel()].astype('<u4');V=roh[ix[g]];m=len(V)
    e=lambda a,b:V[:,a:b].tobytes()
    return struct.pack('<II6f',m,n*3,*lo,*d)+e(0,8)+e(8,12)+e(12,16)+e(16,20)+e(20,24)+I.tobytes(),lo,hi,sp
TAB={};spm=0;nur=[x for x in sys.argv[1:] if x[0]!='-']
for f in F:
    n=os.path.basename(f)[:-4];a=pickle.load(open(f,'rb'));v=a['versatz'];q=a['auftrag'];out=[netz(a,L,v) for L in a['lods']]
    for x in out:spm=max(spm,x[3])
    if not nur or any(n.startswith(x) for x in nur) or not os.path.exists(f'{O}/{n}.gz'):
        open(f'{O}/{n}_v.gz','wb').write(gzip.compress(struct.pack('<I',len(out[0][0]))+out[0][0],9,mtime=0));open(f'{O}/{n}.gz','wb').write(gzip.compress(b''.join(struct.pack('<I',len(x[0]))+x[0] for x in out[1:]),9,mtime=0))
    lo=np.min([x[1] for x in out],0);hi=np.max([x[2] for x in out],0);te=a['teile'];r2=lambda x:round(float(x),2)
    w=dict(b=[r2(x) for x in (*lo,*hi)],n=[L['n'] for L in a['lods']])
    if q.get('art')=='haus':w.update(w=q['w'],d=q['d'],e=q['e'])
    D=[p for p in te if 'tuer' in p['t'] and not p.get('dk')];D.sort(key=lambda p:-p['p'][2]);S=[p for p in te if p['t']=='schornstein']
    if D:p=D[0];w['tu']=[r2(p['p'][0]+v[0]),r2(p['p'][1]),r2(p['p'][2]+v[1]),p['d'][0],p['d'][1]]
    if S:p=S[0];w['ra']=[r2(p['p'][0]+v[0]),r2(p['p'][1]+p['d'][1]),r2(p['p'][2]+v[1])]
    if any(v):w['v']=[r2(x) for x in v]
    # Wo wird wann gebaut? 48 Stellen in Baureihenfolge, damit die Leute am richtigen Platz stehen
    LM=np.isin(a['lods'][0]['M'],[i for i,m in enumerate(a['mats']) if m['n']=='licht'])
    if n.startswith('laterne') and LM.any():w['li']=[r2(x) for x in a['lods'][0]['P'][LM].reshape(-1,3).mean(0)]
    fo=a['folge'];w['fo']=[[round(x[0],3),r2(x[1]+v[0]),r2(x[2]),r2(x[3]+v[1])] for x in (fo if len(fo)<=48 else [fo[int(i*(len(fo)-1)/47)] for i in range(48)])]
    w['ph']=[[p['name'],round(p['bis'],3)] for p in a['ph']];TAB[n]=w
open(G+'/haustab.js','w').write('// Maße, Bauabschnitte und Baustellen der Modelle aus der Bauapp, geschrieben von tools/bauapp/packen.py\nexport const SCHICHTEN = '+str(len(LA))+';\nexport const HT = '+json.dumps(TAB,separators=(',',':'),ensure_ascii=False)+';\n')
print(len(TAB),'Modelle, größte Spanne je Dreieck',round(spm,1),sum(os.path.getsize(x) for x in glob.glob(O+'/*.webp'))//1000,'kB Texturen',sum(os.path.getsize(x) for x in glob.glob(O+'/*.gz'))//1000,'kB Netze',os.path.getsize(G+'/haustab.js')//1000,'kB Tabelle')

# ---------- Pflanzen: nah, mittel und fern in einer Datei. Jede Blattkarte bekommt eine Zufallszahl, nach der sie im Herbst fällt
def karten(L,ist):
    """Zusammenhängende Stücke unter den Blattdreiecken"""
    T=np.nonzero(ist)[0];P=np.round(L['P'].reshape(-1,3,3)[T],4);V,iv=np.unique(P.reshape(-1,3),axis=0,return_inverse=True);iv=iv.reshape(-1,3);el=np.arange(len(V))
    def f(x):
        while el[x]!=x:el[x]=el[el[x]];x=el[x]
        return x
    for a,b,c in iv:
        a,b,c=f(a),f(b),f(c);el[b]=a;el[f(c)]=a
    g=np.array([f(a) for a in iv[:,0]]);u,k=np.unique(g,return_inverse=True);return T,k,len(u)
def schnitt(L,w):
    o=dict(L);n=len(w)
    for k in('P','N','U','C','W','T','M','S','F'):o[k]=L[k][w].copy()
    o['n']=n;return o
PF={'bush_2':('bush_l',),'fern':('fern_l',),'heide':('heather_l',),'pilz':('mush',),'stamm':('deadlog',),'fels_2':('pebbles',),'schilf':('reed_l',),'weizen':('wheat_l',),'fels_0':('rock0',),'fels_1':('rock1',),'stumpf':('stump',),'klee':('klee',),'blume_0':('wblume0',),'blume_1':('wblume1',),'blume_3':('wblume2',),'totholz':('totholz',)}
ZH={'oak':6.6,'maple':6.5,'birch':7.2,'fir':6.6,'pine':6.7};out={};R_=np.random.default_rng(5)
def rein(nm,a,L,mass,arten=None):
    b,lo,hi,sp=netz(a,L,(0,0),mass,arten);out[nm]=b;return lo,hi
for f in FP:
    n=os.path.basename(f)[3:-4];a=pickle.load(open(f,'rb'));L0=a['lods'][0];cd=np.array([1 if m['cd'] else 0 for m in a['mats']]);b=cd[L0['M']]>0;P=L0['P'].reshape(-1,3)
    if n=='fest':continue
    if n.split('_')[0] in ZH:
        sp,i=n.split('_');h=P[:,1].max();s=ZH[sp]/h;mass=(np.array([s,s,s]),np.zeros(3));T,k,c=karten(L0,b);z=R_.random(c);L0['T']=L0['T'].copy();L0['T'][T]=z[k][:,None];L0['F'][:]=0;holz=np.nonzero(~b)[0]
        # Stamm und Äste als Stücke, nach Größe
        TH,kh,ch=karten(L0,~b);PH=L0['P'].reshape(-1,3,3)[TH];gr=np.array([np.ptp(PH[kh==j].reshape(-1,3),axis=0).max()*(1+3*(PH[kh==j][...,1].min()<.5)) for j in range(ch)]);rf=np.argsort(-gr)
        def gross(X,TT,kk,g):
            Q=X['P'].reshape(-1,3,3).astype(np.float64)
            for j in np.unique(kk):
                q=TT[kk==j];mi=Q[q].reshape(-1,3).mean(0);Q[q]=mi+(Q[q]-mi)*g
            X['P']=Q.reshape(-1,9).astype('<f4');return X
        rein(f'{sp}{i}_n',a,L0 if sp=='fir' else gross(dict(L0),T,k,1.42),mass)
        for suf,zb,zh in(('m',760 if sp!='fir' else 330,200),('g',330 if sp!='fir' else 250,84),('f',190 if sp!='fir' else 160,60)):
            anz=np.bincount(k,minlength=c);r=np.argsort(z);cs=np.cumsum(anz[r]);nk=max(1,int(np.searchsorted(cs,zb,'right')));nimm=np.zeros(c,bool);nimm[r[:nk]]=True;g=min(3.6,(c/max(1,nk))**.5*(1.02 if sp=='fir' else 1.36));w=T[nimm[k]];kk=k[nimm[k]];L=schnitt(L0,np.concatenate([w,np.zeros(0,int)]));Q=L['P'].reshape(-1,3,3).astype(np.float64)
            for j in np.unique(kk):
                q=kk==j;mi=Q[q].reshape(-1,3).mean(0);Q[q]=mi+(Q[q]-mi)*(g if sp!='fir' or suf in'fg' else 1)
            L['P']=Q.reshape(-1,9).astype('<f4');s_=0;hz=[]
            for j in rf:
                t=TH[kh==j]
                if s_+len(t)>zh and s_:
                    continue
                hz.append(t);s_+=len(t)
            H=schnitt(L0,np.concatenate(hz));M_={'n':L['n']+H['n']}
            for q in('P','N','U','C','W','T','M','S','F'):M_[q]=np.concatenate([H[q],L[q]])
            rein(f'{sp}{i}_{suf}',a,M_,mass);print(sp,i,suf,H['n'],L['n'],end=' | ')
        continue
    if n not in PF:continue
    nm=PF[n][0];w=np.arange(L0['n']);lo,hi=P.min(0),P.max(0)
    if n=='bush_2':
        fr=np.array([m['n'] in('lack','matt','weiss') or m['rk']=='fruit' for m in a['mats']]);x=fr[L0['M']];s=1.85/(hi-lo)[[0,2]].max();ms=(np.array([s]*3),np.array([0,-lo[1]*s-.06,0]))
        if x.any():
            F_=schnitt(L0,np.nonzero(x)[0]);T,k,c=karten(F_,np.ones(F_['n'],bool));z=R_.random(c);F_['T']=z[k][:,None].repeat(3,1).astype('<f4');F_['F'][:]=0;rein('berries',a,F_,ms,{i:5 for i in range(len(a['mats']))});print('Beeren',F_['n'])
        else: # Die Bauapp hat noch keine Beeren: kleine rote Früchte außen am Laub
            T,k,c=karten(L0,b);Q=L0['P'].reshape(-1,3,3)[T];mi=np.array([Q[k==j].reshape(-1,3).mean(0) for j in range(c)]);w_=np.linalg.norm(mi[:,[0,2]],axis=1)+mi[:,1]*.5;pl=mi[np.argsort(-w_+R_.random(c)*.35)[:46]];O_=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float);FA=[(0,2,4),(4,2,1),(1,2,5),(5,2,0),(4,3,0),(1,3,4),(5,3,1),(0,3,5)];n_=len(pl)*8;F_={q:L0[q][:1].repeat(n_,0).copy() for q in('P','N','U','C','W','T','M','S','F')};F_['n']=n_
            for j,p_ in enumerate(pl):
                rb=(.02+.008*R_.random())/s
                for h,fa in enumerate(FA):F_['P'][j*8+h]=(p_*1.03+O_[list(fa)]*rb).reshape(9);F_['N'][j*8+h]=O_[list(fa)].reshape(9)
                F_['T'][j*8:j*8+8]=R_.random()
            F_['C'][:]=np.tile([.55,.02,.03],3) if F_['C'].shape[1]==9 else np.tile([.55,.02,.03,0],3);F_['U'][:]=0;F_['W'][:]=0;F_['F'][:]=0;A2=dict(a);A2['mats']=[dict(m,cd=0,n='matt') for m in a['mats']];rein('berries',A2,F_,ms,{i:5 for i in range(len(a['mats']))});print('Beeren',n_)
        L0=schnitt(L0,np.nonzero(~x)[0]);b=cd[L0['M']]>0;T,k,c=karten(L0,b);Q=L0['P'].reshape(-1,3,3).astype(np.float64)
        for j in range(c):
            q=T[k==j];mi=Q[q].reshape(-1,3).mean(0);Q[q]=mi+(Q[q]-mi)*1.3
        L0['P']=Q.reshape(-1,9).astype('<f4')
    else:
        B={'fern':1.45,'heide':1.35,'pilz':.42,'stamm':2.4,'fels_2':1.35,'schilf':1.3,'weizen':.9,'fels_0':2.35,'fels_1':2.2,'stumpf':.74,'klee':1.0,'blume_0':.6,'blume_1':.75,'blume_3':.8,'totholz':1.7}[n];s=B/(hi-lo)[[0,2]].max();sy=s
        if n=='weizen':sy=.9/(hi[1]-lo[1])
        if n=='schilf':sy=1.45/(hi[1]-lo[1])
        if n=='stumpf':sy=.42/(hi[1]-lo[1])
        ms=(np.array([s,sy,s]),np.array([0,-lo[1]*sy-(.42 if n[:4]=='fels' and n!='fels_2' else .04),0]))
    if n=='stamm':
        ex=np.ptp(P,axis=0)
        if ex[2]>ex[0]:
            for q in('P','N'):
                X=L0[q].reshape(-1,3).copy();X[:,[0,2]]=np.stack([X[:,2],-X[:,0]],1);L0[q]=X.reshape(-1,9)
    L0['F']=np.zeros_like(L0['F'])
    if b.any():T,k,c=karten(L0,b);z=R_.random(c);L0['T']=L0['T'].copy();L0['T'][T]=z[k][:,None]
    x=rein(nm,a,L0,ms);print(nm,L0['n'],x[0].round(2),x[1].round(2))
    if n=='fels_1':
        C=dict(L0);C['C']=L0['C']*.16;rein('coalrock',a,C,ms);D=dict(L0);X=L0['P'].reshape(-1,3).copy();X[:,0]*=-1;D['P']=X.reshape(-1,3,3)[:,::-1].reshape(-1,9);Y=L0['N'].reshape(-1,3).copy();Y[:,0]*=-1;D['N']=Y.reshape(-1,3,3)[:,::-1].reshape(-1,9);D['U']=L0['U'].reshape(-1,3,2)[:,::-1].reshape(-1,6);D['C']=L0['C'].reshape(-1,3,3)[:,::-1].reshape(-1,9);rein('rock2',a,D,(ms[0]*[1.15,.8,1],ms[1]))
H=json.dumps(list(out)).encode();H+=b' '*(-len(H)%4);open(O+'/pflanzen.gz','wb').write(gzip.compress(struct.pack('<I',len(H))+H+b''.join(struct.pack('<I',len(b))+b for b in out.values()),9,mtime=0));print(len(out),'Pflanzennetze',os.path.getsize(O+'/pflanzen.gz')//1000,'kB')
