from pw import *
serve(8171)
with sync_playwright() as p:
    b,g=page(p,1280,720);g.set_default_timeout(200000);er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8171/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("()=>{GAME.begin('welt',{mode:'welt',gr:640,seed:7,orte:2,name:'T',pop:60,war:0,dis:0,season:1,ziel:''});GAME.V.post&&(window.R0=GAME.V.post.render.bind(GAME.V.post),GAME.V.post.render=()=>{});GAME.step(.05);for(const v of GAME.S.villages)v.age=Math.min(v.age,0)}")
    st=lambda n=2:g.evaluate("n=>{for(let i=0;i<n;i++)GAME.step(.05)}",n)
    vis=lambda q:g.evaluate("q=>{const e=document.querySelector(q);return !!e&&!e.hidden}",q);fest=lambda:g.evaluate("!!document.pointerLockElement")
    for k,q in((1,'#fen'),(2,'#fen'),(3,'#pan'),(4,'#tray'),(5,'#tray'),(7,'#map'),(8,'#spd')):
        g.keyboard.press(str(k));st();g.wait_for_timeout(200);a=vis(q);g.keyboard.press(str(k));st();g.wait_for_timeout(200);print(k,q,'auf',a,'zu',not vis(q))
    g.keyboard.press('2');st();g.keyboard.press('3');st();g.wait_for_timeout(300);R=g.evaluate("[...['#fen .fb','#pan']].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.left,r.right,document.querySelector(q).offsetParent!==null].map(x=>typeof x==='number'?Math.round(x):x)})");print('Welt und Ort',R);g.screenshot(path='/tmp/bd1.png')
    g.keyboard.press('3');st();g.keyboard.press('2');st();g.wait_for_timeout(300)
    y=g.evaluate("GAME.V.C.tyaw");g.mouse.move(600,300);g.mouse.down(button='right');g.wait_for_timeout(300);f=fest();g.mouse.move(700,320,steps=5);g.mouse.up(button='right');g.wait_for_timeout(300);print('Rechts gehalten gefangen',f,'gedreht',round(g.evaluate("GAME.V.C.tyaw")-y,3),'danach frei',not fest())
    print('Menue des Browsers verhindert',g.evaluate("['#c','#dock','#tray','#pan','body'].map(q=>!document.querySelector(q).dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true})))"))
    g.keyboard.press('4');st();n=g.evaluate("GAME.S.villages.map(v=>v.b.length)")
    g.evaluate("[...document.querySelectorAll('#tray .chip')].at(-1).click()");st();print('gesperrt',g.evaluate("document.querySelectorAll('#tray .it[disabled]').length"),'Kuerzel',g.evaluate("getComputedStyle(document.querySelector('#tray .it'),'::after').content"));g.screenshot(path='/tmp/bd2.png')
    for k in('springbrunnen','villa','hochhaus'):
        print(k,g.evaluate("""k=>{const S=GAME.S,v=S.villages[0];for(let r=12;r<90;r+=4)for(let a=0;a<6.2;a+=.4){const x=v.x+Math.cos(a)*r,z=v.z+Math.sin(a)*r;if(!S.canBuild(v,k,x,z,0,1)){const e=S.buildAt(v,k,x,z,0,1,1),b=v.b.at(-1);return [e,b.k,b.done,b.prog]}}return 'kein Platz'}""",k))
    print('Gruende',g.evaluate("()=>{const S=GAME.S,v=S.villages[0],R={};for(let i=0;i<400;i++){const e=S.canBuild(v,'haus',v.x+(i%20-10)*6,v.z+((i/20|0)-10)*6,0,1);R[e]=(R[e]||0)+1}return R}"))
    st(5);print('Fehler',er);b.close()
