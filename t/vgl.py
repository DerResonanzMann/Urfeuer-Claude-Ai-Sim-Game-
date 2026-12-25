# Dieselben Ansichten für den Bildvergleich: vgl.py handy|pc stufe ausgabe
from pw import *
import sys
serve();mob=sys.argv[1]=='handy'
with sync_playwright() as p:
    b,g=page(p,844 if mob else 1280,500 if mob else 720,device_scale_factor=1,is_mobile=mob,has_touch=mob);g.set_default_timeout(560000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.on('pageerror',lambda e:print('FEHLER',e));g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate('''async(q)=>{GAME.begin('modern',{mode:'modern',gr:1024,seed:7,orte:4,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});V=GAME.V;S=GAME.S;V.setQ(q);await new Promise(r=>setTimeout(r,2500));V.setQ(q);S.reg={...S.reg,jahr:1};S.t=Math.floor(S.t/300)*300+((11+17)%24)/24*300;S.weather={...S.weather,k:'klar',t:1e5,cloud:.2,rain:0,fog:0,wet:0,snow:0,ground:0};document.querySelector('#hud').style.visibility='hidden'}''',int(sys.argv[2]))
    W="const s=S.w.shore[0]||{x:0,z:0};"
    for n,(x,d,yaw,pit) in {'nah':('S.villages[0]',30,.5,.35),'weit':('S.villages[0]',130,.5,.5),'flach':('S.villages[1]',22,2.2,.1),'ufer':('S.w.shore[0]',40,1,.35)}.items():
        g.evaluate('''([x,d,yaw,pit])=>{const v=eval(x),R=V.post||V.r,o=R.render;R.render=()=>{};Object.assign(V.C,{x:v.x,z:v.z,tx:v.x,tz:v.z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit,follow:0});V.cy=undefined;for(let i=0;i<12;i++)GAME.step(.05);R.render=o;V.sun.shadow.needsUpdate=true;GAME.step(.02)}''',[x,d,yaw,pit]);g.screenshot(path=f'{sys.argv[3]}_{n}.png',timeout=200000)
    b.close()
