# Boden, Gras, Schnee, Bäume im Vergleich: boden.py ORDNER name [zeitalter] [handy]
import sys,pw;pw.ROOT=sys.argv[1]
from pw import *
T_=sys.argv[2];PO=8170+sum(map(ord,T_))%90;A=int(sys.argv[3]) if len(sys.argv)>3 else 2;mob='handy' in sys.argv;serve(PO)
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True) if mob else page(p,1280,720);g.set_default_timeout(400000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto(f'http://127.0.0.1:{PO}/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("""A=>{GAME.begin('leer',{mode:'leer',gr:640,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';let v=null;for(let r=0;r<400&&!v;r+=20)v=S.addVillage(r*Math.cos(r),r*Math.sin(r),24,A);window.v=v;S.weather={...S.weather,k:'klar',t:1e5,cloud:.15,rain:0,fog:0,wet:0,snow:0,wind:.2};GAME.setSpeed(0);const R0=V.post&&V.post.render.bind(V.post);window.malen=x=>{if(V.post)V.post.render=x?R0:()=>{}};malen(0);window.zeit=h=>{S.kal+=((h-S.hour)%24)/24*300;S.niT=-1};zeit(11);
    window.blick=(x,z,d,y,p)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw:y,tyaw:y,pit:p,tpit:p,follow:0});V.cy=undefined;V.bd=1}}""",A)
    def shot(n):
        g.evaluate('GAME.step(.02)')
        for _ in range(120):
            if g.evaluate("V.nh.l+V.nh.Q.length+(V.nh.l0||0)+(GAME.ST&&GAME.ST.uKC.value.image.width<8?1:0)")==0:break
            g.wait_for_timeout(400);g.evaluate('GAME.step(.001)')
        g.evaluate("()=>{malen(1);for(let i=0;i<3;i++){V.sun.shadow.needsUpdate=true;V.bd=1;V.ter.paths();GAME.step(.02)};malen(0)}");g.screenshot(path=f'/tmp/b_{T_}_{n}.png');print(T_,n,g.evaluate("[V.r.info.render.calls,S.season.toFixed(2)]"),flush=True)
    EXTRA=globals().get('EXTRA')
