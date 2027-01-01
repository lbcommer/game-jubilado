import sys,json
from playwright.sync_api import sync_playwright
from pathlib import Path
JS="""async ([runs,N,ini])=>{
 const mm=q=>Math.floor(Math.random()*q); let accion='';
 window.setTimeout=f=>{queueMicrotask(f);return 0}; window.di=async()=>{}; window.elige=async o=>mm(o.length); window.enfoca=async()=>{}; window.suena=()=>{}; window.aviso=()=>{}; window.guarda=()=>{}; window.pintaInv=()=>{}; window.pintaHud=()=>{}; window.final=async()=>{};
 window.camina=async x=>{E.x=x;return true}; window.minijuego=async n=>n==='duelo'?(E.frases.length>=5&&Math.random()<.5?0:null):n==='cola'?mm(3):Math.random()<.5;
 window.cambia=async a=>{E.escena=a;if(ESCENA[a].alEntrar)await ESCENA[a].alEntrar()};
 const malos={};let fin=0,pasos=0,err={};
 for(let r=0;r<runs;r++){ Object.assign(E,nuevo(),ini?JSON.parse(ini):{}); E.modo='juego'; GENTE.rem.cosido=0; let k=0;
  for(;k<N&&!E.f.fin;k++){ const ps=ESCENA[E.escena].puntos,z=Math.random();
   try{ if(z<.05&&E.inv.includes('pan')) await muerde();
    else if(z<.12&&E.f.lona){const d=Object.keys(PARADA)[mm(5)]; if(E.escena==='super'&&sinP()) await ESCENA.super.puntos[0].hace(d); else await cambia(d);}
    else {const p=ps[mm(ps.length)]; if(Math.random()<.45&&E.inv.length) await usar(p,E.inv[mm(E.inv.length)]); else await p.hace();}
   }catch(e){err[e.message]=(err[e.message]||0)+1} }
  pasos+=k; if(E.f.fin)fin++; else {const s=E.escena+' | '+[...E.inv].sort().join(',')+' | '+objetivo(); malos[s]=(malos[s]||0)+1} if(r%10==0) await new Promise(q=>{const c=new MessageChannel();c.port1.onmessage=q;c.port2.postMessage(0)}); }
 return {runs,fin,media:Math.round(pasos/runs),malos,err}}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto((Path(__file__).resolve().parent.parent/'index.html').as_uri()); pg.wait_for_timeout(800)
    pg.evaluate("()=>{window.sinP=()=>!E.f.pagado&&(tiene('silla')||tiene('pan'))}")
    print('desde cero',json.dumps(pg.evaluate(JS,[int(sys.argv[1]),12000,'']),ensure_ascii=False,indent=1))
    # la partida del usuario: pan cogido, aval firmado, sin baston
    u=json.dumps(dict(escena='super',x=1090,f=dict(puri=1,gorra=1,lona=1,fermin=1,hilario=1,aval=1,pan=1),inv=['monedero','aval','pan'],frases=['marzo'],logros=[],tri=16))
    print('partida bloqueada',json.dumps(pg.evaluate(JS,[int(sys.argv[1]),12000,u]),ensure_ascii=False,indent=1)); b.close()
