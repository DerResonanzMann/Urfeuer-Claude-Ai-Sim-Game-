# Fällen, Stumpf raus, Setzling, Wachstum
import sys
sys.argv=['x','/home/claude/dorf','baum','2'];s=open('boden.py').read();i=s.index("    g.evaluate(\"blick(v.x,v.z,42")
exec(s[:i]+'''
    print(g.evaluate("""()=>{const W=S.w;let q=null;for(let r=20;r<150&&!q;r+=4)for(let a=0;a<6.28;a+=.2){const x=v.x+Math.cos(a)*r,z=v.z+Math.sin(a)*r;let ok=1;for(let i=-14;i<=14&&ok;i+=4)for(let j=-10;j<=22;j+=4){const X=x+i,Z=z+j;if(!W.walk(X,Z)||W.slope(X,Z)>.12||W.rd[W.idx(X,Z)]>.1||W.around(X,Z,3,t=>t.st<3&&Math.hypot(t.x-X,t.z-Z)<3)||v.b.some(b=>Math.hypot(b.x-X,b.z-Z)<7)){ok=0;break}}if(ok){q={x,z};break}}if(!q)return 'nix';[['oak',.03],['oak',.2],['oak',.45],['oak',.75],['oak',1],['fir',1],['birch',1],['pine',1]].forEach(([sp,g],i)=>{const t=W.mkTree(q.x-12+i*3.6,q.z,sp,1,g);V.treeSet(t)});const p=S.of(v).find(p=>p.age>18);S.abort(p);p.inside=0;p.x=q.x-13.2;p.z=q.z+1;p.sx=undefined;S.act(p,'idle',999);V.flo.dirty=1;zeit(11);window.q=q;blick(q.x,q.z,19,0,.12);return q}"""))
    shot('reihe')
    b.close()
''')
