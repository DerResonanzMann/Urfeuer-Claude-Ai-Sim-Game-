from pw import *
serve()
s=open('neu.py').read();i=s.index('with sync')
for A,mob in((3,True),):
    exec(s[i:s.index("    laden();shot('a')")].replace('with sync_playwright() as p:','if 1:\n    p=sync_playwright().start()')+"""
    g.evaluate('GAME.step(.02)');laden();
    for x in (0,1,0,1):
        g.evaluate("x=>{GAME.einst('detail');const B=[...document.querySelectorAll('#fen [data-f]')].find(b=>b.dataset.f==='g.nm');if((V.g('nm')?1:0)!==x)B.click();GAME.fen?.zu?.();document.querySelector('#fen [data-zu]').click();V.r.info.autoReset=false;blick(v.x,v.z,55,.6,.6);malen(1);GAME.step(.02);GAME.step(.02);window.AN=V.g('nm')}",x);laden()
        print('Handy' if mob else 'PC','neu' if x else 'alt',g.evaluate("()=>{const R=[];for(let i=0;i<4;i++){V.r.info.reset();GAME.step(.02);R.push([V.r.info.render.calls,V.r.info.render.triangles])}const t=performance.now();for(let i=0;i<60;i++){malen(0);V.dt0=.016;V.buildings()}return [R[3],AN,V.nh.anz,'Rechenzeit ms je Bild',((performance.now()-t)/60).toFixed(2)]}"),flush=True)
    b.close();p.stop()
""")
