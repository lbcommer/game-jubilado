from utils import *
def pared_f(x0,x1,z1,d,col,zoc,g=.5):
    caja(((x0+x1)/2,d+.6,z1/2),(x1-x0,1.2,z1),mat(col,'pared'),.05,n=3); caja(((x0+x1)/2,d-.03,.42),(x1-x0+.04,.10,.84),mat(zoc,'piedra'),.03); caja(((x0+x1)/2,d-.08,z1+.05),(x1-x0+.24,.5,.20),mat('#f6e6c6','piedra'),.05); caja(((x0+x1)/2,d-.04,z1-.12),(x1-x0+.10,.3,.10),mat('#ead6b0','piedra'),.03)
    n=round((x1-x0)/.24); o=en_limpio(lambda:tubo([(0,-.32,0),(0,.5,.34)],.12,mat('#c4552f'),seg=10,punta=False,aplana=.8)); [pega(o,(x0+(i+.5)*(x1-x0)/n,d+.05,z1+.18),(0,rnd.uniform(-2,2),0),rnd.uniform(.96,1.04)) for i in range(n)]
def vent(gx,gy,w,h,d,post='#4f7a3a',barandal=False,flores=0,cort=True):
    with sit(gx,gy,d):
        caja((0,-.03,0),(w+.22,.12,h+.22),mat('#f6e6c6','piedra'),.03); caja((0,-.07,0),(w,.08,h),mat('#5f97ad','brillo',rough=.06),.01); 
        if cort: [caja((s*w*.33,-.115,0),(w*.30,.01,h*.96),mat('#f7f3e6','tela'),.004,wonk=.01) for s in(-1,1)]
        mk=mat('#fffaf0','madera'); caja((0,-.13,0),(.055,.05,h),mk,.012); caja((0,-.13,h*.12),(w,.05,.05),mk,.012); [caja((s*w/2,-.13,0),(.06,.06,h+.04),mk,.012) for s in(-1,1)]; [caja((0,-.13,s*h/2),(w+.06,.06,.06),mk,.012) for s in(-1,1)]
        if post:
            mp=mat(post,'madera')
            for s in(-1,1):
                with en((s*(w/2+.20),-.13,0),(0,0,s*rnd.uniform(4,16))): caja((0,0,0),(.32,.05,h+.06),mp,.015); [caja((0,-.03,-h/2+.10+i*(h-.1)/9),(.25,.03,.055),mp,.01,rot=(25,0,0)) for i in range(10)]
        if barandal:
            zb=-h/2-.16; W=w+1.0; caja((0,-.36,zb),(W,.78,.12),mat('#e6d3ae','piedra'),.03); hi=mat('#26262e','brillo'); [tubo(P,.024,hi,seg=8,recto=True) for P in([(-W/2+.05,-.70,zb+.60),(W/2-.05,-.70,zb+.60)],[(-W/2+.05,-.70,zb+.14),(W/2-.05,-.70,zb+.14)],[(-W/2+.05,-.70,zb+.60),(-W/2+.05,-.05,zb+.60)],[(W/2-.05,-.70,zb+.60),(W/2-.05,-.05,zb+.60)])]
            n=int(W/.13); [tubo([(-W/2+.05+i*(W-.1)/n,-.70,zb+.06),(-W/2+.05+i*(W-.1)/n,-.70,zb+.60)],.013,hi,seg=6,recto=True) for i in range(n+1)]; [aro((-W/2+.05+(i+.5)*(W-.1)/5,-.71,zb+.37),.075,.010,hi,rot=(90,0,0),seg=16) for i in range(5)]
            for i in range(flores): geranio((-W/2+.28+i*(W-.56)/max(1,flores-1),-.52,zb+.07),1.25,rnd.choice(('#e2341f','#f07aa0','#fff0f0','#e2341f')))
