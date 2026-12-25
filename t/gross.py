# Große Karte: Bild und Zahlen. gross.py groesse [handy]
from pw import *
import sys
serve();n=int(sys.argv[1]);mo=len(sys.argv)>2
with sync_playwright() as p:
    b,g=page(p,*((844,390) if mo else (1280,720)),**(dict(device_scale_factor=1,is_mobile=True,has_touch=True) if mo else {}));g.set_default_timeout(280000);g.on('pageerror',lambda e:print('FEHLER',e));g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""n=>{const t=performance.now();GAME.begin('welt',{seed:7,gr:n,orte:5,season:1,war:0,dis:0,pop:200});window.S=GAME.S;window.V=GAME.V;document.querySelector('#hud').style.visibility='hidden';S.weather.k='klar';S.weather.cloud=.25;return Math.round(performance.now()-t)+' ms laden'}""",n))
    for i,(d,pit,yaw) in enumerate(((16,.12,.4),(60,.35,.4),(180,.5,.9),(420,.7,.4))):
        print(d,g.evaluate("""([d,p,y])=>{const v=S.villages[0];Object.assign(V.C,{x:v.x+(d<20?30:0),z:v.z,tx:v.x+(d<20?30:0),tz:v.z,d,td:d,yaw:y,tyaw:y,pit:p,tpit:p,follow:0});V.cy=undefined;const I=V.r.info;I.autoReset=false;for(let i=0;i<3;i++)GAME.step(.05);I.reset();GAME.step(.05);const t=performance.now();const r=V.post?V.post:V.r,o=r.render;r.render=()=>{};for(let i=0;i<10;i++){V.C.yaw+=.05;V.C.tyaw=V.C.yaw;GAME.step(.016)}r.render=o;const cpu=(performance.now()-t)/10;V.C.yaw=V.C.tyaw=y;V.sun.shadow.needsUpdate=true;GAME.step(.05);return (I.render.triangles/2e6).toFixed(2)+' Mio Dreiecke, '+I.render.calls/2+' Aufrufe, CPU '+cpu.toFixed(1)+' ms, Bäume nah/fern '+Object.values(V.tr).map(t=>t.k.near[0].n+'/'+t.k.far[0].n+'/'+(t.k.f1?t.k.f1[0].n+'/'+t.k.f2[0].n:'')).join(' ')+' Waldgrenze '+(V.r&&0||'')}""",[d,pit,yaw]))
        g.screenshot(path=f's_gr{i}.png',timeout=250000)
    b.close()
