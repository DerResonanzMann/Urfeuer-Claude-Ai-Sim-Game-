from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(200000);E=[];g.on('pageerror',lambda e:E.append(str(e)));g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("()=>{GAME.begin('paar',{mode:'paar',gr:640,seed:7,orte:1,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});GAME.einst('grafik');GAME.step(.05);const q=()=>[GAME.opt.spar,GAME.opt.q,GAME.V.spar,GAME.V.sun.castShadow,document.querySelector('#fen').innerText.includes('Sparmodus')];const o=[q()];GAME.tu('spar',1);GAME.step(.05);o.push(q());GAME.tu('q',1);GAME.step(.05);o.push(q());GAME.tu('spar',1);GAME.tu('spar',0);GAME.step(.05);o.push(q());return JSON.stringify(o)}"),E)
    g.screenshot(path='s_sparui.png');b.close()
