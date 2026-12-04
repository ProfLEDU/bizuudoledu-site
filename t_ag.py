from playwright.sync_api import sync_playwright
import http.server,threading,functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8770),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in (1280,360):
        pg=b.new_page(viewport={'width':w,'height':800}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8770/index.html'); pg.wait_for_timeout(800)
        pg.locator('nav button',has_text='Notícias').click(); pg.wait_for_timeout(300)
        t=pg.locator('section').first.inner_text(); assert 'Plano:' in t,t
        assert pg.get_by_text('DATA OFICIAL').count()>=1
        pg.get_by_role('button',name='Fazer um simulado').click(); pg.wait_for_timeout(300)
        assert 'Simulado' in pg.inner_text('body') or 'ENEM' in pg.inner_text('body')
        pg.locator('nav button',has_text='Notícias').click()
        pg.get_by_role('button',name='Ver bizus').click(); pg.wait_for_timeout(300)
        assert pg.locator('article').count()==38
        assert not errs,errs; print(w,'ok',t[:200].replace('\n',' | '))
    b.close()
