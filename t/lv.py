import pw;pw.ROOT='/home/claude/dorf'
from pw import *
serve(8392)
with sync_playwright() as p:
    b,g=page(p,1280,720);g.set_default_timeout(200000)
    g.route('**/models.json',lambda r:None)
    g.goto('http://127.0.0.1:8392/game/index.html',wait_until='commit');g.wait_for_timeout(4000);print(g.evaluate("document.querySelector('#load').innerText"));g.screenshot(path='/tmp/b_lv.png');b.close()
