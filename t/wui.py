# Wirtschaftsfenster und neue Einstellungen am PC und Handy
from pw import *
serve()
with sync_playwright() as p:
    for mo in(0,1):
        b,g=page(p,*((390,797) if mo else (1280,760)),**(dict(device_scale_factor=1,is_mobile=True,has_touch=True) if mo else {}));g.set_default_timeout(280000);g.add_init_script('window.HOLD=1');g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.evaluate("()=>{GAME.begin('stadt');const S=GAME.S;S.warOn=S.disOn=0;for(let i=0;i<300*4/.4;i++){S.fast=1;S.tick(.4);S.ev.length=0}S.fast=0;for(let i=0;i<4;i++)GAME.step(.05)}")
        g.screenshot(path=f's_wd{mo}.png');g.click('#dock [data-b=geld]')
        for i,t in enumerate(['blick','ware','firma','haus','lauf']):
            g.click(f'#fen [data-tab={t}]');g.screenshot(path=f's_wi{i}{mo}.png')
        g.click('#fen [data-tab=ware]');g.click('#fen .hx');print(g.evaluate("JSON.stringify([GAME.S.villages[0].hx,(()=>{const e=document.querySelector('#fen main');return [e.scrollWidth,e.clientWidth]})()])"))
        g.click('#fen [data-tab=haus]');g.evaluate("()=>{const r=document.querySelector('#fen [data-f=\"st.e\"]');r.value=40;r.dispatchEvent(new Event('change',{bubbles:true}));document.querySelector('#fen [data-f=\"kr+\"]').click()}");print(g.evaluate("JSON.stringify([GAME.S.villages[0].st,GAME.S.villages[0].steuer,GAME.S.villages[0].wi.kr])"))
        g.click('#fen [data-tab=firma]');g.click('#fen .fz');print(g.evaluate("[document.querySelector('#fen').hidden,document.querySelector('#pan').innerText.slice(0,80)]"))
        g.evaluate("GAME.einst('spiel')");g.screenshot(path=f's_wsp{mo}.png');g.click('#fen [data-f="r.alt"][data-w="0"]');print(g.evaluate("JSON.stringify(GAME.S.reg)"));b.close()
