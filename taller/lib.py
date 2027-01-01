# Taller de plastilina: modelado y render de "Los de la valla" con Blender (bpy). 1 unidad = 100 unidades de juego.
import bpy, math, os, random, contextlib
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
_D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fuentes')
F={'b':os.path.join(_D,'bowlby.ttf'),'g':os.path.join(_D,'grand.ttf')}
_M=[Matrix.Identity(4)]; _T=[None]; MATS={}; FT={}
rnd=random.Random(7)
def reset(seed=7):
    global MATS,FT
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS={}; FT={}; rnd.seed(seed); _M[:]=[Matrix.Identity(4)]; _T[:]=[None]
@contextlib.contextmanager
def en(p=(0,0,0),rot=(0,0,0),s=1):
    s=(s,s,s) if not hasattr(s,'__len__') else s
    m=Matrix.Translation(Vector(p))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()@Matrix.Diagonal((*s,1))
    _M.append(_M[-1]@m)
    try: yield
    finally: _M.pop()
@contextlib.contextmanager
def tag(t):
    _T.append(t)
    try: yield
    finally: _T.pop()
def lin(h):
    if not isinstance(h,str): return tuple(h)[:3]
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h; v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)

# ---------- materiales ----------
def mat(col,tipo='barro',rough=None,vcol=False,esc=1.0,bump=1.0,col2=None):
    k=(col if isinstance(col,str) else tuple(col),tipo,rough,vcol,esc,bump,col2)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new(str(len(MATS))); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; c=lin(col)
    N=lambda t,**kw:(lambda q:([setattr(q,a,v) for a,v in kw.items()],q)[1])(n.new(t))
    tc=N('ShaderNodeTexCoord'); co=tc.outputs['Object']
    def ruido(s,det=2,dist=0):
        q=N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=s*esc; q.inputs['Detail'].default_value=det; q.inputs['Distortion'].default_value=dist; l.new(co,q.inputs['Vector']); return q.outputs['Fac']
    def onda(s,dire='X',dist=0,dets=1.0,tipo='BANDS',perfil='SIN'):
        q=N('ShaderNodeTexWave',wave_type=tipo,wave_profile=perfil); 
        if tipo=='BANDS': q.bands_direction=dire
        else: q.rings_direction='SPHERICAL'
        q.inputs['Scale'].default_value=s*esc; q.inputs['Distortion'].default_value=dist; q.inputs['Detail Scale'].default_value=dets; l.new(co,q.inputs['Vector']); return q.outputs['Fac']
    def math_(op,a,b_=None):
        q=N('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b_)):
            if v is None: continue
            if hasattr(v,'is_output'): l.new(v,q.inputs[i])
            else: q.inputs[i].default_value=v
        return q.outputs[0]
    def mezcla(f,a,b_):
        q=N('ShaderNodeMix',data_type='RGBA'); 
        if hasattr(f,'is_output'): l.new(f,q.inputs[0])
        else: q.inputs[0].default_value=f
        for i,v in ((6,a),(7,b_)):
            if hasattr(v,'is_output'): l.new(v,q.inputs[i])
            else: q.inputs[i].default_value=(*v,1)
        return q.outputs[2]
    def rampa(f,a,b_):
        q=N('ShaderNodeMapRange'); l.new(f,q.inputs[0]); q.inputs[1].default_value=a; q.inputs[2].default_value=b_; return q.outputs[0]
    base=c
    if vcol:
        at=N('ShaderNodeAttribute',attribute_name='Col'); base=at.outputs['Color']
    osc=tuple(x*.72 for x in c)
    R=.52; h=None; fuerza=.35
    lum=ruido(3.2,3)
    if tipo in('barro','piel','brillo'):
        huella=math_('MULTIPLY',onda(26,dist=5,dets=1.4,tipo='RINGS'),rampa(ruido(2.3),.5,.62))
        h=math_('ADD',math_('ADD',math_('MULTIPLY',ruido(5,2),1.0),math_('MULTIPLY',ruido(28,3),.16)),math_('MULTIPLY',huella,.05))
        if not vcol: base=mezcla(rampa(lum,.35,.75),tuple(x*.9 for x in c),tuple(min(1,x*1.06) for x in c))
        fuerza=.42 if tipo=='barro' else .22
        if tipo=='piel':
            b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(.12,.045,.025); b.inputs['Subsurface Scale'].default_value=.6; R=.46
        if tipo=='brillo': R=.18; b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.12
    elif tipo=='punto': # jersey de lana
        zz=N('ShaderNodeTexWave',wave_type='BANDS',bands_direction='Z'); zz.inputs['Scale'].default_value=9*esc; zz.inputs['Distortion'].default_value=1.2; zz.inputs['Detail Scale'].default_value=6; l.new(co,zz.inputs['Vector'])
        xx=onda(8,'DIAGONAL',1.0,4); h=math_('ADD',math_('MULTIPLY',zz.outputs['Fac'],xx),math_('MULTIPLY',ruido(70,3),.35)); base=mezcla(rampa(h,.1,.9),osc,tuple(min(1,x*1.12) for x in c)) ; R=.85; fuerza=.36
        b.inputs['Sheen Weight'].default_value=.35
    elif tipo=='tela':
        h=math_('ADD',math_('MULTIPLY',ruido(4,3,.6),1.0),math_('MULTIPLY',math_('MULTIPLY',onda(38,'X',.6),onda(38,'Z',.6)),.10)); R=.8; fuerza=.4; base=mezcla(rampa(lum,.3,.75),tuple(x*.86 for x in c),c) if not vcol else base; b.inputs['Sheen Weight'].default_value=.2
    elif tipo=='tweed':
        s1=ruido(48,1); s2=ruido(60,2); c2=lin(col2) if col2 else tuple(min(1,x*1.9) for x in c); esp=onda(16,'DIAGONAL',1.5,3)
        base=mezcla(rampa(s1,.55,.62),mezcla(rampa(esp,.3,.7),osc,c),c2); h=math_('ADD',math_('MULTIPLY',esp,.4),s2); R=.9; fuerza=.5; b.inputs['Sheen Weight'].default_value=.4
    elif tipo=='pelo':
        w=onda(14,'X',3.5,2.2); h=math_('ADD',w,math_('MULTIPLY',ruido(9),.6)); base=mezcla(rampa(w,.1,.8),tuple(x*.78 for x in c),c); R=.6; fuerza=.6
    elif tipo=='madera':
        w=onda(2.6,'X' if col2!='X' else 'Z',2.6,.55); g=ruido(3,4); base=mezcla(w,tuple(x*.76 for x in c),tuple(min(1,x*1.08) for x in c)); h=math_('ADD',math_('MULTIPLY',w,.35),math_('ADD',math_('MULTIPLY',g,.4),math_('MULTIPLY',ruido(24,3),.12))); R=.5; fuerza=.35
    elif tipo=='metal':
        h=math_('ADD',ruido(5,2),math_('MULTIPLY',ruido(30,2),.1)); R=.34; fuerza=.14; b.inputs['Metallic'].default_value=.85; base=mezcla(rampa(lum,.3,.8),tuple(x*.75 for x in c),c)
    elif tipo=='pared':
        h=math_('ADD',ruido(2.2,4),math_('MULTIPLY',ruido(16,4),.35)); R=.85; fuerza=.3; base=mezcla(rampa(ruido(.9,5),.3,.75),tuple(x*.92 for x in c),tuple(min(1,x*1.03) for x in c)) if not vcol else base
    elif tipo=='piedra':
        h=math_('ADD',ruido(4,5),math_('MULTIPLY',ruido(30,4),.4)); R=.9; fuerza=.55; base=mezcla(rampa(ruido(7,5),.35,.7),tuple(x*.72 for x in c),c)
    elif tipo=='hojas':
        h=ruido(12,3); R=.55; fuerza=.4; oi=N('ShaderNodeObjectInfo'); base=mezcla(rampa(ruido(1.2,2),.3,.7),tuple(x*.55 for x in c),tuple(min(1,x*1.3) for x in c))
    elif tipo=='luz':
        b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=esc*3; 
    elif tipo=='vidrio':
        b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.02; b.inputs['Alpha'].default_value=.14; b.inputs['IOR'].default_value=1.1; R=None
    if hasattr(base,'is_output'): l.new(base,b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=(*base,1)
    if R is not None: b.inputs['Roughness'].default_value=rough if rough is not None else R
    if h is not None:
        bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=min(1,fuerza*bump); bp.inputs['Distance'].default_value=.035; l.new(h,bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    MATS[k]=m; return m
def M(m): return mat(m) if isinstance(m,(str,tuple)) else m

# ---------- mallas ----------
def malla(V,Fc,m,suave=True,vcol=None):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float,v)) for v in V],[],Fc); me.update()
    if suave: me.shade_smooth()
    if vcol is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([np.asarray(vcol),np.ones((len(V),1))],1).ravel().astype('f4'))
    ob=bpy.data.objects.new('o',me); return pon(ob,m)
