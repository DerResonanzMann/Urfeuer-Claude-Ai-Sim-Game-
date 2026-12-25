from sh import *
shots([('l1',"adv(5);V.setQ(1);const h=S.home;cam(h.x,h.z,34,.9,.42);fr(10)"),('l2',"const p=S.people.find(p=>!p.inside&&p.age>18);cam(p.x,p.z,9,p.rot+.5,.25);V.lodH=0;const f=V.frame;fr(6);return V.hul.n+' '+V.hum.n"),('l3',"V.C.follow=0;const h=S.home;cam(h.x,h.z,95,.9,.3);fr(6)")],'stadt')
