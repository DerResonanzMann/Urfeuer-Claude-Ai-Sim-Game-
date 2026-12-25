from pw import *
serve()
with sync_playwright() as p:
    for n,w,h,m in [('l',844,390,True),('d',1280,720,False)]:
        b,g=page(p,w,h,is_mobile=m,has_touch=m);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000);E=g.evaluate
        E("GAME.begin('modern');for(let i=0;i<200;i++)GAME.S.tick(.1);GAME.S.ev.length=0;GAME.V.C.d=30;for(let i=0;i<20;i++)GAME.step(.05)");print(n,E("document.querySelector('#dock').outerHTML.slice(0,300)+document.querySelector('#hud').hidden"));g.click('[data-b=village]',timeout=4000);E("GAME.step(.4)");g.screenshot(path=f's_{n}1.png');g.click('#px');g.click('[data-b=bauen]');E("GAME.step(.4)");g.screenshot(path=f's_{n}2.png');b.close()
