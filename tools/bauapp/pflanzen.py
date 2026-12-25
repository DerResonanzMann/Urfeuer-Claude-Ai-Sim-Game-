#!/usr/bin/env python3
"""Pflanzen fürs Spiel: Arten, Fassungen und Wuchs aus der Bauapp. pflanzen.py plan.json"""
import json,sys
L=[]
def A(nm,a,s,w=1,**k):L.append({'datei':'pf_'+nm,"zeitalter":1,'alter':.05,'jahreszeit':1,'offen':1,'ks':2,'lods':[[{'klein':.02,'det':1},0]],'plus':[['pfl',0,0,0,0,None,{'s':s,'v':{'a':a,'w':w,**k}}]]})
for i,s in enumerate((11,57,203)):
    A(f'oak_{i}','eiche',s,d=72);A(f'maple_{i}','ahorn',s,d=72);A(f'birch_{i}','birke',s,d=72);A(f'fir_{i}','tanne',s,d=72);A(f'pine_{i}','kiefer',s,d=72)
A('fest','wtanne',5,d=70)
for i,a in enumerate(('strauch','hasel','beere')):A(f'bush_{i}',a,31+i,.9)
A('fern','farn',4);A('heide','lavendel',9,n=3);A('pilz','pilz',3,n=1);A('stamm','stamm',7);A('stumpf','stumpf',5);A('schilf','schilf',5,n=2);A('weizen','weizen',5,n=2);A('blume_0','margerite',5,n=3);A('blume_1','mohn',6,n=3);A('blume_2','tulpe',7,n=3);A('blume_3','wild',8,n=3);A('klee','klee2',9,n=2);A('fels_0','felsb',3);A('fels_1','felsb',44);A('fels_2','stein',9);A('totholz','totholz',4);A('flieder','flieder',5,.9);A('rose','rosenst',5,.9)
json.dump(L,open(sys.argv[1],'w'));print(len(L))
