# Grafikspeicher und Heap mitzählen: speicher.py handy|pc [q] [zeitalter]
from pw import *
import sys,json
mob=sys.argv[1]=='handy';q=int(sys.argv[2]) if len(sys.argv)>2 else None;serve(8166)
HOOK=r"""window.HOLD=1;(()=>{const P=WebGL2RenderingContext.prototype,TX=new Map(),BF=new Map(),RB=new Map();let act=0;const bd=new Map();const F={};const bpp=f=>{const g=WebGL2RenderingContext;return f===g.RGBA16F?8:f===g.RGBA32F?16:f===g.R8?1:f===g.RG8||f===g.R16F||f===g.RGB565?2:f===g.DEPTH_COMPONENT16?2:4};
const on=(n,fn)=>{const o=P[n];P[n]=function(...a){try{fn.call(this,a)}catch(e){}return o.apply(this,a)}};
on('activeTexture',a=>act=a[0]);on('bindTexture',a=>bd.set(act+':'+a[0],a[1]));const cur=t=>bd.get(act+':'+(t>=0x8515&&t<=0x851a?0x8513:t));
const put=(t,w,h,d,f,l)=>{const x=cur(t);if(!x)return;const o=TX.get(x)||{};o[(t>=0x8515&&t<=0x851a?t:0)+':'+l]=w*h*d*bpp(f);o.inf=o.inf||w+'x'+h+'x'+d+' '+f.toString(16);TX.set(x,o)};
on('texStorage2D',a=>{let w=a[3],h=a[4];for(let i=0;i<a[1];i++){put(a[0],w,h,1,a[2],i);w=Math.max(1,w>>1);h=Math.max(1,h>>1)}});on('texStorage3D',a=>{let w=a[3],h=a[4];for(let i=0;i<a[1];i++){put(a[0],w,h,a[5],a[2],i);w=Math.max(1,w>>1);h=Math.max(1,h>>1)}});
on('texImage2D',a=>{if(a.length>6)put(a[0],a[3],a[4],1,a[2],a[1]);else put(a[0],a[5]?.width||0,a[5]?.height||0,1,a[2],a[1])});on('texImage3D',a=>put(a[0],a[3],a[4],a[5],a[2],a[1]));on('deleteTexture',a=>TX.delete(a[0]));
const bb=new Map();on('bindBuffer',a=>bb.set(a[0],a[1]));on('bufferData',a=>{const b=bb.get(a[0]);if(b)BF.set(b,typeof a[1]==='number'?a[1]:a[1].byteLength)});on('deleteBuffer',a=>BF.delete(a[0]));let rb;on('bindRenderbuffer',a=>rb=a[1]);on('renderbufferStorage',a=>RB.set(rb,a[2]*a[3]*bpp(a[1])));on('renderbufferStorageMultisample',a=>RB.set(rb,a[1]*a[3]*a[4]*bpp(a[2])));on('deleteRenderbuffer',a=>RB.delete(a[0]));
let bi=0,bo=0;const cb=window.createImageBitmap;window.createImageBitmap=async(...a)=>{const i=await cb(...a);const s=i.width*i.height*4;bi+=s;bo++;const c=i.close.bind(i);i.close=()=>{bi-=s;bo--;c()};return i};
window.SP=()=>{const S=m=>[...m.values()].reduce((a,b)=>a+(typeof b==='number'?b:Object.entries(b).reduce((x,[k,v])=>k==='inf'?x:x+v,0)),0),L=[...TX.values()].map(o=>[Object.entries(o).reduce((x,[k,v])=>k==='inf'?x:x+v,0)/1e6,o.inf]).sort((a,b)=>b[0]-a[0]);const G={};for(const[m,i]of L){const g=G[i]||(G[i]=[0,0]);g[0]++;g[1]+=m}return{tex:S(TX)/1e6|0,nTex:TX.size,buf:S(BF)/1e6|0,nBuf:BF.size,rb:S(RB)/1e6|0,bitmaps:[bo,bi/1e6|0],heap:(window.gc&&gc(),performance.memory.usedJSHeapSize/1e6|0),gross:Object.entries(G).sort((a,b)=>b[1][1]-a[1][1]).slice(0,14).map(([k,v])=>k+' x'+v[0]+'='+v[1].toFixed(0))}}})();"""
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True,device_scale_factor=3) if mob else page(p,1920,1000);er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.set_default_timeout(400000);g.add_init_script(HOOK);g.goto('http://127.0.0.1:8166/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    S=lambda n:print(n,json.dumps(g.evaluate('SP()')),flush=True)
    S('geladen')
    if q is not None:g.evaluate("q=>GAME.tu('q',q)",q)
    g.evaluate("()=>{GAME.begin('welt',{mode:'welt',gr:1024,seed:9,orte:3,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.SS=GAME.S;GAME.step(.02);GAME.step(.02)}");g.wait_for_timeout(4000);g.evaluate("GAME.step(.02)");S('Start q='+str(g.evaluate('V.quality')))
    for i in range(3):
        g.evaluate("i=>{const v=SS.villages[i%SS.villages.length];Object.assign(V.C,{x:v.x,z:v.z,tx:v.x,tz:v.z,d:60,td:60});for(let k=0;k<4;k++)GAME.step(.03)}",i);g.wait_for_timeout(6000);g.evaluate("GAME.step(.02)");S('Dorf '+str(i))
    for r in range(2):
        g.evaluate("()=>{GAME.tu('q',(V.quality+1)%4);GAME.step(.02);GAME.tu('q',(V.quality+3)%4);GAME.step(.02)}");g.wait_for_timeout(3000);S('Umschalten '+str(r))
    g.evaluate("()=>{const x=V.r;let R=V.post&&V.post.render;if(V.post)V.post.render=()=>{};for(let i=0;i<400;i++){SS.tick(.1);if(i%20===0)GAME.step(.1)}if(V.post)V.post.render=R;GAME.step(.02)}");S('nach 40 s')
    import subprocess
    print('RSS',subprocess.run("ps -eo rss,args --sort=-rss|grep -E 'type=(renderer|gpu)'|head -3|cut -c1-90",shell=True,capture_output=True,text=True).stdout)
    print(er);b.close()
