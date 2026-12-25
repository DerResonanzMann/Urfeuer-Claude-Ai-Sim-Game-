from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,1440,810);g.add_init_script("window.HOLD=1;const R=Math.random;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate('''()=>{GAME.begin('paar');window.S=GAME.S;window.V=GAME.V;window.adv=(s,f)=>{const K=["tree","rock","berry","bush","build","newtree","grow","done","gone"];let keep=[];for(let i=0;i<s*10;i++){S.tick(.1);keep.push(...S.ev.filter(e=>K.includes(e.k)));S.ev.length=0;if(f&&f()){break}}S.ev=keep};window.fr=(n,d=.04)=>{for(let i=0;i<n;i++)GAME.step(d)};window.cam=(x,z,d,yaw,pit)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit,follow:0});V.cy=undefined};document.querySelector('#hud').style.visibility='hidden'}''')
    def shot(n):g.screenshot(path=f's_{n}.png',timeout=120000)
    H=lambda js:print(g.evaluate(js))
    H('''()=>{adv(6000,()=>S.villages[0].age>=1&&S.hour>22.5&&S.villages[0].b.filter(b=>b.done&&b.k==='huette').length>1);const v=S.villages[0];cam(v.x,v.z,32,.7,.5);fr(20,.05);return [v.age,S.of(v).length,S.year]}''');shot('night')
    H('''()=>{adv(6000,()=>S.weather.ground>.6&&S.hour>10&&S.hour<15);const v=S.villages[0];cam(v.x,v.z,40,1.6,.5);fr(20,.05);return [v.age,S.of(v).length,S.year,S.weather.k]}''');shot('winter')
    H('''()=>{adv(3000,()=>S.season>2.3&&S.season<2.8&&S.hour>9&&S.hour<17);const v=S.villages[0];cam(v.x,v.z,60,2.6,.45);fr(20,.05);return [v.age,S.of(v).length,S.year,S.weather.k]}''');shot('autumn')
    H('''()=>{const w=S.weather;w.k='gewitter';w.t=60;adv(25);const v=S.villages[0];cam(v.x,v.z,34,3.4,.38);fr(10,.05);S.lightning(v.x-9,v.z-14);fr(2,.03);return w.rain}''');shot('storm')
    H('''()=>{const w=S.weather;w.k='klar';w.t=300;adv(30);adv(12000,()=>S.villages[0].age>=3&&S.hour>17&&S.hour<18.5&&S.villages[0].b.some(b=>b.done&&b.k==='muehle'));const v=S.villages[0];cam(v.x,v.z,58,.9,.5);fr(20,.05);return [v.age,S.of(v).length,S.year,v.b.map(b=>b.k).join(),JSON.stringify(v.store)]}''');shot('town')
    H('''()=>{const v=S.villages[0];cam(v.x,v.z,24,2.2,.35);fr(20,.05);return S.villages.map(v=>v.name+S.of(v).length)}''');shot('town2')
    b.close()
