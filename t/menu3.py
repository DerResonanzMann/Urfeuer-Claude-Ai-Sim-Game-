import sys,pw;pw.ROOT='/home/claude/dorf'
from pw import *
serve(8391)
with sync_playwright() as p:
    for n,w,h,k in(('pc',1280,720,{}),('ph',390,797,dict(is_mobile=True,has_touch=True))):
        b,g=page(p,w,h,**k);g.set_default_timeout(200000);g.goto('http://127.0.0.1:8391/game/index.html');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/b_lad_{n}.png');g.wait_for_function('window.GAME&&document.querySelector("#menu")&&!document.querySelector("#menu").hidden');g.wait_for_timeout(2500);g.screenshot(path=f'/tmp/b_menu_{n}.png');b.close()
