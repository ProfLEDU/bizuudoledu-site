import re,json
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('response',lambda r: r.status>=400 and errs.append(f'{r.status} {r.url}'))
        pg.goto('http://127.0.0.1:8766/'); pg.locator('nav button',has_text='Questões e Simulados').click()
        pg.get_by_role('button',name='Fuvest',exact=True).click()
        pg.get_by_role('button',name='2026',exact=True).click()
        t=pg.inner_text('#app'); assert 'Fuvest 2026' in t and 'Prova V1' in t and '9 questões' not in t, t[:300]
        pg.get_by_role('button',name='2025',exact=True).click(); assert 'Fuvest 2025' in pg.inner_text('#app')
        pg.get_by_role('button',name='Todas',exact=True).click()
        print(name,re.search(r'Seu simulado terá[^.]*\.',pg.inner_text('#app')).group(0))
        pg.get_by_role('button',name=re.compile('Começar|Iniciar')).first.click()
        n=0
        while True:
            t=pg.inner_text('#app')
            if 'Fuvest 2025, Q' not in t: break
            n+=1
            if 'Q69' in t: assert pg.locator('#app img').count()>=5
            pg.locator('#app button',has_text='A) ').first.click()
            pg.screenshot(path=f'work/fuv-{name}-{n}.png') if n in (1,6) else 0
            pg.get_by_role('button',name=re.compile('Próxima questão|Ver resultado')).click()
        print(name,'questões 2025:',n,'| fim:', 'Relatório' in pg.inner_text('#app') or 'acertou' in pg.inner_text('#app').lower())
        print(errs)
        pg.screenshot(path=f'work/fuv-{name}-fim.png',full_page=True)
