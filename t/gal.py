from sh import *
G='''const s=S;s.w.H.fill(2);s.w.navAll();s.w.hDirty=true;for(const t of s.w.trees)if(Math.abs(t.x)<70&&Math.abs(t.z)<60){t.st=4;V.treeSet(t)}for(const t of s.w.bushes)t.gone=true;for(const r of s.w.rocks)r.n=0;s.animals=[];s.people=[];s.villages=[];const v=s.mkVillage(0,60);v.age=3;window.G0=v;const K=%s;K.forEach(([k,m],i)=>{const b=s.place(v,k,(i%%%d-%f)*%f,-26+(i/%d|0)*%f,.35,true);b.m=m;b.occ=1});s.t=18;cam(%s);fr(50,.03);fr(2,.03)'''
def gal(K,n,dx,dz,cam):return G%(K,n,(n-1)/2,dx,n,dz,cam)
if __name__=='__main__':
    shots([('g1',gal("[['huette',0],['huette',1],['huette',2],['haus',0],['haus',1],['haus',2],['stadthaus',0],['stadthaus',1],['stadthaus',2]]",3,9,9.5,'0,-15,27,.35,.5')),
    ('g2','cam(0,-14,11,.5,.28);fr(4)'),('g3','V.C.tx=0;cam(0,-6,14,.2,.25);fr(4)'),('g4','S.t=62;cam(0,-8,20,.4,.4);fr(6)')])
