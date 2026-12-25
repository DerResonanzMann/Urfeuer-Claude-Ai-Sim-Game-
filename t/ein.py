from pw import *
serve()
with sync_playwright() as p:
    for mo in(1,0):
        b,g=page(p,*((390,797) if mo else (1280,760)),**(dict(device_scale_factor=1,is_mobile=True,has_touch=True) if mo else {}));er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(280000);g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.evaluate("window.HOLD=1;document.querySelector('#opt [data-e]').click();GAME.V.frame(.02,1)");g.screenshot(path=f's_e0{mo}.png')
        g.evaluate("GAME.fen.zu();GAME.begin('welt');for(let i=0;i<5;i++)GAME.step(.05);GAME.einst()")
        for i,t in enumerate(['grafik','detail','bild','spiel','stand']):
            g.click(f'#fen [data-tab={t}]');g.screenshot(path=f's_e{i+1}{mo}.png')
        print(g.evaluate("""()=>{const V=GAME.V,O=[];const gl=V.r.getContext();const f=()=>{V.frame(.03,1);V.frame(.03,1);const a=new Uint8Array(4);gl.readPixels(gl.drawingBufferWidth/2,gl.drawingBufferHeight/3|0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,a);return [...a].slice(0,3).join('/')+' '+gl.getError()};O.push(f());for(const [k,L] of Object.entries({aa:[0,1,3],sh:[0,4],ao:[1,0],bl:[0,1],gr:[1,0],dof:[1,0],sp:[1,0],we:[1],lod:[.5,2],hell:[1.4],satt:[.4],kon:[1.4],vig:[0]}))for(const w of L){GAME.opt.g={...GAME.opt.g,[k]:w};GAME.tu('g',k);O.push(k+w+' '+f())}GAME.tu('dyn',0);GAME.tu('q',1);O.push('q1 '+f());return O}"""),er[:4]);b.close()
