from pw import *
serve()
with sync_playwright() as p:
    for mo in(0,1):
        b,g=page(p,*((390,797) if mo else (1280,800)),**(dict(device_scale_factor=1,is_mobile=True,has_touch=True) if mo else {}));g.set_default_timeout(200000);g.on('pageerror',lambda e:print('FEHLER',e));g.add_init_script('window.HOLD=1');g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.click('#go [data-n]');g.evaluate("GAME.V.frame(.02,1)");g.evaluate("document.querySelector('#go [data-s=gr]').scrollIntoView({block:'center'})");g.screenshot(path=f's_me{mo}.png')
        g.click('#go [data-s=orte][data-v="8"]');g.click('#go [data-z1]');g.evaluate("()=>{for(let i=0;i<4;i++)GAME.step(.05)}");print(g.evaluate("[GAME.S.w.trees.length,GAME.S.villages.length]"));g.evaluate("GAME.S&&document.querySelector('#dock [data-b=karte]').click()");g.wait_for_timeout(600);g.screenshot(path=f's_mk{mo}.png');b.close()
