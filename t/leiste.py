# Leiste, Datum, Welt-Fenster, Zeitsprünge und hängende Finger
from pw import *
serve()
with sync_playwright() as p:
    for mo in(0,1):
        b,g=page(p,*((390,797) if mo else (1280,760)),**(dict(device_scale_factor=2 if mo else 1,is_mobile=True,has_touch=True) if mo else {}));g.set_default_timeout(280000);g.on('pageerror',lambda e:print('FEHLER',e));g.add_init_script('window.HOLD=1');g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.evaluate("()=>{GAME.begin('stadt',{q0:1,seed:7,gr:640,orte:2,season:0,war:0,dis:0,pop:110});for(let i=0;i<6;i++)GAME.step(.05)}");g.screenshot(path=f's_le{mo}0.png')
        print(g.evaluate("[...document.querySelectorAll('#dock button')].map(b=>{const r=b.getBoundingClientRect();return b.dataset.b+':'+Math.round(r.left)+'-'+Math.round(r.right)}).join(' ')+' Zeit '+document.querySelector('#time').innerText.replace(/\\n/g,'/')+' breit '+['vil','res','time','mn'].map(i=>Math.round(document.getElementById(i).getBoundingClientRect().right)).join(',')"))
        g.click('#dock [data-b=welt]');g.screenshot(path=f's_le{mo}1.png')
        for k in('fruehling','sonnwend','ernte','weihnacht','silvester'):
            g.evaluate("document.querySelector('#fen').hidden&&document.querySelector('#dock [data-b=welt]').click()");g.click(f'#fen [data-f="f.{k}"]');print(k,g.evaluate("()=>{const S=GAME.S;for(let i=0;i<20;i++){S.tick(.1);S.ev.length=0}GAME.step(.05);return [document.querySelector('#time').innerText.replace(/\\n/g,' '),S.season.toFixed(2),S.year,S.people.filter(p=>/Feiert/.test(p.why)).length+'/'+S.alive,'Schmuck '+S.villages[0].b.filter(b=>b.wk||b.wi).length,'Ziel '+GAME.V.C.td].join(' | ')}"))
            if k=='weihnacht':g.screenshot(path=f's_le{mo}2.png')
        print('nach dem 6. Januar',g.evaluate("()=>{const S=GAME.S;const O=[];for(let i=0;i<12;i++){for(let k=0;k<75;k++){S.tick(.1);S.ev.length=0}O.push(S.datum.lang+':'+S.villages[0].b.filter(b=>b.wk||b.wi).length+(S.villages[0].fb?'+Baum':''))}return O.join(' ')}"))
        for j in range(4):
            g.evaluate("document.querySelector('#fen').hidden&&document.querySelector('#dock [data-b=welt]').click()");g.click(f'#fen [data-f="j.{j}"]');print(j,g.evaluate("[GAME.S.datum.lang,GAME.S.season.toFixed(2),GAME.S.weather.ground]"))
        g.evaluate("document.querySelector('#fen [data-zu]').click()")
        print('Finger',g.evaluate("""()=>{const c=document.querySelector('#c'),C=GAME.V.C,P=(t,id,x,y,pr)=>c.dispatchEvent(new PointerEvent(t,{pointerId:id,clientX:x,clientY:y,isPrimary:pr,pointerType:'touch',bubbles:true}));const O=[];P('pointerdown',1,200,400,true);P('pointermove',1,230,400,true);document.dispatchEvent(new Event('visibilitychange'));let a=[C.tx,C.td,C.tyaw];P('pointerdown',7,200,400,true);P('pointermove',7,260,440,true);P('pointermove',7,280,440,true);O.push('nach Wechsel: verschoben '+(C.tx!==a[0]),'Zoom gleich '+(C.td===a[1]),'Drehung gleich '+(C.tyaw===a[2]));P('pointerdown',9,100,300,true);a=[C.tx,C.td,C.tyaw];P('pointermove',9,160,340,true);O.push('hängender Finger: Zoom gleich '+(C.td===a[1]),'verschoben '+(C.tx!==a[0]));P('pointerup',9,160,340,true);return O}"""));b.close()
