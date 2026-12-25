from pw import *
import sys
serve()
with sync_playwright() as p:
    for n,w,h,mob in[('hf',390,844,True),('pc',1366,768,False)]:
        b,g=page(p,w,h,is_mobile=mob,has_touch=mob);g.set_default_timeout(180000);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME||document.querySelector("#lt")?.textContent.includes("nicht")',timeout=120000);print(g.evaluate("document.querySelector('#lt').textContent"))
        J=lambda s:g.evaluate('()=>{'+s+'}')
        J("GAME.step(.03)");g.screenshot(path=f's_{n}1.png',timeout=200000);g.click('[data-n="2"]');g.fill('#wn','Testland');g.click('[data-v=modern]');J("GAME.step(.03)");g.screenshot(path=f's_{n}2.png',timeout=200000);print('Name bleibt',g.input_value('#wn'));g.click('[data-s=pop][data-v="300"]');g.click('[data-s=season][data-v="2"]');g.click('[data-s=orte][data-v="2"]');g.click('[data-z1]')
        print('gestartet',J("return [GAME.S.villages.length,GAME.S.season.toFixed(2),GAME.S.popCap,GAME.S.people.length,!!localStorage.getItem('urfeuer-2')]"))
        J("for(let i=0;i<30;i++)GAME.S.tick(.1);const v=GAME.S.villages[0];GAME.V.C.x=GAME.V.C.tx=v.x+3;GAME.V.C.z=GAME.V.C.tz=v.z+12");g.click('[data-b=laufen]');J("for(let i=0;i<12;i++)GAME.step(.04)")
        print('läuft',J("return [GAME.me.on,GAME.me.p.name,GAME.me.act&&GAME.me.act.n]"));P0=J("const p=GAME.me.p;return [p.x,p.z]")
        if mob:
            c=g.context.new_cdp_session(g);T=lambda t,x,y:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':1}] if t!='touchEnd' else []});T('touchStart',90,650);T('touchMove',95,590);J("for(let i=0;i<40;i++)GAME.step(.04)");g.screenshot(path=f's_{n}3.png',timeout=200000);T('touchEnd',0,0)
        else:
            g.keyboard.down('w');J("for(let i=0;i<40;i++)GAME.step(.04)");g.screenshot(path=f's_{n}3.png',timeout=200000);g.keyboard.up('w')
        P1=J("const p=GAME.me.p;return [p.x,p.z]");print('Weg',round(((P1[0]-P0[0])**2+(P1[1]-P0[1])**2)**.5,1),'Meter')
        print('Auto',J("const S=GAME.S,p=GAME.me.p,c=S.villages[0].cars.find(c=>!c.by&&!c.g&&!c.fw);p.x=c.x+1.4;p.z=c.z;GAME.me.uT=0;GAME.step(.03);const n=GAME.me.act&&GAME.me.act.n;GAME.me.act.f();return [n,p.car===c.id]"))
        if not mob:
            g.keyboard.down('w');J("for(let i=0;i<60;i++)GAME.step(.04)");g.screenshot(path=f's_{n}4.png',timeout=200000);g.keyboard.up('w');print('fährt',J("return [GAME.me.v.toFixed(1)]"))
        print(J("GAME.me.uT=0;GAME.step(.03);GAME.me.act.f();const S=GAME.S,p=GAME.me.p;const o=[p.car];const t=S.w.trees.find(t=>t.st===0&&t.g>.9&&S.w.walk(t.x+1.2,t.z)&&S.w.walk(t.x+2,t.z));p.x=t.x+1.2;p.z=t.z;GAME.me.uT=0;GAME.step(.03);const a=GAME.me.act;o.push(a.n);a.f();for(let i=0;i<340;i++)GAME.step(.04);o.push(t.st,S.piles.filter(q=>Math.hypot(q.x-p.x,q.z-p.z)<5).length);const v=S.villages[0],b=v.b.find(b=>b.k==='supermarkt'),d=S.door(b,.7);p.x=d.x;p.z=d.z;GAME.me.uT=0;GAME.step(.03);const e=GAME.me.act;o.push(e.n);e.f();for(let i=0;i<30;i++)GAME.step(.04);o.push(p.inside===b.id,GAME.me.act.n);GAME.me.act.f();for(let i=0;i<30;i++)GAME.step(.04);o.push(p.inside);p.hp=1;S.wound(p,50,null);o.push(p.state,p.hp);return o"))
        (g.click('#mb [data-k=end]') if g.is_visible('#mb [data-k=end]') else print('Knopf fehlt',J("return [GAME.me.on,GAME.me.el.hidden,document.querySelector('#mb').innerHTML.length,GAME.me.p&&GAME.me.p.state]")));print('beendet',J("return [GAME.me.on,document.body.className]"));g.click('#mn');g.click('[data-a=home]');J("GAME.step(.03)");g.screenshot(path=f's_{n}5.png',timeout=200000);g.click('[data-g="2"]');print('weiter',J("return [GAME.S.people.length,GAME.playing,GAME.S.me&&GAME.S.byId.get(GAME.S.me).name]"));b.close()
