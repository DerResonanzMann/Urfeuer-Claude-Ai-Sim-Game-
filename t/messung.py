import sys
sys.argv=['x','/home/claude/dorf','ms','2','handy'];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:900],flush=True) if m.type in('error',) else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("()=>{blick(v.x,v.z,26,.6,.35)}");shot('a');g.evaluate("()=>{malen(1);document.querySelector('#hud').style.display=''}")
    g.evaluate("import('/game/messung.js').then(async m=>{window.ERG=await m.messen(V,S)})");g.wait_for_function('window.ERG',timeout=500000);print(g.evaluate('JSON.stringify(ERG)'))
    b.close()
''')
