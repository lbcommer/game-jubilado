from utils import *
def cam_c(w,h,ppu): # plano cenital: x a la derecha, y hacia arriba de la imagen
    s=bpy.context.scene; ca=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',ca); s.collection.objects.link(o); s.camera=o; ca.sensor_fit='HORIZONTAL' if w>=h else 'VERTICAL'; ca.lens=36*14/max(w,h); ca.sensor_width=ca.sensor_height=36; o.location=(0,0,14); CAM.update(x0=-w/2,x1=w/2,z0=-h/2,z1=h/2,D=14,h=0,cx=0)
def petanca(ppu,m):
    empieza(); cam_c(13.6,7.4,ppu); mundo('#a9d2ee',.7)
    caja((0,0,-.06),(16,10,.04),mat('#5f9a3c','hojas'),.01,n=8)
    br=[en_limpio(lambda c=c:[tubo([(0,0,0),(.02*q,.03,.07),(.06*q,.09*abs(q)+.02,.11)],[.012,.010,.003],mat(c),seg=5,k=3) for q in(-1.4,-.5,.5,1.4)]) for c in('#6fb044','#588f34','#86c456')]
    for i in range(2600):
        x,y=rnd.uniform(-7.2,7.2),rnd.uniform(-4.1,4.1)
        if abs(x)<1.68 and abs(y)<2.58: continue
        pega(rnd.choice(br),(x,y,-.04),(0,0,rnd.uniform(0,360)),rnd.uniform(1.1,2.1))
    for i in range(60):
        x,y=rnd.uniform(-7,7),rnd.uniform(-4,4)
        if abs(x)<1.8 and abs(y)<2.7: continue
        c=rnd.choice(('#fff','#ffd84a','#ef7fa4','#fff')); [ball((x+.035*math.cos(a),y+.035*math.sin(a),.12),(.028,.028,.012),c,seg=8,wonk=0) for a in np.linspace(0,6.283,6)[:-1]]; ball((x,y,.13),.02,'#e8a020',seg=8,wonk=0)
    V=[(-1.5+3*i/40,-2.4+4.8*j/64,.0+.012*noise.noise(Vector((i*.3,j*.3,0)))) for j in range(65) for i in range(41)]; malla(np.array(V),rejilla(41,65,False),mat('#e6bd82','piedra'))
    pd=en_limpio(lambda:ball((0,0,0),(.022,.018,.012),mat('#b98f56','piedra'),seg=8)); [pega(pd,(rnd.uniform(-1.45,1.45),rnd.uniform(-2.35,2.35),.0),(0,0,rnd.uniform(0,360)),rnd.uniform(.5,1.7)) for _ in range(420)]
    md=lambda e:mat('#a5653a','madera',col2=e)
    for s in(-1,1):
        for q in range(3): caja((s*1.61,-1.68+q*1.68,.06),(.20,1.65,.20),mat('#a5653a','madera',col2='X'),.04)
        for q in range(2): caja((-.86+q*1.72,s*2.51,.06),(1.68,.20,.20),mat('#a5653a','madera'),.04)
    ho=en_limpio(lambda:ball((0,0,0),(.09,.055,.012),mat('#d08a2e'),seg=8)); [pega(ho,(rnd.choice((-1,1))*rnd.uniform(1.9,6.5),rnd.uniform(-3.6,3.6),.06),(rnd.uniform(-15,15),0,rnd.uniform(0,360)),rnd.uniform(.7,1.2)) for _ in range(50)]
    # sombra moteada de un arbol fuera de campo
    for i in range(70): ball((rnd.uniform(-8.5,-4.6)+rnd.gauss(0,.3),rnd.uniform(1.2,5.2),4.5+rnd.random()),(rnd.uniform(.25,.5),rnd.uniform(.2,.4),.05),'#3d8236',seg=10).visible_camera=False
    luz((-7,6,13),(0,0,0),1,4.2,'#ffe6bd','SUN',ang=.04); render('esc/petanca.png',ppu,m)
