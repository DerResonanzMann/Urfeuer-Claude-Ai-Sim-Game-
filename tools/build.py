import buildings,more,werk,deko,laden,tiefbau,creatures
from lib import dump
P={m.name:{k:m.meta[k] for k in('cls','ctr','ph','parts')} for m in buildings.MODELS if 'cls' in m.meta}
import json;open('../game/parts.js','w').write('// Aus Blender: Bauteil-Reihenfolge je Modell. cls = Material (s Stein, w Holz), ctr = Ort des Bauteils, ph = Beginn von Rohbau, Dach, Ausbau\nexport const PARTS = {\n'+',\n'.join('  '+k+': '+json.dumps(v,separators=(',',':')) for k,v in P.items())+'\n};\n')
for m in buildings.MODELS:
    for k in('cls','ctr'):m.meta.pop(k,None)
print('ohne Halt:',{m.name:m.meta['lose'] for m in buildings.MODELS if m.meta.get('lose')})
D={m.name:m.meta['doors'] for m in buildings.MODELS if 'doors' in m.meta};open('../game/doors.js','w').write('// Aus Blender: Türen je Modell [x, y, z, Drehung, Breite, Höhe, Art]\nexport const DOORS = '+json.dumps(D,separators=(',',':'))+';\n')
c=dump(buildings.MODELS+creatures.allc(),'../game/models.json');print(sum(c.values()),len(c))
