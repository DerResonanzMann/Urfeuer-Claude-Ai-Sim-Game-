# Felltextur für die hohen Stufen (Schicht 11): kurze Haare, nahtlos, selbst erzeugt
import numpy as np,cv2
from PIL import Image
r=np.random.default_rng(4);K=1024;H=np.full((K,K),.5,np.float32)
yy,xx=np.mgrid[0:K,0:K]*2*np.pi/K
fl=.35*np.sin(xx+np.sin(yy))+.3*np.sin(2*yy+np.cos(xx*2))+.2*np.sin(3*xx-yy*2)
for lage in range(5):
    for _ in range(26000):
        x,y=r.integers(0,K,2);l=r.uniform(16,42);a=.45+fl[y,x]*.55+r.normal(0,.16);c=float(np.clip(.28+.13*lage+r.normal(0,.12),0,1));dx,dy=np.cos(a)*l,np.sin(a)*l
        for ox in((0,-K) if x+abs(dx)+3>K else (0,)) if dx>=0 else ((0,K) if x+dx<3 else (0,)):
            for oy in((0,-K) if y+dy+3>K else (0,)) if dy>=0 else ((0,K) if y+dy<3 else (0,)):
                p=[(x+ox,y+oy),(x+ox+dx*.5-dy*.06,y+oy+dy*.5+dx*.06),(x+ox+dx,y+oy+dy)]
                cv2.polylines(H,[np.array([[int(u*16),int(v*16)] for u,v in p])],False,c,1,cv2.LINE_AA,4)
B=H*.8+cv2.copyMakeBorder(H,8,8,8,8,cv2.BORDER_WRAP)[8:-8,8:-8]*.2
o=np.asarray(Image.open('../game/hdc11.webp').convert('RGB')).astype(np.float32);n=np.asarray(Image.open('../game/hdn11.webp').convert('RGB')).astype(np.float32)
Lu=float((o@[.3,.59,.11]).mean());print(o.mean((0,1)),n.mean((0,1)),n.std((0,1)))
g=(B-B.mean())/B.std();C=np.stack([Lu*(1+.17*g)*t for t in(1.035,1.0,.955)],2);Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save('../game/hdc11.webp',quality=86)
S=cv2.GaussianBlur(cv2.copyMakeBorder(B,8,8,8,8,cv2.BORDER_WRAP),(0,0),.9)[8:-8,8:-8];dx=(np.roll(S,-1,1)-np.roll(S,1,1))*1.5;dy=(np.roll(S,-1,0)-np.roll(S,1,0))*1.5
N=np.stack([np.full((K,K),205.)-12*g,128-dx*127,128-dy*127],2);Image.fromarray(np.clip(N,0,255).astype(np.uint8)).save('../game/hdn11.webp',quality=88)
