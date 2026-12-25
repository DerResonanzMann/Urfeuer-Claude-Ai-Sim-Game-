from pw import *
import json,sys
serve(8167)
with sync_playwright() as p:
    b,g=page(p,900,600);er=[];g.set_default_timeout(400000);exec(open('speicher.py').read().split('HOOK=')[1].join(['HOOK=','']).split('with sync')[0]);g.add_init_script(HOOK);g.goto('http://127.0.0.1:8167/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("()=>{GAME.begin('welt',{mode:'welt',gr:1024,seed:9,orte:2,name:'T',pop:60,war:0,dis:0,season:1,ziel:''});window.V=GAME.V;window.SS=GAME.S;GAME.step(.02);window.WR={};}")
    for i in range(4):
        g.evaluate("()=>{for(const k of ['ter','hum','hul','flo','str','tr_','glow','nh','birds','root','bp','tr'])if(V[k])WR[k]=new WeakRef(V[k]);V.reload();GAME.step(.02);GAME.step(.02)}");g.wait_for_timeout(2500)
        print(g.evaluate("async()=>{gc();await new Promise(r=>setTimeout(r,300));gc();const q=SP();return JSON.stringify({heap:q.heap,tex:q.tex,n:q.nTex,buf:q.buf,nB:q.nBuf,lebt:Object.keys(WR).filter(k=>WR[k].deref())})}"),flush=True)
    b.close()
