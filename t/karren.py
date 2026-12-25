# karren.py: hinterlassen Handkarren und Fuhrwerke Spuren?
import sys
A=sys.argv[1] if len(sys.argv)>1 else '2';sys.argv=['x','/home/claude/dorf','ka'+A,A];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""()=>{V.G={...V.G,sn:1};S.springe(9,9);window.tk=n=>{for(let i=0;i<n;i++){S.tick(.1);S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=1;S.ev.length=0}};S.weather.t=1e5;tk(300);S.kreis(S.villages[0].x,S.villages[0].z,60,k=>{S.w.rm[k]=0;S.w.hf[k]=0})}""")
    print(g.evaluate("""()=>{for(let i=0;i<6000;i++){const q=S.people.find(q=>(q.wagon||q.cart)&&q.anim==='walk'&&!q.inside&&q.path?.length>8||(q.wagon||q.cart)&&q.anim==='walk'&&i>3000);if(q&&S.hour>8&&S.hour<16){window.p=q;break}tk(1)}if(!window.p)return 'kein Karren';
     let n=0;const o=V.tr_.stamp.bind(V.tr_);V.tr_.stamp=(...a)=>{if(a[5]>.5&&Math.hypot(a[0]-p.x,a[1]-p.z)<4)n++;return o(...a)};const L=[];GAME.setSpeed(1);for(let i=0;i<130;i++){S.weather.ground=1;S.weather.snow=0;blick(p.x,p.z,9,p.rot+.5,.75);GAME.step(.05);if(i%32===0)L.push([p.x.toFixed(1),p.z.toFixed(1),p.sx?.toFixed(1),p.vis,!!p.cart,!!p.wagon,p.anim,n,V.C.d.toFixed(0),S.w.rm[S.w.idx(p.x,p.z)],p.why])}GAME.setSpeed(0);zeit(11);return JSON.stringify(L)}"""))
    shot('k');b.close()
''')
