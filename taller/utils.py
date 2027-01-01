from lib import *
import lib, json, os
VAR={}; CAPA=[]; _V=[None]; _C=[0]
_pon=lib.pon
def pon(ob,m):
    o=_pon(ob,m)
    if _V[-1]: VAR.setdefault(_V[-1],[]).append(o)
    if _C[-1]: CAPA.append(o)
    return o
lib.pon=pon
@contextlib.contextmanager
def var(n):
    _V.append(n)
    try: yield
    finally: _V.pop()
@contextlib.contextmanager
def capa():
    _C.append(1)
    try: yield
    finally: _C.pop()
def inst(ob,p=(0,0,0),rot=(0,0,0),s=1):
    o=ob.copy(); o.hide_render=False; bpy.context.scene.collection.objects.link(o)
    with en(p,rot,s): o.matrix_world=lib._M[-1].copy()
    if lib._T[-1]: o['tag']=lib._T[-1]
    if _V[-1]: VAR.setdefault(_V[-1],[]).append(o)
    if _C[-1]: CAPA.append(o)
    return o
def prof(gy): a=(552-gy)/100; return a*CAM['D']/(CAM['h']-a)
def kd(d): return (CAM['D']+d)/CAM['D']
def sit(gx,gy,d,rot=(0,0,0),s=1): return en(en_prof(gx/100,(552-gy)/100,d),rot,kd(d)*s)
def piso(gx,d,rot=(0,0,0),s=1): p=en_prof(gx/100,0,d); return en((p[0],d,0),rot,kd(d)*s)
def baldosas(x0,x1,y0,y1,t,mats,z=0,junta=.012,alt=.05,wonk=.006,dibujo=None):
    q=[]
    for m in mats: q.append([caja((0,0,-alt/2),(t-junta,t-junta,alt),m,.018,wonk=wonk,n=2) for _ in range(3)])
    nx=int((x1-x0)/t)+1; ny=int((y1-y0)/t)+1
    for i in range(nx):
        for j in range(ny):
            o=rnd.choice(q[(i+j)%len(mats)]); inst(o,(x0+(i+.5)*t,y0+(j+.5)*t,z+rnd.uniform(-.004,.004)),(rnd.uniform(-.4,.4),rnd.uniform(-.4,.4),rnd.choice((0,90,180,270))+rnd.uniform(-.5,.5)))
            if dibujo and (i+j)%len(mats)==0: inst(dibujo,(x0+(i+.5)*t,y0+(j+.5)*t,z))
    for a in q:
        for o in a: o.hide_render=True
    if dibujo: dibujo.hide_render=True
def molde(f): # crea algo fuera de camara para instanciarlo
    f0=len(bpy.data.objects); a=set(bpy.data.objects); f(); n=[o for o in bpy.data.objects if o not in a]; return n
def pega(obs,p,rot=(0,0,0),s=1):
    with en(p,rot,s): m=lib._M[-1].copy()
    r=[]
    for ob in obs:
        o=ob.copy(); o.hide_render=False; bpy.context.scene.collection.objects.link(o); o.matrix_world=m@ob.matrix_world; r.append(o)
        if lib._T[-1]: o['tag']=lib._T[-1]
        if _V[-1]: VAR.setdefault(_V[-1],[]).append(o)
        if _C[-1]: CAPA.append(o)
    return r
def esconde(obs):
    for o in obs: o.hide_render=True
def en_limpio(f):
    M0=lib._M[:]; T0=lib._T[:]; lib._M[:]=[Matrix.Identity(4)]; lib._T[:]=[None]; _V.append(None); _C.append(0); n=molde(f); _V.pop(); _C.pop(); lib._M[:]=M0; lib._T[:]=T0
    bpy.context.view_layer.update(); esconde(n); return n
def tablas(x0,x1,z0,z1,y,w,col,gr=.04,tipo='madera'):
    n=max(1,round((x1-x0)/w)); w=(x1-x0)/n
    for i in range(n): caja((x0+(i+.5)*w,y,(z0+z1)/2),(w-.012,gr,z1-z0),mat(col,tipo,col2='X') if i%2 else mat(col,tipo,col2='X',esc=1.15),.012,rot=(0,rnd.uniform(-.15,.15),0),wonk=.008,n=3)
def geranio(p,s=1,col='#e2341f',maceta='#c1603a'):
    with en(p,(0,0,rnd.uniform(0,360)),s):
        torno([(.0,0),(.085,0),(.115,.16),(.135,.165),(.135,.21),(.11,.21),(.10,.17),(0,.17)],(0,0,0),mat(maceta,'barro'),seg=22)
        for i in range(13): a=rnd.uniform(0,6.28); r=rnd.uniform(.02,.15); ball((r*math.cos(a),r*math.sin(a),.24+rnd.uniform(0,.12)),(.065,.065,.022),mat(rnd.choice(('#3f8a3c','#56a447','#2f7434')),'hojas'),rot=(rnd.uniform(-40,40),rnd.uniform(-40,40),0),seg=10)
        for i in range(5):
            a=i*1.3+rnd.random(); r=rnd.uniform(.03,.12); P=(r*math.cos(a),r*math.sin(a),.40+rnd.uniform(0,.09)); tubo([(0,0,.2),P],.008,'#4c8a3c',seg=6)
            for k in range(8): b=rnd.uniform(0,6.28); c=rnd.uniform(-1,1.4); ball((P[0]+.04*math.cos(b)*math.cos(c),P[1]+.04*math.sin(b)*math.cos(c),P[2]+.035*math.sin(c)),.021,col,seg=8,wonk=0)
