from lib import *
PIEL='#f0ab82'
def pinta_piel(base,rubor,puntos):
    b=np.array(lin(base)); r=np.array(lin(rubor))
    def f(V):
        a=np.zeros(len(V))
        for p,s,w in puntos: a=np.maximum(a,w*np.exp(-((V-np.array(p))**2).sum(1)/(2*s*s)))
        return b+(r-b)*a[:,None]
    return f
def cabeza_pt(th,ph,out=0): # th: giro desde el frente, ph: elevacion (rad); superficie de la cabeza
    x,y,z=math.cos(ph)*math.sin(th),-math.cos(ph)*math.cos(th),math.sin(ph); x,y,z=forma_cab(x,y,z); return ((.36+out)*x,(.35+out)*y,(.385+out)*z)
def forma_cab(x,y,z):
    if z<0: k=1-.10*z*(-1)*(-1); x*=1+.13*min(1,-z*1.3); y*=1+.06*min(1,-z*1.4)
    else: x*=1-.05*z
    return x,y,z
def mano(p,d,m,gesto='puno',esc=1):
    d=Vector(d).normalized(); q=d.to_track_quat('Z','Y').to_euler(); q=[math.degrees(a) for a in q]
    with en(p,q,esc):
        o=[ball((0,0,.02),(.085,.06,.085),m,wonk=0,seg=16)]
        if gesto=='dedo': o+=[tubo([(.045,0,.05),(.05,-.01,.14),(.05,-.01,.22)],[.027,.025,.021],m,seg=8)]+[tubo([(.045-.035*i,0,.07),(.04-.035*i,-.06,.10),(.04-.035*i,-.075,.04)],.027,m,seg=8) for i in(1,2,3)]+[tubo([(.07,-.01,.01),(.06,-.07,.05),(.0,-.085,.06)],.026,m,seg=8)]
        elif gesto=='abierta': o+=[tubo([((i-1.5)*.038,0,.06),((i-1.5)*.055,-.01,.13),((i-1.5)*.066,-.03,.19-abs(i-1.4)*.012)],[.027,.025,.021],m,seg=8) for i in range(4)]+[tubo([(.07,0,0),(.12,-.02,.05),(.135,-.03,.09)],[.028,.026,.021],m,seg=8)]
        else: o+=[tubo([((i-1.5)*.036,0,.07),((i-1.5)*.038,-.03,.13),((i-1.5)*.038,-.075,.12)],[.028,.027,.022],m,seg=8) for i in range(4)]+[tubo([(.07,0,.0),(.09,-.05,.06),(.06,-.09,.09)],.026,m,seg=8)]
        return une(o,.011,alisa=4)
POSES={ # hombro->codo->muneca; lado cercano (x<0) y lejano (x>0)
 'atras':([(-.25,.0,1.5),(-.42,.13,1.24),(-.16,.36,1.05)],[(.25,.0,1.5),(.42,.13,1.24),(.12,.37,1.07)],'puno','puno'),
 'jarras':([(-.25,0,1.5),(-.55,.05,1.26),(-.33,-.12,1.03)],[(.25,0,1.5),(.55,.05,1.26),(.33,-.12,1.03)],'puno','puno'),
 'cruz':([(-.25,-.02,1.5),(-.42,-.16,1.24),(.06,-.40,1.24)],[(.25,-.02,1.5),(.42,-.16,1.2),(-.1,-.43,1.15)],'puno','puno'),
 'mesa':([(-.25,0,1.5),(-.38,-.02,1.2),(-.2,-.46,1.1)],[(.25,0,1.5),(.38,-.02,1.2),(.2,-.48,1.12)],'puno','puno'),
 'gesto':(None,[(.25,0,1.5),(.44,-.1,1.24),(.46,-.42,1.42)],None,'dedo'),
 'gesto2':(None,[(.25,0,1.5),(.48,-.12,1.28),(.6,-.42,1.36)],None,'abierta'),
}
def torso_pt(z,th,o,out=0):
    zs=[.76,.9,1.08,1.28,1.45,1.57,1.65,1.70]; rx=[.27,.305,.315,.30,.275,.215,.135,.10]; r=np.interp(z,zs,rx)*o.get('ancho',1); b=o.get('panza',.05)*math.exp(-((z-1.03)/.2)**2); f=max(0,math.cos(th))
    if o.get('mujer') : b+=.075*math.exp(-((z-1.36)/.1)**2)
    return ((r+out)*math.sin(th),-(r*.84+out+b*f**.8)*math.cos(th),z)
def malla_torso(z0,z1,o,m,out=0,nz=22,seg=44,fold=.0,vcol=None):
    V=[]; 
    for i in range(nz):
        z=z0+(z1-z0)*i/(nz-1)
        for j in range(seg):
            th=2*math.pi*j/seg; w=fold*math.sin(th*3+z*13)*math.sin(z*21+th); V.append(torso_pt(z,th,o,out+w))
    V=np.array(V); return malla(bulto(V,.012,2,rnd.random()*9),rejilla(seg,nz)+[tuple(range(seg))[::-1],tuple((nz-1)*seg+j for j in range(seg))],m)
