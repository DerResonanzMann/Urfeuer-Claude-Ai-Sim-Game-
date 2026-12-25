from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(400000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    st="()=>{for(let i=0;i<3;i++)GAME.step(.05)}";sh=lambda n:(g.evaluate(st),g.screenshot(path=f's_u{n}.png'))
    g.evaluate("()=>{GAME.begin('welt');GAME.V.setQ(2);GAME.opt.fps=1;document.querySelector('#fps').hidden=false;document.querySelector('#fps').textContent='47 FPS, 4 ms';const S=GAME.S,V=GAME.V;S.t=Math.floor(S.t/300)*300+((11+17)%24)/24*300;S.weather={...S.weather,k:'klar',t:1e5,cloud:.2,rain:0,fog:0,wet:0,snow:0};Object.assign(V.C,{d:46,td:46,pit:.3,tpit:.3})}")
    sh('a')
    g.evaluate("GAME.einst('ferne')");sh('b')
    print(g.evaluate("[...document.querySelectorAll('#fen input')].map(i=>i.dataset.f+'='+i.value).join(' ')"))
    # Regler ziehen: Klasse und Livewert
    r=g.evaluate("()=>{const i=document.querySelector('[data-f=\"g.nb\"]');i.value=250;i.dispatchEvent(new Event('input',{bubbles:true}));return [document.querySelector('#fen').className,GAME.opt.g?.nb]}");print(r);sh('c')
    print(g.evaluate("()=>{const i=document.querySelector('[data-f=\"g.nb\"]');i.value=100;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));return [document.querySelector('#fen').className,GAME.opt.g?.nb,[...document.querySelectorAll('#fen nav span')].map(x=>x.textContent)]}"))
    g.evaluate("document.querySelector('[data-zu]').click()");g.tap('[data-b=welt]');sh('d');g.evaluate("document.querySelector('[data-zu]').click()")
    # Blinkt noch etwas? Knoten müssen dieselben bleiben
    print('gleiche Knoten',g.evaluate("()=>{GAME.open('village');const s=()=>[...document.querySelectorAll('#dock svg,#res svg,#pb svg,#pb button,#time svg,#dock button')];const a=s();for(let i=0;i<60;i++)GAME.step(.05);const b=s();return [a.length,b.length,a.filter((x,i)=>x===b[i]).length]}"));sh('e')
    g.evaluate("document.querySelector('#px').click()");g.evaluate("GAME.walk()");sh('f');print(er);b.close()
