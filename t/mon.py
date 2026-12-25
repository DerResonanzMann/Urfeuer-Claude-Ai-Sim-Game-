import sys
from PIL import Image
L=sys.argv[1:];im=[Image.open(f's_{i}.png').convert('RGB') for i in L];w,h=im[0].size;c=2;W=960;H=int(W*h/w) if w>=h else int(W*h/w)
o=Image.new('RGB',(W*c,H*((len(L)+1)//2)))
for i,m in enumerate(im):o.paste(m.resize((W,H)),((i%2)*W,(i//2)*H))
o.save('m.jpg',quality=88)
