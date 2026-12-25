# bewuchs.py zeitalter art: dasselbe Haus im Zeitraffer, Werte kommen aus der echten Alterung des Spiels (Sim.wetter)
import sys
A=sys.argv[1];K=sys.argv[2];sys.argv=['x','/home/claude/dorf','bw'+A,A];exec(open('kopf_boden.py').read().replace('season:1','season:1.4')+'''
    g.evaluate("K=>{S.springe(1.5,11);for(let i=0;i<60;i++)S.tick(.1);S.weather.k='klar';S.weather.ground=0;S.ev.length=0;const H=v.b.filter(b=>b.done&&b.k===K).map(b=>[b,Math.min(...v.b.filter(o=>o!==b&&o.k!=='laterne'&&!/kasten|beet|bank/.test(o.k)).map(o=>Math.hypot(o.x-b.x-Math.sin(b.rot+.6)*6,o.z-b.z-Math.cos(b.rot+.6)*6)))]).sort((a,b)=>b[1]-a[1]).map(q=>q[0]);window.b=H[0]||v.b.find(b=>b.done&&['haus','stadthaus','huette'].includes(b.k));for(const o of v.b.filter(o=>o!==b&&['laterne','baumkasten','feuer'].includes(o.k)&&Math.hypot(o.x-b.x,o.z-b.z)<14))0;for(const t of S.w.trees)if(t.st<4&&Math.hypot(t.x-b.x,t.z-b.z)<19){t.st=4;V.treeSet(t)}b.sm=0;b.mo=0;b.gs=0;b.gv=0;b.fs=0;b.hu=undefined;for(const p of S.people)if(p.home===b.id){p.home=0}b.occ=0;b.ht=1e9;window.sicht=()=>{zeit(12.5);V.cut=null;blick(b.x+Math.sin(b.rot)*4.6,b.z+Math.cos(b.rot)*4.6,15.5,b.rot+.55,.3)}}",K)
    def bild(n):g.evaluate("sicht()");shot(n);print(n,g.evaluate("JSON.stringify([b.k,b.sm.toFixed(2),b.mo.toFixed(2),b.gs,(b.gv||0).toFixed(2)])"),flush=True)
    bild('warm');bild('0')
    for n,t in (('1',16),('2',20),('3',40)):
        g.evaluate("t=>{for(let i=0;i<t*2;i++){S.weather.rain=i%3?0:.6;S.wetter(v);b.occ=0}S.weather.rain=0;S.weather.wet=0}",t);bild(n)
    b0=g.evaluate("()=>{const p=S.of(v).find(p=>p.age>18&&!p.inside);p.home=b.id;p.tr={...p.tr,fleiss:1};b.ht=0;b.occ=1;const L=[];for(let k=0;k<400&&(b.mo>.3||b.sm>.4);k++){b.ht=0;S.t+=.01;S.abort(p);p.cool=0;if(S.heim(p,v)){L.push(p.why);for(const s of p.q)if(s.k==='go'){p.x=s.x;p.z=s.z}for(let i=0;i<200&&p.q.length;i++)S.step(p,.1)}}return JSON.stringify(L)}");print(b0);bild('4')
    g.evaluate("()=>{b.gs=S.gartenFrei(v,b,3)?3:S.gartenFrei(v,b,2)?2:1;b.gz=S.t-60;b.fs=1;b.fz=S.t-60}");bild('5')
    b.close()
''')
