from sh import *
L=[]
for d in (6,12,30):L.append((f'n{d}',f"S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.1;const p=S.people.find(p=>!p.inside&&p.age>18);if(!window.PP){{window.PP=p;V.setQ(1)}};cam(PP.x,PP.z,{d},.7,.6);fr(8);return [S.hour,V.sun.shadow.camera.right,V.sun.shadow.normalBias,V.sun.position.y-V.sun.target.position.y]"))
shots(L,'stadt',900,900,is_mobile=True,has_touch=True)
