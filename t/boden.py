# Boden, Gras, Schnee, Bäume im Vergleich: boden.py ORDNER name [zeitalter] [handy]
import sys,pw;pw.ROOT=sys.argv[1]
from pw import *
T_=sys.argv[2];PO=8170+sum(map(ord,T_))%90;A=int(sys.argv[3]) if len(sys.argv)>3 else 2;mob='handy' in sys.argv;serve(PO)
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True) if mob else page(p,1280,720);g.set_default_timeout(400000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto(f'http://127.0.0.1:{PO}/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("""A=>{GAME.begin('leer',{mode:'leer',gr:640,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';let v=null;for(let r=0;r<400&&!v;r+=20)v=S.addVillage(r*Math.cos(r),r*Math.sin(r),24,A);window.v=v;S.weather={...S.weather,k:'klar',t:1e5,cloud:.15,rain:0,fog:0,wet:0,snow:0,wind:.2};GAME.setSpeed(0);const R0=V.post&&V.post.render.bind(V.post);window.malen=x=>{if(V.post)V.post.render=x?R0:()=>{}};malen(0);window.zeit=h=>{S.t=Math.floor(S.t/300)*300+((h+17)%24)/24*300};zeit(11);
    window.blick=(x,z,d,y,p)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw:y,tyaw:y,pit:p,tpit:p,follow:0});V.cy=undefined;V.bd=1}}""",A)
    def shot(n):
        g.evaluate('GAME.step(.02)')
        for _ in range(120):
            if g.evaluate("V.nh.l+V.nh.Q.length")==0:break
            g.wait_for_timeout(400)
        g.evaluate("()=>{malen(1);for(let i=0;i<3;i++){V.sun.shadow.needsUpdate=true;V.bd=1;V.ter.paths();GAME.step(.02)};malen(0)}");g.screenshot(path=f'/tmp/b_{T_}_{n}.png');print(T_,n,g.evaluate("[V.r.info.render.calls,S.season.toFixed(2)]"),flush=True)
    EXTRA=globals().get('EXTRA')
    g.evaluate("blick(v.x,v.z,42,.6,1.25)");shot('oben')
    g.evaluate("blick(v.x+6,v.z+6,17,.6,.5)");shot('nah')
    g.evaluate("blick(v.x,v.z,75,.6,.45)");shot('weit')
    if 'schnee' in sys.argv:
        g.evaluate("()=>{S.springe&&S.springe(11,9);S.weather={...S.weather,k:'klar',t:1e5,cloud:.2,rain:0,fog:0,wet:0,snow:0,ground:1,wind:.1};for(let i=0;i<300;i++){S.tick(.1);S.weather.ground=1;S.weather.snow=0;S.weather.k='klar'}zeit(11);}")
        for st in (1,2,3):
            g.evaluate("s=>{V.G={...V.G,sn:s};blick(v.x+3,v.z+3,20,.6,.42)}",st);shot('schnee%d'%st)
        g.evaluate("()=>{V.G={...V.G,sn:1};const p=S.people.find(p=>p.vis&&p.anim==='walk')||S.people[0];blick(p.x,p.z,7,.6,.5);for(let i=0;i<60;i++)GAME.step(.05)}");shot('spur')
    b.close()
