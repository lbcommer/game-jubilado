import json,glob,os,re,sys
from PIL import Image,ImageEnhance
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); S='../img'; os.makedirs(S,exist_ok=True)
def gr(im,sat=1.14,con=1.05,bri=1.03):
    a=None
    if im.mode=='RGBA': a=im.getchannel('A')
    r=im.convert('RGB'); r=ImageEnhance.Color(r).enhance(sat); r=ImageEnhance.Contrast(r).enhance(con); r=ImageEnhance.Brightness(r).enhance(bri)
    if a: r.putalpha(a)
    return r
def g(im,n,q=84): im.save(f'{S}/{n}.webp',quality=q,method=5,alpha_quality=88)
LAM={}
gr_={}
for f in sorted(glob.glob('sprites/*.png')):
    a,b=os.path.basename(f)[:-4].split('-'); gr_.setdefault(a,{})[b]=f
for n,F in gr_.items():
    ims={k:Image.open(f) for k,f in F.items()}; bb=[i.getbbox() for i in ims.values()]; x0=max(0,min(b[0] for b in bb)-2); y0=max(0,min(b[1] for b in bb)-2); x1=max(b[2] for b in bb)+2; y1=max(b[3] for b in bb)+2; w,h=x1-x0,y1-y0; c=min(len(ims),max(1,3400//w)); r=-(-len(ims)//c)
    o=Image.new('RGBA',(w*c,h*r)); fr={}
    for i,(k,im) in enumerate(ims.items()): o.paste(im.crop((x0,y0,x1,y1)),(i%c*w,i//c*h)); fr[k]=i
    g(gr(o),'g-'+n,86); P=1.9; LAM[n]=dict(w=w,h=h,c=c,p=P,ox=round(1.2*100*P-x0,1),oy=round(2.8*100*P-y0,1),f=fr)
ESC=('casa','plaza','hogar','super','ambu','obra','cola')
def gr_esc(im,media): # misma correccion exacta para el fondo y para sus parches, o se notan los bordes
    a=im.getchannel('A') if im.mode=='RGBA' else None; r=ImageEnhance.Color(im.convert('RGB')).enhance(1.12); r=Image.blend(Image.new('RGB',r.size,(media,)*3),r,1.05); r=ImageEnhance.Brightness(r).enhance(1.08)
    if a: r.putalpha(a)
    return r
MED={e:round(np.asarray(ImageEnhance.Color(Image.open(f'esc/{e}.png').convert('RGB')).enhance(1.12).convert('L')).mean()) for e in ESC}
for f in glob.glob('esc/*.png'):
    n=os.path.basename(f)[:-4]; im=Image.open(f); e=n.split('-')[0]
    if e not in ESC: g(gr(im) if im.mode=='RGBA' else gr(im,1.12,1.05,1.08),n,88 if im.mode=='RGBA' else 84 if n!='hule' else 80); continue
    r=gr_esc(im,MED[e])
    if '-' in n and im.mode!='RGBA': # parche: borde difuminado
        w,h=r.size; m=16; x=np.minimum(np.arange(w),np.arange(w)[::-1])/m; y=np.minimum(np.arange(h),np.arange(h)[::-1])/m; al=np.clip(np.minimum(x[None,:],y[:,None]),0,1); al=al*al*(3-2*al); r.putalpha(Image.fromarray((al*255).astype('uint8')))
    g(r,n,88 if '-' in n else 84)
Z=json.load(open('zonas.json')); PA=json.load(open('parches.json')); open('../datos.js','w').write('// Generado por el taller de plastilina: laminas de animacion, zonas tactiles y parches de cada escenario.\nconst LAMINAS = '+json.dumps(LAM)+';\nconst ZONAS = '+json.dumps(Z)+';\nconst PARCHES = '+json.dumps(PA)+';\n')
print(len(LAM),sum(os.path.getsize(x) for x in glob.glob(S+'/*'))/1e6,'MB')
