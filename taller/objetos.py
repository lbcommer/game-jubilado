from utils import *
from gente import persona,GENTE,GIRO,plato
def paloma(ala=None,papel=False,pico=0):
    g=mat('#8d97b8'); g2=mat('#b4bdd6'); 
    une([ball((0,0,.30),(.30,.17,.17),g,rot=(0,-14,0),wonk=0),tubo([(.16,0,.34),(.25,0,.46)],[.13,.09],g),tubo([(-.2,0,.28),(-.52,0,.18)],[.12,.05],g,aplana=.5)],.018)
    [ball((-.42-i*.03,(i-1)*.05,.20-i*.004),(.16,.03,.014),mat('#5d6688'),rot=(0,-14,(i-1)*-8),seg=12) for i in range(3)]
    with en((.24,0,.44),(0,pico,0)):
        ball((0,0,.04),(.10,.09,.10),mat('#4f8a7e','brillo'),seg=20); ball((.03,0,.16),(.105,.095,.10),mat('#6d7aa0'),seg=22); tubo([(.11,0,.15),(.21,0,.12)],[.035,.012],mat('#f0b03a'),seg=10); ball((.115,0,.175),(.03,.035,.02),'#fff',seg=10)
        for s in(-1,1): ball((.065,s*.078,.19),(.030,.018,.032),'#ff9a3a',seg=12,wonk=0); ball((.070,s*.092,.19),(.015,.010,.017),'#120c10',seg=10,wonk=0)
        torno([(0,0),(.10,0),(.115,.05),(.12,.085),(.04,.10),(0,.10)],(.0,0,.235),mat('#2f3f6a'),seg=24,rot=(0,-6,0)); forma([(.05,-.08),(.15,-.06),(.17,0),(.15,.06),(.05,.08)],(0,0,.245),mat('#1a1a22','brillo'),.016,.006,rot=(0,8,0)); ball((.11,0,.29),.018,mat('#e0b44a','metal'),seg=10); aro((0,0,.25),.105,.008,mat('#e0b44a','metal'))
        if papel:
            with en((.24,-.01,.08),(0,20,0)): caja((0,0,0),(.24,.012,.17),'#fffdf4',.004,wonk=.012); texto('13',(0,-.012,0),.13,'#d0342c',.006,.001)
    if ala is None: [une([ball((-.06,s*.155,.32),(.24,.045,.12),g2,rot=(0,-16,0),wonk=0),ball((-.22,s*.14,.25),(.16,.03,.06),mat('#5d6688'),rot=(0,-20,0),wonk=0)],.016) for s in(-1,1)]; [tubo([(.02,s*.06,.16),(.04,s*.07,.06),(.03,s*.07,.0)],.014,'#d9664a',seg=8) for s in(-1,1)]; [tubo([(.03,s*.07,.01),(.10*math.cos(a)+.03,s*.07+.08*math.sin(a),.005)],[.012,.006],'#d9664a',seg=6) for s in(-1,1) for a in(-.6,0,.6,3.14)]
    else:
        for s in(-1,1):
            for k in range(6): a=math.radians(ala); q=.16+k*.095; tubo([(.02-k*.02,s*.10,.36),(-.02-k*.05,s*(.10+q*math.cos(a)),.36+q*math.sin(a)),(-.12-k*.05,s*(.12+q*1.25*math.cos(a)),.36+q*1.3*math.sin(a))],[.05,.055,.018],g2 if k<4 else mat('#5d6688'),seg=10,aplana=.4)
def foto(n,f,x0,x1,z0,z1,ppu,m=40,D=9,h=2.0,rot=0):
    empieza(); plato(); camara(x0,x1,z0,z1,D,h)
    with en((0,0,0),(0,0,rot)): f()
    render(f'esc/{n}.png',ppu,m,True)
OBJ={}
def ob(f): OBJ[f.__name__]=f; return f
@ob
def monedero():
    m=mat('#a32a48','brillo',rough=.4); une([ball((0,0,-.10),(.40,.17,.30),m,wonk=.02),ball((0,0,.08),(.33,.12,.16),m,wonk=0)],.022); o=mat('#e0b44a','metal'); tubo([(-.36,-.06,.12),(-.30,-.07,.25),(0,-.08,.29),(.30,-.07,.25),(.36,-.06,.12)],.034,o); [ball((s*.045,-.08,.345),.05,o,seg=16) for s in(-1,1)]; ball((-.02,-.17,-.10),(.12,.03,.12),mat('#c9466b'),seg=20); [ball((x,-.10,.31),(.07,.02,.07),mat('#e0a92e','metal'),seg=16) for x in(-.18,.19)]
