#!/usr/bin/env python3
"""Bauapp-Häuser ins Spielformat: haus.py rohordner. Je Haus: Netze (gz), Farbtextur mit Ausschnitt, Normale+Rauheit, Fensterlicht.
Schreibt game/h/* und die Maßtabelle game/haustab.js"""
import sys,os,json,io,gzip,struct,glob
sys.path.insert(0,'/home/claude/bau/kit')
from einslot import lies,acc
from PIL import Image
import numpy as np
R=sys.argv[1];G='/home/claude/bau/rohg';O='/home/claude/dorf/game/h';TAB={}
def bild(j,B,t):
    if not t:return None
    v=j['bufferViews'][j['images'][j['textures'][t['index']]['source']]['bufferView']];return Image.open(io.BytesIO(B[v.get('byteOffset',0):][:v['byteLength']]))
def netz(f,off):
    j,B=lies(f);p=j['meshes'][0]['primitives'][0];X=lambda k:acc(j,B,p['attributes'][k]).astype(np.float64);t=np.zeros(3)
    for n in j['nodes']:
        if 'mesh' in n:t=np.array(n.get('translation',[0,0,0]))
    P=X('POSITION')+t+np.array(off);N=X('NORMAL');U=X('TEXCOORD_0');I=acc(j,B,p['indices']).ravel().astype(np.uint32);return P,N,U,I,j,B
def packe(P,N,U,I):
    lo,hi=P.min(0),P.max(0);d=np.maximum(hi-lo,1e-4);q=np.round((P-lo)/d*65535).astype('<u2');n=np.round(np.clip(N,-1,1)*127).astype(np.int8);n=np.hstack([n,np.zeros((len(n),1),np.int8)]);u=np.round(np.clip(U,0,1)*65535).astype('<u2')
    return struct.pack('<II6f',len(P),len(I),*lo,*d)+q.tobytes()+(b'\0'*(-len(q)*6%4))+n.tobytes()+u.tobytes()+I.astype('<u4').tobytes()
def tex(j,B,n,S,teil=''):
    m=j['materials'][0];r=m['pbrMetallicRoughness'];b=bild(j,B,r['baseColorTexture']).convert('RGBA');nm=bild(j,B,m.get('normalTexture'));mr=bild(j,B,r.get('metallicRoughnessTexture'));em=bild(j,B,m.get('emissiveTexture'))
    a=np.asarray(b).copy();w=b.size
    if nm:
        N=np.asarray(nm.convert('RGB').resize(w));M=np.asarray(mr.convert('RGB').resize(w)) if mr else None;C=np.stack([N[...,0],N[...,1],M[...,1] if M is not None else np.full(w[::-1],230,np.uint8)],-1);C=Image.fromarray(C)
    # Rand der Ausschnitte: Farbe unter den durchsichtigen Stellen auffüllen
    im=Image.fromarray(a)
    for s in S:
        x=im.resize((s,s),Image.BOX) if s!=w[0] else im;k='' if s==S[0] else 's';x.save(f'{O}/{n}{teil}_a{k}.webp',quality=82,method=4,exact=True,alpha_quality=80)
        if nm and teil!='_l':(C.resize((s,s),Image.BOX) if s!=w[0] else C).save(f'{O}/{n}{teil}_b{k}.webp',quality=80,method=4)
    if em and not teil:em.convert('RGB').resize((512,512),Image.BOX).save(f'{O}/{n}_e.webp',quality=70,method=4);return True
for f in sorted(glob.glob(R+'/*.info.json')+glob.glob(G+'/*.info.json')):
    n=os.path.basename(f)[:-10];R=os.path.dirname(f);g=n[0]=='g';J=json.load(open(f));I=J['info'];q=J['auftrag'];doc=json.loads(json.load(open(f'{R}/{n}.asset.json'))['data']);out=b'';teile=[]
    if n[4:] and n.startswith('mfh') and '_z0_' in n and '_s3' not in n:continue
    for t,suf in(('haus',''),('lod1','_LOD1'),('fassade','_fassade')):
        if t not in I or not os.path.exists(f'{R}/{n}{suf}.glb'):continue
        P,N,U,X,j,B=netz(f'{R}/{n}{suf}.glb',I[t]['off']);b=packe(P,N,U,X);out+=struct.pack('<I',len(b))+b;teile.append(t)
        if t=='haus':bb=(P.min(0),P.max(0))
        if not os.path.exists(f'{O}/{n}.gz') or '-f' in sys.argv:tex(j,B,n,{'haus':[1024,512] if g else [2048,1024],'lod1':[256],'fassade':[512]}[t],{'haus':'','lod1':'_l','fassade':'_f'}[t])
    open(f'{O}/{n}.gz','wb').write(gzip.compress(out,9,mtime=0))
    T=[p for p in doc['p'] if 'tuer' in p['t'] and not p.get('dk')];T.sort(key=lambda p:-p['p'][2]);S=[p for p in doc['p'] if p['t']=='schornstein']
    w=dict(b=[round(float(v),2) for v in (*bb[0],*bb[1])],w=0 if g else q['w'],d=0 if g else q['d'],e=1 if g else q['e'],t=''.join(t[0] for t in teile))
    if T:p=T[0];w['tu']=[round(v,2) for v in (p['p'][0],p['p'][1],p['p'][2],p['d'][0],p['d'][1])]
    if S:p=S[0];w['ra']=[round(p['p'][0],2),round(float(bb[1][1])-.1,2),round(p['p'][2],2)]
    TAB[n]=w
open('/home/claude/dorf/game/haustab.js','w').write('// Maße der Häuser aus der Bauapp, geschrieben von tools/haus.py\nexport const HT = '+json.dumps(TAB,separators=(',',':'))+';\n')
print(len(TAB),'Häuser',sum(os.path.getsize(x) for x in glob.glob(O+'/*'))//1000000,'MB')
