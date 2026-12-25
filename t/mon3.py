import sys
from PIL import Image
L=sys.argv[1:];o=Image.new('RGB',(1920,360*((len(L)+2)//3)))
for i,n in enumerate(L):o.paste(Image.open(f's_{n}.png').convert('RGB').resize((640,360)),((i%3)*640,(i//3)*360))
o.save('m.jpg',quality=88)
