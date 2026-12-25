from sh import *
src=open('fxb.py').read();ns={};exec(src.split("shots([")[0],ns);L=ns['L']
js=L['pflaster'].replace("return [R.p","const m=V.steine,M=new Float32Array(m.instanceMatrix.array.slice(0,16));const qq=R.pts[R.p];return JSON.stringify([m.count,m.visible,m.parent===V.sc,m.layers.mask,[...M],qq,W.hy(qq.x,qq.z),W.h(qq.x,qq.z),V.cam.layers.mask,m.material.visible]);return [R.p")
shots([('ste',js)],'stadt',1280,720)
