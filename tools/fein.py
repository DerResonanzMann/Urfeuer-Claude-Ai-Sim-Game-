# Zweiter Durchgang: dieselben Modelle mit feineren Netzen, nur für die hohen Grafikstufen am PC
import os,sys;os.environ['FEIN']='1'
import buildings,more,werk,deko,laden,tiefbau,creatures,autos
from lib import dump
W=set(sys.argv[1].split(',')) if len(sys.argv)>1 else None
L=[m for m in buildings.MODELS if not m.name.endswith('_f') and not m.name.startswith(('oak_l','maple_l','birch_l','grass_l'))]+creatures.allc()
if not W or 'car' in W:
    A=autos.alle();L=[m for m in L if m.name not in{a.name for a in A}]+A
for m in L:
    for k in list(m.meta):
        if k not in('skin','pivots','parts','h','L'):m.meta.pop(k)
import json
B={k:v['n'] for k,v in json.load(open('../game/models.json')).items()}
L=[m for m in L if (not W or m.name in W) and len(m.r[0])<65000 and len(m.r[0])>B.get(m.name,0)*1.08]
AP='fein.json';alt=json.load(open(AP)) if W and os.path.exists(AP) else {}
c=dump(L,AP)
if alt:alt.update(json.load(open(AP)));json.dump(alt,open(AP,'w'),separators=(',',':'))
print(len(c),sum(c.values()),{k:(B.get(k),v) for k,v in c.items() if k in('human','horse','cow','oak_h','oak_t','fir_l','pine_l','house_a','town_b','cart','car','campfire','lantern','bush_l')})
