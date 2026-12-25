import sys
sys.argv=['x','/home/claude/dorf','ka','2','handy'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:900],flush=True) if m.type in('error','warning') and 'ReadPix' not in m.text else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("()=>{v.kar=4;for(let i=0;i<900&&Math.abs(S.season-3.5)>.03;i++)S.kal+=30;zeit(12);S.weather={...S.weather,k:'klar',t:1e5,ground:.8};V.itT=0;blick(v.x,v.z,20,.6,.8)}");shot('x')
    p_=g.evaluate("()=>{const m=V.it.cart,a=m.m.instanceMatrix.array;return m.n?[a[12],a[14]]:null}");print(p_)
    if p_:g.evaluate("p=>blick(p[0],p[1],7,.6,.9)",p_);shot('karre')
    g.evaluate("()=>{document.querySelector('#hud').style.display='';malen(1)}");g.click('#mn');g.wait_for_timeout(300);g.click('[data-f=q][data-w="5"]');g.wait_for_timeout(500);print(g.evaluate("JSON.stringify([V.quality,V.max,V.rs,V.gDi,V.gRe,V.uf,V.fr_,V.G,V.r.getPixelRatio()])"));g.evaluate("GAME.step(.02)");g.screenshot(path='/tmp/b_ka_menu.png')
    b.close()
''')
