from utils import *
from super import estante,C8
def escena():
    empieza(); W=1300; cam_escena(W,14,4.3); d=prof(450); mundo('#eef4ff',.42); X=lambda gx:en_prof(gx/100,0,d)[0]
    baldosas(-3,16,-1.6,d+.1,.9,['#eef0ea','#d3dedb']); caja((X(650),d+.1,4.5),(24,.2,9.6),mat('#fff0c4','pared'),.01,wonk=0); caja((X(650),d-.03,6.55),(24,.1,.5),mat('#e2412e','brillo'),.02); caja((X(650),d-.05,6.22),(24,.1,.14),mat('#ffc52e','brillo'),.02)
    nm=['SOPA','ARROZ','GARBANZOS','CAFÉ','LEJÍA','GALLETAS','ATÚN','FIDEOS']
    for i in range(5):
        with piso(110+i*236,d-.5):
            estante(2.45,2.9,.78,4,'#c3ccd4')
            for j in range(4):
                x=-1.05; z=.12+j*.695; k=(i*4+j)
                while x<.98:
                    w=rnd.uniform(.16,.32); h=rnd.uniform(.32,.52); c=C8[(k+int(x*5))%8]
                    if (k)%3==0: torno([(0,0),(.105,0),(.11,.02),(.105,.34),(.11,.36),(0,.36)],(x+.1,-.12,z),mat(c,'brillo'),seg=18); torno([(.112,.08),(.112,.27)],(x+.1,-.12,z),'#fff6e2',seg=18); w=.20
                    elif (k)%3==1: paquete((x+w/2,-.10,z),w,h,.40,c); caja((x+w/2,-.31,z+h*.62),(w*.7,.012,h*.26),'#fff6e2',.004)
                    else: botella((x+.1,-.12,z),c,rnd.uniform(.44,.56),.09,etq='#fff6e2',tapon=C8[(k+3)%8]); w=.2
                    x+=w+.03
    for gx,t,c,w,s in((330,'Guarden la cola','#d9352a',2.7,.26),(840,'Caja rápida (ja)','#2a63bf',2.7,.26)):
        with sit(gx,76,d-1.3,(0,rnd.uniform(-1.2,1.2),0)): cartel((0,0,0),w,.56,t,c,'#fff',s); [tubo([(x*w*.4,0,.26),(x*w*.4,0,2.4)],.01,'#555',seg=6) for x in(-1,1)]
    with capa(), piso(1165,.55):
        caja((.02,0,.60),(2.3,.98,1.20),mat('#dbe1e6','brillo'),.06); caja((.02,-.50,.62),(2.31,.04,.30),mat('#e2412e','brillo'),.02); caja((0,-.02,1.25),(2.5,1.12,.12),mat('#8a9298','metal'),.05); caja((-.3,-.05,1.32),(1.5,.80,.05),mat('#2a2a30','tela'),.02)
        with en((.85,.05,1.31),(0,0,14)): caja((0,0,.12),(.62,.50,.24),mat('#4a5560','brillo'),.05); caja((0,.10,.46),(.50,.10,.42),mat('#4a5560','brillo'),.05)
    # cordon de la cola
    for gx in(250,430,610,790,970):
        with piso(gx,2.05): torno([(0,0),(.17,0),(.16,.04),(.03,.07),(.026,.95),(.05,.98),(.05,1.04),(0,1.06)],(0,0,0),mat('#e0b44a','metal'),seg=20)
    for a in(250,430,610,790): p=[en_prof(a/100+t*1.8,0,2.05)[0] for t in np.linspace(0,1,9)]; tubo([(x,2.05,.98-.30*math.sin(math.pi*i/8)) for i,x in enumerate(p)],.035,mat('#b8203a','tela'))
    for gx in(200,560,920): p=en_prof(gx/100,7.05,1.6); luz((p[0],p[1],p[2]-.12),(p[0],p[1],0),2.2,75,'#f4f8ff',ty=.35)
    luz((6.5,-5,8.6),(6.5,2.4,1),9,460,'#fffaf0',ty=3); luz((-2,-6,6),(6,3,1),3,200,'#ffe9c8')
if __name__=='__main__':
    import sys; escena(); saca('cola',70,8,()) if sys.argv[1]=='p' else saca('cola',155,18,(),exp=.35)
