# Favicon: la cabeza de Eusebio con su gorra. Necesita sprites/eusG-i0.png (python3 sprites.py).
import os
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im=Image.open('sprites/eusG-i0.png').convert('RGBA'); x0,y0,x1,y1=im.getbbox()
A=im.getchannel('A').crop((0,y0,im.width,y0+int((y1-y0)*.34))).getbbox()
cx=(A[0]+A[2])/2; l=(A[2]-A[0])*1.06
cab=im.crop((round(cx-l/2),round(y0-l*.04),round(cx+l/2),round(y0+l*.96))).resize((512,512),Image.LANCZOS)
fondo=Image.new('RGBA',(512,512)); ImageDraw.Draw(fondo).ellipse((0,0,511,511),fill=(255,201,60,255))
cab.putalpha(Image.composite(cab.getchannel('A'),Image.new('L',(512,512)),fondo.getchannel('A')))
ico=Image.alpha_composite(fondo,cab)
ico.resize((64,64),Image.LANCZOS).save('../favicon.png')
ico.resize((48,48),Image.LANCZOS).save('../favicon.ico',sizes=[(16,16),(32,32),(48,48)])
t=Image.new('RGB',(512,512),(255,201,60)); t.paste(cab,(0,0),cab); t.resize((180,180),Image.LANCZOS).save('../apple-touch-icon.png')
