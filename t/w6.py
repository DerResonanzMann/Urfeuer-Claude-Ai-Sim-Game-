from sh import *
shots([('x',"S.disOn=S.warOn=0;const [a,b]=S.villages;const A=S.declare(a,b,'').A;const r=[];for(let i=0;i<14;i++){const q=i*2.4,R=4+i*.8,x=b.x+Math.cos(q)*R,z=b.z+Math.sin(q)*R;r.push([S.w.walk(x,z),S.w.near(x,z)])}return JSON.stringify([S.seed,a.x,a.z,b.x,b.z,A.x,A.z,S.w.near(A.x,A.z),S.reach(a,{x:b.x+2,z:b.z+2}),!!S.w.coarse(A.x,A.z,b.x+4,b.z+4),r])")],'welt')
