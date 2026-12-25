from pw import *
import sys
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=2,is_mobile=True,has_touch=True);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(200000);g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000);E=g.evaluate;E('window.HOLD=1');g.wait_for_timeout(300)
    g.screenshot(path='s_ua.png');E("GAME.begin('welt');for(let i=0;i<4;i++)GAME.step(.05)");g.screenshot(path='s_ub.png')
    E("document.querySelector('[data-b=bauen]').click();GAME.step(.05)");g.screenshot(path='s_uc.png');E("document.querySelector('[data-b=bauen]').click();GAME.open('menu');GAME.step(.05)");g.screenshot(path='s_ud.png');E("GAME.open('menu');GAME.open('village');GAME.step(.05)");g.screenshot(path='s_ue.png');E("GAME.open('village');GAME.walk();for(let i=0;i<6;i++)GAME.step(.05)")
    if len(sys.argv)>1:E(sys.argv[1])
    g.screenshot(path='s_uf.png');print(er);b.close()
from PIL import Image
o=Image.new('RGB',(6*390,797))
for i,k in enumerate('abcdef'):o.paste(Image.open(f's_u{k}.png').convert('RGB').resize((390,797)),(i*390,0))
o.save('m.jpg',quality=88)