def persona(o,pose=None,boca=0,parpado=.16,paso=None,sienta=False,gorra=False,gesto=None,mirada=(0,0),cabeceo=0,resp=0,semilla=1):
    rnd.seed(semilla); pose=pose or o['pose']; piel=o.get('piel',PIEL); mp=mat(piel,'piel',vcol=True); mpp=mat(piel,'piel'); tela=o.get('tela','punto'); mt=mat(o['top'],tela); pant=mat(o.get('pant','#5b4c40'),'tela')
    media=mat('#d9a27e','piel') if o.get('falda') else pant; zap=mat(o.get('zap','#5a3521'),'brillo'); baja=-.28 if sienta else 0; bob=0
    if paso is not None: bob=-.035*abs(math.cos(paso))+.02
    # ---- piernas
    rp=.075 if o.get('falda') else .112
    for s in(-1,1):
        hx=s*.125
        if sienta: ca=(hx,0,.86+baja); ro=(s*.15,-.46,.62); pi=(s*.15,-.50,.13)
        elif paso is not None:
            f=paso+(0 if s<0 else math.pi); y=-.27*math.sin(f); lz=max(0,math.cos(f))*.13; ca=(hx,0,.86+bob); pi=(s*.125,y,.13+lz); ro=(hx,y*.5-.05-lz*.5,.49+lz*.4)
        else: ca=(hx,0,.86); ro=(s*.13,-.02,.48); pi=(s*.135,.0,.13)
        R=[rp*1.15,rp*1.05,rp*.95,rp*1.0,rp*.92,rp*1.03]; tubo([ca,ro,pi],R,media,seg=18,k=9,wonk=.012 if not o.get('falda') else .004)
        if not o.get('falda'): aro((pi[0],pi[1],pi[2]+.01),rp*.98,.022,pant,seg=20)
        elif o.get('calcetin'): aro((pi[0],pi[1],pi[2]+.05),rp*.95,.02,o['calcetin'],seg=20)
        with en((pi[0],pi[1],pi[2]-.13),(-18 if pi[2]>.2 else 0,0,s*8)):
            une([ball((0,-.07,.075),(.095,.17,.075),zap,wonk=0,seg=18),ball((0,.03,.10),(.085,.10,.095),zap,wonk=0,seg=18)],.016,alisa=5); ball((0,-.05,.022),(.105,.19,.026),'#33211a',wonk=0,seg=22)
            for q in(0,1): tubo([(-.05,-.11-q*.05,.143-q*.015),(0,-.115-q*.05,.153-q*.015),(.05,-.11-q*.05,.143-q*.015)],.008,'#e8dcc4',seg=6)
    if sienta and not o.get('falda'): ball((0,-.05,.62),(.29*o.get('ancho',1),.30,.17),pant,seg=26)
    with en((0,0,baja+bob+resp*.012)):
        # ---- cuerpo
        if o.get('falda'):
            lar=.40 if not sienta else .62; V=[];nz=16;sg=60
            if sienta:
                une([ball((0,-.2,.80),(.34,.40,.20),mat(o['falda'],'tela'),wonk=0)]+[tubo([(x,-.05,.84),(x,-.42,.86),(x*1.05,-.52,.60)],[.2,.19,.15],mat(o['falda'],'tela'),seg=16) for x in(-.13,0,.13)],.03,alisa=8)
            else:
                for i in range(nz):
                    t=i/(nz-1); z=1.0-t*(1.0-lar)
                    for j in range(sg):
                        th=2*math.pi*j/sg; r=.30+.13*t**1.2+.022*t*math.sin(th*9+1); V.append((r*math.sin(th),-(r*.88+o.get('panza',.05)*.6*(1-t)*max(0,math.cos(th)))*math.cos(th),z))
                malla(bulto(np.array(V),.012,2),rejilla(sg,nz),mat(o['falda'],o.get('telaf','tela')))
        z0=.76 if not o.get('falda') else .88
        malla_torso(z0,1.70,o,mt,fold=.006 if tela=='punto' else .004)
        if tela=='punto': # elastico
            sg=64; V=[]
            for z,r in((z0-.035,.006),(z0-.03,.022),(z0,.03),(z0+.045,.028),(z0+.055,.004)):
                for j in range(sg): th=2*math.pi*j/sg; V.append(torso_pt(max(.76,z),th,o,r+(.008 if j%2 else 0))[:2]+(z,))
            malla(np.array(V),rejilla(sg,5),mt)
        def cinta(pts,r,m,seg=8,apl=1): return tubo([torso_pt(z,th,o,out) for z,th,out in pts],r,m,seg=seg,k=8,aplana=apl)
        t=o['tipo']
        if t=='pico':
            sg=[]; 
            forma([(-.10,.0),(.10,.0),(0,-.24)],torso_pt(1.665,0,o,.0),mat(o.get('cuello','#f4f1ea'),'tela'),.05,.01,rot=(90-24,0,0))
            for s in(-1,1): cinta([(1.68,s*.75,.02),(1.58,s*.42,.022),(1.44,s*.05,.03)],.024,mt)
            for s in(-1,1): forma([(0,0),(s*.13,-.02),(s*.14,-.11),(s*.04,-.12)],(s*.01,-.19,1.735),mat(o.get('cuello','#f4f1ea'),'tela'),.03,.01,rot=(60,0,s*14))
            forma([(-.03,0),(.03,0),(.04,-.12),(0,-.15),(-.04,-.12)],torso_pt(1.655,0,o,.028),mat(o.get('corbata','#8a2f2a'),'tela'),.03,.01,rot=(90-20,0,0)) if o.get('corbata') else 0
        if t=='tirantes':
            for s in(-1,1): cinta([(1.63,s*1.9,.012),(1.62,s*.95,.016),(1.4,s*.62,.02),(1.05,s*.5,.022),(.80,s*.5,.02)],.034,mat('#c4301f','tela'),apl=.4); caja(torso_pt(.98,s*.5,o,.035),(.08,.03,.07),mat('#d8b25a','metal'),.01)
            for z in(1.5,1.32,1.14,.96): ball(torso_pt(z,0,o,.014),(.02,.012,.02),'#8a6b4a',seg=10,wonk=0)
            cinta([(1.67,0,.01),(1.4,.02,.014),(.8,.0,.014)],.014,mt); 0 if sienta else cinta([(.80,a,.02) for a in np.linspace(-3.1,3.1,17)],.045,mat('#5a3521','brillo'),apl=.5); 0 if sienta else caja(torso_pt(.80,0,o,.05),(.11,.03,.09),mat('#d8b25a','metal'),.015)
            for s in(-1,1): forma([(0,0),(s*.15,-.01),(s*.17,-.13),(s*.05,-.12)],(s*.005,-.2,1.735),mt,.035,.012,rot=(58,0,s*14))
            for s in(-1,1): tubo([(s*.30,0,1.5),(s*.40,.0,1.38)],.1,mt)
        if t=='corbata':
            forma([(-.13,.02),(.13,.02),(0,-.42)],torso_pt(1.66,0,o,-.005),mat('#f3f1ec','tela'),.06,.01,rot=(80,0,0)); tubo([torso_pt(z,0,o,.05) for z in(1.6,1.45,1.3,1.24)],[.022,.034,.05,.02],mat('#a8291d','tela'),aplana=.45); ball(torso_pt(1.635,0,o,.05),(.04,.03,.035),mat('#a8291d','tela'),seg=14)
            for s in(-1,1): cinta([(1.69,s*.8,.02),(1.5,s*.42,.03),(1.28,s*.08,.04),(1.1,s*.05,.03),(.78,s*.1,.02)],.035,mt,apl=.6); forma([(0,0),(s*.13,-.02),(s*.12,-.11),(s*.03,-.11)],(s*.01,-.18,1.735),mat('#f3f1ec','tela'),.03,.01,rot=(60,0,s*14))
            for z in(1.15,1.0): ball(torso_pt(z,.07,o,.045),(.024,.014,.024),'#1c1822',seg=10,wonk=0)
            tubo([torso_pt(1.42,-.75,o,.02),torso_pt(1.42,-.45,o,.025)],.014,mt); tubo([torso_pt(1.40,-.55,o,.03),torso_pt(1.52,-.55,o,.03)],.012,mat('#d8b25a','metal'))
        if t=='delantal':
            V=[];nz=20;sg=18; zz=np.linspace(.52,1.5,nz)
            for z in zz:
                an=.42 if z>1.12 else .95
                for j in range(sg):
                    th=-an+2*an*j/(sg-1); 
                    if z>=.95: P=torso_pt(z,th,o,.022)
                    else: r=.33+.10*(.95-z)/.55; P=(r*math.sin(th),-(r*.9+.05*(z-.5)+.035)*math.cos(th)-.012*math.sin(th*9),z)
                    V.append(P)
            q=malla(bulto(np.array(V),.006,3),rejilla(sg,nz,False),mat('#fbf3e2','tela')); q.modifiers.new('g','SOLIDIFY').thickness=.02
            for i in range(34):
                z=rnd.uniform(.56,1.42); an=.36 if z>1.12 else .8; th=rnd.uniform(-an,an); P=torso_pt(z,th,o,.036) if z>=.95 else (lambda r:(r*math.sin(th),-(r*.9+.05*(z-.5)+.05)*math.cos(th),z))(.33+.10*(.95-z)/.55); ball(P,(.02,.014,.02),'#cf3b2a',seg=8,wonk=0)
            for s in(-1,1): cinta([(1.5,s*.42,.024),(1.62,s*.75,.02),(1.66,s*1.6,.02)],.018,'#cf3b2a')
            cinta([(1.1,a,.03) for a in np.linspace(.9,5.38,14)],.024,'#cf3b2a')
        if t=='flores':
            for i in range(46):
                z=rnd.uniform(.9,1.55); th=rnd.uniform(-2.6,2.6); P=Vector(torso_pt(z,th,o,.006)); n=Vector((math.sin(th),-math.cos(th),0)); q=[math.degrees(a) for a in n.to_track_quat('Z','Y').to_euler()]
                with en(P,q):
                    cc=['#fff3dc','#ffd257','#e8452f'][i%3]
                    for k in range(5): a=k*1.2566; ball((.03*math.cos(a),.03*math.sin(a),0),(.02,.02,.009),cc,seg=8,wonk=0)
                    ball((0,0,.008),(.013,.013,.009),'#c8361f' if i%3!=2 else '#ffe9a8',seg=8,wonk=0)
            if not sienta:
                for i in range(40):
                    tt=rnd.uniform(.15,.95); th=rnd.uniform(-2.2,2.2); r=.30+.13*tt**1.2+.012; z=1-tt*.6; P=(r*math.sin(th),-(r*.88+.02)*math.cos(th),z); q=[math.degrees(a) for a in Vector((math.sin(th),-math.cos(th),.15)).to_track_quat('Z','Y').to_euler()]
                    with en(P,q):
                        for k in range(5): a=k*1.2566; ball((.03*math.cos(a),.03*math.sin(a),0),(.02,.02,.009),['#fff3dc','#ffd257','#e8452f'][i%3],seg=8,wonk=0)
        if t=='botones':
            cinta([(1.67,0,.012),(1.3,0,.02),(.9,0,.02)],.028,mt,apl=.5)
            for i,z in enumerate((1.54,1.38,1.22,1.06)):
                if i==1 and not o.get('cosido'): tubo([torso_pt(z,0,o,.03),torso_pt(z-.03,.05,o,.06),torso_pt(z-.09,.02,o,.05)],.006,'#f4f1ea',seg=6)
                else: torno([(.0,.0),(.03,0),(.034,.01),(.026,.018),(.0,.014)],torso_pt(z,0,o,.035),mat('#f6efe2','brillo'),seg=16,rot=(90,0,0),wonk=0)
        if t=='chaleco':
            refl=mat('#e9ecef','brillo',rough=.2)
            for z in(.98,1.2): cinta([(z,a,.012) for a in np.linspace(-3.1,3.1,21)],.036,refl,apl=.4)
            for s in(-1,1): cinta([(1.60,s*.9,.014),(1.4,s*.66,.014),(1.2,s*.6,.014),(.8,s*.6,.014)],.032,refl,apl=.4)
            cinta([(1.66,0,.008),(1.3,0,.014),(.78,0,.014)],.014,'#7a5a10')
            for s in(-1,1): forma([(0,0),(s*.14,-.01),(s*.15,-.12),(s*.05,-.11)],(s*.005,-.17,1.72),mat('#e07b22','tela'),.035,.012,rot=(58,0,s*14))
            forma([(-.07,-.05),(.07,-.05),(.07,.05),(-.07,.05)],torso_pt(1.38,.5,o,.03),'#fff',.015,.005,rot=(84,0,28)); forma([(-.05,.0),(.05,.0),(.05,.03),(-.05,.03)],torso_pt(1.38,.5,o,.045),'#2c6fb0',.01,.003,rot=(84,0,28))
        if t=='camiseta':
            cinta([(1.665,a,.012) for a in np.linspace(-3.1,3.1,17)],.022,mt); 
            if o.get('placa'): forma([(-.07,-.035),(.07,-.035),(.07,.035),(-.07,.035)],torso_pt(1.42,.42,o,.02),'#fff7e0',.02,.006,rot=(82,0,22)); texto('YOLI',torso_pt(1.42,.42,o,.036),.045,'#a8291d',.004,.001,rot=(82,0,22))
        if t=='bata':
            for s in(-1,1): cinta([(1.68,s*.8,.02),(1.5,s*.42,.03),(1.3,s*.05,.036)],.034,mt,apl=.6)
            forma([(-.10,.02),(.10,.02),(0,-.3)],torso_pt(1.66,0,o,-.005),mat('#5fa39a','tela'),.06,.01,rot=(80,0,0))
            V=[];sg=44
            for i in range(14):
                tt=i/13
                for j in range(sg): th=.12+(2*math.pi-.24)*j/(sg-1); r=.29+.07*tt+.014*tt*math.sin(th*7); V.append((r*math.sin(th),-(r*.9)*math.cos(th),.98-tt*.5))
            malla(bulto(np.array(V),.01,2),rejilla(sg,14,False),mt).modifiers.new('g','SOLIDIFY').thickness=.02
            tubo([torso_pt(1.66,-1.2,o,.03),torso_pt(1.58,-.5,o,.045),torso_pt(1.42,-.3,o,.05),torso_pt(1.36,.0,o,.055),torso_pt(1.42,.32,o,.05),torso_pt(1.58,.52,o,.045),torso_pt(1.66,1.2,o,.03)],.017,'#2d4a4a'); ball(torso_pt(1.22,.0,o,.06),(.04,.025,.04),mat('#c9d0d6','metal'),seg=14); tubo([torso_pt(1.36,0,o,.055),torso_pt(1.25,0,o,.06)],.015,'#2d4a4a')
        if o.get('perlas'):
            for a in np.linspace(-1.5,1.5,13): ball(torso_pt(1.60-.055*math.cos(a),a,o,.028),.026,mat('#f7efe4','brillo'),seg=12,wonk=0)
        # ---- brazos
        A=POSES[pose]; G=POSES[gesto] if gesto else (None,None,None,None)
        for i in(0,1):
            P=G[i] or A[i]; g=(G[i+2] if G[i] else A[i+2]); P=[Vector(p) for p in P]; P[0].x*=o.get('ancho',1); sm=mat(o['manga'],'tela') if o.get('manga') else mt; an=o.get('brazo',.092)
            corta=o.get('corta'); d=(P[2]-P[1]).normalized()
            if corta: tubo([P[0]*1,P[1],P[2]],[.062,.066,.055,.05],mpp,seg=16,k=8); tubo([P[0],P[0].lerp(P[1],.62)],[an*1.12,an*1.2],sm,seg=18)
            else:
                tubo([P[0],P[1],P[2]],[an*1.12,an*1.05,an*1.1,an*.92,an*.86],sm,seg=20,k=9,wonk=.014)
                with en(P[2],[math.degrees(a) for a in d.to_track_quat('Z','Y').to_euler()]): aro((0,0,0),an*.72,.024,sm,seg=22)
                if tela!='punto' and not o.get('manga'): pass
            ball(P[0],(an*1.25,)*3,sm,seg=18,wonk=0)
            dd=Vector((0,-.35,.95)) if g in('dedo','abierta') else d; mano(P[2]+d*.05,dd,mpp,g)
        # ---- cuello y cabeza
        tubo([(0,.0,1.6),(0,-.01,1.76)],[.105,.1],mpp,seg=18)
        caida=26 if o.get('dormido') else 0
        with en((0,-.0,1.72),(caida+cabeceo,0,0)): 
            with en((0,-.02,.29)): cabeza(o,mp,mpp,boca,parpado,gorra,mirada)
