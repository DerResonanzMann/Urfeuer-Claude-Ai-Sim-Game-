from pw import *
serve()
with sync_playwright() as p:
    for (n,w,h,mob) in [('ph',390,844,True),('pc',1280,720,False)]:
        b,g=page(p,w,h,is_mobile=mob,has_touch=mob,device_scale_factor=2 if mob else 1);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.evaluate("GAME.begin('modern');for(let i=0;i<300;i++){GAME.S.tick(.1);}GAME.S.ev.length=0;GAME.step(.03);GAME.openMap()");g.screenshot(path=f's_map_{n}.png')
        g.evaluate("(()=>{const h=GAME.map.hit[0];GAME.map.tap(h.x,h.y)})()");g.screenshot(path=f's_map2_{n}.png');b.close()
