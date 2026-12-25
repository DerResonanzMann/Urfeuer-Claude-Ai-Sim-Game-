from pw import *
serve(8177)
with sync_playwright() as p:
    b,g=page(p,390,797,is_mobile=True,has_touch=True);g.add_init_script("window.HOLD=1");g.goto('http://127.0.0.1:8177/game/index.html');g.wait_for_function('window.GAME',timeout=120000)
    print(g.evaluate("""async()=>{GAME.begin('leer',{mode:'leer',gr:640,seed:9,orte:1,name:'T',pop:200,war:0,dis:0,season:1,ziel:''});const V=GAME.V,{G,lodIndex}=await import('/game/gfx.js');const n=i=>i.count/3|0,R={quality:V.quality};for(const k of['huf','hum','hul','huw','hux']){const c=V[k];R[k]=c?[n((c.a||c).g.index),n((c.b||c).g.index)]:0}
    R.alt=['human',G.human.index.count/3,'human_l',G.human_l.index.count/3,'grob',n(lodIndex('human_l',.13))];
    // nur sichtbare Teile einer typischen Person
    const vis=(g,ix,P)=>{const e=g.attributes.aExt.array;let c=0;for(let i=0;i<ix.count;i+=3)if(P.has(e[ix.array[i]*4+3]))c++;return c};const pn=V.hum.parts,S=new Set(['base','torsoM','sleeve','trousers','tunic','belt','boots','short'].map(k=>pn[k]));R.sichtbar={neu:{hum:vis(G.mannM,V.hum.a.g.index,S),hul:vis(G.mannM,V.hul.a.g.index,S),huw:vis(G.mannM,V.huw.a.g.index,S)},alt:{hum:vis(G.human,G.human.index,S),hul:vis(G.human_l,G.human_l.index,S),huw:vis(G.human_l,lodIndex('human_l',.13),S)}};return JSON.stringify(R)}"""));b.close()