def pon(ob,m):
    bpy.context.scene.collection.objects.link(ob); ob.matrix_world=_M[-1].copy()
    if m is not None: ob.data.materials.append(M(m))
    if _T[-1]: ob['tag']=_T[-1]
    return ob
def bulto(V,a,f=1.7,s=0):
    if not a: return V
    return np.array([np.array(v)+np.array(noise.noise_vector(Vector(v)*f+Vector((s,s*.7,-s))))*a for v in V])
def rejilla(nu,nv,ciclo=True):
    Fc=[]
    for i in range(nv-1):
        for j in range(nu if ciclo else nu-1): Fc.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
    return Fc
def ball(p,r,m,rot=(0,0,0),seg=28,wonk=.012,fn=None,vcol=None,desde=0,hasta=1):
    r=(r,r,r) if not hasattr(r,'__len__') else r; nv=seg*2//3; V=[]
    for i in range(nv):
        a=math.pi*(desde+(hasta-desde)*i/(nv-1)); 
        for j in range(seg):
            b=2*math.pi*j/seg; V.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    V=np.array(V); 
    if fn: V=np.array([fn(*v) for v in V])
    V=V*np.array(r); s=rnd.random()*50; V=bulto(V,wonk*min(1,max(r)*2.2),1.7/max(.25,max(r)),s)
    with en(p,rot): return malla(V,rejilla(seg,nv),m,vcol=vcol(V) if vcol else None)