@ob
def costurero():
  with en((0,0,-.06),(0,0,0),.86):
      a=mat('#1f56a8','brillo'); torno([(0,0),(.42,0),(.43,.03),(.43,.26),(.41,.26),(.40,.04),(0,.04)],(0,0,-.32),a,seg=44); aro((0,0,-.10),.43,.012,mat('#e0b44a','metal'),seg=44); torno([(0,0),(.40,0),(.40,.02),(0,.02)],(0,0,-.16),mat('#fff3dc'),seg=36)
      for x,y,c in((-.22,.02,'#d9352a'),(.0,.12,'#3f8f4c'),(.22,.02,'#f0b52a')): torno([(.0,0),(.085,0),(.085,.03),(.055,.04),(.06,.20),(.085,.21),(.085,.24),(0,.24)],(x,y,-.14),mat('#e8c89a','madera'),seg=20); torno([(.075,.04),(.082,.12),(.075,.20)],(x,y,-.14),mat(c,'punto',esc=3),seg=20)
      tubo([(-.10,-.16,-.10),(.10,-.20,.02),(.28,-.16,.36)],.012,mat('#ccd3d8','metal'),seg=8); tubo([(.02,-.24,-.10),(.12,-.20,.0),(.05,-.16,.38)],.012,mat('#ccd3d8','metal'),seg=8); [aro((x,-.22,-.10),.07,.018,mat('#d9352a','brillo'),rot=(70,0,0),seg=18) for x in(-.12,.03)]; [torno([(0,0),(.055,0),(.05,.02),(0,.015)],(x,-.28,-.12),c,seg=16,rot=(20,0,0)) for x,c in((-.27,'#fff'),(.20,'#2f9d94'),(.31,'#ef7fa4'))]
      with en((.0,.36,.12),(-72,0,0)): torno([(0,0),(.44,0),(.45,.03),(.44,.09),(0,.10)],(0,0,0),mat('#2f6cc4','brillo'),seg=44); texto('GALLETAS',(0,0,.105),.13,'#ffe9b0',.01,.002,rot=(0,0,0))
      
@ob
def bolsas():
    b=mat('#f7f7f4','brillo',rough=.3); une([ball((0,0,-.12),(.38,.24,.30),b,wonk=.05),ball((-.14,0,.08),(.2,.16,.18),b,wonk=.04),ball((.16,0,.06),(.2,.16,.18),b,wonk=.04)],.022,alisa=3); [tubo([(s*.24,-.02,.12),(s*.20,-.04,.36),(s*.06,-.05,.36),(s*.05,-.04,.14)],[.05,.035,.035,.05],b,aplana=.4) for s in(-1,1)]; [ball((x,-.06,z),(.09,.07,.08),mat(c,'brillo',rough=.3),wonk=.03,seg=16) for x,z,c in((-.06,.20,'#f2a0a8'),(.09,.22,'#8fd0e0'),(.02,.27,'#ffd257'))]; texto('BOLSAS',(0,-.255,-.12),.13,'#1f8f86',.015,.002)
@ob
def baston():
    with en((0,0,0),(0,22,0)): tubo([(-.02,0,-.48),(-.02,0,.20),(.0,0,.36),(.11,0,.44),(.22,0,.37),(.23,0,.24)],[.042,.045,.05,.052,.05,.046],mat('#b06a34','madera'),k=9); tubo([(-.02,0,-.50),(-.02,0,-.44)],.055,'#2a2024'); aro((-.02,0,.17),.05,.014,mat('#e0b44a','metal'))
@ob
def silla():
    ma=mat('#d3dade','metal')
    with en((0,0,-.42),(0,0,-28),.74):
        for y in(-.26,.26): tubo([(-.42,y,.02),(.30,y,.56)],.026,ma); tubo([(.40,y,.02),(-.30,y,.52),(-.46,y,1.10)],.026,ma)
        for i in range(6): y=-.23+i*.092; c=mat('#2a7fc4','tela') if i%2 else '#fff'; caja((0,y,.53),(.66,.088,.035),c,.015,rot=(0,3,0)); caja((-.41,y,.84),(.035,.088,.50),c,.015,rot=(0,-17,0))
