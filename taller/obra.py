from utils import *
from plaza import cielo,nube_,farola
def escena():
    empieza(); W=1500; cam_escena(W,14,4.3); d=prof(452); mundo('#ffdcc4',.85); X=lambda gx:en_prof(gx/100,0,d)[0]
    cielo(38,W,('#ffe6a6','#ffb877','#c98aa0')); ball(en_prof(11.0,5.0,34),2.3,mat('#fff0b0','luz',esc=1.4),seg=40,wonk=0); [nube_(*q,'#ffd2b0') for q in((300,-60,28,1.2),(760,-120,30,1.4),(1330,-90,30,1.0))]
    V=[(X(-700)+i*.5,-2.5+j*.4,-.04+.12*noise.noise(Vector((i*.22,j*.3,2)))*(1 if j>7 else .3)) for j in range(70) for i in range(80)]; malla(np.array(V),rejilla(80,70,False),mat('#dcae78','piedra'))
    pd=en_limpio(lambda:ball((0,0,0),(.06,.05,.04),mat('#8f5a30','piedra'),seg=8)); [pega(pd,(rnd.uniform(X(-60),X(1560)),rnd.uniform(-1.4,8),0),(0,0,rnd.uniform(0,360)),rnd.uniform(.4,2.0)) for _ in range(420)]
    for i in range(22):
        gx=-40+i*78+rnd.uniform(-14,14); h=rnd.uniform(1.5,3.0)
        with piso(gx,rnd.uniform(13,18),s=.86): caja((0,0,h/2),(1.8,1.4,h),mat(('#e0a088','#eab694','#d6948c','#f0c8a0')[i%4],'pared'),.05); forma([(-1.05,0),(1.05,0),(0,.62)],(0,-.05,h),mat('#b8685a'),1.7,.05); [caja((x,-.72,z),(.24,.06,.36),mat('#ffdc8a','luz',esc=.6) if rnd.random()<.4 else mat('#6b4a5a'),.02) for x in(-.42,.42) for z in np.arange(h-.55,1.0,-.85)]
    # mirador
    with tag('mirador'), piso(1155,d-.6):
        pi=mat('#cfc4b2','piedra'); caja((0,.5,.76),(5.6,2.2,1.52),pi,.05); caja((0,.45,1.60),(5.85,2.45,.18),mat('#e6dac4','piedra'),.05); [caja((-3.05-i*.0-(.32*i),.3,.76-.0-i*.15-.0),(.34,1.6,1.52-i*.30),pi,.03) for i in range(5)]
        mv=mat('#2f8f7a','brillo'); [tubo([(x,-.70,1.66),(x,-.70,2.36)],.035,mv) for x in np.linspace(-2.8,2.8,10)]; [tubo([(-2.8,-.70,z),(2.8,-.70,z)],.04 if z>2 else .02,mv,recto=True) for z in(2.38,2.02)]
        for i in range(4):
            with en((-2.1+i*1.4,.25,1.68)): mb=mat('#b06a34','madera',col2='X'); [caja((0,-.12+q*.14,.40),(1.15,.12,.06),mb,.02) for q in range(3)]; [caja((0,.24,.60+q*.17),(1.15,.05,.13),mb,.02) for q in range(2)]; [caja((x,.03,.2),(.06,.4,.38),mat('#2c3a40','brillo'),.02) for x in(-.46,.46)]
        cartel((0,-.66,.96),4.0,.62,'Mirador Municipal de Obras','#fff0cc','#b8321f',.235); caja((0,-.63,.38),(2.9,.04,.26),mat('#fffdf4'),.02); texto('14 plazas · quejas ilimitadas',(0,-.67,.38),.145,'#2a2024',.01,.002,f='g')
        for x in(-2.75,2.75): tubo([(x,-.70,2.36),(x,-.70,3.1)],.02,mv); pano(x,x+.62,2.62,3.05,-.70,mat('#d9352a' if x<0 else '#ffc52e','tela'),.05,8,18,8)
    # hormigonera
    with tag('hormigonera'), piso(178,d-.9):
        mz=mat('#f2a01c','brillo'); [tubo([(x,y,0),(x*.45,0,.95)],.045,mat('#c9352a','brillo')) for x in(-.7,.7) for y in(-.35,.35)]; aro((.62,-.4,.24),.20,.07,'#231a18',rot=(90,0,0)); aro((-.62,-.4,.24),.20,.07,'#231a18',rot=(90,0,0))
        with en((0,0,1.22),(0,-38,0)): torno([(0,-.62),(.40,-.60),(.60,-.32),(.62,.02),(.46,.46),(.34,.66),(.36,.72),(.29,.72),(.29,.62),(0,.3)],(0,0,0),mz,seg=36); [aro((0,0,z),r,.035,mat('#c97a14','brillo')) for z,r in((-.18,.62),(.0,.625))]; ball((0,0,.42),(.28,.28,.12),mat('#a8a49c','piedra'),seg=20)
        caja((.62,-.02,.80),(.34,.4,.42),mat('#3a6ea8','brillo'),.05)
    with piso(395,d-.7):
        ld=en_limpio(lambda:[caja((0,0,0),(.42,.26,.19),mat(c,'piedra'),.02) for c in('#c4532f','#d0643c','#b3482a')])
        for r in range(6):
            for i in range(6-r//2): pega([rnd.choice(ld)],(-1.1+i*.44+(r%2)*.2,rnd.uniform(-.03,.03),.10+r*.195),(0,0,rnd.uniform(-4,4)))
        [pega([ld[0]],(x,y,.10),(0,0,a)) for x,y,a in((1.5,-.4,30),(-1.5,-.5,-50),(1.1,-.7,10))]
    with piso(560,d-.4): [une([caja((x,0,.14+z),(.72,.44,.26),mat('#d8cfba','tela'),.11,rot=(0,rnd.uniform(-3,3),rnd.uniform(-8,8)),wonk=.03)],.03) for x,z in((-.4,0),(.38,0),(0,.25))]; texto('CEMENTO',(-.4,-.24,.15),.10,'#3a6ea8',.006,.001); texto('CEMENTO',(.38,-.24,.15),.10,'#3a6ea8',.006,.001)
    with piso(760,d-1.0): # carretilla y pala
        ball((0,0,.52),(.52,.34,.26),mat('#2f8f4c','brillo'),seg=26,desde=.5); torno([(0,0),(.40,.0),(.1,.18),(0,.2)],(0,0,.50),mat('#d9a866','piedra'),sy=.66); aro((.62,0,.18),.13,.06,'#231a18',rot=(90,0,0)); [tubo([(.62,s*.08,.18),(0,s*.24,.34),(-.9,s*.26,.52)],.03,mat('#c9352a','brillo')) for s in(-1,1)]; [tubo([(-.35,s*.24,.42),(-.42,s*.24,0)],.03,mat('#c9352a','brillo')) for s in(-1,1)]; tubo([(.1,.1,.6),(.35,.2,1.55)],.025,mat('#b06a34','madera'))
    for gx in(40,660,1465):
        with piso(gx,d-1.5): torno([(.21,.05),(.03,.78),(.015,.80),(0,.80)],(0,0,0),mat('#f2742b','brillo'),seg=28); caja((0,0,.03),(.56,.56,.06),mat('#e2622a','brillo'),.03); torno([(.165,.26),(.115,.46),(.10,.46),(.15,.26)],(0,0,0),mat('#fff','brillo'),seg=28)
    P=[en_prof(x/100,1.0-.12*math.sin(math.pi*((x-40)%155)/155),d-1.5) for x in range(40,665,12)]; tubo(P,.03,mat('#fff'),seg=6,recto=True)
    luz((24,14,9),(7,2,1),1,3.0,'#ffd2a0','SUN',ang=.05); luz((-4,-9,8),(6,2,1),6,560,'#ffeedd'); luz((9,-8,3),(9,3,1),5,160,'#d8c8f0')
if __name__=='__main__':
    import sys; escena(); saca('obra',70,8,()) if sys.argv[1]=='p' else saca('obra',160,20,(),exp=.3)
