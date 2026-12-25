from sh import *
L=[('w4',"const w=S.w;let b=null;for(let i=0;i<9000&&!b;i++){const x=S.rnd(-260,260),z=S.rnd(-260,260);if(w.biome(x,z)==2&&w.biome(x+20,z)==2&&w.walk(x,z))b={x,z}}cam(b.x,b.z,20,.4,.45);fr(8);const o={};for(const k in V.tr){const q=V.tr[k].k;o[k]=[q.near[1].n,q.far[1].n]}return JSON.stringify([o,V.flo.kinds.filter(k=>k.deco).map(k=>[k.src.length,k.near[0].n,k.H.reduce((a,b)=>a+b,0)]),V.cam.position])")]
shots(L,'welt')