def cabeza(o,mp,mpp,boca,parp,gorra,mirada):
    pn=o.get('piel',PIEL); jov=o.get('joven'); rub=o.get('rubor','#e2664f'); f=pinta_piel(pn,rub,[((.22,-.27,-.10),.085,.62),((-.22,-.27,-.10),.085,.62),((0,-.36,.0),.07,.3)]+([((.1,-.18,.3),.03,.25),((-.16,-.1,.3),.025,.25)] if not jov else []))
    def fn(x,y,z): return forma_cab(x,y,z)
    ball((0,0,0),(.36,.35,.385),mp,seg=64,wonk=.012,fn=fn,vcol=f)
    # orejas
    for s in(-1,1):
        fo=pinta_piel(pn,rub,[((s*.03,0,-.08),.06,.6)]); ball((s*.365,.03,-.02),(.055,.09,.125) if not jov else (.045,.07,.095),mp,rot=(0,s*12,s*-22),vcol=fo,seg=22); tubo([(s*.40,-.03,.06),(s*.425,.02,.07),(s*.42,.06,.0),(s*.40,.02,-.07)],.016,mpp,seg=8)
        if o.get('perlas'): ball((s*.385,.0,-.155),.033,mat('#f7efe4','brillo'),seg=14,wonk=0)
        if not o.get('hombre') and jov: ball((s*.375,.0,-.115),.018,mat('#e6b84a','metal'),seg=10,wonk=0)
    # nariz
    rn=(.115,.14,.108) if not jov else (.062,.085,.058); fnz=pinta_piel(pn,rub,[((0,-.13,.0),.09,.8 if not jov else .35)]); ball((0,-.415 if not jov else -.36,-.085 if not jov else -.045),rn,mp,vcol=fnz,seg=32,wonk=.012)
    for s in(-1,1): ball((s*.045,-.435 if not jov else -.37,-.18 if not jov else -.09),(.02,.02,.012),'#8c4632',seg=10,wonk=0)
    # ojos
    for s in(-1,1):
        E=Vector((s*.118,-.300,.125)); r=(.112,.105,.126); ball(E,r,mat('#fbf8f2','brillo'),seg=28,wonk=0); d=Vector((mirada[0]*.35+.0,-1,mirada[1]*.3)).normalized()
        if parp<.95:
            pup=E+Vector((d.x*.105,d.y*.100,d.z*.12)); q=[math.degrees(a) for a in d.to_track_quat('Z','Y').to_euler()]; ball(pup,(.052,.052,.014),o.get('iris','#4b3020'),rot=q,seg=18,wonk=0); ball(pup+d*.007,(.034,.034,.013),mat('#0c0a10','brillo'),rot=q,seg=18,wonk=0); ball(pup+d*.018+Vector((-.012,0,.016)),.0085,mat('#ffffff','luz',esc=.5),seg=8,wonk=0)
        # parpado superior: media esfera que baja
        ball(E,(.121,.114,.135),mpp,rot=(-66+parp*122,0,0),seg=28,wonk=0,hasta=.5); 
        if not jov: ball(E+Vector((0,.004,-.006)),(.119,.112,.133),mpp,rot=(205-14,0,0),seg=28,wonk=0,hasta=.40)
        if jov and not o.get('hombre'): tubo([E+Vector((x*.12,-.112+abs(x)*.035,.085-abs(x)*.06-parp*.10)) for x in(-1,-.5,0,.5,1)],.011,'#2a1a18',seg=8)
        # cejas
        cj=o.get('cejas',o['peloC']); z=.282 if not o.get('gafas') else .298; tubo([(s*.03,-.335,z-.01+(.0)),(s*.11,-.335,z+.022),(s*.2,-.27,z-.004)],[.018,.034,.016] if not jov else [.012,.018,.008],mat(cj,'pelo'),seg=10)
        if not jov: tubo([cabeza_pt(s*.62,-.02,.004),cabeza_pt(s*.42,-.12,.008),cabeza_pt(s*.24,-.10,.004)],.012,mpp,seg=8)
    if not jov:
        for k,(ph) in enumerate((.86,.98,1.09)): tubo([cabeza_pt(t,ph+.03*math.cos(t*4),-.002) for t in np.linspace(-.55,.55,7)],.010,mpp,seg=8)
        for s in(-1,1): tubo([cabeza_pt(s*.40,-.20,.005),cabeza_pt(s*.56,-.36,.008),cabeza_pt(s*.55,-.56,.003)],.017,mpp,seg=8)
    # boca
    Bm=cabeza_pt(0,-.50,0); osc=mat('#5e1620','brillo')
    if boca<=.05:
        tubo([cabeza_pt(t,-.52+.16*t*t*4*(1 if not o.get('serio') else -.5),.002) for t in np.linspace(-.42,.42,9)],[.008,.016,.016,.016,.008],osc,seg=8)
        if not jov or o.get('labios'): tubo([cabeza_pt(t,-.63,.004) for t in np.linspace(-.2,.2,5)],[.006,.016,.006],mpp if not o.get('labios') else mat(o['labios'],'brillo'),seg=8)
    else:
        h=.03+boca*.085; w=.12-boca*.02; cb=Vector(cabeza_pt(0,-.56,-.03)); 
        with en(cb,(-24,0,0)):
            ball((0,0,0),(w,.06,h),osc,seg=24,wonk=0); aro((0,-.042,0),1,.0,osc) if False else 0
            tubo([(w*1.04*math.cos(a),-.034-.012*abs(math.sin(a)),h*1.06*math.sin(a)) for a in np.linspace(0,2*math.pi,21)[:-1]],.015,mpp if not o.get('labios') else mat(o['labios'],'brillo'),seg=8,recto=True,cierra=True)
            for k in range(-2,3): caja((k*w*.33,-.042+abs(k)*.006,h*.70),(w*.31,.03,h*.42),mat('#f6f0dc','brillo'),.008,wonk=0)
            ball((0,-.035,-h*.6),(w*.62,.04,h*.42),mat('#d0606a','brillo'),seg=16,wonk=0)
    # gafas
    if o.get('gafas'):
        mg=mat(o.get('gafasC','#3a2a22'),'brillo')
        for s in(-1,1):
            aro((s*.140,-.455,.115),.128,.0145,mg,rot=(90,0,s*10)); torno([(0,0),(.12,0),(.12,.006),(0,.008)],(s*.140,-.45,.115),mat('#dff2f7','vidrio'),rot=(90,0,s*10),wonk=0).visible_shadow=False; tubo([(s*.262,-.42,.135),(s*.36,-.2,.12),(s*.385,.02,.07)],.012,mg,seg=8)
        tubo([(-.025,-.465,.125),(0,-.475,.14),(.025,-.465,.125)],.013,mg,seg=8)
    # bigote
    if o.get('bigote'):
        mb=mat(o['bigote'],'pelo')
        for s in(-1,1): tubo([(s*.01,-.44,-.205),(s*.1,-.43,-.215),(s*.19,-.365,-.245),(s*.25,-.30,-.225)],[.036,.05,.036,.010],mb,seg=14)
    # pelo
    p=o['pelo']; mh=mat(o['peloC'],'pelo')
    def fuera(th,ph,out): return cabeza_pt(th,ph,out)
    if p=='lados':
        for s in(-1,1):
            for i in range(26):
                th=s*rnd.uniform(1.35,2.9); ph=rnd.uniform(-.38,.33); a=Vector(fuera(th,ph,.0)); b=Vector(fuera(th+s*.16,ph-.16,.05)); c=Vector(fuera(th+s*.30,ph-.24,.03)); tubo([a,b,c],[.02,.034,.010],mh,seg=8)
        if not gorra:
            for i in range(5): t=-.5+i*.25; tubo([fuera(t*1.2,1.18,.0),(t*.2,.02,.42+.02*math.cos(t*3)),(t*.25+.03,.2,.36)],[.005,.007,.004],mh,seg=6)
    if p=='rizo':
        n=150
        for i in range(n):
            z=1-(i+.5)/n*1.35; a=i*2.39996; r=math.sqrt(max(0,1-z*z)); x,y=r*math.sin(a),-r*math.cos(a)
            if y<-.45 and z<.62: continue
            if abs(x)>.75 and z<.12 and y<.25: continue
            P=Vector((x*.375,y*.365+.015,z*.40+.02)); q=[math.degrees(t) for t in Vector((x,y,z)).to_track_quat('Z','Y').to_euler()]; R=rnd.uniform(.032,.043)
            with en(P,(q[0]+rnd.uniform(-25,25),q[1]+rnd.uniform(-25,25),rnd.uniform(0,360))): tubo([(R*(1-.35*t/14)*math.cos(t*.95),R*(1-.35*t/14)*math.sin(t*.95),t*.0062) for t in range(15)],[.021,.023,.012],mh,seg=7,recto=True,wonk=.002)
    if p in('mono','coleta','melena','cortina'):
        def casco(y0,out,ph0,hasta_z=-.2):
            V=[];sg=60;nz=24
            for i in range(nz):
                t=i/(nz-1)
                for j in range(sg):
                    th=2*math.pi*j/sg; fr=max(0,math.cos(th)); lim=hasta_z+(ph0-hasta_z)*min(1,(fr*1.55)**1.4); ph=math.pi/2-(math.pi/2-lim)*t; o_=out*(1 if t<.96 else .2)+.008*math.sin(th*17)*t; V.append(cabeza_pt(th,ph,o_))
            return malla(bulto(np.array(V),.012,3),rejilla(sg,nz),mh)
        if p=='mono':
            casco(0,.045,.92); 
            for i in range(3): aro((0,.17,.40+i*.035),.10-i*.026,.036,mh,rot=(-22,0,0),seg=24)
            for k in range(9): th=-1.2+k*.3; tubo([cabeza_pt(th,.95-abs(th)*.25,.045),cabeza_pt(th*1.4,1.2,.055),(th*.05,.13,.42)],[.010,.018,.012],mh,seg=8)
        if p=='coleta':
            if not o.get('casco'): casco(0,.045,.85); [tubo([cabeza_pt(a,.80,.045),cabeza_pt(a+.45,.72,.06),cabeza_pt(a+.9,.5,.05)],[.02,.04,.018],mh,seg=10) for a in(-.35,-.1)]
            else: casco(0,.03,1.2,-.3)
            from lib import _M as PM; PM.append(PM[-1]@Matrix.Rotation(math.radians(50),4,'Z'))
            aro((0,.37,.05),.05,.024,mat(o.get('goma','#d0342c')),rot=(60,0,0),seg=18)
            for i in range(9): a=i*.7; tubo([(.02*math.cos(a),.36,.05+.02*math.sin(a)),(.06*math.cos(a),.50,.06+.05*math.sin(a)),(.08*math.cos(a),.56,-.12+.03*math.sin(a)),(.04*math.cos(a),.50,-.34+.03*math.sin(a))],[.026,.042,.04,.010],mh,seg=10)
            PM.pop()
        if p=='melena':
            casco(0,.05,.80)
            for s in(-1,1):
                for i in range(11): th=s*(1.05+i*.19); tubo([cabeza_pt(th,.35,.045),cabeza_pt(th,-.15,.075),Vector(cabeza_pt(th,-.5,.09))+Vector((0,.02,-.05)),Vector(cabeza_pt(th*.97,-.7,.07))+Vector((0,.0,-.10))],[.035,.05,.046,.018],mh,seg=10)
            for k in range(5): tubo([cabeza_pt(-.35,1.05,.06),cabeza_pt(-.2+k*.18,.86,.07),cabeza_pt(.1+k*.28,.62-.02*k,.055)],[.018,.034,.012],mh,seg=10)
        if p=='cortina':
            for s in(-1,1):
                for i in range(20): th=s*rnd.uniform(1.3,2.95); ph=rnd.uniform(-.3,.5); tubo([cabeza_pt(th,ph,.0),cabeza_pt(th+s*.18,ph-.10,.035),cabeza_pt(th+s*.34,ph-.18,.012)],[.022,.034,.010],mh,seg=8)
            for k in range(11): y=-.16+k*.045; tubo([(-.33,y+.05,.16),(-.22,y,.33),(0,y-.01,.405),(.2,y,.35),(.31,y+.04,.2)],[.010,.018,.018,.016,.006],mh,seg=8)
    # tocados
    if o.get('casco'):
        from lib import _M as PM; PM.append(PM[-1]@Matrix.Translation((0,.07,.10))@Matrix.Rotation(math.radians(-13),4,'X'))
        mc=mat('#f7f6f2','brillo'); ball((0,.015,.13),(.415,.43,.34),mc,seg=48,wonk=.006,hasta=.5); aro((0,.01,.135),.415,.022,mc,seg=48,ov=1.04)
        forma([(math.sin(a)*r,-math.cos(a)*r) for a,r in [(t,.58-.10*abs(t)) for t in np.linspace(-.85,.85,17)]+[(t,.38) for t in np.linspace(.85,-.85,17)]],(0,.0,.128),mc,.035,.014,rot=(6,0,0))
        for x in(-.1,0,.1): tubo([(x,-.36*math.sqrt(1-(x*2)**2),.29),(x,-.2,.44),(x,.05,.485),(x,.30,.39)],.024,mc,seg=10)
        torno([(0,0),(.05,0),(.05,.012),(0,.016)],(0,-.395,.28),'#d0342c',rot=(72,0,0),seg=20); PM.pop()
    if gorra:
        from lib import _M as PM; PM.append(PM[-1]@Matrix.Translation((0,.05,.075))@Matrix.Rotation(math.radians(-9),4,'X')); mg=mat('#8a7762','tweed',col2='#c9b48e'); V=[];sg=64;nz=22
        for i in range(nz):
            t=i/(nz-1); a=t*math.pi*.56
            for j in range(sg):
                th=2*math.pi*j/sg; r=math.sin(min(a,math.pi/2)); k=1+.03*abs(math.cos(th*4)); x=.43*r*k*math.sin(th); y=-(.44+.05*max(0,math.cos(th)))*r*k*math.cos(th); z=.20*math.cos(a)+.255; z-=.06*max(0,math.cos(th))*r; 
                if t>.88: q=(t-.88)/.12; x*=1-.13*q; y*=1-.13*q
                V.append((x,y,z))
        malla(bulto(np.array(V),.016,3.2),rejilla(sg,nz),mg)
        for k in range(8): th=math.pi/4*k+.39; tubo([(.43*math.sin(a)*1.03*math.sin(th),-(.44+.05*max(0,math.cos(th)))*math.sin(a)*1.03*math.cos(th),.20*math.cos(a)+.257-.06*max(0,math.cos(th))*math.sin(a)) for a in np.linspace(.12,1.5,9)],.007,mg,seg=6)
        ball((0,0,.462),(.035,.035,.02),mg,seg=14)
        V=[];na=25;nr=7
        for i in range(nr):
            for j in range(na): a=-1.0+2.0*j/(na-1); r=.38+(.24*math.cos(a*1.25)**.6 if math.cos(a*1.25)>0 else 0)*i/(nr-1); V.append((math.sin(a)*r*1.02,-math.cos(a)*r-.02,.205-.10*(i/(nr-1))**1.4-.05*abs(a)**2*.5))
        malla(np.array(V),rejilla(na,nr,False),mg).modifiers.new('g','SOLIDIFY').thickness=.03
        PM.pop()
