# Verdeckung an/aus vergleichen: Das Bild muss gleich bleiben
from pw import *
import io,sys
from PIL import Image,ImageChops
import numpy as np
serve()
with sync_playwright() as p:
    for mode in ['modern','stadt','welt']:
        b,g=page(p,1000,640);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
        g.evaluate("m=>{GAME.begin(m);const S=GAME.S;S.warOn=S.disOn=0;for(let i=0;i<900;i++)S.tick(.1);S.ev.length=0;document.querySelector('#hud').style.visibility='hidden';for(let i=0;i<12;i++)GAME.step(.04);window.TT=S.tick;S.tick=()=>{};const V=GAME.V;V.fx=()=>{};V.part.P.length=0;V.mark=1}",mode)
        for (d,y,pi) in [(14,.4,.16),(22,1.7,.22),(34,2.9,.3),(48,4.2,.4),(80,5.2,.3)]:
            R=[]
            for on in (0,1):
                R.append(g.evaluate("""([d,y,pi,on])=>{const V=GAME.V,h=GAME.S.villages[0],C=V.C;V.occ.on=!!on;V.flo.dirty=1;Object.assign(C,{x:h.x+3,z:h.z+3,tx:h.x+3,tz:h.z+3,d,td:d,yaw:y,tyaw:y,pit:pi,tpit:pi,follow:0});V.cy=GAME.S.w.h(C.x,C.z)+1;V.t=50;V.r.info.autoReset=false;for(let i=0;i<3;i++){V.t=50;V.flash=0;V.r.info.reset();V.frame(1e-6,1)}return [V.r.info.render.triangles,V.occN,V.occP]}""",[d,y,pi,on]))
                g.screenshot(path=f's_v{on}.png');
            A,B=[np.asarray(Image.open(f's_v{i}.png').convert('RGB')).astype(int) for i in(0,1)];D=np.abs(A-B).max(2)
            print(mode,d,'ohne',R[0][0],'mit',R[1][0],f'{100-100*R[1][0]/R[0][0]:.0f}% weniger','Häuser',R[1][1],'Menschen',R[1][2],'Pixel anders',int((D>24).sum()),'max',D.max())
            if (D>24).sum()>150:Image.fromarray((np.clip(D*4,0,255)).astype('uint8')).save(f's_vd_{mode}{d}.png');Image.open('s_v1.png').save(f's_vm_{mode}{d}.png')
        b.close()