def caja(p,s,m,bev=.03,rot=(0,0,0),wonk=.012,n=5):
    hx,hy,hz=[max(x/2,.002) for x in s]; b=min(bev,hx,hy,hz)*.999; H=(hx,hy,hz); V=[];Fc=[]
    def eje(h): 
        k=max(1,min(14,int(n*h*1.2)+1)); return [-h,-h+b*.35,-h+b]+[(-h+b)+(2*(h-b))*i/k for i in range(1,k)]+[h-b,h-b*.35,h]
    for ax in range(3):
        u,v=[(1,2),(2,0),(0,1)][ax]
        for sg in(-1,1):
            A,Bv=eje(H[u]),eje(H[v]); o=len(V)
            for q in Bv:
                for w in A:
                    P=[0,0,0]; P[ax]=sg*H[ax]; P[u]=w; P[v]=q; V.append(P)
            na=len(A)
            for i in range(len(Bv)-1):
                for j in range(na-1):
                    f=(o+i*na+j,o+i*na+j+1,o+(i+1)*na+j+1,o+(i+1)*na+j); Fc.append(f if sg>0 else f[::-1])
    V=np.array(V,float); I=np.clip(V,[-hx+b,-hy+b,-hz+b],[hx-b,hy-b,hz-b]); d=V-I; L=np.linalg.norm(d,axis=1,keepdims=True); V=I+d/np.maximum(L,1e-9)*b
    V=bulto(V,wonk,1.3,rnd.random()*50)
    with en(p,rot):
        ob=malla(V,Fc,m); 
    return ob
def suavel(P,k=6):
    P=[np.array(p,float) for p in P]
    if len(P)<3: return [P[0]+(P[1]-P[0])*i/k for i in range(k+1)]
    Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for i in range(1,len(Q)-2):
        for j in range(k):
            t=j/k; a,b,c,d=Q[i-1:i+3]; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return out+[P[-1]]
def tubo(P,r,m,seg=12,k=6,wonk=.006,punta=True,aplana=1,cierra=False,recto=False):
    P=[np.array(p,float) for p in P]; Q=P if recto else suavel(P,k); n=len(Q); r=[r,r] if not hasattr(r,'__len__') else list(r); R=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r)
    T=[Q[min(i+1,n-1)]-Q[max(i-1,0)] for i in range(n)]; T=[t/max(1e-9,np.linalg.norm(t)) for t in T]; u=np.cross(T[0],[0,0,1]); 
    if np.linalg.norm(u)<.1: u=np.cross(T[0],[0,1,0])
    u/=np.linalg.norm(u); V=[]; an=[]
    if punta and not cierra:
        for a in(.15,.5,.8): an.append((0,-math.sqrt(1-a*a)*R[0]*.9,a))
    an+=[(i,0,1) for i in range(n)]
    if punta and not cierra:
        for a in(.8,.5,.15): an.append((n-1,math.sqrt(1-a*a)*R[-1]*.9,a))
    U=[u]
    for i in range(1,n): w=U[-1]-T[i]*np.dot(U[-1],T[i]); U.append(w/np.linalg.norm(w))
    for i,o,e in an:
        w=np.cross(T[i],U[i])
        for j in range(seg):
            a=2*math.pi*j/seg; V.append(Q[i]+T[i]*o+(U[i]*math.cos(a)+w*math.sin(a)*aplana)*R[i]*e)
    N=len(an); Fc=rejilla(seg,N); 
    if not cierra: Fc+=[tuple(range(seg))[::-1],tuple((N-1)*seg+j for j in range(seg))]
    else: Fc+=[((N-1)*seg+j,(N-1)*seg+(j+1)%seg,(j+1)%seg,j) for j in range(seg)]
    return malla(bulto(np.array(V),wonk,2.2,rnd.random()*50),Fc,m)
