#!/usr/bin/env python3
"""Holt Rohgeometrie aus der Bauapp: roh.py plan.json ausgabe/ teil von
Je Asset drei Detailstufen (voll, mittel, fern) ohne gebackene Bilder, dafür mit Material je Dreieck, Tönung und Bauzeit je Einzelteil.
Die Bauapp selbst bleibt unverändert, der Zugriff läuft über eine Kopie (roh.html), die ein paar innere Funktionen nach außen reicht."""
import sys,os,json,base64,time,pickle
import numpy as np
from playwright.sync_api import sync_playwright
W='/home/claude/bau2'
def kopie():
    h=open(W+'/index.html').read();a='window.baukasten={';assert h.count(a)==1
    h=h.replace(a,a+'bauPlan,faerbe,weltBieger,feuerQuellen,FW,altArt,TS,CARD,T,mk,LODS,DKG,roles,')
    e="</script></body></html>";assert h.count(e)==1
    h=h.replace(e,"""
window.BAUO=q=>{let o;if(q.art)o=baukasten.auftrag(q);else o={v:2,st:'mittel',det:1,re:1,j:q.jahreszeit??1,age:q.alter??.12,moss:0,uv:1,n:'x',p:[]};const K=A;try{A={...o,sti:undefined,p:[]};const z=q.zeitalter??1,l=q.stufe??2;
 if(q.weg){const r=new RegExp(q.weg);o.p=o.p.filter(p=>!r.test(p.t+':'+(p.hk||'')))}
 if(q.xmax)o.p=o.p.filter(p=>p.p[0]<q.xmax);
 if(q.NUR){const x=q.w/2+.3,Z=q.d/2+.3;o.p=o.p.filter(p=>{const a=Math.abs(p.p[0]),b=p.p[2];if(/^(feuer|gestell|fels|deck|tisch|bank|liege|schirm2?|tonne|holzstapel|fass|kiste|beet|kuebel|saule|traeger|pergola|dreibein|fackel|karren)$/.test(p.t))return false;return a<x&&b>-Z&&(b<Z||/treppe|balkon|vordach|pultdach|laterne|tuer|schild|quader|wand|pfosten/.test(p.t)&&b<Z+1.6)})}
 id=5000;const plus=(q.plus||[]).map(([t,x,y,zz,r,d,ex])=>{const e=JSON.parse(JSON.stringify(ex||{})),m=e.m,f=e.f,qq=e.q;delete e.m;delete e.f;delete e.q;const p=mk(t,x,y,zz,((r||0)%360+360)%360,d||null,e);if(!d&&P[t])p.d=[...P[t][2]];if(t=='pfl'){p.v={a:'strauch',w:.75,h:50,b:50,d:50,k:50,bl:50,n:1,fz:0,bunt:0,...(e.v||{})};p.d=pflD(p.v);pflStoff(p)}p.s=e.s??(Math.abs(Math.round(x*131+zz*77+y*31))%9973);if(!e.roh&&t!='pfl')faerbe(p,e.z??z,l);if(m)p.m={...(p.m||{}),...m};if(f)p.f={...(p.f||{}),...f};if(p.t=='figur')p.fg={...person(5),g:'m',a:1,z:1,j:1};if(e.gold)for(const r of roles(p)){(p.m||(p.m={}))[r]='gold';if(p.f)delete p.f[r]}if(p.e==null)p.e=0;if(qq)p.q=qq;return p});o.p=[...o.p,...plus];
 if(q.mitte){let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const p of o.p){if(p.t=='pfl')continue;const h=hull(p);a=Math.min(a,h.min.x);b=Math.max(b,h.max.x);c=Math.min(c,h.min.z);d=Math.max(d,h.max.z)}const X=(a+b)/2,Y=(c+d)/2;o.versatz=[-X,-Y]}return o}finally{A=K}};
window.ROH=async(q,fest)=>{const KS=q.ks??2;const B=baukasten,o=BAUO(q),ab=u=>{const b=new Uint8Array(u.buffer,u.byteOffset,u.byteLength);let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));return btoa(s)};
 const lod=q.lods||[[{klein:.14,det:1},0],[{klein:.42,det:0,dk:1,LF:.85,pe:.05},0],[{klein:1.6,det:0,dk:1,LF:.3,pe:.5,vorn:1.2},1]],aus={lods:[],mats:[],T:[]},MI=new Map(),pOf=new Map(o.p.map(p=>[p.i,p])),merk={...B.LODS[KS]};
 for(const[def,fern]of lod){for(const k in B.LODS[KS])delete B.LODS[KS][k];Object.assign(B.LODS[KS],{det:.6,klein:.2},def);const L=B.lodTeile(o,KS);await Promise.all(L.map(x=>x.m.userData.ready));if(!q.offen)await B.verdeckt(L);
  const pl=B.bauPlan(L.filter(x=>pOf.has(x.pi)).map(x=>x.bi={p:pOf.get(x.pi),rk:x.sch?'zimmer':x.rk,kc:x.ex?.kc,cd:x.cd,P:x.g.attributes.position.array}));
  let n=0;for(const x of L){const c=x.g.attributes.position.count/3;for(let t=0;t<c;t++)if(!x.weg?.[t])n++}
  const P1=new Float32Array(n*9),N1=new Float32Array(n*9),U1=new Float32Array(n*6),C1=new Float32Array(n*9),W1=new Float32Array(n*3),T1=new Float32Array(n*3),M1=new Uint16Array(n),S1=new Float32Array(n*2),F1=new Uint8Array(n);let j=0;
  for(const x of L){const a=x.g.attributes,m=x.m,dk=x.ex?.dk?1:0,key=[m.name,x.cd||'',x.sch?1:0,dk,m.color.getHexString(),x.rk].join('|');let mi=MI.get(key);if(mi===undefined){mi=aus.mats.length;MI.set(key,mi);aus.mats.push({n:m.name,cd:x.cd||0,sch:x.sch?1:0,dk,c:m.color.toArray(),r:m.roughness,me:m.metalness,map:m.map?1:0,tr:m.transparent?1:0,e:m.emissive?m.emissive.toArray():0,rk:x.rk,t:pOf.get(x.pi)?.t})}
   const c=a.position.count/3;for(let t=0;t<c;t++){if(x.weg?.[t])continue;const k=x.bi?.K[t];for(let v=0;v<3;v++){const i=t*3+v,q9=j*3+v;for(let e=0;e<3;e++){P1[q9*3+e]=a.position.array[i*3+e];N1[q9*3+e]=a.normal.array[i*3+e];C1[q9*3+e]=a.color.array[i*3+e]}U1[q9*2]=a.uv.array[i*2];U1[q9*2+1]=a.uv.array[i*2+1];W1[q9]=a.wind?a.wind.array[i]:0;let z=k?k.t??0:0;if(k&&k.fl){const y=k.fl==1?1:2;z+=k.du*Math.min(1,Math.max(0,(a.position.array[i*3+y]-k.lo[y])/(k.hi[y]-k.lo[y]||1)))}T1[q9]=z}
    if(x.sch){S1[j*2]=a.uv2.array[t*6];S1[j*2+1]=a.uv2.array[t*6+1]}F1[j]=k?.fl?1:0;M1[j]=mi;j++}}
  aus.lods.push({n,P:ab(P1),N:ab(N1),U:ab(U1),C:ab(C1),W:ab(W1),T:ab(T1),M:ab(M1),S:ab(S1),F:ab(F1)});if(!aus.folge){aus.folge=pl.folge.map(a=>a.map(v=>+v.toFixed(3)));aus.ph=pl.ph}for(const x of L)x.g.dispose()}
 for(const k in B.LODS[KS])delete B.LODS[KS][k];Object.assign(B.LODS[KS],merk);
 aus.feuer=B.feuerQuellen(o.p,o.h);aus.teile=o.p.map(p=>({t:p.t,p:p.p,d:p.d,r:p.r,hk:p.hk,dk:p.dk,e:p.e}));aus.versatz=o.versatz||[0,0];return aus};
"""+e)
    open(W+'/roh.html','w').write(h)
