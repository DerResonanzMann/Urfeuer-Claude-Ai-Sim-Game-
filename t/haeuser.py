# Wie viel Grafikspeicher brauchen viele Hausmodelle gleichzeitig?
from pw import *
import json,sys,pw
pw.ROOT=sys.argv[2];serve(8168);q=int(sys.argv[1])
with sync_playwright() as p:
    b,g=page(p,700,500);g.set_default_timeout(400000);exec(open('speicher.py').read().split('HOOK=')[1].join(['HOOK=','']).split('with sync')[0]);g.add_init_script(HOOK);g.goto('http://127.0.0.1:8168/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("q=>{GAME.tu('q',q);GAME.begin('welt',{mode:'welt',gr:640,seed:9,orte:1,name:'T',pop:40,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.SS=GAME.S;GAME.step(.02)}",q)
    print(q,g.evaluate("""async()=>{const N=V.nh,a=SP();const H=Object.values(await import('./haustab.js'))[0],K=Object.keys(H).filter(k=>/_s\\d$/.test(k)).slice(0,30);N.end=()=>{};const L=K.map((n,i)=>({T:{n,H:H[n],m:1,y:1,hoch:5,tuer:null},key:'x'+n,cd:i*4,vorn:i<5,u:performance.now(),st:1}));for(const E of L){await N.hole(E);N.D.set(E.key,E);for(const t of E.tex)V.r.initTexture(t);SP}const c=SP();return JSON.stringify({haeuser:L.length,vorher:a.tex,tex:c.tex,bitmaps:c.bitmaps})}"""))
    b.close()
