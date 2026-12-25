from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,844,390,device_scale_factor=1,is_mobile=True,has_touch=True);g.add_init_script("window.HOLD=1");U='http://127.0.0.1:8123/game/index.html';g.goto(U);g.wait_for_function('window.GAME',timeout=120000)
    st=lambda n=4,d=.05:g.evaluate(f'()=>{{for(let i=0;i<{n};i++)GAME.step({d})}}');E=g.evaluate
    g.tap('[data-m=leer]');st();print('hint',E("document.querySelector('#hint').textContent"))
    g.touchscreen.tap(420,230);st();print('leer: Dörfer/Menschen',E('[GAME.S.villages.length,GAME.S.people.length]'))
    g.tap('[data-t=mensch]');g.touchscreen.tap(520,250);st();g.tap('[data-t=deer]');g.touchscreen.tap(560,200);st();print('nach Mensch',E('[GAME.S.villages.length,GAME.S.people.length]'))
    g.tap('[data-b=kraft]');
    for k in ['blitz','segen','geschenk']:g.tap(f'[data-t={k}]');g.touchscreen.tap(560,240);st()
    g.tap('[data-t=regen]');st();print('Wetter',E('GAME.S.weather.k'))
    g.tap('[data-b=schau]');E('()=>{GAME.V.C.td=GAME.V.C.d=18;GAME.V.C.tx=GAME.V.C.x=GAME.S.people[0].x;GAME.V.C.tz=GAME.V.C.z=GAME.S.people[0].z}');st(6)
    q=E('()=>{const p=GAME.S.people.find(p=>p.state=="live"&&!p.inside),w=GAME.S.w;const a=GAME.V.scr(p.sx,w.h(p.sx,p.sz)+.9,p.sz);return [a.x,a.y,p.name]}');g.touchscreen.tap(q[0],q[1]);st();print('Antippen',q[2],E("document.querySelector('#pan h2').textContent"))
    g.tap('[data-a=job]');st();g.tap('[data-j=holz]');st();print('Beruf',E("document.querySelector('#pan small').textContent"));g.tap('[data-a=follow]');g.tap('[data-a=send]');st();g.touchscreen.tap(300,200);st();print(E("document.querySelector('.say').textContent"))
    g.tap('#vil');st();g.tap('[data-o=holz]');st();g.tap('#px');g.tap('[data-b=log]');st(8);print('Chronik',E("document.querySelectorAll('#pb .li').length"));g.tap('#mn');st();g.tap('[data-a=save]');g.tap('[data-q="0"]');st();g.screenshot(path='v_menu.png',timeout=90000)
    # Zwei Finger
    cd=g.context.new_cdp_session(g);T=lambda t,P:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(P)]})
    g.tap('#px');a=E('[GAME.V.C.td,GAME.V.C.tyaw]');T('touchStart',[(350,200)]);T('touchStart',[(350,200),(450,200)])
    for i in range(8):T('touchMove',[(350-i*8,200-i*3),(450+i*8,200+i*3)])
    T('touchEnd',[]);print('Zoom/Drehen',a,E('[GAME.V.C.td,GAME.V.C.tyaw]'))
    # lange laufen lassen mit Bild
    E('GAME.begin("welt")');r=E('''()=>{let n=0,js=0;for(let k=0;k<60;k++){for(let i=0;i<150;i++)GAME.S.tick(.1);const g=GAME.V.r;const r=g.render;const o=g.render.bind(g);g.render=()=>{};const t=performance.now();for(let i=0;i<5;i++)GAME.step(.016);js+=performance.now()-t;n+=5;g.render=r}return [js/n,GAME.S.people.filter(p=>p.state=='live').length,GAME.S.year]}''');print('JS ms/Bild ohne GPU',r);st(2);
    print('Speichern',E('GAME.save()'),E('[GAME.S.people.filter(p=>p.state=="live").length,GAME.S.t|0]'));g.reload();g.wait_for_function('window.GAME',timeout=120000);g.tap('[data-m=weiter]');st(6);print('Geladen',E('[GAME.S.people.filter(p=>p.state=="live").length,GAME.S.t|0]'));g.screenshot(path='v_load.png',timeout=90000)
    g.set_viewport_size({'width':390,'height':844});st(4);g.tap('#vil');st(4);g.screenshot(path='v_port.png',timeout=90000);print('Render',E('[GAME.V.r.info.render.triangles,GAME.V.r.info.render.calls]'));b.close()
