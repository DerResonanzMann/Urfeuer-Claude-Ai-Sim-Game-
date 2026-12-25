import sys
sys.argv=['x','/home/claude/dorf','sp',sys.argv[1]];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:1500],flush=True) if m.type in('error','warning') and 'ReadPix' not in m.text else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("()=>{for(let i=0;i<900&&Math.abs(S.season-3.5)>.03;i++)S.kal+=30;zeit(12);S.weather={...S.weather,k:'schnee',t:1e5,ground:.8,snow:.7};GAME.setSpeed(1);window.wer=()=>S.people.filter(p=>p.state==='live'&&!p.inside&&p.vis&&p.age>14).sort((a,b)=>(b.wk?.f||0)-(a.wk?.f||0))[0];blick(v.x,v.z,30,.6,.5);for(let i=0;i<900;i++){GAME.step(.05);S.weather.k='schnee';S.weather.snow=.7}GAME.setSpeed(0);const p=wer();window.P=p;blick(p.x,p.z,4.2,p.rot+.5,.12)}");shot('schnee');print(g.evaluate("JSON.stringify(P.wk)"))
    g.evaluate("()=>{for(let i=0;i<900&&Math.abs(S.season-1.3)>.03;i++)S.kal+=30;zeit(12);S.weather={...S.weather,k:'regen',t:1e5,ground:0,snow:0,rain:.8,wet:1};for(const p of S.people)p.wk={f:0,t:0,n:.95,m:.9};blick(P.x,P.z,4.2,P.rot+.5,.12)}");shot('matsch')
    b.close()
''')
