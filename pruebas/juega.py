import sys,time
from playwright.sync_api import sync_playwright
from pathlib import Path
JUEGO=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
W,H=int(sys.argv[1]),int(sys.argv[2]); pre=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1.5)
    err=[]; pg.on('pageerror',lambda e:(err.append(str(e)),print('ERR',e))); pg.on('console',lambda m:(err.append(m.text),print('CON',m.text)) if m.type in('error','warning') and 'GPU' not in m.text else 0)
    pg.goto(JUEGO); pg.wait_for_function("document.querySelector('#portada').classList.contains('lista')"); pg.wait_for_timeout(700); pg.screenshot(path=pre+'00-portada.png')
    n=[0]; vistos=set()
    def shot(s):
        n[0]+=1; pg.screenshot(path=f'{pre}{n[0]:02d}-{s}.png')
    def st(): return pg.evaluate("""()=>({oc:ocupado,voz:voz&&voz.q,opc:!$('opc').hidden,carta:!$('carta').hidden,ops:[...$('opc').children].map(b=>b.textContent),j:juego?(juego.estado?'cola':'otro'):null,tit:$('cartaIn').querySelector('h2')?.textContent,mira:juego?.estado?.mira,listo:$('escena')})""")
    def pump(pick=None):
        t0=time.time(); quiet=0
        while time.time()-t0<240:
            s=st()
            if s['j'] is None or not s['carta']:
                pass
            if s['carta']:
                t=s['tit']
                if t not in vistos: vistos.add(t); pg.wait_for_timeout(300); shot('carta')
                if t and t.startswith('Son 7,87'):
                    for v in [200,200,100,100,50,50,20,20,20,20,5,2]: pg.click(f'[data-v="{v}"]')
                    pg.wait_for_timeout(200); shot('justo'); pg.wait_for_timeout(1000); continue
                if t and t.startswith('Fin'): return 'fin'
                pg.click('#cy'); pg.wait_for_timeout(150); continue
            if s['j']=='cola' and not s['voz']:
                if s['mira']==0: pg.mouse.move(W/2,H/2); pg.mouse.down()
                else: pg.mouse.up()
                k='cola'+str(s['mira'])
                if k not in vistos: vistos.add(k); shot(k)
                pg.wait_for_timeout(40); continue
            if s['j']=='otro' and not s['voz']:
                pg.mouse.move(W/2,H*.55); pg.mouse.down(); pg.mouse.move(W/2+2,H*.55+105,steps=4)
                if 'pet' not in vistos: pg.wait_for_timeout(300); vistos.add('pet'); shot('petanca')
                pg.mouse.up(); pg.wait_for_timeout(700)
                if len([v for v in vistos if v.startswith('pp')])<4: vistos.add('pp'+str(time.time())); shot('petanca')
                continue
            if s['voz']:
                pg.wait_for_timeout(210); 
                k='voz-'+s['voz']+str(pg.evaluate('E.escena'))
                if k not in vistos: vistos.add(k); pg.wait_for_timeout(500); shot(k)
                pg.mouse.click(W*.3,H*.4); quiet=0; continue
            if s['opc']:
                i=0
                if pick is not None: i=pick(s['ops'])
                if 'opc' not in vistos: vistos.add('opc'); shot('opc')
                pg.click(f'#opc button:nth-child({i+1})'); continue
            if not s['oc']:
                quiet+=1
                if quiet>4: return
            pg.wait_for_timeout(60)
        raise Exception('atasco '+str(st()))
    def act(id,item=None,pick=None):
        if item: pg.click('#i-'+item); pg.wait_for_timeout(60)
        q=pg.evaluate("""id=>{const p=ESCENA[E.escena].puntos.find(p=>p.id===id);const[x,y,w,h]=zona(p);E.manual=1;E.foco=null;E.cam=tope(x+w/2-vista()/2);
          const top=600-(H-80)/sc; let best=null; for(let i=1;i<10&&!best;i++)for(let j=1;j<10&&!best;j++){const X=x+w*((i*3)%10)/10,Y=y+h*((j*3)%10)/10;const sx=(X-E.cam)*sc,sy=H-(600-Y)*sc;if(sx>5&&sx<W-5&&sy>76&&sy<H-(E.sel?70:5)&&busca(X,Y)===p)best=[sx,sy]} return best}""",id)
        if not q: print('NO ALCANZABLE',id); err.append('inalcanzable '+id); return
        pg.mouse.click(*q); pg.wait_for_timeout(50)
        for _ in range(200):
            if pg.evaluate("E.destino===null"): break
            pg.wait_for_timeout(60)
        r=pump(pick); 
        e=pg.evaluate("[E.escena,E.tri,E.inv.join(),objetivo()]"); print(id,item or '','->',e); return r
    pg.click('#bNueva'); pg.wait_for_function("E.modo==='juego'&&ocupado"); pump()
    pg.wait_for_timeout(700); shot('casa-inicio'); pg.click('#uGafas'); pg.wait_for_timeout(200); shot('gafas')
    act('puerta'); act('puri'); act('gorra'); act('visillo'); act('tele'); act('foto'); act('sofa'); act('galletas'); act('cajon'); act('nevera'); act('puerta')
    pg.click('#uGafas'); pg.wait_for_timeout(200); shot('gafas-plaza')
    for x in ['fer','van','esquelas','banco','arbol','grua','lona','estatua','paloma','cono','escaparate','cartel']: act(x)
    pg.click('#uPuri'); pump()
    act('hogar'); 
    for x in ['paraguero']+['azucar']*6+['bar','tablon','cuadro','anselmo','her','her','hil','hil','salir']: act(x)
    act('super'); 
    for x in ['fruta','fruta','fruta','pan','aceite','silla']: act(x)
    act('silla','baston'); act('pasillo'); act('salir',pick=lambda o:1); act('caja'); 
    pg.click('#i-pan'); pg.wait_for_timeout(100); shot('sel'); pg.click('#sel button:has-text("Morder")'); pump(); act('salir')
    pg.click('#uLib'); pg.wait_for_timeout(200); shot('libreta'); pg.click('#cx')
    act('paloma','costurero'); act('paloma','migas'); act('ambu')
    for x in ['rem','maquina','cartel','pantalla','revistas','silencio','planta','consulta']: act(x)
    act('rem','costurero'); act('rem','turno13'); act('consulta',pick=lambda o:2); act('salir')
    pg.click('#uBus'); pg.wait_for_timeout(200); shot('bus'); pg.click('[data-p="casa"]'); pump()
    act('puri','panmord'); act('puerta'); act('fer'); 
    if not pg.evaluate('E.f.aval'): act('fer')
    act('hogar'); act('hil'); act('hil','croquetas'); act('salir'); print(pg.evaluate("E.frases.length"))
    corr=lambda o:next((i for i,t in enumerate(o) if t==pg.evaluate("Object.values(FRASE).find(f=>f[0]===window.__u)?.[1]")),0)
    pg.evaluate("()=>{const a=di;const v=GENTE.van;setInterval(()=>{if(voz&&voz.q==='van'){const t=$('globo').childNodes[1]?.textContent;if(Object.values(FRASE).some(f=>f[0]===t))window.__u=t}},20)}")
    r=act('van',pick=corr); print('fin?',r); pg.wait_for_timeout(300); shot('fin'); pg.click('#cx'); pump(); shot('obra')
    act('mirador'); act('volver'); print(pg.evaluate("[E.tri,rango(),E.logros.length,Object.keys(LOGRO).filter(k=>!E.logros.includes(k)).join()]"))
    pg.reload(); pg.wait_for_timeout(800); shot('recarga'); pg.click('#bCont'); pg.wait_for_function("E.modo==='juego'"); pg.wait_for_timeout(900); print(pg.evaluate("[E.escena,E.tri]")); print('ERRORES',err); b.close()
