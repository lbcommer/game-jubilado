import json
from playwright.sync_api import sync_playwright
from pathlib import Path
JUEGO=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
u=json.dumps(dict(escena='super',x=1090,f=dict(puri=1,gorra=1,lona=1,fermin=1,hilario=1,aval=1,pan=1),inv=['monedero','aval','pan'],frases=['marzo'],logros=[],tri=16))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':393,'height':705},device_scale_factor=2); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto(JUEGO); pg.evaluate("u=>localStorage.setItem('los-de-la-valla-1',u)",u); pg.reload(); pg.wait_for_timeout(1500); pg.click('#bCont'); pg.wait_for_function("E.modo==='juego'"); pg.wait_for_timeout(1200); pg.screenshot(path='l1.png')
    def avanza(n=40):
        for _ in range(n):
            if pg.evaluate("!$('opc').hidden || (!ocupado && !voz)"): return
            pg.wait_for_timeout(220); pg.evaluate('!!voz') and pg.mouse.click(120,300)
    pg.evaluate("E.manual=1;E.cam=0"); pg.wait_for_timeout(100); q=pg.evaluate("()=>{const[x,y,w,h]=ESCENA.super.puntos[0].z;return[(x+w*.5-E.cam)*sc,H-(600-y-h*.5)*sc]}"); pg.mouse.click(*q); pg.wait_for_function("ocupado"); avanza(); pg.wait_for_timeout(200); pg.screenshot(path='l2.png'); pg.click('#opc button:nth-child(1)'); avanza(); pg.wait_for_function("E.escena==='plaza'&&!ocupado"); pg.wait_for_timeout(700); pg.screenshot(path='l3.png'); print(pg.evaluate("[E.escena,E.inv.join(),E.f.pan,objetivo()]"))
    pg.click('#uBus'); pg.click('[data-p=super]'); pg.wait_for_function("E.escena==='super'&&!ocupado"); pg.evaluate("E.manual=1;E.cam=420"); pg.wait_for_timeout(500); pg.screenshot(path='l4.png'); print('errores',er); b.close()
from PIL import Image
o=Image.new('RGB',(4*590,1058))
for i in range(4): o.paste(Image.open(f'l{i+1}.png').resize((590,1058)),(i*590,0))
o.save('l.png')
