from utils import *
C8=['#d9352a','#2a63bf','#f0b52a','#3f8f4c','#ef7fa4','#1f9d94','#7b4a9c','#f2742b']
def estante(w,h,p,nz,col='#c3ccd4'):
    m=mat(col,'metal'); [caja((s*(w/2-.03),0,h/2),(.06,p,h),m,.015) for s in(-1,1)]; caja((0,p/2-.02,h/2),(w,.03,h),mat('#dfe5ea','brillo'),.01)
    for i in range(nz+1): caja((0,0,.08+i*(h-.12)/nz),(w,p,.06),m,.015); caja((0,-p/2-.01,.08+i*(h-.12)/nz),(w,.03,.10),mat('#e2412e','brillo'),.01)
def fruta(tipo,p,r):
    if tipo=='nar': ball(p,r,mat('#f08a24','brillo',rough=.5),seg=16,wonk=.004)
    if tipo=='man': ball(p,(r,r,r*.92),mat('#d52f28','brillo'),seg=16,wonk=.008); tubo([(p[0],p[1],p[2]+r*.8),(p[0]+.01,p[1],p[2]+r*1.3)],.008,'#5a3a1e',seg=6)
    if tipo=='mel': ball(p,(r*1.7,r*1.35,r*1.3),mat('#9fc04a','barro'),seg=20,wonk=.01,rot=(0,rnd.uniform(-20,20),rnd.uniform(-40,40)))
