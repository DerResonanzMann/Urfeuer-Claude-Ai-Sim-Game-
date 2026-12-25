from pw import *
serve(8169)
with sync_playwright() as p:
    b,g=page(p,700,500);g.set_default_timeout(200000);er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto('http://127.0.0.1:8169/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("()=>{GAME.begin('welt',{mode:'welt',gr:320,seed:9,orte:1,name:'Probe',pop:20,war:0,dis:0,season:1,ziel:''});GAME.S.t}");g.wait_for_timeout(4000);a=g.evaluate("[GAME.S.t,GAME.S.people.length]")
    g.evaluate("()=>{window.ALT=1;GAME.V.r.getContext().getExtension('WEBGL_lose_context').loseContext()}");g.wait_for_function("window.GAME&&!window.ALT",timeout=120000);g.wait_for_timeout(3000);print('vorher',a,'nachher',g.evaluate("[GAME.S.t,GAME.S.people.length,GAME.V.r.getContext().isContextLost(),document.querySelector('#menu').hidden]"),er);b.close()
