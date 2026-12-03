import re
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8767),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8767/')
        q1=pg.locator('section p').filter(has_text='?').first.inner_text(); assert 'DESAFIO DO DIA' in pg.inner_text('#app')
        pg.reload(); assert pg.locator('section p').filter(has_text='?').first.inner_text()==q1
        seen=set(); 
        for k in range(120):
            q=pg.locator('section p').filter(has_text='?').first.inner_text(); seen.add(q)
            pg.locator('section button',has_text='A) ').first.click()
            t=pg.inner_text('#app'); L=re.search(r'Resposta: alternativa ([A-E])',t).group(1)
            corr=pg.locator('section button',has_text=f'{L}) ').first.inner_text(); assert '(correta)' in corr,(q,L,corr)
            assert '{{' not in t
            if k==0:
                o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth'); assert o<=0,o; pg.screenshot(path=f'work/ch-{name}.png')
            pg.get_by_role('button',name='Próximo desafio').click()
        print(name,len(seen),'desafios vistos',errs); assert len(seen)>=24 and not errs