def escena():
    empieza(); cam_escena(1500,14,4.3); d=prof(450); mundo('#eef4ff',.42)
    X=lambda gx:en_prof(gx/100,0,d)[0]
    baldosas(-3,18.2,-1.6,d+.1,.9,['#eef0ea','#d3dedb']); caja((X(750),d+.1,4.5),(24,.2,9.6),mat('#fff0c4','pared'),.01,wonk=0)
    caja((X(750),d-.03,.55),(24,.1,.35),mat('#e2412e','brillo'),.02); caja((X(750),d-.03,6.55),(24,.1,.5),mat('#e2412e','brillo'),.02); caja((X(750),d-.05,6.22),(24,.1,.14),mat('#ffc52e','brillo'),.02)
    puerta(d,'#d6dce0','#e6ebee')
    # fruta
    with tag('fruta'), piso(322,d-1.0):
        md=mat('#a5613a','madera',col2='X'); caja((0,.1,.42),(2.75,1.1,.84),md,.04); [caja((0,-.47,z),(2.78,.05,.2),mat('#c98a52','madera',col2='X'),.02) for z in(.15,.42,.69)]
        for i,t in enumerate(('nar','mel','man')):
            with en((-.92+i*.92,-.02,1.0),(24,0,0)):
                caja((0,0,0),(.86,.86,.06),md,.02); [caja((s*.42,0,.12),(.05,.9,.26),md,.015) for s in(-1,1)]; [caja((0,s*.42,.12),(.86,.05,.26),md,.015) for s in(-1,1)]
                n=5 if t!='mel' else 3
                for a in range(n):
                    for b in range(n): fruta(t,(-.32+a*.64/(n-1)+rnd.uniform(-.015,.015),-.32+b*.64/(n-1),.17+rnd.uniform(0,.04)),.092)
                for a in range(n-1):
                    for b in range(n-1): fruta(t,(-.24+a*.48/max(1,n-2) if n>3 else -.15+a*.3,-.22+b*.48/max(1,n-2) if n>3 else -.12+b*.3,.32),.092)
            with en((-.92+i*.92,-.56,.74),(-8,rnd.uniform(-4,4),0)): caja((0,0,0),(.52,.03,.30),'#fffdf4',.015); texto(('1,99','2,49','3,15')[i],(0,-.02,0),.19,'#d0342c',.015,.003)
    # pan
    with tag('pan'), piso(576,d-.5):
        md=mat('#7f4a28','madera'); caja((0,.32,1.45),(1.95,.06,2.9),mat('#5c3218','madera'),.02); [caja((s*.97,0,1.45),(.10,.75,2.9),md,.03) for s in(-1,1)]; [caja((0,0,z),(1.95,.75,.09),mat('#8f5630','madera',col2='X'),.02) for z in(.06,.98,1.9,2.86)]; caja((0,-.38,2.82),(2.05,.08,.24),md,.03); texto('del horno (de ayer)',(0,-.43,2.82),.135,'#ffe9b0',.015,.003,f='g')
        def barra(x,z,r,c):
            with en((x,-.02,z),(0,r,0)):
                ob=tubo([(0,0,0),(0,0,.36),(0,0,.74)],[.055,.092,.05],mat(c),seg=16,k=8,wonk=.012); [tubo([(-.05,-.075,z2-.04),(0,-.095,z2),(.05,-.075,z2+.05)],[.010,.02,.010],mat('#f7dfa6'),seg=8) for z2 in(.18,.34,.50,.63)]
        for i in range(8):
            if i==4:
                with var('pan'): barra(-.80+i*.225,1.02,5,'#d99a45')
            else: barra(-.80+i*.225,1.02,rnd.uniform(-6,8),rnd.choice(('#d99a45','#c98636','#dfa552')))
        for i in range(5): ball((-.72+i*.36,-.04,2.10),(.17,.20,.13),mat(('#c98636','#dfa552','#b87430')[i%3]),seg=20); [tubo([(-.72+i*.36-.09,-.18+q*.02,2.17+q*.012),(-.72+i*.36+.09,-.16+q*.02,2.18+q*.012)],.010,mat('#f7dfa6'),seg=6) for q in(-1,1)]
        for x in(-.5,.42): torno([(0,0),(.30,0),(.36,.28),(.33,.28),(.27,.03),(0,.03)],(x,-.02,.10),mat('#c99b5c','tweed'),seg=26); [ball((x+.16*math.cos(a),-.02+.16*math.sin(a),.36),(.12,.12,.09),mat('#dfa552'),seg=14) for a in(0,1.5,3,4.5)]
    # aceite en vitrina de lujo
    with tag('aceite'), piso(822,d-.5):
        mo=mat('#d9a52a','metal'); caja((0,.30,1.45),(2.25,.06,2.9),mat('#5a1f2c','tela'),.02); [caja((s*1.12,0,1.45),(.10,.72,2.9),mo,.03) for s in(-1,1)]; [caja((0,0,z),(2.25,.72,.09),mo,.02) for z in(.06,1.42,2.86)]
        for z in(.10,1.46):
            for i in range(6): botella((-.86+i*.345,-.02,z),'#b9a41e',1.02,.125,etq='#fff7e0',tapon='#2f5a2a'); ball((-.86+i*.345,-.155,z+.33),(.035,.012,.05),'#5b7a2a',seg=10)
        P=[(-1.1+.22*i,-.52,1.02-.16*math.sin(math.pi*(i%5)/5)) for i in range(11)]; tubo(P,.03,mat('#b8203a','tela')); [(tubo([(x,-.52,0),(x,-.52,1.05)],.03,mo),ball((x,-.52,1.1),.06,mo,seg=14)) for x in(-1.1,0,1.1)]
        with en((0,-.42,1.42),(0,-3,0)): caja((0,0,0),(1.10,.05,.40),mat('#ffc52e'),.03); texto('9,95 €',(0,-.035,0),.25,'#d0342c',.02,.004)
    # pasillo
    with piso(1097,d-.5):
        with tag('pasillo'):
            estante(2.75,2.75,.78,3)
            paquete((-.98,0,.12),.62,.52,.5,'#fff6e2','SOLDADOR','#d0342c',.085); paquete((-.30,0,.12),.5,.62,.5,'#c98a52'); torno([(0,0),(.28,0),(.30,.05),(.24,.5),(.12,.62),(0,.62)],(.35,0,.12),mat('#3f8f4c','brillo'),seg=24); paquete((.98,0,.12),.55,.5,.45,'#2a63bf','YOGA',t=.14)
            for i in range(4): 
                with en((-1.1+i*.34,-.05,1.0)): torno([(0,0),(.11,0),(.12,.14),(.09,.24),(0,.26)],(0,0,0),['#2a63bf','#d9352a','#3f8f4c'][i%3],seg=16); ball((0,0,.31),.085,'#efb48c',seg=14); ball((0,-.06,.23),(.075,.05,.11),'#fff',seg=12); ball((0,-.09,.32),.025,'#e88a74',seg=8); torno([(.10,0),(.07,.10),(.02,.24),(0,.26)],(0,.01,.36),'#d9352a',seg=16)
            with en((.62,-.03,1.0)): torno([(0,0),(.17,0),(.165,.03),(.03,.42),(0,.42)],(0,0,0),mat('#f2742b','brillo'),seg=24); aro((0,0,.20),.105,.03,'#fff',seg=20)
            paquete((1.04,0,1.0),.48,.55,.45,'#ffc52e','¿?','#2a2024',.3)
            paquete((-1.02,0,1.88),.50,.62,.45,'#d9352a','TALADRO',t=.075); 
            with en((-.36,-.12,2.16),(78,0,0)): aro((0,0,0),.19,.085,mat('#6fc4dc','brillo'),seg=30); [ball((.19*math.cos(a),.19*math.sin(a),.03),(.06,.09,.07),'#fff',seg=10) for a in(0.4,2.5,4.6)]
            paquete((.52,0,1.88),1.0,.50,.45,'#7b4a9c','BUZO (XL)',t=.14); botella((1.2,0,1.88),'#2f7fb8',.55,.1)
        with tag('silla'), en((-.12,0,2.80),(0,0,8)):
            with var('silla'):
                ma=mat('#d3dade','metal')
                for y in(-.26,.26):
                    tubo([(-.42,y,.02),(.30,y,.66)],.028,ma); tubo([(.40,y,.02),(-.30,y,.56),(-.46,y,1.10)],.028,ma)
                tubo([(-.46,-.26,1.10),(-.46,.26,1.10)],.028,ma)
                for i in range(6): y=-.23+i*.092; caja((0,y,.60),(.66,.088,.035),mat('#2a7fc4','tela') if i%2 else '#fff',.015,rot=(0,3,0)); caja((-.41,y,.88),(.035,.088,.46),mat('#2a7fc4','tela') if i%2 else '#fff',.015,rot=(0,-17,0))
                with en((.62,-.3,.42),(0,5,-8)): caja((0,0,0),(.72,.04,.34),mat('#ffc52e'),.03); texto('6,92 €',(0,-.03,0),.18,'#d0342c',.02,.003)
    # carteles colgantes
    for gx,t,c,k,w,s in((322,'Fruta (sin manosear)','#3f8f4c','#fff',2.6,.20),(576,'Pan','#a5613a','#fff3d0',1.5,.26),(822,'Artículos de lujo','#2a2024','#ffc52e',2.4,.22),(1097,'Pasillo de los caprichos','#2a63bf','#fff',3.0,.20),(1365,'Caja 1 de 9','#d9352a','#fff',1.9,.24)):
        with sit(gx,42,d-1.3,(0,rnd.uniform(-1.2,1.2),0)): cartel((0,0,0),w,.52,t,c,k,s); [tubo([(x*w*.4,0,.26),(x*w*.4,0,2.4)],.01,'#555',seg=6) for x in(-1,1)]
    # caja
    with capa(), piso(1355,.0):
        caja((.02,0,.66),(2.75,.98,1.32),mat('#dbe1e6','brillo'),.06); caja((.02,-.50,.62),(2.76,.04,.30),mat('#e2412e','brillo'),.02); caja((0,-.02,1.37),(2.95,1.12,.12),mat('#8a9298','metal'),.05); caja((-.42,-.05,1.44),(1.85,.80,.05),mat('#2a2a30','tela'),.02); [caja((-1.3+i*.11,-.05,1.467),(.015,.80,.008),'#4a4a52',.002) for i in range(17)]
        with en((1.02,.05,1.43),(0,0,14)): caja((0,0,.12),(.62,.50,.24),mat('#4a5560','brillo'),.05); caja((0,.10,.46),(.50,.10,.42),mat('#4a5560','brillo'),.05); 
        with en((1.02,.0,1.93),(0,0,-10)): caja((0,0,0),(.52,.07,.26),mat('#2c343c','brillo'),.04); texto('7,87',(0,-.04,0),.17,mat('#8dffb0','luz',esc=.9),.008,.001)
        tubo([(.62,.1,1.4),(.62,.1,1.9)],.025,mat('#c9d0d6','metal')); [paquete((x,-.05,1.47),w,h,.3,c) for x,w,h,c in((-1.1,.22,.34,'#f0b52a'),(-.82,.26,.22,'#3f8f4c'))]; torno([(0,0),(.09,0),(.09,.3),(0,.31)],(-.5,-.05,1.47),mat('#d9352a','brillo'),seg=20)
        caja((-1.0,-.56,1.0),(.5,.04,.36),'#fff',.02); texto('Rápida\n(ja)',(-1.0,-.59,1.0),.11,'#2a2024',.01,.002,f='g')
    with piso(1450,d-.6): estante(1.2,2.3,.5,4); [paquete((-.42+i*.2,-.05,.12+j*.545),.17,rnd.uniform(.25,.4),.3,C8[(i*3+j)%8]) for i in range(5) for j in range(4)]
    for gx in(220,620,1020,1400):
        p=en_prof(gx/100,7.05,1.6); caja(p,(2.3,.34,.10),mat('#ffffff','luz',esc=1.6),.03); luz((p[0],p[1],p[2]-.12),(p[0],p[1],0),2.2,75,'#f4f8ff',ty=.35)
    luz((7.5,-5,8.6),(7.5,2.4,1),9,480,'#fffaf0',ty=3); luz((-2,-6,6),(6,3,1),3,200,'#ffe9c8')
if __name__=='__main__':
    import sys; escena(); saca('super',70,10,()) if sys.argv[1]=='p' else saca('super',165,20,('pan','silla'),exp=.35)