GENTE={
 'eus':dict(top='#2f6b4c',pelo='lados',peloC='#eeece4',gafas=1,panza=.10,pose='atras',tipo='pico',pant='#6d5a48'),
 'puri':dict(top='#c9466b',falda='#6b4080',pelo='rizo',peloC='#a9764a',gafas=1,gafasC='#7a2440',panza=.08,pose='jarras',tipo='delantal',mujer=1,labios='#c8454a',zap='#6a3148'),
 'fer':dict(top='#efdcb4',tela='tela',pant='#33548a',pelo='lados',peloC='#c4c4cc',bigote='#d2d2d8',panza=.22,ancho=1.1,pose='mesa',tipo='tirantes'),
 'her':dict(top='#e8812a',tela='tela',falda='#e8812a',pelo='rizo',peloC='#b893dc',gafas=1,gafasC='#7d5bb0',panza=.10,pose='mesa',tipo='flores',perlas=1,mujer=1,labios='#d0433f',cejas='#9a86b0',zap='#6a3148'),
 'hil':dict(top='#4d4666',tela='tela',pant='#393450',pelo='cortina',peloC='#43352c',bigote='#43352c',gafas=1,panza=.07,pose='mesa',tipo='corbata',serio=1),
 'rem':dict(top='#2f7fb8',falda='#274f74',pelo='mono',peloC='#dcdce2',gafas=1,gafasC='#8a6a2a',panza=.14,ancho=1.06,pose='cruz',tipo='botones',perlas=1,mujer=1,labios='#b84a50',serio=1,zap='#33303a'),
 'van':dict(top='#f5b81e',tela='tela',manga='#e27a20',pant='#2f3c66',pelo='coleta',peloC='#5e2c1e',casco=1,pose='cruz',tipo='chaleco',joven=1,panza=.0,ancho=.92,zap='#c08433',labios='#c9605a',iris='#3d6b3a'),
 'yol':dict(top='#d23a2a',tela='tela',pant='#2b2b33',pelo='coleta',peloC='#e0a636',pose='mesa',tipo='camiseta',placa=1,joven=1,corta=1,panza=.02,ancho=.92,labios='#d0525a',goma='#d23a2a',iris='#2f6a96'),
 'doc':dict(top='#f4f4f0',tela='tela',pant='#4f8c84',pelo='melena',peloC='#2b2028',gafas=1,pose='jarras',tipo='bata',joven=1,panza=.0,ancho=.92,piel='#c98a62',rubor='#b8503e',labios='#a8484a',zap='#f0eee8'),
 'ans':dict(top='#7c5c42',pant='#454352',pelo='lados',peloC='#eeece4',panza=.12,pose='mesa',tipo='pico',cuello='#bcd3e0',dormido=1),
 'cl1':dict(top='#5d9a3c',tela='tela',pant='#4b5a86',pelo='melena',peloC='#7d3f22',pose='cruz',tipo='camiseta',joven=1,panza=.02,ancho=.95,labios='#c9605a',corta=1),
 'cl2':dict(top='#3c69b8',tela='tela',pant='#33333c',pelo='cortina',peloC='#2b2028',pose='jarras',tipo='camiseta',joven=1,hombre=1,panza=.14,ancho=1.05,corta=1,serio=1,piel='#e39d74'),
}
GIRO=36
def plato(): # luces de estudio para los sprites
    mundo('#cfe0f0',.42)
    luz((-3.2,-4.2,5.2),(0,0,1.3),1.6,520,'#ffedd0'); luz((4.2,-3.2,2.2),(0,0,1.2),3,90,'#bcd6ff'); luz((2.6,3.2,4.2),(0,0,1.5),1.4,330,'#ffe2b8'); luz((0,-2,.05),(0,0,1),2,14,'#ffd9b0'); luz((1.6,-4.2,1.7),(.15,0,2.0),.8,34,'#fff4e4')
def cuadro(id,ruta,ppu=1,m=40,**k):
    reset(); plato(); camara(-1.2,1.2,-.4,2.8,12,4.2); sienta=k.get('sienta')
    with en((-.12 if sienta else 0,0,0),(0,0,GIRO)): persona(GENTE[id],**k)
    render(ruta,ppu,m,True)
