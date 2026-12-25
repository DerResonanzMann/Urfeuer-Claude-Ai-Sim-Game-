# Handybild wie vom Nutzer: Silvesterabend im Winter, Baum und Feuer
from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(400000);g.on('pageerror',lambda e:print('FEHLER',e));g.on('console',lambda m:m.type in('error',) and print(m.text[:400]))
    g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async()=>{GAME.begin('welt',{mode:'welt',gr:1024,seed:7,orte:3,name:'T',pop:200,war:0,dis:0,season:0,ziel:''});const V=GAME.V,S=GAME.S;GAME.opt.fps=1;V.setQ(2);await new Promise(r=>setTimeout(r,2500));S.zumFest('silvester');for(let i=0;i<60;i++){S.tick(.2);S.ev.length=0}S.weather={...S.weather,k:'klar',t:1e5,cloud:.3,rain:0,fog:0,wet:0,snow:0};const v=S.villages.find(v=>v.age>0);Object.assign(V.C,{x:v.x,z:v.z,tx:v.x,tz:v.z,d:24,td:24,yaw:.2,tyaw:.2,pit:.36,tpit:.36});V.bd=V.gd=1;document.querySelector('#fps').hidden=false;document.querySelector('#fps').textContent='33 FPS, 6 ms';const b=[...document.querySelectorAll('button')].find(b=>/Tempo/.test(b.textContent));b&&b.click();for(let i=0;i<8;i++)GAME.step(.05);return [S.datum.kurz,V.glow.d.reduce((a,b)=>Math.max(a,b),0),v.fb]}"""))
    g.screenshot(path='s_nacht.png');b.close()
