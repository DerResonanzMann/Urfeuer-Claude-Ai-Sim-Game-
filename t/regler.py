from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True);g.set_default_timeout(200000);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    g.evaluate("()=>{GAME.begin('paar',{mode:'paar',gr:640,seed:7,orte:1,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});GAME.V.post&&(GAME.V.post.render=()=>{});GAME.einst('ferne');GAME.step(.05)}")
    print('Regler',g.evaluate("document.querySelectorAll('#fen input[type=range]').length"))
    z="document.querySelector('#fen').classList.contains('zieh')"
    for n,js in(('ohne change, losgelassen',"window.dispatchEvent(new Event('touchend'))"),('abgebrochen',"window.dispatchEvent(new Event('pointercancel'))"),('gar kein Ereignis','0')):
        r=g.evaluate("(js)=>{const t=document.querySelector('#fen input[type=range]');t.value=+t.min+(t.max-t.min)*Math.random();t.dispatchEvent(new Event('input',{bubbles:true}));const a="+z+";eval(js);return a}",js);g.wait_for_timeout(2000 if js=='0' else 200);print(n,'beim Ziehen klein:',r,'danach klein:',g.evaluate(z))
    b.close()