def _barra(mord):
    with en((0,0,0),(0,48,0)):
        tubo([(0,0,-.52),(0,0,-.2),(0,0,.2),(0,0,.52 if not mord else .30)],[.07,.125,.125,.07 if not mord else .12],mat('#d99a45'),seg=24,k=9,wonk=.02,punta=True); [tubo([(-.07,-.10,z-.05),(0,-.128,z),(.07,-.10,z+.06)],[.012,.026,.012],mat('#f7dfa6'),seg=8) for z in((-.36,-.18,.0,.18,.36) if not mord else(-.36,-.18,.0,.16))]
        if mord: [ball((x,y,.31+q),(.045,.045,.035),mat('#fbeecb'),seg=12,wonk=.01) for x,y,q in((-.06,-.03,.02),(.04,-.06,.0),(.07,.04,.02),(-.03,.06,.03),(0,0,.03),(-.09,.03,-.01))]
@ob
def pan(): _barra(False)
@ob
def panmord(): _barra(True); [ball((.30+rnd.uniform(-.1,.12),-.1,.18+rnd.uniform(-.14,.16)),rnd.uniform(.012,.024),'#e8b765',seg=8) for _ in range(9)]
@ob
def migas():
    V=[]; 
    for j in range(24):
        for i in range(24): x=-.44+.88*i/23; y=-.44+.88*j/23; r=math.hypot(x,y); V.append((x,y,.45*max(0,r-.24)**1.3*(1+.5*math.sin(math.atan2(y,x)*4))-.16))
    malla(np.array(V),rejilla(24,24,False),mat('#fffdf6','tela')).modifiers.new('g','SOLIDIFY').thickness=.012; [ball((rnd.gauss(0,.12),rnd.gauss(0,.10),-.12+rnd.uniform(0,.10)),rnd.uniform(.02,.055),rnd.choice(('#e8b765','#fbeecb','#d99a45')),seg=9,wonk=.02) for _ in range(60)]
@ob
def turno13():
    with en((0,0,0),(0,-9,-10)): caja((0,0,0),(.62,.02,.80),'#fffdf4',.01,wonk=.03); texto('SU TURNO',(0,-.03,.25),.095,'#2a2024',.006,.001); texto('13',(0,-.03,-.05),.42,'#d0342c',.02,.003); ball((.22,-.025,-.30),(.06,.012,.045),'#d8d8c4',seg=12,wonk=.02); [forma([(-.05,0),(.05,0),(0,-.06)],(-.26+i*.104,0,-.39),'#fffdf4',.02,.002) for i in range(6)]
@ob
def croquetas():
    t=mat('#5fb9d8','brillo',rough=.2); V=[]
    for z,k in((-.30,.80),(-.29,.86),(-.02,1.0),(.0,1.05),(.0,.97),(-.26,.82)):
        for a in np.linspace(0,2*math.pi,49)[:-1]: V.append((.46*k*math.copysign(abs(math.cos(a))**.5,math.cos(a)),.32*k*math.copysign(abs(math.sin(a))**.5,math.sin(a)),z))
    malla(np.array(V),rejilla(48,6),t); c=mat('#cf8330','piedra',bump=1.6)
    for x,y,z,a in((-.24,-.12,-.05,20),(.06,-.14,-.04,-15),(.28,-.08,-.05,40),(-.14,.10,-.03,70),(.16,.12,-.03,10),(-.06,-.02,.10,-30),(.16,.0,.10,25),(.05,.03,.22,60)): tubo([(x-.10*math.cos(math.radians(a)),y-.10*math.sin(math.radians(a)),z),(x,y,z+.01),(x+.10*math.cos(math.radians(a)),y+.10*math.sin(math.radians(a)),z)],[.075,.088,.075],c,seg=16,wonk=.02)
@ob
def informe():
    with en((0,0,0),(0,6,8)): caja((0,.02,-.02),(.68,.03,.88),mat('#a5613a','madera'),.03); caja((0,-.01,-.04),(.60,.015,.76),'#fffdf6',.006); caja((0,-.02,.42),(.26,.05,.09),mat('#ccd3d8','metal'),.02); [caja((0,-.03,.23),q,'#d0342c',.008) for q in((.18,.012,.06),(.06,.012,.18))]; [tubo([(-.23+k*.058,-.025,.06-i*.085+.012*math.sin(k*2.3+i)) for k in range(9 if i<3 else 6)],.009,'#3a4a5a',seg=6) for i in range(4)]; tubo([(.0,-.025,-.33),(.06,-.025,-.26),(.10,-.025,-.35),(.16,-.025,-.27),(.24,-.025,-.33)],.012,'#1f56a8',seg=6)
