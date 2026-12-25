from sh import *
L=[('a1',"V.setQ(1);S.weather.k='klar';S.weather.t=1e5;S.weather.cloud=.1;adv(20);const h=S.home;cam(h.x,h.z,7,.7,.35);fr(8)"),('a2',"const h=S.home;cam(h.x,h.z,75,.7,.6);fr(8)"),('a3',"const h=S.home;cam(h.x,h.z,400,.7,.7);fr(8);return V.post.tri"),('a4',"S.t+=300*.52;adv(1);const h=S.home;cam(h.x,h.z,46,.7,.45);fr(20);return S.hour")]
shots(L,'modern',900,900,is_mobile=True,has_touch=True)
