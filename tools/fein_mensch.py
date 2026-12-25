# Nur den Menschen neu fein rechnen und in fein.json ersetzen
import os,json;os.environ['FEIN']='1'
import creatures
from lib import dump
h=creatures.human()
for k in list(h.meta):
    if k not in('skin','pivots','parts','h','L'):h.meta.pop(k)
alt=json.load(open('fein.json'));print(dump([h],'fein_h.json'));alt.update(json.load(open('fein_h.json')));os.remove('fein_h.json');json.dump(alt,open('fein.json','w'),separators=(',',':'))