def botella(p,col,h=.62,r=.085,etq='#f4ead0',tapon='#2a2420'):
    torno([(0,0),(r,0),(r*1.03,h*.05),(r,h*.55),(r*.75,h*.66),(r*.34,h*.76),(r*.32,h*.95),(r*.4,h*.955),(r*.4,h*.985),(0,h*.985)],p,mat(col,'brillo'),seg=20,wonk=.006); torno([(r*1.04,h*.16),(r*1.055,h*.17),(r*1.055,h*.45),(r*1.04,h*.46)],p,mat(etq,'tela'),seg=20,wonk=.002); torno([(0,0),(r*.36,0),(r*.36,h*.07),(0,h*.07)],(p[0],p[1],p[2]+h*.97),tapon,seg=12,wonk=0)
def taza(p,col='#f4efe4',s=1):
    with en(p,(0,0,rnd.uniform(-60,60)),s): torno([(0,.01),(.06,0),(.07,.02),(.075,.13),(.066,.135),(.06,.03),(0,.03)],(0,0,0),mat(col,'brillo'),seg=20,wonk=.003); tubo([(.07,0,.11),(.12,0,.10),(.115,0,.05),(.065,0,.035)],.012,mat(col,'brillo'),seg=8)
def pano(x0,x1,z0,z1,y,m,ondas=.05,frec=14,nx=60,nz=26,recoge=None,grosor=.012):
    V=[]
    for i in range(nz):
        t=i/(nz-1)
        for j in range(nx):
            u=j/(nx-1); a,b=(x0,x1) if not recoge else recoge(t); x=a+(b-a)*u; V.append((x,y+ondas*math.sin(u*frec*1.7+math.sin(t*3)*.6)*(.4+.6*t)+.012*math.sin(t*9+u*7),z1+(z0-z1)*t))
    o=malla(bulto(np.array(V),.012,1.5),rejilla(nx,nz,False),m); o.modifiers.new('g','SOLIDIFY').thickness=grosor; return o
def cartel(p,w,h,txt,fondo,tinta,t,rot=(0,0,0),m2=None,bev=.04,f='b',gr=.07):
    with en(p,rot):
        caja((0,0,0),(w,gr,h),mat(fondo),bev); L=txt.split('\n'); 
        for i,l in enumerate(L): texto(l,(0,-gr/2-.008,(len(L)-1)*t*.55-i*t*1.1),t,mat(tinta),.035,.008,f=f)
def paquete(p,w,h,d,col,txt=None,tinta='#fff7e6',t=.1,rot=0):
    with en(p,(0,0,rot)):
        caja((0,0,h/2),(w,d,h),mat(col),.02)
        if txt: texto(txt,(0,-d/2-.006,h/2),t,mat(tinta),.012,.003)
def silueta(p,s=1,col='#a08c70'):
    with en(p,(0,0,0),s): ball((0,0,.26),(.06,.03,.07),col,seg=14); ball((0,0,.08),(.10,.035,.13),col,seg=14)
def zonas(esc,extra={}):
    bpy.context.view_layer.update(); Z={}
    for o in bpy.data.objects:
        t=o.get('tag')
        if not t or o.hide_render: continue
        P=[proy(o.matrix_world@Vector(c)) for c in o.bound_box]; a=[min(p[0] for p in P)*100,552-max(p[1] for p in P)*100,max(p[0] for p in P)*100,552-min(p[1] for p in P)*100]
        if t in Z: b=Z[t]; a=[min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])]
        Z[t]=a
    Z={k:[round(v[0]),round(v[1]),round(v[2]-v[0]),round(v[3]-v[1])] for k,v in Z.items()}
    J=json.load(open('zonas.json')) if os.path.exists('zonas.json') else {}; J[esc]=Z; json.dump(J,open('zonas.json','w'),indent=0); return Z
def region(obs,m=.22):
    bpy.context.view_layer.update(); P=[proy(o.matrix_world@Vector(c)) for o in obs for c in o.bound_box]
    return [max(CAM['x0'],min(p[0] for p in P)-m),min(CAM['x1'],max(p[0] for p in P)+m),max(CAM['z0'],min(p[1] for p in P)-m),min(CAM['z1'],max(p[1] for p in P)+m)]
def cam_escena(W,D,h): camara(0,W/100,-.48,7.72,D,h)
def vivos(L):
    r=[]
    for o in L:
        try: o.name; r.append(o)
        except ReferenceError: pass
    return r
