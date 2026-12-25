# Bild auf Handygroesse: Sparmodus neben Schnell
from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(400000);g.on('pageerror',lambda e:print('FEHLER',e));g.on('console',lambda m:m.type in('error','warning') and 'swiftshader' not in m.text.lower() and 'GPU stall' not in m.text and print(m.text[:300]))
    g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("async()=>{GAME.begin('stadt',{mode:'stadt',gr:1024,seed:7,orte:4,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});const V=GAME.V,S=GAME.S;S.t=Math.floor(S.t/300)*300+((11+17)%24)/24*300;S.weather={...S.weather,k:'klar',t:1e5,cloud:.2,rain:0,fog:0,wet:0,snow:0};const v=S.villages[0];Object.assign(V.C,{x:v.x,z:v.z,tx:v.x,tz:v.z,d:40,td:40,yaw:.5,tyaw:.5,pit:.4,tpit:.4})}")
    for n,f in(('0','q'),('spar','spar')):
        g.evaluate("([n,f])=>{GAME.tu(f,n==='spar'?1:0);for(let i=0;i<4;i++)GAME.step(.05);const e=document.querySelector('#fen');}",[n,f]);g.screenshot(path=f's_{n}.png');print(n,g.evaluate("[GAME.V.r.getPixelRatio(),GAME.opt.spar,GAME.V.quality,GAME.V.sun.castShadow]"))
    b.close()
