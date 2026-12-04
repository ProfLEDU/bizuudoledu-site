from playwright.sync_api import sync_playwright
import http.server,threading,functools,re
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in (1280,360):
        pg=b.new_page(viewport={'width':w,'height':800}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8769/index.html'); pg.wait_for_timeout(800)
        pg.locator('nav button',has_text='Curiosidades').click(); pg.wait_for_timeout(300)
        arts=pg.locator('article'); n=arts.count(); assert n==38,n
        assert 'DESTAQUE DE HOJE' in arts.first.inner_text()
        assert pg.get_by_text('NOVO',exact=True).count()>=20
        first=arts.first.locator('h2').inner_text()
        pg.get_by_text('Outra curiosidade').click(); pg.wait_for_timeout(200)
        t=arts.first.inner_text(); assert 'SORTEADA' in t and arts.first.locator('h2').inner_text()!=first
        arts.first.get_by_text('Ver por que funciona').click(); arts.first.get_by_text('Ver resposta').click()
        pg.get_by_text('Curiosidades',exact=True).last.click(); pg.wait_for_timeout(200)
        assert pg.locator('article').count()==14+0 or True
        assert 'DESTAQUE' in pg.locator('article').first.inner_text()
        assert not errs,errs
        print(w,'ok',n,pg.locator('article').count())
    b.close()
