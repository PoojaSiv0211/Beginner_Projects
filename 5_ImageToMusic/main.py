import numpy as np
from PIL import Image

w,h=64,64
arr = np.tile(np.linspace(0,255,w,dtype=np.uint8),(h,1))
img = Image.fromarray(arr); img.save('generated.png')
scale = ['C4','D4','E4','F4','G4','A4','B4','C5']
pixels = np.array(img).flatten()
notes = [scale[int(v/256*len(scale))] for v in pixels[::128]]
open('notes.txt','w').write(' '.join(notes))
print('Saved generated.png and notes.txt')