def hule(m):
    empieza(); cam_c(12,3,130); mundo('#eaf2ff',.6); nx=220;nz=60; V=[]
    for j in range(nz):
        for i in range(nx): x=-6.4+12.8*i/(nx-1); y=-1.8+3.6*j/(nz-1); V.append((x,y,.07*noise.noise(Vector((x*.7,y*.55,1)))+.02*noise.noise(Vector((x*2,y*2,4)))))
    n=bpy.data.materials.new('hule'); n.use_nodes=True; N=n.node_tree.nodes; l=n.node_tree.links; b=N['Principled BSDF']; t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); l.new(t.outputs['Object'],s.inputs[0])
    def franja(o):
        a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=1/.62; l.new(o,a.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='FRACT'; l.new(a.outputs[0],f.inputs[0]); g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5; l.new(f.outputs[0],g.inputs[0]); return g.outputs[0]
    ad=N.new('ShaderNodeMath'); ad.operation='ADD'; l.new(franja(s.outputs[0]),ad.inputs[0]); l.new(franja(s.outputs[1]),ad.inputs[1]); h=N.new('ShaderNodeMath'); h.operation='MULTIPLY'; h.inputs[1].default_value=.5; l.new(ad.outputs[0],h.inputs[0]); r=N.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; r.color_ramp.interpolation='CONSTANT'; E[0].color=(*lin('#fff8ee'),1); E[1].position=.75; E[1].color=(*lin('#c42a22'),1); q=E.new(.25); q.color=(*lin('#ea8f86'),1); l.new(h.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.38
    malla(np.array(V),rejilla(nx,nz,False),n); luz((-6,5,7),(0,0,0),3,700,'#fff0d8'); luz((6,-4,6),(0,0,0),3,160,'#d8e6ff'); render('esc/hule.png',130,m)
def bolas():
    for n,c,c2 in(('b0','#b4c6ce','#0f8f86'),('b1','#d4583f','#5a120a'),('b2','#ffb400',None)):
        empieza(); cam_c(2.3,2.3,56); mundo('#dfeefc',.38); 
        if c2:
            b=mat(c,'brillo',rough=.22); ball((0,0,0),1,b,seg=60,wonk=0); [aro((0,0,.26 if q==0 else 0),.965 if q==0 else .985,.035,mat(c2,'brillo'),rot=(0,0,0) if q==0 else (68,0,35 if q==1 else -55),seg=60) for q in(1,2)]
        else: ball((0,0,0),1,mat(c,'brillo'),seg=50,wonk=.01)
        luz((-4,5,8),(0,0,0),3,460,'#fff0d8'); luz((5,-3,5),(0,0,0),2,50,'#bcd6ff'); render(f'esc/{n}.png',56,40,True)
def monedas():
    for v in(200,100,50,20,10,5,2,1):
        empieza(); cam_c(2.3,2.3,60); mundo('#f2f6ff',.8); oro=mat('#e0a92e','metal',rough=.3); pl=mat('#ccd3d8','metal',rough=.28); co=mat('#c06a34','metal',rough=.34)
        A,Bm=(pl,oro) if v==200 else (oro,pl) if v==100 else (oro,oro) if v>=10 else (co,co)
        torno([(0,0),(1.0,0),(1.02,.06),(1.0,.14),(.93,.15),(.92,.11),(0,.11)],(0,0,0),A,seg=60,wonk=.01); torno([(0,.1),(.72,.1),(.72,.13),(0,.135)],(0,0,0),Bm,seg=50,wonk=.006)
        t=str(v//100) if v>=100 else str(v); texto(t,(0,.0,.16),1.15 if len(t)<2 else .92,mat('#3a1e08'),.05,.01,rot=(0,0,0))
        luz((-4,5,7),(0,0,0),3,520,'#fff0d8'); luz((5,-3,5),(0,0,0),2,160,'#bcd6ff'); render(f'esc/m{v}.png',60,40,True)
if __name__=='__main__':
    import sys
    if sys.argv[1]=='p': petanca(60,8); hule(8)
    elif sys.argv[1]=='x': bolas(); monedas(); petanca(160,18)
    else: petanca(160,20); hule(24); bolas(); monedas()
