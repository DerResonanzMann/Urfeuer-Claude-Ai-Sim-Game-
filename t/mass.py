from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,400,300);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8123/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async()=>{const {G}=await import('/game/gfx.js');const R=[];for(const k in G){const g=G[k];g.computeBoundingBox();const s=g.boundingBox,d=[s.max.x-s.min.x,s.max.y-s.min.y,s.max.z-s.min.z].map(v=>+v.toFixed(1));R.push(k+' '+d.join('x'))}return R.join(' | ')}"""))
    b.close()
