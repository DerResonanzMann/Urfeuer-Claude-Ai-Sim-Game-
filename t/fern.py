# Ferne: Zeit und Dreiecke mit und ohne halbe Auflösung. fern.py handy|pc stufen
from pw import *
import sys
serve();mo=sys.argv[1]=='handy'
with sync_playwright() as p:
    for q in map(int,sys.argv[2].split(',')):
        b,g=page(p,*((844,390) if mo else (1440,810)),**(dict(device_scale_factor=2,is_mobile=True,has_touch=True) if mo else {}));g.set_default_timeout(280000);g.add_init_script("window.HOLD=1;window.KURZ=KKK;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}".replace("KKK",str(int(len(sys.argv)>3))));g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        r=g.evaluate('''async(q)=>{GAME.begin('stadt');const V=GAME.V,S=GAME.S;V.setQ(q);if(q>1)for(let i=0;i<300&&!V.hd();i++)await new Promise(r=>setTimeout(r,250));S.weather.k='klar';S.weather.cloud=.15;S.weather.rain=0;S.weather.t=1e5;for(let i=0;i<100;i++)S.tick(.1);S.ev=[];const v=S.villages[0],I=V.r.info;I.autoReset=false;const O=[],gl=V.r.getContext(),px=new Uint8Array(4),N=window.OLD?1:2;window.setv=(d,p)=>{Object.assign(V.C,{x:v.x+6,z:v.z+22,tx:v.x+6,tz:v.z+22,d,td:d,yaw:.5,tyaw:.5,pit:p,tpit:p});V.cy=undefined};for(const [d,p] of (window.KURZ?[]:[[8,.16],[24,.3],[60,.7]])){for(let k=0;k<N;k++){window.NOFERNE=k?0:1;setv(d,p);for(let i=0;i<3;i++)V.frame(.03,1);const T=[];let tr=0;for(let i=0;i<5;i++){I.reset();const t=performance.now();V.frame(.001,1);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);T.push(performance.now()-t);tr=I.render.triangles}T.sort((a,b)=>a-b);O.push([d,k?'weich':'voll',T[2]|0,(tr/1e6).toFixed(2),I.render.calls,V.post?.split|0])}}setv(8,.16);V.frame(.03,1);V.frame(.03,1);return O}''',q)
        g.evaluate("document.querySelector('#hud').style.visibility='hidden'");print(q,r);g.screenshot(path=f's_fe{q}{"h" if mo else "p"}.png')
        g.evaluate("window.NOFERNE=1;GAME.V.frame(.001,1)");g.screenshot(path=f's_fv{q}{"h" if mo else "p"}.png');b.close()