def torno(perfil,p,m,seg=36,rot=(0,0,0),wonk=.008,sy=1):
    V=[(r*math.cos(2*math.pi*j/seg),sy*r*math.sin(2*math.pi*j/seg),z) for r,z in perfil for j in range(seg)]
    with en(p,rot): return malla(bulto(np.array(V),wonk,1.8,rnd.random()*50),rejilla(seg,len(perfil))+[tuple(range(seg))[::-1],tuple((len(perfil)-1)*seg+j for j in range(seg))],m)
def aro(p,R,r,m,rot=(0,0,0),seg=36,ov=1):
    with en(p,rot): return tubo([(R*math.cos(2*math.pi*i/seg),ov*R*math.sin(2*math.pi*i/seg),0) for i in range(seg)],r,m,seg=8,recto=True,cierra=True,wonk=.003)
def forma(pts,p,m,prof=.05,bev=.015,rot=(90,0,0)):
    cu=bpy.data.curves.new('f','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(0,prof/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=2
    for P in (pts if isinstance(pts[0][0],(tuple,list)) else [pts]):
        s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,(x,y) in enumerate(P): s.points[i].co=(x,y,0,1)
    with en(p,rot): return pon(bpy.data.objects.new('f',cu),m)
def texto(s,p,t,m,ext=.03,bev=.006,rot=(90,0,0),f='b',al='CENTER'):
    bev=min(bev,t*.016); ext=min(ext,t*.14)
    if f not in FT: FT[f]=bpy.data.fonts.load(F[f])
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=FT[f]; cu.size=t; cu.align_x=al; cu.align_y='CENTER'; cu.extrude=ext/2; cu.bevel_depth=bev; cu.bevel_resolution=2; cu.space_line=.95
    with en(p,rot): return pon(bpy.data.objects.new('t',cu),m)
def une(obs,vox=.02,m=None,alisa=6): # funde piezas de barro
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.iterations=alisa; s.factor=.5
    return o

# ---------- luz, camara y render ----------
def luz(p,mira,tam,w,col=(1,1,1),tipo='AREA',ty=None,ang=.02):
    d=bpy.data.lights.new('l',tipo); d.energy=w; d.color=lin(col)
    if tipo=='AREA': d.shape='RECTANGLE'; d.size=tam; d.size_y=ty or tam
    elif tipo=='SUN': d.angle=ang
    else: d.shadow_soft_size=tam
    o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(mira)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
def mundo(col,f=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*lin(col),1); b.inputs[1].default_value=f
CAM={}
def camara(x0,x1,z0,z1,D,h):
    """El plano y=0 se proyecta exactamente en el rectangulo [x0,x1]x[z0,z1]"""
    s=bpy.context.scene; ca=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',ca); s.collection.objects.link(o); s.camera=o; w,al=x1-x0,z1-z0; m=max(w,al)
    ca.sensor_fit='HORIZONTAL' if w>=al else 'VERTICAL'; ca.sensor_width=ca.sensor_height=36; ca.lens=36*D/m; o.location=((x0+x1)/2,-D,h); o.rotation_euler=(math.pi/2,0,0); ca.shift_y=((z0+z1)/2-h)/m; ca.clip_end=300
    CAM.update(x0=x0,x1=x1,z0=z0,z1=z1,D=D,h=h,cx=(x0+x1)/2)
def en_prof(x,z,d): # punto del mundo a profundidad d que se ve en (x,z) del plano de juego
    k=(CAM['D']+d)/CAM['D']; return (CAM['cx']+(x-CAM['cx'])*k,d,CAM['h']+(z-CAM['h'])*k)
def proy(v):
    k=CAM['D']/(CAM['D']+v[1]); return CAM['cx']+(v[0]-CAM['cx'])*k, CAM['h']+(v[2]-CAM['h'])*k
def render(ruta,ppu,muestras=32,transp=False,borde=None,exp=0,denoise=True):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=muestras; c.use_denoising=denoise; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.07; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=8; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    r.film_transparent=transp; r.resolution_x=round((CAM['x1']-CAM['x0'])*ppu); r.resolution_y=round((CAM['z1']-CAM['z0'])*ppu); r.resolution_percentage=100; r.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exp
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if transp else 'RGB'; r.filepath=ruta
    if borde:
        x0,x1,z0,z1=borde; W,H=CAM['x1']-CAM['x0'],CAM['z1']-CAM['z0']; r.use_border=r.use_crop_to_border=True; r.border_min_x=(x0-CAM['x0'])/W; r.border_max_x=(x1-CAM['x0'])/W; r.border_min_y=(z0-CAM['z0'])/H; r.border_max_y=(z1-CAM['z0'])/H
    else: r.use_border=False
    bpy.ops.render.render(write_still=True)
