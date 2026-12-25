from pw import *
serve()
with sync_playwright() as p:
    b,g=page(p,1500,850);g.goto('http://127.0.0.1:8123/dev.html')
    g.wait_for_function('window.ready||window.err',timeout=120000);print(g.evaluate('window.err||"ok"'))
    g.evaluate('''()=>{const s=new Sim(1);s.w.H.fill(2);s.w.navAll();for(const t of s.w.trees)if(Math.abs(t.x)<60&&Math.abs(t.z)<50)t.st=4;for(const t of s.w.bushes)t.gone=true;for(const r of s.w.rocks)r.n=0;s.animals=[];window.s=s;const v=s.mkVillage(0,40);window.v=v;v.age=2;
     const K=[['zelt',0],['zelt',1],['zelt',2],['lager0',0],['huette',0],['huette',1],['huette',2],['brunnen',0],['jagd',0],['feld',0],['lager1',0],['haus',0],['haus',1],['haus',2],['schmiede',0],['schneider',0],['scheune',0],['halle',0],['mine',0],['stadthaus',0],['stadthaus',1],['stadthaus',2],['markt',0],['muehle',0],['schule',0],['burg',0],['statue',0],['laterne',0]];
     K.forEach(([k,m],i)=>{const b=s.place(v,k,(i%7-3)*13,-22+(i/7|0)*13.5,0.35,true);b.m=m;if(b.rows)b.rows.forEach((r,j)=>{r.s=2;r.g=j/5})});Object.assign(v.store,{holz:50,stein:40,essen:60,fleisch:30,leder:20,kohle:20,wasser:30,geld:80});
     s.home={x:0,z:0};V.load(s);s.t=DAY*.18;
     const A=['idle','walk','run','chop','pick','hammer','gather','sit','eatsit','bow','throw','chat','dance','cheer','punch','fish','hoe','sleep'],W={chop:'axe',pick:'pick',hammer:'hammer',gather:'basket',bow:'bow',throw:'spear',fish:'rod',hoe:'hoe'};
     window.pp=A.map((a,i)=>{const q=s.mkPerson({v,x:-14+(i%9)*3.4,z:60+(i/9|0)*4,sex:i%2?'f':'m',age:[24,30,9,40,66,35,22,28,50,30,33,5,26,70,31,45,38,29][i]});q.rot=.2;q.anim=a;q.tool=W[a]||null;q.at=.5;q.cloth=i%4;q.job=['holz','jagen','farm','stein','bauen'][i%5];q.carry=[null,{k:'holz'},null,null,null][i]||null;return q});pp[0].carry={k:'stein',n:1};v.king=pp[11].id;
     ['deer','boar','rabbit','wolf','sheep'].forEach((k,i)=>s.animals.push({id:900+i,k,x:-6+i*2.6,z:53,rot:1.3,s:1,anim:i%2?'walk':'graze',at:1,ph:1}));
     window.cam=(x,z,d,yaw,pit)=>{Object.assign(V.C,{x,z,tx:x,tz:z,d,td:d,yaw,tyaw:yaw,pit,tpit:pit});V.cy=undefined;for(let i=0;i<5;i++)V.frame(i<4?.12:.016,1)}}''')
    for i,a in enumerate(['-9,61,8,.1,.3','4.5,60,4.2,.15,.22','-14,60,3.2,.2,.2','-20,6,28,.3,.45','0,10,95,.5,.6']):
        g.evaluate('cam('+a+')');g.screenshot(path=f'g{i}.png',timeout=120000)
    g.evaluate('()=>{s.t=DAY*.6}');g.evaluate('cam(0,14,36,.4,.4)');g.screenshot(path='g5.png',timeout=120000);g.evaluate('()=>{s.t=DAY*.52}');g.evaluate('cam(0,14,40,2.4,.3)');g.screenshot(path='g6.png',timeout=120000)
    b.close()