def toldo_(gx,gy,w,d,a,b,sal=.75,al=.55):
    with sit(gx,gy,d):
        n=max(5,round(w/.28)); 
        for i in range(n):
            x0=-w/2+i*w/n; V=[(x0+(w/n)*u,-t*sal,-t*al+.03*math.sin(t*3.14)) for t in np.linspace(0,1,8) for u in(0,.5,1)]+[(x0+(w/n)*u,-sal-.01,-al-.16*math.sin(math.pi*u)-.06) for u in(0,.5,1)]
            malla(np.array(V),rejilla(3,9,False),mat(a if i%2 else b,'tela')).modifiers.new('g','SOLIDIFY').thickness=.03
        tubo([(-w/2,-sal,-al),(w/2,-sal,-al)],.022,mat('#c9d0d6','metal'),seg=8)
def arbol_(gx,d,s=1):
    with piso(gx,d,s=s):
        mt=mat('#8a5c3c','madera'); une([tubo([(0,0,-.05),(.04,0,.6),(-.03,0,1.25),(.03,0,1.7)],[.26,.17,.15,.17],mt,seg=18),tubo([(.02,0,1.4),(.35,-.05,1.85),(.6,-.1,2.15)],[.12,.09,.05],mt),tubo([(0,0,1.35),(-.32,.05,1.8),(-.55,0,2.2)],[.12,.09,.05],mt)]+[tubo([(0,0,.12),(.32*math.cos(a),.32*math.sin(a),.0)],[.12,.05],mt) for a in(0,1.3,2.5,3.6,5)],.035,alisa=5)
        hj=[en_limpio(lambda c=c:ball((0,0,0),(.115,.075,.032),mat(c,'hojas',esc=2),seg=8,wonk=0)) for c in('#4f9a40','#6bb552','#3d8236','#82c561')]
        B=[(0,0,2.55,.82),(-.72,.05,2.35,.58),(.76,-.05,2.32,.60),(-.35,-.25,3.05,.55),(.42,-.15,3.0,.56),(.05,-.45,2.25,.52)]
        for x,y,z,r in B: ball((x,y,z),r*.93,mat('#3f8436','hojas'),seg=22,wonk=.05)
        for x,y,z,r in B:
            for i in range(int(330*r*r)):
                u=rnd.uniform(-1,1); a=rnd.uniform(0,6.283); q=math.sqrt(1-u*u); n=Vector((q*math.cos(a),q*math.sin(a),u)); 
                if n.y>.45: continue
                e=n.to_track_quat('Z','Y').to_euler(); pega(hj[min(3,max(0,int((n.z+1)*1.4+rnd.uniform(-.7,.9))))],Vector((x,y,z))+n*r*rnd.uniform(.95,1.06),(math.degrees(e.x)+rnd.uniform(-35,35),math.degrees(e.y)+rnd.uniform(-35,35),math.degrees(e.z)+rnd.uniform(0,360)),rnd.uniform(.8,1.25))
def farola(gx,d):
    with piso(gx,d):
        mf=mat('#2c3a40','brillo'); torno([(.0,0),(.17,0),(.17,.1),(.11,.16),(.12,.32),(.06,.42),(.045,1.0),(.06,1.04),(.06,1.12),(.042,1.18),(.036,2.75),(.07,2.8),(.07,2.86),(0,2.86)],(0,0,0),mf,seg=20); torno([(.10,0),(.17,.42),(.155,.42),(.09,0)],(0,0,2.88),mat('#fff1c0','luz',esc=.35),seg=6); [tubo([(.10*math.cos(a),.10*math.sin(a),2.88),(.175*math.cos(a),.175*math.sin(a),3.32)],.012,mf,seg=6) for a in np.linspace(0,6.283,7)[:-1]]; torno([(.21,0),(.20,.04),(.07,.17),(.03,.2),(.035,.27),(0,.3)],(0,0,3.31),mf,seg=6)
