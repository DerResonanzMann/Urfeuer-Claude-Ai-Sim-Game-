from pw import *
import sys
serve();A=int(sys.argv[1]);mob='handy' in sys.argv
s=open('neu.py').read();i=s.index('with sync');exec(s[i:s.index("    laden();shot('a')")].replace('with sync_playwright() as p:','if 1:\n    p=sync_playwright().start()')+"""
    A_=['haus','stadthaus'] if A<5 else ['villa','wohnblock']
    g.evaluate("K=>{window.h=v.b.filter(b=>b.done&&K.includes(b.k)).sort((a,b)=>(b.gs||0)-(a.gs||0))[0]||v.b.find(b=>b.done&&['huette','zelt'].includes(b.k));blick(h.x,h.z,17,h.rot+.45,.4)}",A_);shot('1')
    g.evaluate("()=>{blick(h.x+Math.sin(h.rot)*2,h.z+Math.cos(h.rot)*2,21.5,h.rot+.2,.16);V.cam.fov=16;for(let i=0;i<25;i++){h.dop=S.t+50;GAME.step(.05)}}");shot('2');g.evaluate('V.cam.fov=GAME.V.fov0||45')
    g.evaluate("()=>{V.sel=h;blick(h.x,h.z,15,h.rot+.3,.9);GAME.step(.05)}");shot('3')
    g.evaluate("()=>{V.sel=null;h.done=false;h.prog=.55;blick(h.x,h.z,17,h.rot+.45,.4);GAME.step(.05)}");shot('4')
    g.evaluate("()=>{h.done=true;h.prog=1;S.t=Math.floor(S.t/300)*300+((21.5-7+24)%24)/24*300;S.mw=1;for(let i=0;i<4;i++)GAME.step(.05);for(const b of v.b)b.occ=3;v.dark=0;blick(h.x,h.z,24,h.rot+.45,.4)}");shot('5')
    print(g.evaluate("[S.hour,V.nh.res(),h.occ,h.am]"),er);b.close();p.stop()
""")
