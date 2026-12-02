from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8766/'); pg.locator('nav button',has_text='Simulados').click()
        for ex in ['Fuvest','Unicamp','Unesp','Militares']:
            pg.get_by_role('button',name=f'{ex} (em breve)').click(); t=pg.inner_text('#app'); assert 'EM BREVE' in t and 'Começar simulado' not in t,ex
        pg.screenshot(path=f'work/rel-{name}-soon.png',full_page=True)
        pg.get_by_role('button',name='Treinar com o ENEM agora').click(); assert 'Começar simulado' in pg.inner_text('#app')
        pg.get_by_role('button',name='2025',exact=True).click(); pg.get_by_role('button',name='10',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        for k in range(10):
            pg.locator('main button',has_text='A) ').first.click() if k%2==0 else pg.locator('main button',has_text='B) ').first.click()
            pg.locator('main button',has_text='Próxima questão' if k<9 else 'Ver resultado').click()
        t=pg.inner_text('#app'); assert "Aulas para revisar" in t and "Seu relatório por assunto" in t and 'Comece revisando' in t and '{{' not in t
        print(name,[l for l in t.split('\n') if ' de ' in l and '·' in l][:8]); 
        o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth'); assert o<=0,o
        pg.screenshot(path=f'work/rel-{name}.png',full_page=True)
        # 5 questoes: aviso
        pg.get_by_role('button',name='Novo simulado').click(); pg.get_by_role('button',name='5',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        for k in range(5):
            pg.locator('main button',has_text='A) ').first.click(); pg.locator('main button',has_text='Próxima questão' if k<4 else 'Ver resultado').click()
        assert 'poucas questões' in pg.inner_text('#app'); print(name,'ok',errs)
