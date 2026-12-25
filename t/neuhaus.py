# Vorher/Nachher: Häuser des Spiels neben denen aus der Bauapp, gleiches Licht. Das Spiel selbst bleibt unverändert
from pw import *
import sys
serve();A='/tmp/aus15'
JS='''async()=>{const T=await import('three'),{U}=await import('/game/gfx.js');window.lade=async u=>{const b=await(await fetch(u)).arrayBuffer(),d=new DataView(b),l=d.getUint32(12,true),j=JSON.parse(new TextDecoder().decode(new Uint8Array(b,20,l))),o=28+l,G=new T.Group();
const im=async(i,s)=>{if(i===undefined)return null;const q=j.images[j.textures[i.index].source],v=j.bufferViews[q.bufferView],t=new T.Texture(await createImageBitmap(new Blob([new Uint8Array(b,o+(v.byteOffset||0),v.byteLength)],{type:q.mimeType})));t.flipY=false;t.anisotropy=8;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;if(s)t.colorSpace=T.SRGBColorSpace;t.needsUpdate=true;return t};
const ac=(i,C)=>{const a=j.accessors[i],v=j.bufferViews[a.bufferView];return new C(b.slice(o+(v.byteOffset||0)+(a.byteOffset||0),o+(v.byteOffset||0)+(a.byteOffset||0)+a.count*({SCALAR:1,VEC2:2,VEC3:3,VEC4:4})[a.type]*C.BYTES_PER_ELEMENT))};
for(const m of j.meshes)for(const p of m.primitives){const g=new T.BufferGeometry();for(const[k,n,s]of[['POSITION','position',3],['NORMAL','normal',3],['TEXCOORD_0','uv',2]])if(p.attributes[k]!==undefined)g.setAttribute(n,new T.BufferAttribute(ac(p.attributes[k],Float32Array),s));g.setIndex(new T.BufferAttribute(ac(p.indices,j.accessors[p.indices].componentType===5125?Uint32Array:Uint16Array),1));const M=j.materials[p.material],r=M.pbrMetallicRoughness||{},mr=await im(r.metallicRoughnessTexture),f=r.baseColorFactor||[1,1,1,1];const mt=new T.MeshStandardMaterial({map:await im(r.baseColorTexture,1),normalMap:await im(M.normalTexture),roughnessMap:mr,metalnessMap:mr,roughness:r.roughnessFactor??1,metalness:r.metallicFactor??1,alphaTest:M.alphaMode==='MASK'?M.alphaCutoff:0,transparent:M.alphaMode==='BLEND',opacity:f[3]});mt.color.setRGB(f[0],f[1],f[2]);mt.onBeforeCompile=s=>{Object.assign(s.uniforms,U)};const h=new T.Mesh(g,mt);h.castShadow=h.receiveShadow=true;h.frustumCulled=false;G.add(h)}return G}}'''
with sync_playwright() as p:
    b,g=page(p,1200,640);g.set_default_timeout(500000);g.route('**/neu/*',lambda r:r.fulfill(path=A+'/'+r.request.url.split('/')[-1]))
    g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async()=>{GAME.begin('leer',{mode:'leer',gr:1024,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';GAME.tu('q',3);for(let i=0;i<400&&!V.hd();i++)await new Promise(r=>setTimeout(r,250));
    const W=S.w;let best=null;for(let i=0;i<4000;i++){const x=(Math.random()-.5)*700,z=(Math.random()-.5)*700;let m=99,M=-99;for(let a=0;a<9;a++){const h=W.h(x+(a%3-1)*32,z+((a/3|0)-1)*22);m=Math.min(m,h);M=Math.max(M,h)}if(m>2&&(!best||M-m<best.d))best={x,z,d:M-m}}window.P=best;for(const t of W.trees)if(Math.hypot(t.x-best.x,t.z-best.z)<75){t.st=3;S.emit('tree',{t})}for(const r of W.rocks)if(Math.hypot(r.x-best.x,r.z-best.z)<60){r.n=0;S.emit('rock',{o:r})}W.bushes?.forEach?.(b=>{if(Math.hypot(b.x-best.x,b.z-best.z)<60)b.st=3});
    const y=W.h(best.x,best.z);window.Y=y;S.weather={...S.weather,k:'klar',t:1e5,cloud:.1,rain:0,fog:0,wet:0,snow:0,wind:.2};S.t=Math.floor(S.t/300)*300+((10+17)%24)/24*300;GAME.setSpeed(0);return [best,Object.keys(V.bp).filter(k=>/villa|town|house|hut|tent/.test(k)).join(),V.hd()]}"""))
    g.evaluate(JS)
    g.evaluate("""()=>{window.neue=[];window.alt=[];const put=V.bp.house_a.put;window.zeige=async(L,d,yaw,pit,dy=0)=>{for(const h of neue)V.sc.remove(h);neue.length=0;alt=[];for(const q of L){const x=P.x+q.x,z=P.z+(q.z||0),y=S.w.h(x,z);if(q.u){const h=await lade('/neu/'+q.u+'.glb');h.position.set(x,y,z);h.rotation.y=q.r||0;h.scale.setScalar(q.s||1);V.sc.add(h);neue.push(h)}else alt.push({...q,x:x,y,z})}
      Object.assign(V.C,{x:P.x,z:P.z,tx:P.x,tz:P.z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit,follow:0});V.cy=undefined;V.bd=1;for(let i=0;i<5;i++){V.sun.shadow.needsUpdate=true;V.bd=1;GAME.step(.02)}};
      }""")
    g.evaluate("""()=>{GAME.tu('gd',.1);const v=S.mkVillage(P.x+260,P.z,{});window.bau=(L)=>{for(const b of v.b.filter(b=>b.k!=='feuer')){v.b.splice(v.b.indexOf(b),1)}for(const p of S.people.slice()){p.x=P.x+500}for(const q of L.filter(q=>q.k)){const b=S.place(v,q.k,P.x+q.x,P.z+(q.z||0),q.r||0,true);if(q.m!==undefined)b.m=q.m}for(const q of L.filter(q=>q.p)){const p=S.mkPerson({v,x:P.x+q.x,z:P.z+(q.z||0),age:25});p.x=P.x+q.x;p.z=P.z+(q.z||0);p.rot=0;p.cool=1e9}V.bd=1}}""")
    Z=['Fruehzeit','Mittelalter','Industriezeit','Moderne','Zukunft']
    # Alle 15 Stufen: gleicher Ausschnitt je Zeitalter
    for z in range(5):
        x=[-15,0,15] if z==0 else [-17,0,18] if z==1 else [-20,0,21] if z==2 else [-25,0,26]
        g.evaluate("async([L,d])=>{bau([]);await zeige(L,d,.12,.24)}",[[dict(u=f'h{z}{t+1}',x=x[t]) for t in range(3)],[38,46,54,64,64][z]]);g.screenshot(path=f'/tmp/st{z}.png');print('Stufe',z,flush=True)
    # Vorher/Nachher auf gleichem Bauplatz, daneben ein Mensch
    for n,(k,m,u,w) in enumerate([('zelt',0,'h01',3.4),('huette',0,'h11',5),('haus',1,'h13',5.8),('stadthaus',0,'h23',6.2),('villa',0,'h33',8.2)]):
        for j,L in enumerate(([dict(k=k,m=m,x=0),dict(p=1,x=w/2+1.6,z=3)],[dict(u=u,x=0,s='S'),dict(p=1,x=w/2+1.6,z=3)])):
            sk=dict(h01=.5,h11=.62,h13=.62,h23=.55,h33=.55)[u]
            for q in L:
                if q.get('s'):q['s']=sk
            g.evaluate("async([L,d])=>{bau(L);await zeige(L.filter(q=>q.u),d,.5,.3)}",[L,[10,13,15,16,18][n]]);g.screenshot(path=f'/tmp/vn{n}{j}.png')
        print('Paar',n,flush=True)
    b.close()
