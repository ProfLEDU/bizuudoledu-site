import re
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8768),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
def xp(pg): return int(re.search(r'(\d+) XP\n',pg.inner_text('header')+'\n').group(1))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        ctx=b.new_context(viewport=vp); pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8768/'); h=pg.inner_text('header'); assert 'Calouro' in h and '0 XP' in h and 'Sequência: 0 dias' in h and 'Faltam 100 XP' in h,h
        # desafio do dia: acerta -> +25 e sequencia 1
        pg.locator('section button',has_text='A) ').first.click(); L=re.search(r'Resposta: alternativa ([A-E])',pg.inner_text('#app')).group(1)
        pg.reload(); pg.goto('http://127.0.0.1:8768/')
        pg.locator('section button',has_text=f'{L}) ').first.click(); t=pg.inner_text('#app'); print(name,'desafio',re.search(r'Sequência do desafio[^\n]*',t).group(0),'|',re.search(r'(\+25 XP\.|Sem XP[^\n]*)',t).group(0)); 
        x=xp(pg); assert x in (25,),x; assert 'Sequência: 1 dia' in pg.inner_text('header')
        # repetir o mesmo desafio no mesmo dia nao pontua de novo
        pg.reload(); pg.locator('section button',has_text=f'{L}) ').first.click(); assert xp(pg)==25 and 'Sem XP novo' in pg.inner_text('#app')
        # persistencia
        pg.reload(); assert xp(pg)==25
        # simulado: 5 acertos 2022 (DBAAA)
        pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2022',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        for k,Lt in enumerate('DBAAA'):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            pg.locator('main button',has_text=f'{Lt}) ').first.click(); assert re.search(r'\+\d+ XP por esta questão',pg.inner_text('#app'))
            pg.locator('main button',has_text='Próxima questão').click()
        x2=xp(pg); assert x2>=25+50 and (x2-25)%10==0,x2
        # refazer as mesmas questoes: sem XP novo
        pg.get_by_role('button',name='Trocar opções').click(); pg.get_by_role('button',name='Começar simulado').click()
        for k,Lt in enumerate('DBAAA'):
            pg.locator('main button',has_text=f'{Lt}) ').first.click(); assert 'Sem XP novo' in pg.inner_text('#app')
            pg.locator('main button',has_text='Próxima questão').click()
        assert xp(pg)==x2
        o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth'); assert o<=0,o
        pg.locator('nav button',has_text='Início').click(); pg.screenshot(path=f'work/xp-{name}.png')
        print(name,'ok',x2,errs); assert not errs
