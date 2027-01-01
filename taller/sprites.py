import os,sys,time; from gente import *
os.makedirs('sprites',exist_ok=True)
def npc(n,id,g='gesto2',**k): return [(f'{n}-i0',id,k),(f'{n}-i1',id,dict(k,resp=1,cabeceo=2)),(f'{n}-b',id,dict(k,parpado=1)),(f'{n}-t0',id,dict(k,boca=.45)),(f'{n}-t1',id,dict(k,boca=1,gesto=g,cabeceo=-4)),(f'{n}-t2',id,dict(k,boca=.2,gesto=g,resp=1))]
Q=[]
Q+=npc('eusG','eus','gesto',gorra=True)+[(f'eusG-w{i}','eus',dict(gorra=True,paso=i*math.pi/4+.2,resp=0)) for i in range(8)]
Q+=npc('puri','puri','gesto')+npc('ferS','fer',sienta=True)+npc('van','van','gesto')+npc('hil','hil','gesto')+npc('herS','her',sienta=True)
Q+=npc('eusN','eus','gesto')+[(f'eusN-w{i}','eus',dict(paso=i*math.pi/4+.2)) for i in range(8)]
Q+=npc('remS','rem','gesto',sienta=True)+npc('yol','yol')+npc('doc','doc','gesto')+npc('ferP','fer',pose='atras')+npc('herP','her',pose='jarras')
Q+=[x for x in npc('ansS','ans',sienta=True,parpado=1) if x[0][-2:] in('i0','i1','t0')]
Q+=[('eusS-i0','eus',dict(gorra=True,sienta=True,pose='mesa')),('eusS-t0','eus',dict(gorra=True,sienta=True,pose='mesa',boca=.5)),('eusS-t1','eus',dict(gorra=True,sienta=True,pose='mesa',boca=1,cabeceo=-6))]
Q+=[x for x in npc('remP','rem','gesto',pose='jarras') if x[0][-2:] in('i0','i1','t1')]+[x for x in npc('cl1','cl1') if x[0][-2:] in('i0','i1')]+[x for x in npc('cl2','cl2') if x[0][-2:] in('i0','i1','t0','t1')]
Q+=[(a.replace('remS','remC'),b,dict(k,cos=1)) for a,b,k in npc('remS','rem','gesto',sienta=True)]
Q=[(a,b,dict(k)) for a,b,k in Q]
for n,id,k in Q:
    f=f'sprites/{n}.png'
    if os.path.exists(f): continue
    GENTE['rem']['cosido']=k.pop('cos',0); t=time.time(); cuadro(id,f,190,30,**k); print(n,round(time.time()-t,1),flush=True)
print('FIN',len(Q),flush=True)
