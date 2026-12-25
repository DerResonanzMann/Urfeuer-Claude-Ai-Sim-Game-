from pw import *
import sys,time
serve()
def run(tag,w,h,**k):
    with sync_playwright() as p:
        b,g=page(p,w,h,**k);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME||document.querySelector("#lt")?.textContent.includes("nicht")',timeout=120000)
        S=lambda n:(g.screenshot(path=f'u_{tag}_{n}.png',timeout=120000))
        st=lambda n,d=.05:g.evaluate(f'()=>{{for(let i=0;i<{n};i++)GAME.step({d})}}')
        sim=lambda s:g.evaluate(f'()=>{{const S=GAME.S;for(let i=0;i<{s}*10;i++){{S.tick(.1);if(S.ev.length>300)S.ev=S.ev.filter(e=>["tree","rock","berry","build","newtree","grow","done"].includes(e.k)).slice(-3000)}}}}')
        st(3);S('title');g.click('[data-m=welt]');st(25);S('a')
        g.evaluate("()=>{const S=GAME.S,v=S.villages[0],p=S.king(v);GAME.select(p);GAME.V.C.follow=p.id;GAME.V.C.td=12}");st(25);S('person')
        g.click('#vil');st(6);S('village');g.click('[data-b=kraft]');g.click('[data-t=blitz]');st(2);S('kraft')
        print(tag,g.evaluate('GAME.save()'),g.evaluate("localStorage.getItem('urfeuer-1').length"))
        b.close()
run('pc',1440,810)
run('ph',844,390,device_scale_factor=2,is_mobile=True,has_touch=True)