def saca(esc,ppu,m,parches=(),exp=0,solo=None):
    """parches: nombre -> variantes que se muestran / 'n!' variantes que se ocultan en ese parche"""
    CAPA[:]=vivos(CAPA)
    for q in VAR: VAR[q]=vivos(VAR[q])
    os.makedirs('esc',exist_ok=True); Z=zonas(esc); info={}
    def vis(n,si):
        for o in VAR.get(n,[]): o.hide_render=not si
    for n in VAR: vis(n,n.endswith('!'))
    if solo is None or 'base' in solo: render(f'esc/{esc}.png',ppu,m,exp=exp)
    for n in parches:
        vis(n,True); vis(n+'!',False); r=region(VAR[n]+VAR.get(n+'!',[]))
        # ajusta a pixeles enteros
        X=lambda v:round((v-CAM['x0'])*ppu)/ppu+CAM['x0']; Zz=lambda v:CAM['z1']-round((CAM['z1']-v)*ppu)/ppu; r=[X(r[0]),X(r[1]),Zz(r[2]),Zz(r[3])]
        render(f'esc/{esc}-{n}.png',ppu,m,borde=r,exp=exp); info[n]=[round(r[0]*100,2),round(552-r[3]*100,2),round((r[1]-r[0])*100,2),round((r[3]-r[2])*100,2)]; vis(n,False); vis(n+'!',True)
    if CAPA:
        r=region(CAPA,.08); X=lambda v:round((v-CAM['x0'])*ppu)/ppu+CAM['x0']; Zz=lambda v:CAM['z1']-round((CAM['z1']-v)*ppu)/ppu; r=[X(r[0]),X(r[1]),Zz(r[2]),Zz(r[3])]
        c=set(CAPA)
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT') and o not in c: o.visible_camera=False
        render(f'esc/{esc}-delante.png',ppu,m,transp=True,borde=r,exp=exp); info['delante']=[round(r[0]*100,2),round(552-r[3]*100,2),round((r[1]-r[0])*100,2),round((r[3]-r[2])*100,2)]
    J=json.load(open('parches.json')) if os.path.exists('parches.json') else {}; J[esc]=info; json.dump(J,open('parches.json','w'),indent=0); print(esc,Z,info)
def empieza(): reset(); VAR.clear(); CAPA.clear(); _V[:]=[None]; _C[:]=[0]
def calle_fuera(x0,x1,z0,z1,y,luzf=1.1): # lo que se ve por una puerta o ventana: fachada soleada
    caja(((x0+x1)/2,y+1.6,(z0+z1)/2+1),(x1-x0+6,.05,z1-z0+6),mat('#9fd4ea','luz',esc=.35*luzf),.01,wonk=0)

def puerta(d,col='#8a4826',hoja='#a5613a',gx=112,fondo='#bfe4f0'):
    with tag('salir'), sit(gx,450,d):
        caja((0,.0,1.4),(1.26,.2,2.8),mat(fondo,'luz',esc=.55),.01,wonk=0)
        for s in(-1,1): caja((s*.70,-.10,1.42),(.16,.22,2.86),mat(col,'madera'),.035)
        caja((0,-.10,2.88),(1.62,.24,.18),mat(col,'madera',col2='X'),.035); caja((.05,-.12,.75),(1.1,.03,.5),mat('#e8b98a','pared'),.02); caja((-.25,-.125,1.35),(.55,.03,.9),mat('#d9805c','pared'),.02); [ball((x,-.13,1.32+z),(.15,.04,.13),mat('#5fae52','hojas'),seg=14) for x,z in((.22,.0),(.36,.12),(.42,-.03),(.30,.22))]; caja((.33,-.125,1.1),(.05,.03,.35),'#7a4a2a',.01)
        with en((.60,-.12,0),(0,0,-62)): caja((-.56,0,1.38),(1.14,.09,2.7),mat(hoja,'madera'),.03); [caja((-.56,-.055,z),(.78,.03,h),mat(col,'madera'),.03) for z,h in((.72,.95),(1.95,1.1))]; ball((-1.02,-.1,1.3),.055,mat('#e0b44a','metal'),seg=16)
        caja((0,-.45,.02),(1.05,.6,.05),mat('#7d6a3e','tweed'),.02)
def lampara(gx,d,z,col,w=70,r=.42,caida=3):
    p=en_prof(gx/100,z,d)
    with en(p): torno([(.06,.34),(.10,.30),(r*.8,.10),(r,0),(r*.96,0),(r*.76,.08),(.07,.26)],(0,0,0),mat(col,'brillo'),seg=30); ball((0,0,.02),.10,mat('#fff0c8','luz',esc=2),seg=16); tubo([(0,0,.3),(0,0,caida)],.012,'#222')
    luz((p[0],p[1],p[2]-.12),(p[0],p[1],0),.25,w,'#ffd9a0','POINT')