def start(p):
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);pg=b.new_page(viewport={"width":900,"height":1000});pg.set_default_timeout(400000);pg.on("pageerror",lambda e:print("FEHLER",e,flush=True))
    def r(rt):
        u=rt.request.url
        if "three@0.180.0" in u:return rt.fulfill(path=W+"/node_modules/three"+u.split("three@0.180.0")[1],content_type="text/javascript",headers={"Access-Control-Allow-Origin":"*"})
        f=u.split("x.test/")[1].split("?")[0] if "x.test" in u else ""
        if f and os.path.exists(os.path.join(W,f)):return rt.fulfill(path=os.path.join(W,f))
        rt.abort()
    pg.route("**/*",r);pg.goto("http://x.test/roh.html");pg.wait_for_selector("#wait",state="detached",timeout=180000);return b,pg
def lade(aus):
    d=lambda s,t,k:np.frombuffer(base64.b64decode(s),t).reshape(-1,k) if k>1 else np.frombuffer(base64.b64decode(s),t)
    for L in aus['lods']:
        for k,t,z in(('P','<f4',9),('N','<f4',9),('U','<f4',6),('C','<f4',9),('W','<f4',3),('T','<f4',3),('M','<u2',1),('S','<f4',2),('F','u1',1)):L[k]=d(L[k],t,z)
    return aus
if __name__=='__main__':
    auf,ziel,teil,von=json.load(open(sys.argv[1])),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(ziel,exist_ok=True)
    if teil==0:kopie()
    else:time.sleep(2)
    with sync_playwright() as p:
        b,pg=start(p)
        for i,q in enumerate(auf):
            z=f"{ziel}/{q['datei']}.pkl"
            if i%von!=teil or os.path.exists(z) and '-f' not in sys.argv:continue
            t=time.time()
            try:a=lade(pg.evaluate("q=>ROH(q)",q))
            except Exception as x:print('SCHIEF',q['datei'],str(x)[:300],flush=True);continue
            a['auftrag']=q;pickle.dump(a,open(z,'wb'));print(q['datei'],[L['n'] for L in a['lods']],round(time.time()-t,1),'s',flush=True)
        b.close()
