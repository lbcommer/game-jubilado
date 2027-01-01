from utils import *
from plaza import cielo,nube_,grua_,lona,farola
from gente import persona,GENTE
from objetos import paloma
def escena():
    empieza(); camara(0,20,-1.8,6.6,15,3.0); CAM['cx']=10; mundo('#a9d2ee',.7); d=2.4; W=2000
    cielo(36,W); [nube_(*q) for q in((420,-40,26,1.3),(1560,-90,28,1.5),(1000,-230,28,1.2),(60,-160,30,1.0),(1950,40,30,1.0))]
    V=[(-8+i*.5,-7.6+j*.6,-.03+.03*noise.noise(Vector((i*.5,j*.4,0)))) for j in range(20) for i in range(74)]; malla(np.array(V),rejilla(74,20,False),mat('#e2b878','piedra'))
    baldosas(-9,29,d-1.3,d+.4,.62,['#cfc4b2','#c2b6a3'],z=.10,alt=.12); caja((10,d-1.38,.05),(40,.2,.17),mat('#a89c8a','piedra'),.03)
    pd=en_limpio(lambda:ball((0,0,0),(.05,.04,.02),mat('#b98f56','piedra'),seg=8)); [pega(pd,(rnd.uniform(-1,21),rnd.uniform(-6.5,d-1.6),0),(0,0,rnd.uniform(0,360)),rnd.uniform(.5,1.9)) for _ in range(520)]
    lona(-500,2500,d,z1=2.95); grua_(800,d+5)
    for i in range(20):
        with piso(-150+i*122+rnd.uniform(-20,20),rnd.uniform(13,17),s=.8): h=rnd.uniform(3.6,5.0); caja((0,0,h/2),(1.7,1.4,h),mat(('#e8a77c','#f0c48e','#d98f70','#f3d3a4')[i%4],'pared'),.05); forma([(-1.0,0),(1.0,0),(0,.62)],(0,-.05,h),mat('#b8553a'),1.7,.05)
    # agujero en la lona
    with sit(1172,366,d-.10):
        ball((0,-.03,0),(.44,.03,.36),mat('#8fd3ea','luz',esc=.34),seg=30); ball((.02,-.05,-.20),(.38,.02,.17),mat('#d9a866'),seg=24); caja((-.12,-.07,-.02),(.10,.02,.30),mat('#f2a01c'),.01,rot=(0,20,0)); caja((.06,-.07,.06),(.28,.02,.08),mat('#f2a01c'),.01,rot=(0,28,0)); ball((.20,-.07,-.03),(.07,.02,.06),mat('#7d858c'),seg=12)
        tubo([(.46*math.cos(a)*(1+.10*math.sin(a*7)),-.07,.38*math.sin(a)*(1+.10*math.cos(a*5))) for a in np.linspace(0,2*math.pi,41)[:-1]],.045,mat('#2f8a48','tela'),recto=True,cierra=True); [forma([(-.09,0),(.09,0),(.02,.20)],(.50*math.cos(a),-.10,.42*math.sin(a)),mat('#46a35e','tela'),.02,.006,rot=(80,math.degrees(-a)+90,0)) for a in(.5,1.7,2.8,4.2,5.4)]
    with sit(420,372,d-.25,(0,-4,0)): cartel((0,0,0),2.3,.8,'OBRA','#ffc21c','#1a1418',.48)
    with sit(1580,372,d-.25,(0,4,0)): caja((0,0,0),(1.7,.05,1.1),mat('#fffdf4'),.03); texto('Fin previsto:',(0,-.035,.27),.19,'#2a2024',.01,.002,f='g'); texto('marzo',(0,-.035,-.14),.42,'#d0342c',.02,.004)
    for id,x,y,a,k in(('fer',8.36,.55,32,dict(pose='atras',semilla=2)),('her',10.66,.55,34,dict(pose='jarras',boca=.35,semilla=3)),('eus',9.5,.05,34,dict(gorra=True,semilla=1,mirada=(.5,.1)))):
        with en((x,y,0),(0,0,a),1.12 if id=='eus' else 1): persona(GENTE[id],**k)
    with en((11.5,-1.1,0),(0,0,200),1.15): paloma()
    for x in(5.2,14.6):
        with en((x,.6,0),(0,0,20)): torno([(.21,.05),(.03,.78),(.015,.80),(0,.80)],(0,0,0),mat('#f2742b','brillo'),seg=28); caja((0,0,.03),(.56,.56,.06),mat('#e2622a','brillo'),.03); torno([(.165,.26),(.115,.46),(.10,.46),(.15,.26)],(0,0,0),mat('#fff','brillo'),seg=28)
    luz((-6,-16,17),(10,2,0),1,4.2,'#ffe6bd','SUN',ang=.035); luz((20,-9,6),(10,1,1.4),6,260,'#bfe0ff'); luz((6,-7,4),(10,0,1.6),4,120,'#ffe9cc')
if __name__=='__main__':
    import sys; escena(); render('esc/portada.png',60 if sys.argv[1]=='p' else 160,8 if sys.argv[1]=='p' else 22)
