from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,device_scale_factor=2,is_mobile=True,has_touch=True);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000);E=g.evaluate
    E("GAME.begin('welt');for(let i=0;i<20;i++)GAME.step(.05);window.P=GAME.S.people.find(p=>!p.inside&&p.age>18);GAME.select(P)");E("GAME.step(.05)")
    print(E("[P.why,P.enc,document.querySelector('.say').textContent]"));g.tap('[data-a=mut]');print(E("[P.why,P.enc,document.querySelector('.say').textContent]"));g.screenshot(path='s_e1.png')
    E("document.querySelector('#pan').dataset.h=1;GAME.V.C.follow=P.id;GAME.V.C.td=12;for(let i=0;i<40;i++)GAME.step(.05)");g.wait_for_timeout(300);E("for(let i=0;i<20;i++)GAME.step(.05)");g.screenshot(path='s_e2.png');b.close()
