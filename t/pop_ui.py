from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,844,device_scale_factor=2,is_mobile=True,has_touch=True);g.add_init_script("window.HOLD=1");U='http://127.0.0.1:8123/game/index.html';g.goto(U);g.wait_for_function('window.GAME',timeout=120000);E=g.evaluate
    E("GAME.begin('modern');GAME.S.warOn=GAME.S.disOn=0;for(let i=0;i<10;i++)GAME.step(.05)");g.tap('#mn');g.tap('[data-n="500"]');E("GAME.step(.05)");print('Grenze',E("[GAME.S.popCap,GAME.S.maxPop,GAME.S.maxV,GAME.V.hul.cap,JSON.parse(localStorage['urfeuer-1-opt']).pop]"))
    E("document.querySelector('[data-n]').scrollIntoView({block:'center'})");g.wait_for_timeout(300);g.screenshot(path='s_pop.png');g.tap('#px')
    for n in (110,300,480):
        print(n,E("""n=>{const S=GAME.S,V=GAME.V;let k=0;while(S.people.filter(p=>p.state==='live').length<n)for(const v of S.villages){for(let i=0;i<4;i++)S.mkPerson({v,x:v.x+3+i,z:v.z+3,age:S.rnd(4,50)});S.add(v,'essen',99);S.add(v,'wasser',99)}for(let i=0;i<900;i++){S.tick(.1);S.ev.length=0}V.C.follow=0;V.C.d=V.C.td=40;const o=(V.post||V.r),r=o.render;o.render=()=>{};for(let i=0;i<20;i++)GAME.step(.016);let mx=0,t0=performance.now(),big=0;for(let i=0;i<600;i++){const t=performance.now();GAME.step(.016);const q=performance.now()-t;mx=Math.max(mx,q);if(q>16)big++}const js=(performance.now()-t0)/600;o.render=r;GAME.step(.016);return [S.alive,'JS je Bild '+js.toFixed(2)+' ms','Spitze '+mx.toFixed(0),'über 16 ms: '+big+' von 600','im Bild '+(V.hum.n+V.hul.n)]}""",n))
    g.screenshot(path='s_pop2.png');print('Speichern',E("GAME.save()"));g.reload();g.wait_for_function('window.GAME',timeout=120000);g.tap('[data-m=weiter]');E("GAME.step(.05)");print('geladen',E("[GAME.S.alive,GAME.S.popCap]"));b.close()
