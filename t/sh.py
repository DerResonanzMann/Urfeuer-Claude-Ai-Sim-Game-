# Schnelle Bildserie: sh.py name=JS ...
from pw import *
import sys
serve()
def shots(L,mode='welt',w=1440,h=810,pre='',**k):
    import os
    with sync_playwright() as p:
        b,g=page(p,w,h,**k)
        if os.environ.get('NOF'):g.add_init_script('window.NOF=1');g.route('**/fein*.gz',lambda r:r.abort())
        g.on('pageerror',lambda e:print('FEHLER',e));g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME||document.querySelector("#lt")?.textContent.includes("nicht")',timeout=120000)
        if not g.evaluate('!!window.GAME'):print(g.evaluate('document.querySelector("#lt").textContent'));return
        g.evaluate('''(m)=>{GAME.begin(m);window.S=GAME.S;window.V=GAME.V;window.adv=(s,f)=>{const K=["tree","rock","berry","bush","build","newtree","grow","done","gone","rail"];let keep=[];for(let i=0;i<s*10;i++){S.tick(.1);for(const e of S.ev)if(K.includes(e.k))keep.push(e);S.ev.length=0;if(f&&f()){break}}S.ev=keep};window.fr=(n,d=.04)=>{const r=V.post?V.post:V.r,o=r.render;r.render=()=>{};for(let i=0;i<n-1;i++)GAME.step(d);r.render=o;V.sun.shadow.needsUpdate=true;GAME.step(d)};window.cam=(x,z,d,yaw,pit)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit,follow:0});V.cy=undefined};document.querySelector('#hud').style.visibility='hidden'}''',mode)
        import os
        if os.environ.get('HD'):
            g.evaluate('async(q)=>{V.setQ(q);for(let i=0;i<400&&!V.hd();i++)await new Promise(r=>setTimeout(r,250))}#uHD'.replace('#uHD',''),int(os.environ['HD']))
        for n,js in L:
            print(n,g.evaluate('()=>{'+js+'}'));g.screenshot(path=f's_{n}.png',timeout=200000)
        b.close()
