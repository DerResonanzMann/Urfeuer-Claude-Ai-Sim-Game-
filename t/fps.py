from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,device_scale_factor=1,is_mobile=True,has_touch=True);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(200000);g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("GAME.begin('welt');GAME.open('menu')");g.wait_for_selector('[data-a=fps]');g.evaluate("document.querySelector('[data-a=fps]').click()");g.wait_for_timeout(9000);g.evaluate("window.HOLD=1");print(g.evaluate("[document.querySelector('#fps').textContent,document.querySelector('#fps').hidden]"),er);g.screenshot(path='s_fps.png');b.close()
