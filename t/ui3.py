from pw import *
import sys
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,is_mobile=True,has_touch=True,device_scale_factor=2);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    n=[0]
    def st(k=3):g.evaluate(f"for(let i=0;i<{k};i++)GAME.step(.04)")
    def sh():st(1);g.screenshot(path=f's_u{n[0]}.png',timeout=120000);n[0]+=1
    sh();g.tap('[data-m=stadt]');g.evaluate("GAME.S.warOn=GAME.S.disOn=0;for(let i=0;i<300;i++)GAME.S.tick(.1);GAME.S.ev.length=0;GAME.V.C.d=GAME.V.C.td");st(20);sh()
    g.tap('#res');st();sh();g.tap('#res')
    g.evaluate("(()=>{const p=GAME.S.people.find(p=>!p.inside&&p.age>18);GAME.select(p)})()");st(6);sh();g.tap('[data-a=follow]');g.evaluate("document.querySelector('#pan').dataset.h=1");st(10);sh();g.tap('#px')
    g.tap('[data-b=village]');st(3);sh();g.tap('[data-v="1"]');st(2);sh();g.tap('[data-v="2"]');st(2);sh();g.tap('#px')
    g.tap('[data-b=bauen]');st(2);sh();g.tap('[data-p=haus]');st(20);sh();print('ghost',g.evaluate("GAME.V.gho&&GAME.V.gho.ok"));g.tap('[data-x="1"]');g.tap('[data-x="0"]')
    g.tap('[data-b=bauen]') if g.evaluate("document.querySelector('#tray').hidden") else None
    g.tap('[data-p=haus]');st(3);n0=g.evaluate("GAME.S.villages[0].b.length");g.tap('[data-x="2"]');print('gebaut',g.evaluate("GAME.S.villages[0].b.length")-n0)
    g.tap('[data-b=tempo]');st(1);sh();g.evaluate("(()=>{const s=document.querySelector('#sl');s.value=6;s.dispatchEvent(new Event('input'))})()");print('tempo',g.evaluate("document.querySelector('#spd b').textContent"));g.tap('[data-b=tempo]')
    g.tap('[data-b=kraft]');st(1);sh();g.tap('[data-b=kraft]')
    g.evaluate("GAME.S.declare(GAME.S.villages[0],GAME.S.villages[1],'')");st(3);sh();g.tap('#alert button');st(6)
    g.tap('[data-b=weg]');st(2);sh();g.tap('#eye')
    g.tap('#mn');st(1);sh();print('ok');b.close()
