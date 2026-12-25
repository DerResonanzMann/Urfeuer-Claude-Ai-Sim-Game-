# Stufen, Max, Sparmodus, Anzeige und Feuerplatz auf dem Handy; danach jeden Knopf einmal drücken
from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,390,797,device_scale_factor=2,is_mobile=True,has_touch=True);g.set_default_timeout(500000);E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    g.add_init_script("window.HOLD=1;let q=3;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""()=>{let n=0,L=[];for(let sd=1;sd<=12;sd++){const S=new GAME.S.constructor(sd,1024,3);const alt=[...S.w.rocks.map(r=>r.n)];S.start('paar',{mode:'paar',gr:1024,seed:sd,orte:1});const v=S.villages[0];const r=S.w.rocks.filter((r,i)=>alt[i]>0&&Math.hypot(r.x-v.x,r.z-v.z)<8.6);const noch=r.filter(r=>r.n>0).length;L.push(sd+':'+r.length+'>'+noch+' Lager '+Math.hypot(S.lagerPlatz(v).x-v.x,S.lagerPlatz(v).z-v.z).toFixed(1))}return L.join(' | ')}"""))
    st="JSON.stringify([GAME.opt.q,GAME.opt.max,GAME.opt.spar,GAME.opt.dyn,GAME.opt.sdyn,GAME.V.r.getPixelRatio(),GAME.opt.gd,GAME.opt.gr,GAME.opt.fr,GAME.opt.g])"
    g.evaluate("()=>{GAME.begin('paar',{mode:'paar',gr:1024,seed:7,orte:1,name:'T',pop:200,war:1,dis:0,season:0,ziel:''});GAME.tu('fps',1);document.querySelector('#fps').textContent='36 FPS, 4 ms';for(let i=0;i<30;i++)GAME.step(.05)}");g.screenshot(path='s_feuer.png')
    g.evaluate("GAME.einst('grafik')")
    kl=lambda t:g.evaluate("t=>{const b=[...document.querySelectorAll('#fen button')].find(b=>b.textContent.trim()===t||b.getAttribute('aria-label')===t);if(!b)return 'fehlt '+t;b.click();return 'ok'}",t)
    for t in('Max','Ultra','Sparmodus','Auflösung im Sparmodus anpassen','Sparmodus','Schön','Max'):
        print(t,kl(t),g.evaluate(st));g.evaluate("()=>{GAME.step(.05)}")
        if t=='Auflösung im Sparmodus anpassen':g.screenshot(path='s_sparneu.png')
    g.evaluate("async()=>{for(let i=0;i<200&&!GAME.V.hd();i++)await new Promise(r=>setTimeout(r,250));for(let i=0;i<4;i++)GAME.step(.05)}");g.screenshot(path='s_max.png');print('Max gezeichnet',g.evaluate("[GAME.V.r.domElement.width,GAME.V.r.domElement.height,GAME.V.r.info.memory.textures]"))
    kl('Schnell');n=0
    g.evaluate("()=>{const V=GAME.V;(V.post||V.r).render=()=>{}}")
    for w in('einst','welt'):
        g.evaluate("w=>w==='einst'?GAME.einst():GAME.tu('welt')",w);g.wait_for_timeout(100)
        for i in range(g.evaluate("document.querySelectorAll('#fen [data-tab]').length")):
            m=g.evaluate("i=>{document.querySelectorAll('#fen [data-tab]')[i].click();return [document.querySelector('#fen .on')?.textContent,document.querySelectorAll('#fen main button').length]}",i)
            for j in range(m[1]):
                n+=g.evaluate("""([w,i,j])=>{const f=document.querySelector('#fen');if(f.hidden){w==='einst'?GAME.einst():GAME.tu('welt');return 0}const B=document.querySelectorAll('#fen main button')[j];if(!B||['save','sichern','laden','home','full','log'].includes(B.dataset.f))return 0;B.click();GAME.step(.05);return 1}""",[w,i,j]);g.wait_for_timeout(5)
                g.evaluate("([w,i])=>{const f=document.querySelector('#fen');if(f.hidden)w==='einst'?GAME.einst():GAME.tu('welt')}",[w,i]);g.wait_for_timeout(5);g.evaluate("i=>document.querySelectorAll('#fen [data-tab]')[i]?.click()",i)
    print('Knöpfe gedrückt',n,'Fehler',E);b.close()