def grua_(gx,d):
    with piso(gx,d):
        am=mat('#f2b01c','brillo'); H=6.2
        def celosia(P0,P1,a,n,eje):
            P0,P1=Vector(P0),Vector(P1); t=(P1-P0).normalized(); u=Vector((0,1,0)); w=t.cross(u); C=[(u*sa+w*sb)*a for sa,sb in((-1,-1),(1,-1),(1,1),(-1,1))]; [tubo([P0+c,P1+c],.045,am,seg=8,recto=True) for c in C]; L=(P1-P0).length/n
            for i in range(n):
                for k in range(4): A,Bb=C[k],C[(k+1)%4]; tubo([P0+t*(i*L)+A,P0+t*((i+1)*L)+Bb],.022,am,seg=6,recto=True); tubo([P0+t*((i+1)*L)+A,P0+t*((i+1)*L)+Bb],.022,am,seg=6,recto=True)
        celosia((0,0,0),(0,0,H),.24,19,0); celosia((-2.4,0,H+.3),(5.0,0,H+.3),.19,18,1); caja((-2.0,0,H-.15),(.9,.7,.85),mat('#8f979e','piedra'),.05); caja((.55,-.35,H-.25),(.62,.62,.72),mat('#d9352a','brillo'),.06); caja((.60,-.68,H-.18),(.44,.04,.40),mat('#a9dbe8','brillo',rough=.05),.03); celosia((0,0,H+.5),(0,0,H+1.6),.12,3,0); [tubo([(0,0,H+1.6),(x,0,H+.5)],.018,'#30343a',seg=6) for x in(-2.2,3.8)]
def lona(gx0,gx1,d,z0=.12,z1=2.72):
    xa=en_prof(gx0/100,0,d)[0]; xb=en_prof(gx1/100,0,d)[0]; nx=220; nz=26; V=[]
    for i in range(nz):
        t=i/(nz-1); z=z0+(z1-z0)*t
        for j in range(nx):
            x=xa+(xb-xa)*j/(nx-1); f=((x-xa)/.98)%1; w=.075*math.sin(f*math.pi)+.03*math.sin(x*9+math.sin(z*2.2)*1.3)*(1-.5*t)+.022*math.sin(x*21+z*3); V.append((x,d-w,z-.05*math.sin(f*math.pi)*(t**6)))
    malla(bulto(np.array(V),.012,1.4),rejilla(nx,nz,False),mat('#2f8a48','tela',bump=1.3)).modifiers.new('g','SOLIDIFY').thickness=.02
    n=round((xb-xa)/.98)
    for i in range(n+1): x=xa+i*(xb-xa)/n; tubo([(x,d-.10,0),(x,d-.10,2.95)],.045,mat('#aab3ba','metal'),seg=12); ball((x,d-.10,2.97),.06,mat('#aab3ba','metal'),seg=12); caja((x,d-.12,.07),(.42,.5,.14),mat('#b7b0a4','piedra'),.04)
    [tubo([(xa,d-.06,z),(xb,d-.06,z)],.022,mat('#aab3ba','metal'),seg=8,recto=True) for z in(2.76,.22)]; [aro((xa+(i+.5)*(xb-xa)/(n*3),d-.10,2.70),.035,.012,mat('#e0b44a','metal'),rot=(90,0,0),seg=12) for i in range(n*3)]
def cielo(d,W,c=None):
    q=mat('#6fc0e4','luz',esc=.30); n=bpy.data.materials.new('cielo'); n.use_nodes=True; N=n.node_tree.nodes; l=n.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); r=N.new('ShaderNodeValToRGB'); t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); l.new(t.outputs['Generated'],s.inputs[0]); l.new(s.outputs[2],r.inputs[0]); l.new(r.outputs[0],e.inputs[0]); l.new(e.outputs[0],o.inputs[0]); e.inputs[1].default_value=1.0
    c=c or ('#fff0c9','#a9dcec','#3f9fd2'); E=r.color_ramp.elements; E[0].position=.12; E[0].color=(*lin(c[0]),1); E[1].position=.75; E[1].color=(*lin(c[2]),1); m=r.color_ramp.elements.new(.38); m.color=(*lin(c[1]),1)
    ob=caja((W/200,d,7*kd(d)/2.5),(W/100*kd(d)*1.3,.05,9.5*kd(d)),n,.01,wonk=0,n=0); ob.visible_diffuse=False; ob.visible_shadow=False
