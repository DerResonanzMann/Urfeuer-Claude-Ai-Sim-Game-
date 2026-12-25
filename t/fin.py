from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,1440,810);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0);g.set_default_timeout(250000);g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000);E=g.evaluate
    E("window.HOLD=1;GAME.begin('stadt');for(let i=0;i<4;i++)GAME.step(.05);GAME.open('menu');GAME.step(.05)");g.screenshot(path='s_fa.png')
    E("GAME.open('menu');GAME.V.setQ(0);for(let i=0;i<4;i++)GAME.step(.05)");g.screenshot(path='s_fb.png')
    E("async()=>{GAME.V.setQ(3);for(let i=0;i<300&&!GAME.V.hd();i++)await new Promise(r=>setTimeout(r,250));const C=GAME.V.C;C.td=C.d=26;C.tpit=C.pit=.4;for(let i=0;i<4;i++)GAME.step(.05)}");g.screenshot(path='s_fc.png')
    E("GAME.walk();for(let i=0;i<12;i++)GAME.step(.05)");g.screenshot(path='s_fd.png');print(er);b.close()