@ob
def aval():
    with en((0,0,0),(0,-7,-8)): caja((0,0,0),(.66,.02,.84),'#ffe59a',.008,wonk=.03); texto('AVAL',(0,-.025,.27),.19,'#5b2a18',.012,.002); [tubo([(-.23,-.02,.11-i*.09),(.23-.06*(i%2),-.02,.11-i*.09)],.009,'#6b5a3a',seg=6) for i in range(3)]; tubo([(-.20,-.02,-.24),(-.12,-.02,-.14),(-.08,-.02,-.28),(.0,-.02,-.16),(.06,-.02,-.26),(.20,-.02,-.20)],.013,'#1f56a8',seg=6); ball((.20,-.02,-.33),(.07,.02,.055),mat('#7f9a3a','brillo'),seg=14); ball((.225,-.035,-.33),(.018,.01,.018),'#d0342c',seg=8)
@ob
def carnet():
    with en((0,0,0),(0,-6,-8)):
        caja((0,0,0),(.94,.04,.62),mat('#fffdf6','brillo'),.05); caja((0,-.022,.22),(.90,.012,.15),mat('#d9352a','brillo'),.02); texto('MIRADOR',(0,-.035,.22),.115,'#fff',.008,.001); caja((-.27,-.025,-.07),(.28,.012,.34),mat('#8fd0e0'),.01); [tubo([(-.05,-.03,z),(.36-w,-.03,z)],.014,'#4a4a58',seg=6) for z,w in((.05,.0),(-.04,.1))]; aro((.27,-.03,-.17),.085,.013,'#1f56a8',rot=(90,0,0),seg=22); texto('0001',(.02,-.035,-.18),.10,'#4a4a58',.006,.001)
        with en((-.27,-.06,-.52),(0,0,0),.25): persona(GENTE['eus'],gorra=True,parpado=1)
@ob
def u_gafas():
    m=mat('#3a2a22','brillo'); [ (aro((s*.24,-.02,0),.20,.034,m,rot=(90,0,s*6),seg=40),torno([(0,0),(.19,0),(.19,.01),(0,.03)],(s*.24,-.0,0),mat('#a9dff0','brillo',rough=.05),rot=(90,0,s*6),wonk=0),tubo([(s*.43,-.01,.05),(s*.47,.30,.06)],.026,m)) for s in(-1,1)]; tubo([(-.06,-.03,.04),(0,-.04,.08),(.06,-.03,.04)],.03,m)
@ob
def u_bus():
    with en((0,0,-.06),(0,0,-20)):
        r=mat('#d9352a','brillo'); caja((0,0,.02),(.98,.34,.44),r,.09); caja((0,0,.02),(1.0,.35,.06),mat('#fff'),.02); [caja((-.35+i*.20,-.172,.12),(.16,.02,.16),mat('#a9dff0','brillo',rough=.05),.03) for i in range(4)]; caja((.42,-.172,.02),(.11,.02,.36),mat('#a9dff0','brillo',rough=.05),.03); [torno([(0,0),(.10,0),(.10,.06),(0,.07)],(x,-.15,-.20),'#231a18',rot=(90,0,0),seg=22) for x in(-.28,.28)]; [torno([(0,0),(.045,0),(0,.02)],(x,-.215,-.20),mat('#ccd3d8','metal'),rot=(90,0,0),seg=16) for x in(-.28,.28)]; caja((0,0,.27),(.5,.05,.12),mat('#ffc52e'),.02); texto('GRATIS',(0,-.035,.27),.085,'#2a2024',.006,.001)
@ob
def u_libreta():
    with en((0,0,0),(0,-9,-14)): caja((0,.03,0),(.66,.07,.84),mat('#2f7a68','tela'),.03); caja((.02,-.012,0),(.60,.03,.78),'#fffdf4',.01); caja((0,-.035,0),(.66,.02,.84),mat('#2f8f7a','tela'),.02); [aro((-.31,-.0,-.34+i*.085),.045,.012,mat('#ccd3d8','metal'),rot=(90,0,0),seg=14) for i in range(9)]; caja((.04,-.05,.14),(.42,.012,.24),'#fff3d0',.01); texto('Cosas',(.04,-.06,.14),.12,'#5b2a18',.006,.001,f='g')
    with en((.26,-.12,-.10),(0,24,0)): tubo([(0,0,-.30),(0,0,.32)],.036,mat('#ffc52e','brillo'),seg=8); tubo([(0,0,-.30),(0,0,-.40)],[.034,.006],'#f0d0a0',seg=8); tubo([(0,0,.32),(0,0,.39)],.038,'#ef7fa4',seg=10)
