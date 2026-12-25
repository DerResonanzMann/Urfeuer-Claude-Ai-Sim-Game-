# winterbild.py zeitalter schneehoehe [handy]: Schippen, Haufen, Dächer, Eiszapfen, Radspuren, Baum fällen
import sys
A=sys.argv[1];H0=sys.argv[2];M=sys.argv[3:];sys.argv=['x','/home/claude/dorf','wi'+A,A,*M];exec(open('kopf_boden.py').read()+'''
    g.evaluate("""h=>{V.G={...V.G,sn:h};S.springe(9,8);window.tk=n=>{for(let i=0;i<n;i++){S.tick(.1);if(S.weather.k==='schnee'||S.weather.k==='nebel')S.weather.k='klar';S.weather.snow=0;S.weather.fog=0;S.weather.ground=1;S.ev.length=0}};S.weather.t=1e5;S.weather.k='klar';tk(900)}""",int(H0))
    def such(f,n=1500):return g.evaluate("([f,n])=>{const F=eval(f);for(let i=0;i<n;i++){const p=S.people.find(p=>p.v&&F(p));if(p){window.p=p;return [p.why,p.anim,p.tool,S.hour|0]}tk(2)}return null}",[f,n])
    def folge(n=14):g.evaluate("n=>{GAME.setSpeed(1);for(let i=0;i<n;i++){S.weather.ground=1;S.weather.snow=0;p.hunger=p.thirst=0;blick(p.x,p.z,V.C.td,V.C.tyaw,V.C.tpit);GAME.step(.05)}GAME.setSpeed(0)}",n)
    print('Schippen',such("p=>p.anim==='schippen'&&p.at>5&&S.hour>8&&S.hour<17"));g.evaluate("blick(p.x,p.z,8,p.rot+2.4,.4)");folge(3);
    for i in range(3):folge(13);shot('schipp%d'%i)
    print('Dienst',such("p=>p.tool==='fraese'&&p.at>5&&p.anim==='maeher'" if A=='5' else "p=>p.rdA>S.t&&p.anim==='schippen'&&p.at>8&&S.hour>8&&S.hour<17"));g.evaluate("p&&blick(p.x,p.z,12,p.rot+2.4,.45)");folge(40);shot('strasse')
    g.evaluate("tk(1500);S.springe(9,9);tk(40)");g.evaluate("blick(v.x,v.z,34,.6,.6)");shot('ort')
    g.evaluate("()=>{const b=v.b.filter(b=>b.done&&['haus','huette','stadthaus','villa','wohnblock'].includes(b.k))[0]||v.b[1];window.b=b;S.zapf=1;blick(b.x+Math.sin(b.rot)*3,b.z+Math.cos(b.rot)*3,13,b.rot+.4,.2)}");shot('dach')
    b.close()
''')
