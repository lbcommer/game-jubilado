from utils import *
def escena():
    empieza(); cam_escena(1400,14,4.3); d=prof(450); mundo('#e6f4fa',.42)
    X=lambda gx:en_prof(gx/100,0,d)[0]; Z=lambda gy:en_prof(0,(552-gy)/100,d)[2]
    baldosas(-3,17.4,-1.6,d+.1,.8,['#e3e9e4','#c4d6d2']); caja((X(700),d+.1,4.5),(24,.2,9.6),mat('#dbeef0','pared'),.01,wonk=0)
    zr=Z(250)
    bz=[caja((0,0,0),(.385,.05,.385),mat(c,'brillo'),.016,wonk=.004,n=2) for c in('#7fc0c8','#8acbd2','#74b5be')]; esconde(bz); na=int(24/.4)
    for i in range(na):
        for j in range(int(zr/.4)): inst(rnd.choice(bz),(X(700)-12+(i+.5)*.4,d-.03,(j+.5)*.4),(rnd.uniform(-.5,.5),rnd.uniform(-.5,.5),0))
    caja((X(700),d-.06,zr-.05),(24,.12,.16),mat('#1f7fa0','brillo'),.03); caja((X(700),d-.06,.12),(24,.12,.24),mat('#1f7fa0','brillo'),.03)
    puerta(d,'#c9d6da','#dbe6e8')
    with tag('maquina'), piso(238,d-.7):
        torno([(0,0),(.34,0),(.33,.05),(.07,.09),(.06,1.4),(0,1.4)],(0,0,0),mat('#9aa6ae','metal'),seg=26); caja((0,0,1.78),(.78,.42,.92),mat('#d9352a','brillo'),.14); torno([(0,0),(.26,0),(.25,.03),(0,.04)],(0,-.20,1.90),'#fffaf0',rot=(90,0,0),seg=30); texto('SU\nTURNO',(0,-.25,1.90),.12,'#d0342c',.012,.003); caja((0,-.21,1.52),(.36,.06,.06),'#2a2024',.02); caja((0,-.27,1.43),(.26,.012,.26),'#fff',.005,rot=(-10,0,0),wonk=.03); texto('87',(0,-.30,1.42),.12,'#2a2024',.006,.001,rot=(80,0,0))
    with tag('cartel'), sit(392,142,d,(0,-1.5,0)):
        caja((0,-.03,0),(1.32,.05,1.72),'#fffdf6',.02); texto('CAMINE',(0,-.07,.62),.21,'#1f8f86',.02,.004); 
        with en((0,-.09,.10)): ball((.05,0,.27),.085,'#1f8f86',seg=16); tubo([(.02,0,.16),(-.02,0,-.06)],[.06,.055],'#1f8f86'); tubo([(-.02,0,-.06),(.12,0,-.18),(.10,0,-.36)],.04,'#1f8f86'); tubo([(-.02,0,-.06),(-.10,0,-.20),(-.24,0,-.30)],.04,'#1f8f86'); tubo([(.02,0,.13),(.16,0,.02),(.24,0,.08)],.03,'#1f8f86'); tubo([(.02,0,.13),(-.14,0,.06),(-.17,0,-.06)],.03,'#1f8f86')
        texto('30 min al día',(0,-.07,-.46),.135,'#2a2024',.01,.002,f='g'); texto('(la nevera no cuenta)',(0,-.07,-.66),.095,'#2a2024',.01,.002,f='g')
    with tag('pantalla'), sit(650,95,d):
        caja((0,-.12,0),(2.35,.24,1.18),mat('#23262e','brillo'),.09); caja((0,-.25,0),(2.12,.02,.95),mat('#0e1016','brillo',rough=.1),.03); texto('TURNO',(0,-.27,.30),.19,mat('#ffffff','luz',esc=.4),.006,.001); [tubo([(x,-.05,.6),(x,-.05,3)],.03,mat('#9aa6ae','metal')) for x in(-.7,.7)]
        with var('t13!'): texto('12',(0,-.27,-.15),.55,mat('#ff5a34','luz',esc=1.1),.006,.001)
        with var('t13'): texto('13',(0,-.27,-.15),.55,mat('#5cff8a','luz',esc=.8),.006,.001)
    # asientos
    for i in range(4):
        with piso(738+i*96,1.55):
            ms=mat('#2a7fc4','brillo'); une([caja((0,.0,.62),(.80,.66,.10),ms,.05),caja((0,.32,1.10),(.80,.10,.92),ms,.05,rot=(-9,0,0))],.028,alisa=10); tubo([(0,.05,.58),(0,.05,.22)],.045,mat('#9aa6ae','metal'))
    with piso(882,1.6): caja((0,0,.20),(4.1,.12,.10),mat('#9aa6ae','metal'),.03); [caja((x,0,.05),(.12,.62,.08),mat('#9aa6ae','metal'),.03) for x in(-1.7,1.7)]
    with tag('revistas'), piso(565,1.9):
        mm=mat('#c98a52','madera',col2='X'); caja((0,0,.55),(1.45,.72,.09),mm,.04); [tubo([(x,y,.52),(x*1.08,y*1.08,0)],.035,mat('#9aa6ae','metal')) for x in(-.6,.6) for y in(-.26,.26)]; caja((0,0,.24),(1.3,.6,.05),mm,.02)
        for i,(x,r,c) in enumerate(((-.42,8,'#d9352a'),(-.38,-14,'#fff'),(.05,-6,'#2a63bf'),(.08,12,'#ef7fa4'),(.46,20,'#f0b52a'))): caja((x,-.02,.61+i%2*.028),(.40,.50,.025),c,.008,rot=(0,0,r),wonk=.02)
        texto('¡BODA!',(.46,-.12,.645),.09,'#d0342c',.004,.001,rot=(0,0,20)); [caja((x,0,.29+i*.03),(.40,.44,.03),['#3f8f4c','#fff','#7b4a9c'][i%3],.008,rot=(0,0,rnd.uniform(-20,20))) for i,x in enumerate((-.3,-.28,.3,.32))]
    with tag('silencio'), sit(1048,118,d,(0,1.5,0)):
        caja((0,-.03,0),(1.10,.06,.84),mat('#1f8fb8','brillo'),.05); ball((-.02,-.08,.08),(.20,.04,.25),PIELC,seg=22); ball((-.02,-.12,.05),(.05,.05,.045),'#e88a6a',seg=12); [ball((x,-.12,.16),(.028,.014,.034),'#1a1418',seg=10) for x in(-.09,.05)]; tubo([(.12,-.12,-.24),(.02,-.15,-.06),(-.01,-.16,.02)],[.045,.032,.026],PIELC); texto('¡Silencio!',(0,-.07,-.32),.13,'#fff',.012,.002)
    # consulta
    with tag('consulta'), sit(1228,449,d):
        mk=mat('#f2ead6','madera'); [caja((s*.86,-.06,1.62),(.17,.22,3.24),mk,.04) for s in(-1,1)]; caja((0,-.06,3.28),(1.9,.24,.20),mat('#f2ead6','madera',col2='X'),.04)
        with var('abierta!'):
            caja((0,-.04,1.6),(1.56,.10,3.2),mat('#5fa9b8','madera'),.03); caja((0,-.10,.72),(1.1,.04,.95),mat('#4f98a8','madera'),.04); caja((0,-.11,2.42),(1.18,.05,.92),'#fffdf6',.03); texto('Consulta',(0,-.15,2.64),.21,'#22303a',.015,.003); texto('3',(0,-.15,2.27),.42,'#d0342c',.02,.004); ball((.62,-.14,1.45),.065,mat('#e0b44a','metal'),seg=16)
        with var('abierta'):
            caja((0,-.03,1.6),(1.56,.05,3.2),mat('#f4fbfb','luz',esc=.22),.01,wonk=0); 
            with en((.74,-.06,0),(0,0,-75)): caja((-.76,0,1.6),(1.5,.09,3.16),mat('#5fa9b8','madera'),.03); caja((-.76,-.06,.72),(1.1,.04,.95),mat('#4f98a8','madera'),.04); caja((-.76,-.07,2.42),(1.1,.05,.92),'#fffdf6',.03)
            caja((-.40,-.08,2.1),(.52,.04,.72),'#fff',.02); [texto(t,(-.40,-.12,2.32-i*.17),.15-i*.03,'#22303a',.006,.001) for i,t in enumerate(('E','F P','T O Z','L P E D'))]
    caja((X(1228),d+.62,Z(449)+1.6),(1.7,.02,3.3),mat('#cfe6ea','pared'),.01) if False else 0
    with tag('planta'), piso(1362,d-.6):
        torno([(0,0),(.30,0),(.40,.62),(.43,.64),(.43,.72),(.36,.72),(0,.66)],(0,0,0),mat('#c1603a'),seg=30)
        for i in range(17):
            a=i*2.4; h=rnd.uniform(1.0,1.75); r=rnd.uniform(.18,.5); pr=[]; 
            P=suavel([(0,0,.66),(r*.35*math.cos(a),r*.35*math.sin(a),.66+h*.55),(r*math.cos(a),r*math.sin(a),.66+h*(.95-.25*r))],6); V=[];n=len(P)
            for k,p in enumerate(P): w=.085*math.sin(math.pi*min(1,.12+k/(n-1)*.88))**.8; V+=[(p[0]-w*math.sin(a),p[1]+w*math.cos(a),p[2]),(p[0],p[1],p[2]-.02),(p[0]+w*math.sin(a),p[1]-w*math.cos(a),p[2])]
            malla(np.array(V),rejilla(3,n,False),mat(('#3f8a3c','#57a34a','#2f7434')[i%3],'brillo',rough=.35)).modifiers.new('g','SOLIDIFY').thickness=.018
    # extintor, camilla de atrezzo
    with sit(486,322,d): torno([(0,0),(.13,0),(.14,.05),(.14,.5),(.07,.6),(.05,.66),(0,.66)],(0,-.2,-.3),mat('#d9352a','brillo'),seg=22); tubo([(.03,-.2,.36),(.18,-.22,.33),(.20,-.24,.05)],.022,'#1a1418'); caja((0,-.34,.0),(.16,.02,.18),'#fff',.01)
    with sit(1000,258,d): pass
    for gx in(250,700,1150):
        p=en_prof(gx/100,7.0,1.7); caja(p,(2.6,.6,.10),mat('#ffffff','luz',esc=1.3),.03); luz((p[0],p[1],p[2]-.12),(p[0],p[1],0),2.4,95,'#f0faff',ty=.6)
    luz((7,-5,8.6),(7,2.4,1),9,430,'#fbfdff',ty=3); luz((-2,-6,6),(6,3,1),3,230,'#ffeccc')
PIELC='#f0ab82'
if __name__=='__main__':
    import sys; escena(); saca('ambu',70,10,('t13','abierta'),exp=.25) if sys.argv[1]=='p' else saca('ambu',165,20,('t13','abierta'),exp=.25)
