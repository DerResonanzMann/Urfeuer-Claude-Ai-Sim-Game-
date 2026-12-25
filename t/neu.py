# Dorf mit neuen Häusern: neu.py zeitalter [handy] -> /tmp/neu_*.png
from pw import *
import sys
serve();A=int(sys.argv[1]);mob='handy' in sys.argv
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True) if mob else page(p,1280,720);er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.set_default_timeout(400000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async A=>{GAME.begin('leer',{mode:'leer',gr:1024,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';let v=null;for(let r=0;r<400&&!v;r+=20)v=S.addVillage(r*Math.cos(r),r*Math.sin(r),24,A);window.v=v;if(!v)return 'kein Platz';S.weather={...S.weather,k:'klar',t:1e5,cloud:.15,rain:0,fog:0,wet:0,snow:0,wind:.2};S.t=Math.floor(S.t/300)*300+((10+17)%24)/24*300;GAME.setSpeed(0);window.R0=V.post&&V.post.render.bind(V.post);window.malen=x=>{if(V.post)V.post.render=x?R0:()=>{}};malen(0);
    window.blick=(x,z,d,y,p)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw:y,tyaw:y,pit:p,tpit:p,follow:0});V.cy=undefined;V.bd=1};blick(v.x,v.z,60,.6,.6);for(let i=0;i<3;i++)GAME.step(.03);
    const B=v.b.filter(b=>b.done);return JSON.stringify([v.x,v.z,B.reduce((a,b)=>(a[b.k]=(a[b.k]||0)+1,a),{})])}""",A),flush=True)
    def laden():
        import time;t0=time.time()
        while time.time()-t0<90:
            r=g.evaluate("[V.nh.l,V.nh.Q.length,[...V.nh.D.values()].map(E=>E.st).join('')]")
            if r[0]==0 and r[1]==0:break
            g.wait_for_timeout(500)
        print('geladen',r,round(time.time()-t0),'s',flush=True)
    def shot(n):
        g.evaluate('GAME.step(.02)');laden()
        g.evaluate("()=>{malen(1);for(let i=0;i<2;i++){V.sun.shadow.needsUpdate=true;V.bd=1;GAME.step(.02)};malen(0)}");g.screenshot(path=f'/tmp/neu_{n}.png');print(n,g.evaluate("[V.nh.anz,[...V.nh.D.values()].map(E=>E.key+':'+E.st).join(' '),V.r.info.render.calls,V.r.info.memory.textures]"),flush=True)
    laden();shot('a');g.evaluate("()=>{const h=v.b.filter(b=>b.done&&['haus','huette','stadthaus','villa','zelt'].includes(b.k)).sort((a,b)=>Math.hypot(a.x-v.x,a.z-v.z)-Math.hypot(b.x-v.x,b.z-v.z))[0];window.h=h;blick(h.x,h.z,15,h.rot+.5,.35)}");shot('b');b.close();raise SystemExit
    g.evaluate("()=>{blick(h.x+Math.sin(h.rot)*3,h.z+Math.cos(h.rot)*3,8,h.rot+.25,.22);for(let i=0;i<30;i++){h.dop=S.t+50;GAME.step(.05)}}");shot('c')
    g.evaluate("()=>{V.sel=h;blick(h.x,h.z,14,h.rot+.3,.85)}");shot('d')
    g.evaluate("()=>{V.sel=null;S.t=Math.floor(S.t/300)*300+((21-7+24)%24)/24*300;for(const b of v.b)b.occ=1;blick(v.x,v.z,40,.6,.45);for(let i=0;i<8;i++)GAME.step(.05)}");shot('n')
    print(er);b.close()
