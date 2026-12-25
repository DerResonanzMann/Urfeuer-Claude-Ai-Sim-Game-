# last3.py zeitalter stufe saison schnee uhr: was kostet am Handy wie viel (Rechenzeit ohne Grafikkarte als Maß)
import sys
A,Q,SE,SN,UH=sys.argv[1:6];sys.argv=['x','/home/claude/dorf','l3',A,'handy'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:500],flush=True) if m.type=='error' else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate(f"()=>{{V.setQ({Q});for(let i=0;i<900&&Math.abs(S.season-{SE})>.03;i++)S.kal+=30;zeit({UH});S.weather={{...S.weather,k:'klar',t:1e5,wind:.4,ground:{SN},snow:0,cloud:.2}};blick(v.x,v.z,26,.6,.35)}}");shot('bild')
    print(g.evaluate("""async()=>{const gl=V.r.getContext(),px=new Uint8Array(4),sh=V.sun.shadow;sh.autoUpdate=false;malen(1);GAME.step(.001);const P=V.post,ren=P.render.bind(P);
    const mess=(vor,n=2)=>{const L=[];for(let i=0;i<n+1;i++){sh.needsUpdate=!!vor;P.voll=1;const t=performance.now();ren(V.sc,V.cam);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);L.push(performance.now()-t)}L.shift();return Math.round(Math.min(...L))};
    const out={px:[V.r.domElement.width,V.r.domElement.height],split:P.split,alles:mess(0),mitSchatten:mess(1)};const PR=x=>{V.r.setPixelRatio(x);V.resize_=1;const p=V.r.getPixelRatio();V.r.setSize(V.w,V.hh,false);V.post.size(Math.floor(V.w*p),Math.floor(V.hh*p))};PR(.25);out.klein=mess(0);const basis={};PR(1.6);out.gross=mess(0);const G=new Map();V.sc.traverse(o=>{if((o.isMesh||o.isPoints)&&o.visible&&(o.count===undefined||o.count>0)&&o.layers.mask){const m=[].concat(o.material)[0];let k=m.customProgramCacheKey&&m.onBeforeCompile?m.customProgramCacheKey():'';if(k.length>24||!k)k=m.type+'|'+(o.name||'')+'|'+(m.name||'')+'|'+o.constructor.name;(G.get(k)||G.set(k,[]).get(k)).push(o)}});
    const R=[];for(const[k,L]of G){const ms=L.map(o=>o.layers.mask);let tri=0;L.forEach(o=>{const ix=o.geometry.index,c=ix?ix.count:o.geometry.attributes.position?.count||0;tri+=c/3*(o.isInstancedMesh?o.count:o.geometry.instanceCount<1e9?o.geometry.instanceCount||1:1);o.layers.mask=0});const x_=mess(0,2);L.forEach((o,i)=>o.layers.mask=ms[i]);R.push([k.slice(0,70),mess(0,2)-x_,L.length,tri|0]);L.forEach((o,i)=>o.layers.mask=ms[i])}
    {const L=[];V.sc.traverse(o=>{if(o.isMesh||o.isPoints){L.push([o,o.layers.mask]);o.layers.mask=0}});out.post=mess(0);L.forEach(([o,m])=>o.layers.mask=m)}
    R.sort((a,b)=>b[1]-a[1]);return JSON.stringify(out)+'\\\\n'+R.slice(0,18).map(r=>r.join('  ')).join('\\\\n')}"""))
    b.close()
''')
