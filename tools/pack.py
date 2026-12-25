# Feine Modelle verpacken: fein.gz (PC) und fein_m.gz (Handy, nur was dort nah zu sehen ist). Aufbau: Länge des Kopfs, Kopf als JSON, Rohdaten
import json,base64,gzip,struct
D=json.load(open('fein.json'))
def pack(names,out):
    H={};B=bytearray()
    for k in names:
        v=D[k];h={q:v[q] for q in v if q not in('p','nr','uv','c','e','b','i')}
        for q in('p','nr','uv','c','e','b','i'):
            if v.get(q):
                r=base64.b64decode(v[q]);h[q]=[len(B),len(r)];B+=r
                while len(B)%4:B.append(0)
        H[k]=h
    j=json.dumps(H,separators=(',',':')).encode();raw=struct.pack('<I',len(j))+j+bytes(B);z=gzip.compress(raw,9,mtime=0);open('../game/'+out,'wb').write(z);print(out,len(names),round(len(raw)/1e6,1),'MB, gepackt',round(len(z)/1e6,1),'MB')
pack(list(D),'fein.gz')
X=('tower','flats','office','clinic','school','station','hall','barracks','armory','keep','factory','plane','heli','airport','police','firestation','inn','sawmill','stable','store','barn','bakery','tailor','loco','wtower','dec_garden','hedge','agrar','quarry','lumber')
pack([k for k in D if not k.startswith(X) or k in('policecar',)],'fein_m.gz')
