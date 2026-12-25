#!/usr/bin/env python3
"""Vorschau: bilder.py plan.json aus.jpg [spalten]"""
import sys,json,io,base64
from roh import *
from PIL import Image,ImageDraw
kopie();L=json.load(open(sys.argv[1]));sp=int(sys.argv[3]) if len(sys.argv)>3 else 6;B=[];w=330
with sync_playwright() as p:
    b,pg=start(p);J="async([q,w])=>{const o=BAUO(q);let u=await baukasten.bild(o,w);await new Promise(r=>setTimeout(r,350));return await baukasten.bild(o,w)}"
    for q in L:
        try:d=pg.evaluate(J,[q,w])
        except Exception as x:print(q['datei'],str(x)[:260]);continue
        im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB');ImageDraw.Draw(im).text((5,3),q['datei'],fill=(0,0,0));B.append(im)
    b.close()
W_,H_=B[0].size;o=Image.new('RGB',(W_*sp,H_*((len(B)+sp-1)//sp)),(180,190,220))
for i,m in enumerate(B):o.paste(m,(i%sp*W_,i//sp*H_))
o.save(sys.argv[2],quality=85);print(o.size)
