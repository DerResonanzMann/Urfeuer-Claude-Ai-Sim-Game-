from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p);g.goto('http://127.0.0.1:8123/t/dev.html'.replace('/t/dev.html','/dev.html'))
    g.wait_for_function('window.ready||window.err',timeout=120000);print(g.evaluate('window.err||"ok"'))
    # Galerie
    g.evaluate('''()=>{const s=new Sim(1);s.start('paar');window.s=s;V.load(s);for(let i=0;i<300;i++)s.tick(.05);for(let i=0;i<3;i++)V.frame(.05,1)}''');g.screenshot(path='a1.png',timeout=120000)
    g.evaluate('''()=>{const p=s.people[0];Object.assign(V.C,{tx:p.x,tz:p.z,x:p.x,z:p.z,td:7,d:7,tpit:.25,pit:.25});for(let i=0;i<8;i++){s.tick(.05);V.frame(.05,1)}}''');g.screenshot(path='a2.png',timeout=120000)
    b.close()
