# Aufgereihte Bewohner je Zeitalter: leute.py [winter] -> /tmp/leute.jpg
from pw import *
import sys
serve(8199);win='winter' in sys.argv
with sync_playwright() as p:
    b,g=page(p,1500,420);er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.set_default_timeout(400000);g.add_init_script("window.HOLD=1;let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647}");g.goto('http://127.0.0.1:8199/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async w=>{GAME.begin('leer',{mode:'leer',gr:1024,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:w?3:1,ziel:''});window.V=GAME.V;window.S=GAME.S;document.querySelector('#hud').style.display='none';GAME.tu('q',2);for(let i=0;i<100&&!V.hd();i++)await new Promise(r=>setTimeout(r,250));GAME.tu('gd',.1);
    S.weather={...S.weather,k:'klar',t:1e5,cloud:.15,rain:0,fog:0,wet:0,snow:0,wind:.1};S.t=Math.floor(S.t/300)*300+((10+17)%24)/24*300;GAME.setSpeed(0);window.v=S.mkVillage(0,0,{});for(const t of S.w.trees)if(Math.hypot(t.x,t.z)<30){t.st=3;S.emit('tree',{t})}const b0=v.b[0];v.b.length=0;S.temp=()=>w?0:20;
    window.reihe=(A,o)=>{for(const p of S.people)p.x=900;v.age=A;S.ka=()=>A;const J=[0,'farm','holz','schmied','baecker','handel','jagen',0,0,0,0,'bauen'],L=[];for(let i=0;i<12;i++){const x=(i-5.5)*1.05,p=S.mkPerson({v,x,z:0,age:i===7?8:i===8?5:i===9?68:i===10?70:25+i*3,sex:i%2?'f':'m'});p.job=J[i]||0;p.dk=p.job;p.cloth=Math.max(0,A-1);p.x=x;p.z=0;p.rot=.25;p.cool=1e9;p.hold=1e9;p.look.ht=1;p.anim=['idle','walk','idle','idle','wave','idle','idle','idle','walk','idle','idle','idle'][i];p.at=1;L.push(p)}Object.assign(V.C,{x:0,z:0,tx:0,tz:0,d:o.d,td:o.d,yaw:0,tyaw:0,pit:.12,tpit:.12,follow:0});V.cy=undefined;for(let i=0;i<5;i++){V.sun.shadow.needsUpdate=true;for(const p of L){p.vt=-1;p.hold=1e9;p.at=1}GAME.step(.12)}};return [V.neuM,V.quality,S.w.h(0,0)]}""",win),flush=True)
    from PIL import Image
    o=Image.new('RGB',(1500,420*5))
    for i,A in enumerate((0,2,3,4,5)):
        g.evaluate("A=>reihe(A,{d:7.5})",A);g.screenshot(path='/tmp/l.png');o.paste(Image.open('/tmp/l.png').convert('RGB'),(0,420*i));print(A,flush=True)
    o.save('/tmp/leute.jpg');g.evaluate("()=>reihe(2,{d:4.2})");g.screenshot(path='/tmp/leute_nah.png');print(er);b.close()
