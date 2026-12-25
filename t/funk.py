# Wirkt jeder Schalter? Jede Einstellung einmal umstellen und das Bild vergleichen. funk.py handy|pc
from pw import *
import sys,io,numpy as np
from PIL import Image
serve();mo=sys.argv[1]=='handy'
with sync_playwright() as p:
    b,g=page(p,390 if mo else 640,700 if mo else 400,device_scale_factor=2 if mo else 1,is_mobile=mo,has_touch=mo);g.set_default_timeout(900000)
    g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async()=>{GAME.begin('welt',{mode:'welt',gr:1024,seed:7,orte:3,name:'T',pop:200,war:0,dis:0,season:0,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';GAME.tu('q',2);await new Promise(r=>setTimeout(r,1000));for(let i=0;i<200&&!V.hd();i++)await new Promise(r=>setTimeout(r,250));GAME.setSpeed(0);const v=S.villages[0];
    window.ort={dorf:[v.x,v.z,40,.7,.3],nah:[v.x,v.z,9,.7,.16],weit:[v.x,v.z,75,.7,.42]};const s=S.nearest(S.w.shore,v,()=>1,200);window.ort.nah2=[v.x+6,v.z+8,26,2.2,.4];window.ort.sonne=[s.x,s.z,30,2.03,.05];window.ort.see=[s.x,s.z,30,Math.atan2(v.x-s.x,v.z-s.z),.35];
    window.bild=(o,h)=>{S.t=Math.floor(S.t/300)*300+((h+17)%24)/24*300;S.weather={...S.weather,k:'klar',t:1e5,cloud:.3,rain:0,fog:0,wet:0,snow:0,wind:.2};const[x,z,d,yaw,pit]=ort[o];Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit,follow:0});V.cy=undefined;V.t=50;V.sf=0;V.sun.shadow.needsUpdate=true;if(V.post)V.post.voll=1;V.part.P.length=0;for(let i=0;i<2;i++){V.t=50+(window.zz=(window.zz||0)+.0007)%.05;GAME.step(.0001)}};return [V.hd(),V.quality]}"""))
    def bild(o,h):
        g.evaluate("([o,h])=>bild(o,h)",[o,h]);return np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('RGB')).astype(int)
    T=[('g.aa',0,'dorf',12),('g.sh',0,'dorf',15),('g.sh',4,'dorf',15),('g.ao',1,'dorf',12),('g.bl',0,'nah',22),('g.wo',0,'weit',12),('g.wo',1.5,'weit',12),('g.gr',1,'sonne',17),('g.hd',0,'nah',12),('g.we',0,'see',12),('g.sp',1,'see',12),('g.dof',1,'nah',12),('g.lod',.5,'nah2',12),('g.lod',2,'weit',12),('g.nb',0,'weit',12),('g.nb',2.5,'weit',12),('g.nd',.1,'nah2',12),('g.nd',3,'weit',12),('g.ud',.4,'dorf',12),('g.ud',5,'weit',12),('uf',0,'weit',12),('uf',2,'weit',12),('fr',.2,'weit',12),('fr',1,'weit',12),('gd',.1,'nah',12),('gd',2,'nah',12),('gr',.4,'dorf',12),('gr',2.5,'dorf',12),('g.hell',1.5,'dorf',12),('g.satt',.4,'dorf',12),('g.kon',1.5,'dorf',12),('g.vig',0,'dorf',12),('rs',.4,'dorf',12)]
    if len(sys.argv)>2:T=[t for t in T if t[0] in sys.argv[2].split(',')]
    B={}
    for f,w,o,h in T:
        k=0;bild(o,h);a=bild(o,h);c=bild(o,h);B[k]=(c,np.abs(a-c).mean())
        g.evaluate("([f,w])=>{if(f.startsWith('g.')){GAME.opt.g={...GAME.opt.g,[f.slice(2)]:w};GAME.tu('g',f.slice(2))}else GAME.tu(f,w)}",[f,w])
        if f=='g.hd':g.evaluate("()=>new Promise(r=>setTimeout(r,3000))")
        d=np.abs(bild(o,h)-B[k][0]).mean();n=f.replace('.','_');Image.fromarray(np.hstack([B[k][0],bild(o,h)]).astype('uint8')).resize((780,700)).save(f'/tmp/fk_{n}.png') if mo else 0;print(f'{f}={w} {o}: Unterschied {d:.2f} (Rauschen {B[k][1]:.2f})','' if d>B[k][1]*1.5+.05 else '  <<< WIRKT NICHT',flush=True)
        g.evaluate("()=>{GAME.opt.g={};GAME.tu('q',2);GAME.tu('uf',1)}")
        if f=='g.hd':g.evaluate("async()=>{for(let i=0;i<100&&!V.hd();i++)await new Promise(r=>setTimeout(r,250))}")
    b.close()