def nube_(gx,gy,d,s,col='#ffffff'):
    with sit(gx,gy,d,s=s): une([ball((x,y,z),r,mat(col,'tela',bump=1.8),wonk=.04) for x,y,z,r in((0,0,0,.6),(-.62,.05,-.12,.44),(.60,0,-.10,.48),(.28,-.1,.28,.44),(-.28,-.05,.24,.40),(1.05,0,-.2,.28),(-1.02,0,-.22,.26))],.06,alisa=4)
def escena():
    empieza(); W=2240; cam_escena(W,22,5.6); d=prof(468); mundo('#a9d2ee',.75); X=lambda gx,dd=None:en_prof(gx/100,0,d if dd is None else dd)[0]
    cielo(40,W); [nube_(*q) for q in((640,-150,30,1.5),(330,-110,34,1.0),(1700,-140,32,1.6),(2050,-60,36,1.0),(1010,-120,36,1.1))]
    # suelo: tierra, bordillo y acera de losas
    V=[(X(-300)+i*.5,-2.5+j*.35,-.03+.03*noise.noise(Vector((i*.5,j*.35,0)))) for j in range(24) for i in range(70)]; malla(np.array(V),rejilla(70,24,False),mat('#e2b878','piedra'))
    ya=d-1.15; baldosas(X(-250),X(2500),ya,d+.1,.62,['#cfc4b2','#c2b6a3'],z=.10,alt=.12); caja((X(1120),ya-.08,.05),(X(2500)-X(-250),.2,.17),mat('#a89c8a','piedra'),.03)
    pd=en_limpio(lambda:ball((0,0,0),(.05,.04,.02),mat('#b98f56','piedra'),seg=8)); [pega(pd,(rnd.uniform(X(-60),X(2300)),rnd.uniform(-1.4,ya-.2),0),(0,0,rnd.uniform(0,360)),rnd.uniform(.5,1.9)) for _ in range(330)]
    ho=en_limpio(lambda:ball((0,0,0),(.08,.05,.012),mat('#c98a2e'),seg=8)); [pega(ho,(X(870)+rnd.gauss(0,1.2),rnd.uniform(-.6,d-.4),.02 if 1 else 0),(rnd.uniform(-10,10),0,rnd.uniform(0,360)),rnd.uniform(.7,1.3)) for _ in range(46)]
    # pueblo al fondo
    cols=['#e8a77c','#f0c48e','#d98f70','#f3d3a4','#e2b08c']
    for i in range(24):
        gx=430+i*66+rnd.uniform(-14,14); dd=rnd.uniform(11,17); h=rnd.uniform(1.9,3.7)
        with piso(gx,dd,s=.86): 
            caja((0,0,h/2),(1.7,1.4,h),mat(cols[i%5],'pared'),.05); forma([(-1.0,0),(1.0,0),(0,.62)],(0,-.05,h),mat('#b8553a'),1.7,.05); [caja((x,-.72,z),(.24,.06,.36),mat('#6b8a96','brillo'),.02) for x in(-.42,.42) for z in np.arange(h-.55,1.0,-.85)]
    caja((W/200,d+16,-.06),(W/100*2.4,30,.04),mat('#c9b48e','piedra'),.01,n=0)
    with piso(744,13,s=.72): 
        mi=mat('#eec596','piedra'); caja((0,0,3.2),(1.9,1.9,6.4),mi,.05); caja((0,0,6.5),(2.15,2.15,.22),mat('#f6e0b8','piedra'),.05); torno([(1.5,0),(1.3,.2),(.12,1.9),(0,2.0)],(0,0,6.6),mat('#b8553a'),seg=4,rot=(0,0,45)); forma([(-.32,0),(.32,0),(.32,.8),(.2,1.08),(0,1.18),(-.2,1.08),(-.32,.8)],(0,-.96,4.9),'#4a3a34',.12,.02); torno([(0,0),(.16,0),(.10,.16),(.09,.3),(0,.34)],(0,-1.0,5.35),mat('#d9a52a','metal'),seg=18); torno([(0,0),(.52,0),(.54,.05),(0,.07)],(0,-.96,3.7),'#fffaf0',rot=(90,0,0),seg=30); tubo([(0,-1.05,3.7),(0,-1.05,4.08)],.03,'#222',seg=6); tubo([(0,-1.05,3.7),(.25,-1.05,3.6)],.035,'#222',seg=6)
        torno([(0,0),(.5,.02),(.62,.2),(.5,.22),(.3,.1),(0,.1)],(0,0,8.55),mat('#9a7a4e','tweed'),seg=20); ball((.05,-.1,8.95),(.24,.14,.17),'#fff',seg=14); tubo([(-.12,-.1,9.0),(-.26,-.1,9.25)],.04,'#fff'); ball((-.28,-.1,9.3),.07,'#fff',seg=10); tubo([(-.32,-.1,9.3),(-.62,-.1,9.18)],[.03,.012],'#e2542e',seg=8)
    grua_(1230,d+4.5)
    # casa de Eusebio
    pared_f(X(-120),X(214),6.05,d,'#f0a050','#a8542f'); 
    for gy in(40,196): vent(107,gy,.66,1.15,d,'#4f7a3a',True,4)
    vent(-20,60,.6,1.1,d,'#4f7a3a')
    with tag('casa'), sit(108,468,d):
        [caja((s*.52,-.06,.98),(.18,.2,1.98),mat('#f6e6c6','piedra'),.03) for s in(-1,1)]; caja((0,-.06,2.05),(1.26,.24,.22),mat('#f6e6c6','piedra'),.04); caja((0,-.04,.98),(.88,.12,1.92),mat('#6e3a20','madera'),.02); [caja((x,-.12,z),(.34,.05,h),mat('#8a4c2a','madera'),.04) for x in(-.21,.21) for z,h in((.50,.72),(1.40,.86))]; ball((.03,-.17,.98),.045,mat('#e0b44a','metal'),seg=14); caja((0,-.13,1.10),(.24,.03,.06),mat('#e0b44a','metal'),.01); caja((0,-.35,.03),(1.1,.5,.10),mat('#cfc4b2','piedra'),.03)
        with en((.92,-.05,1.42)): caja((0,0,0),(.34,.05,.27),mat('#fff','brillo'),.04); texto('4',(0,-.03,0),.19,'#1f56a8',.012,.002)
    # Hogar del Jubilado
    pared_f(X(217),X(530),5.0,d,'#6fbd9c','#2f6f5a'); [vent(gx,108,.56,.92,d,None) for gx in(272,372,472)]
    with sit(372,204,d): cartel((0,-.10,0),3.0,.50,'Hogar del Jubilado','#fff0cc','#b8321f',.245)
    with tag('hogar'), sit(298,468,d):
        caja((0,-.03,.98),(1.10,.14,1.98),mat('#f6e6c6','piedra'),.03); caja((0,-.09,.95),(.90,.10,1.86),mat('#2f6f5a','madera'),.03); caja((0,-.15,1.28),(.64,.03,.90),mat('#a4d3dc','brillo',rough=.06),.03); texto('EMPUJE\n(con calma)',(0,-.175,1.30),.088,'#fff8e2',.006,.001,f='g'); tubo([(.33,-.15,.70),(.33,-.22,.74),(.33,-.22,1.0),(.33,-.15,1.04)],.022,mat('#e0b44a','metal'),seg=8)
    toldo_(298,250,1.30,d,'#2f8f7a','#fff6e2')
    with tag('cartel'), sit(444,330,d):
        caja((0,-.03,0),(1.30,.14,1.34),mat('#f6e6c6','piedra'),.03); caja((0,-.09,0),(1.12,.05,1.16),mat('#8fc3d0','brillo',rough=.06),.02); 
        with en((0,-.13,.12),(0,-5,0)): caja((0,0,0),(.86,.02,.62),'#fff8e6',.01); texto('HAY\nBINGO',(0,-.02,.05),.20,'#d0342c',.012,.002); texto('(y ganas)',(0,-.02,-.23),.105,'#2a2024',.008,.001,f='g')
        [ball((-.40+i*.16,-.17,-.48),.075,mat(('#d9352a','#f0b52a','#2a63bf','#3f8f4c')[i%4],'brillo'),seg=14) for i in range(6)]
    farola(545,ya+.35)
    # columna de esquelas
    with tag('esquelas'), piso(584,d-.65):
        torno([(0,0),(.40,0),(.40,.18),(.34,.22),(.34,1.86),(.42,1.92),(.42,2.0),(.36,2.04),(.24,2.28),(.06,2.42),(.05,2.52),(0,2.54)],(0,0,0),mat('#3d6e62','piedra'),seg=34); torno([(.35,.26),(.355,.27),(.355,1.82),(.35,1.83)],(0,0,0),mat('#e6d6b4','tela'),seg=34)
        for i,(a,z) in enumerate(((-.62,1.45),(-.02,1.50),(.58,1.42),(-.55,.86),(.06,.90),(.66,.84))):
            with en((.37*math.sin(a),-.37*math.cos(a),z),(0,rnd.uniform(-3,3),math.degrees(a))): caja((0,0,0),(.27,.012,.44),'#fffdf6',.004,wonk=.01); tubo([(0,-.012,.17),(0,-.012,.05)],.011,'#1a1418',seg=6); tubo([(-.04,-.012,.13),(.04,-.012,.13)],.011,'#1a1418',seg=6); [tubo([(-.09,-.012,-.02-k*.055),(.09-.03*(k%2),-.012,-.02-k*.055)],.006,'#555',seg=6) for k in range(3)]
    # banco
    with tag('banco'), piso(712,ya-.55):
        mb=mat('#b06a34','madera',col2='X'); [caja((0,-.22+i*.16,.52),(2.15,.14,.07),mb,.03) for i in range(3)]; [caja((0,.24+i*.05,.76+i*.20),(2.15,.06,.15),mb,.03,rot=(-13,0,0)) for i in range(2)]; mf=mat('#2c3a40','brillo'); [(tubo([(x,-.30,0),(x,-.26,.46),(x,.16,.46),(x,.34,1.05)],.04,mf,seg=10),tubo([(x,.28,0),(x,.16,.46)],.04,mf,seg=10),tubo([(x,.22,.72),(x,-.12,.76),(x,-.28,.70),(x,-.27,.5)],.032,mf,seg=10)) for x in(-.92,.92)]
    # árbol con alcorque
    with piso(858,ya+.15): aro((0,0,.10),.62,.07,mat('#a89c8a','piedra'),seg=40); torno([(0,0),(.58,0),(.5,.03),(0,.06)],(0,0,.08),mat('#6b4a30','piedra'),seg=30)
    with tag('arbol'): arbol_(858,ya+.15,.86)
    # estatua
    with tag('estatua'), piso(978,ya-.1):
        mp=mat('#cbc3b4','piedra'); caja((0,0,.10),(.98,.92,.20),mp,.04); caja((0,0,.52),(.76,.70,.70),mp,.03); caja((0,0,.92),(.92,.86,.12),mp,.04); caja((0,-.37,.52),(.62,.03,.36),mat('#c9a24a','metal'),.02); texto('Al vecino\npaciente',(0,-.395,.52),.105,'#3a2a14',.008,.001)
        br=mat('#6f9a88','metal',rough=.55); une([ball((0,0,1.16),(.38,.26,.28),br,wonk=0),tubo([(0,0,1.3),(0,-.01,1.56)],[.13,.11],br),ball((0,-.02,1.72),(.18,.19,.23),br,wonk=0),ball((.0,-.22,1.70),(.045,.07,.055),br,wonk=0,seg=14),ball((-.18,0,1.70),(.03,.05,.07),br,wonk=0,seg=12),ball((.18,0,1.70),(.03,.05,.07),br,wonk=0,seg=12),ball((0,.03,1.83),(.20,.20,.16),br,wonk=0)],.016,alisa=4); [tubo([(s*.02,-.22,1.62),(s*.10,-.21,1.60),(s*.17,-.16,1.63)],[.03,.03,.01],br) for s in(-1,1)]; [ball((x,-.185,1.76),(.025,.02,.03),br,seg=10) for x in(-.07,.07)]; [ball((x,y,1.98),(.05,.04,.02),'#f4f4ee',seg=10) for x,y in((.02,-.02),(-.07,.05),(.10,.06))]; tubo([(.11,-.12,1.93),(.13,-.18,1.80),(.12,-.19,1.70)],[.03,.022,.012],'#f4f4ee',seg=8)
    # valla y lona
    dl=d-.55
    with tag('lona'): lona(1045,1396,dl)
    lona(1504,1512,dl) if False else 0
    with tag('cobra'), sit(1158,336,dl-.2,(0,-3,0)): cartel((0,0,0),2.0,.66,'OBRA','#ffc21c','#1a1418',.40); [caja((x,-.045,0),(.12,.02,.60),'#1a1418',.005,rot=(0,28,0)) for x in(-.86,.86)]; [ball((x,-.05,z),.03,mat('#aab3ba','metal'),seg=10) for x in(-.93,.93) for z in(-.27,.27)]
    with sit(1152,408,dl-.2,(0,-3,0)): caja((0,0,0),(1.25,.03,.28),mat('#fff'),.02); texto('No mirar',(0,-.03,0),.185,'#d0342c',.015,.003)
    with sit(1320,356,dl-.2,(0,4,0)): caja((0,0,0),(1.0,.05,.70),mat('#fffdf4'),.03); texto('Fin previsto:',(0,-.035,.18),.115,'#2a2024',.008,.001,f='g'); texto('marzo',(0,-.035,-.08),.24,'#d0342c',.015,.003); tubo([(-.35,-.04,-.24),(.0,-.045,-.21),(.36,-.04,-.25)],.012,'#d0342c',seg=6)
    with tag('verja'), sit(1452,468,dl-.05):
        mg=mat('#aab3ba','metal'); [tubo([(x,0,0),(x,0,2.5)],.05,mg) for x in(-.58,.58)]; caja((0,.02,1.22),(1.10,.08,2.34),mat('#dfe4e8','brillo'),.03)
        for i in range(7): forma([(-.53,0),(.53,.38),(.53,.58),(-.53,.20)],(0,-.03,.08+i*.40-.1),mat('#d9352a','brillo'),.02,.004) if i<6 else 0
        cartel((0,-.12,1.30),1.02,.34,'SOLO PERSONAL','#fff','#1a1418',.095); tubo([(.40,-.08,.95),(.40,-.15,.97),(.40,-.15,1.15),(.40,-.08,1.17)],.022,'#1a1418',seg=8); caja((0,-.10,2.05),(.34,.05,.30),mat('#ffc21c'),.02); texto('!',(0,-.13,2.05),.24,'#1a1418',.01,.002)
    with tag('cono'), piso(1546,ya-.35):
        caja((0,0,.03),(.56,.56,.06),mat('#e2622a','brillo'),.03); torno([(.21,.05),(.03,.78),(.015,.80),(0,.80)],(0,0,0),mat('#f2742b','brillo'),seg=28); torno([(.165,.26),(.115,.46),(.10,.46),(.15,.26)],(0,0,0),mat('#fff','brillo'),seg=28)
    farola(1586,ya+.35)
    # súper
    pared_f(X(1606),X(1902),4.75,d,'#ffd05a','#c47a24')
    with sit(1750,120,d): cartel((0,-.10,0),2.74,.60,'Súper Ofertón','#d9352a','#fff6e2',.30); [ball((s*x,-.17,z),.035,mat('#fff2b8','luz',esc=1),seg=8) for s in(-1,1) for x in(.15,.45,.75,1.05,1.30) for z in(-.24,.24)]
    with sit(1750,172,d): texto('¡Hoy también caduca!',(0,-.03,0),.17,'#b8321f',.02,.003,f='g')
    toldo_(1750,196,2.86,d,'#d9352a','#fff6e2')
    with tag('escaparate'), sit(1688,338,d):
        caja((0,-.03,0),(1.62,.14,1.74),mat('#fff6e2','piedra'),.03); caja((0,-.08,0),(1.46,.05,1.58),mat('#7fb4c4','brillo',rough=.06),.02)
        with en((-.18,-.13,.36),(0,-6,0)): caja((0,0,0),(1.0,.02,.42),mat('#ffc52e'),.02); texto('3x2',(0,-.02,0),.32,'#d0342c',.015,.003)
        with en((.20,-.13,-.12),(0,5,0)): caja((0,0,0),(.92,.02,.40),'#fff',.02); texto('-70%',(0,-.02,0),.27,'#d0342c',.015,.003)
        texto('en la 2ª que no quieres',(0,-.12,-.42),.095,'#2a2024',.008,.001,f='g'); [botella((-.55+i*.22,-.16,-.79),('#c9b52e','#7a2a20','#2f6b3a')[i%3],.30,.05) for i in range(6)]
    with tag('super'), sit(1834,468,d):
        caja((0,-.03,1.14),(1.10,.14,2.30),mat('#fff6e2','piedra'),.03); [caja((s*.24,-.09,1.08),(.44,.06,2.10),mat('#9fd2de','brillo',rough=.05),.02) for s in(-1,1)]; [caja((s*.24,-.13,1.08),(.40,.02,.05),mat('#c9d0d6','metal'),.01) for s in(-1,1)]; caja((0,-.12,1.08),(.03,.05,2.1),mat('#c9d0d6','metal'),.01); caja((.24,-.135,1.4),(.26,.01,.18),'#d9352a',.01); texto('Tirar',(.24,-.145,1.4),.08,'#fff',.005,.001,f='g')
    # ambulatorio
    pared_f(X(1905),X(2420),5.35,d,'#e6eef0','#7fa9b8'); 
    with sit(2074,64,d): cartel((0,-.10,0),2.95,.58,'Ambulatorio','#1f8fb8','#fff',.30); [caja((-1.22,-.16,0),q,'#fff',.02) for q in((.34,.05,.12),(.12,.05,.34))]
    [vent(gx,154,.58,.72,d,None) for gx in(1960,2060,2160,2260)]
    with tag('ambu'), sit(2060,468,d):
        caja((0,-.03,1.16),(1.42,.14,2.34),mat('#7fa9b8','piedra'),.03); [caja((s*.31,-.09,1.10),(.58,.06,2.14),mat('#a4d8e4','brillo',rough=.05),.02) for s in(-1,1)]; caja((0,-.12,1.10),(.03,.05,2.1),mat('#c9d0d6','metal'),.01); [caja((s*.31,-.13,1.25),q,mat('#d9352a'),.01) for s in(-1,1) for q in((.22,.01,.08),(.08,.01,.22))]
    with sit(2180,268,d): caja((0,-.04,0),(1.02,.05,.44),mat('#d9352a'),.03); texto('Urgencias',(0,-.075,.06),.155,'#fff',.012,.002); texto('(tómeselo con calma)',(0,-.075,-.12),.075,'#fff',.006,.001,f='g')
    with piso(2190,ya+.25):
        caja((0,0,.26),(1.05,.46,.44),mat('#c1603a'),.05); [geranio((-.34+i*.34,0,.34),1.5,c) for i,c in enumerate(('#e2341f','#fff0f0','#f07aa0'))]
    with piso(690,-.9): pass
    # luz: sol alto por la izquierda
    luz((-10,-16,19),(8,3,0),1,4.4,'#ffe6bd','SUN',ang=.035); luz((26,-16,7),(12,3,2),10,420,'#bfe0ff')
if __name__=='__main__':
    import sys; escena(); saca('plaza',46,8,()) if sys.argv[1]=='p' else saca('plaza',160,20,())