@ob
def u_puri():
    with en((.0,0,-1.72),(0,0,24)): persona(GENTE['puri'],parpado=.12)
@ob
def cable(): pass
def gancho():
    m=mat('#f2b01c','brillo'); caja((0,0,1.05),(.34,.26,.42),m,.05); aro((0,-.14,1.05),.10,.03,'#30343a',rot=(90,0,0)); tubo([(0,0,.84),(.0,0,.70),(.10,0,.60),(.06,0,.48),(-.06,0,.48),(-.10,0,.56)],[.05,.05,.05,.045,.04,.02],mat('#8f979e','metal')); [tubo([(0,0,.52),(x,y,.14)],.014,'#30343a',seg=6) for x in(-.62,.62) for y in(-.2,.2)]; caja((0,0,.06),(1.6,.6,.17),mat('#c9c2b4','piedra'),.03); [tubo([(x,0,.14),(x,0,.24)],.02,mat('#8f979e','metal')) for x in(-.6,.6)]
def pala():
    a=mat('#f2a01c','brillo'); h=mat('#ccd3d8','metal'); une([tubo([(0,0,0),(.12,0,.55),(.55,0,.95)],[.12,.15,.09],a,aplana=.7)],.03); tubo([(.52,0,1.02),(.80,0,.62),(.98,0,.30)],[.09,.085,.06],a,aplana=.7); tubo([(.10,-.10,.25),(.42,-.10,.80)],.035,h); tubo([(.50,-.10,1.04),(.84,-.10,.72)],.03,h); ball((.54,0,.97),.10,'#30343a',seg=16)
    une([caja((.92,0,.10),(.42,.46,.08),mat('#7d858c','metal'),.03,rot=(0,20,0)),caja((1.10,0,.22),(.08,.46,.34),mat('#7d858c','metal'),.03,rot=(0,14,0))],.02); [caja((.70,y,.02),(.12,.06,.06),mat('#aab3ba','metal'),.015,rot=(0,25,0)) for y in(-.16,0,.16)]
def titulo():
    def linea(t,z,T,cols):
        x=0; L=[]
        for i,ch in enumerate(t):
            if ch==' ': x+=T*.30; continue
            o=texto(ch,(0,0,0),T,mat(cols[i%len(cols)],'barro',bump=1.2),.42,.035,al='LEFT'); o.data.extrude=.13; o.data.bevel_depth=.045; bpy.context.view_layer.update(); w=max(c[0] for c in o.bound_box); L.append((o,x,w)); x+=w+T*.045
        for i,(o,x0,w) in enumerate(L): o.matrix_world=Matrix.Translation((x0-x/2,-.05*(i%2),z+.05*math.sin(i*2.1)))@Euler((math.radians(90),math.radians([3,-4,2,-2,5][i%5]),0)).to_matrix().to_4x4()
    linea('LOS DE',.44,1.0,['#fffdf8']); linea('LA VALLA',-.52,1.12,['#e8412c'])
if __name__=='__main__':
    import sys; q=sys.argv[1]; k=1 if q!='p' else .5; M=28 if q!='p' else 10
    sel=sys.argv[2:] 
    for n,f in OBJ.items():
        if n=='cable' or (sel and n not in sel): continue
        z=.56 if n!='u_puri' else .60; foto('o_'+n,f,-z,z,-z+(.08 if n=='u_puri' else 0),z+(.08 if n=='u_puri' else 0),210*k*(.56/z),M)
    if not sel or 'paloma' in sel:
        for n,a in(('i0',{}),('i1',dict(pico=38)),('p0',dict(papel=1)),('p1',dict(papel=1,pico=12)),('v0',dict(ala=55,papel=1)),('v1',dict(ala=-28,papel=1))): foto('pal_'+n,lambda:paloma(**a),-.85,.85,-.15,1.15,200*k,M,h=1.6,rot=-24)
    if not sel or 'otros' in sel: foto('gancho',gancho,-.95,.95,-.15,1.35,170*k,M,D=14); foto('pala',pala,-.25,1.45,-.3,1.35,170*k,M,D=14)
    if not sel or 'titulo' in sel: foto('titulo',titulo,-2.9,2.9,-1.25,1.35,230*k,M,D=12,h=.4)
