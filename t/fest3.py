# Weihnachtsbaum nah, Tag und Abend
import sys
A=sys.argv[1];sys.argv=['x','/home/claude/dorf','fb',A];exec(open('kopf_boden.py').read()+'''
    g.on('console',lambda m:print('LOG',m.text[:1800],flush=True) if m.type in('error','warning') and 'ReadPixels' not in m.text else None);g.on('pageerror',lambda e:print('FEHLER',str(e)[:600],flush=True))
    g.evaluate("()=>{for(let i=0;i<900&&Math.abs(S.season-3.28)>.03;i++)S.kal+=30;zeit(12);S.weather={...S.weather,k:'klar',t:1e5,wind:.4,ground:.7,snow:0,cloud:.2};v.fb=v.fb||{x:v.x+5,z:v.z+4};v.fb.g=1;v.fb.a=null;for(const t of S.w.trees)if(Math.hypot(t.x-v.fb.x,t.z-v.fb.z)<22){t.st=3;V.treeSet(t)};blick(v.fb.x,v.fb.z,13,.6,.2)}");shot('tag')
    g.evaluate("()=>{S.weather.ground=.7;zeit(18.5);blick(v.fb.x,v.fb.z,13,.6,.2)}");shot('abend')
    b.close()
''')
