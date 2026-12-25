#!/usr/bin/env python3
"""Nimmt nicht mehr gebrauchte Modelle aus models.json, fein.gz und fein_m.gz heraus: ausduennen.py liste.json"""
import sys,json,gzip,struct,os
W=set(json.load(open(sys.argv[1])));G='/home/claude/dorf/game/'
J=json.load(open(G+'models.json'));n=len(J);J={k:v for k,v in J.items() if k not in W};json.dump(J,open(G+'models.json','w'),separators=(',',':'));print('models.json',n,len(J),os.path.getsize(G+'models.json')//1000,'kB')
for f in('fein.gz','fein_m.gz'):
    b=gzip.open(G+f).read();h=struct.unpack('<I',b[:4])[0];d=json.loads(b[4:4+h]);o=4+h;D={};out=bytearray()
    for k,m in d.items():
        if k in W:continue
        m=dict(m)
        for q in('p','nr','uv','c','e','b','i'):
            if q in m and isinstance(m[q],list) and len(m[q])==2:
                a,l=m[q];out+=b'\0'*(-len(out)%4);m[q]=[len(out),l];out+=b[o+a:o+a+l]
        D[k]=m
    H=json.dumps(D,separators=(',',':')).encode();H+=b' '*(-len(H)%4);open(G+f,'wb').write(gzip.compress(struct.pack('<I',len(H))+H+bytes(out),9,mtime=0));print(f,len(d),len(D),os.path.getsize(G+f)//1000,'kB')
