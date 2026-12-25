from pw import *
import io,cv2,numpy as np
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=1,is_mobile=True,has_touch=True);g.set_default_timeout(500000);g.on('pageerror',lambda e:print('FEHLER',e))
    g.add_init_script("window.HOLD=1;let q=3;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("async()=>{GAME.begin('paar',{mode:'paar',gr:1024,seed:7,orte:1,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});document.querySelector('#hud').style.display='none';for(let i=0;i<30;i++)GAME.step(.05);GAME.tu('q',3);for(let i=0;i<200&&!GAME.V.hd();i++)await new Promise(r=>setTimeout(r,250));GAME.setSpeed(0)}")
    I=[]
    def bild(n,js):
        g.evaluate("()=>{"+js+";for(let i=0;i<8;i++)GAME.step(.05)}");im=cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),1);I.append(im);print(n,round(im.mean(),1),g.evaluate("JSON.stringify([GAME.V.sun.shadow.mapSize.x,GAME.V.sun.intensity,GAME.V.sun.shadow.needsUpdate,GAME.S.weather.k,GAME.S.weather.cloud])"),flush=True)
    bild('Ultra','');bild('Max',"GAME.tu('q',4)")
    for k,w in(('sh',3),('ao',0),('dof',0),('gr',0),('sp',0),('aa',2),('lod',1),('ud',1.5)):bild(f'Max mit {k}={w}',f"GAME.opt.g={{...GAME.opt.g,{k}:{w}}};GAME.tu('g','{k}')")
    bild('Ultra wieder',"GAME.tu('q',3)");cv2.imwrite('/tmp/a.png',np.hstack([cv2.resize(i,None,fx=.5,fy=.5) for i in I]));b.close()
