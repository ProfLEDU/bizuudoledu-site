import re,random
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8771),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
def solve(t):
    m=re.search(r'(\d+) × (\d+)',t)
    if m: return int(m[1])*int(m[2])
    m=re.search(r'(\d+) \+ (\d+)',t)
    if m: return int(m[1])+int(m[2])
    m=re.search(r'dobro de (\d+)',t)
    if m: return 2*int(m[1])
    m=re.search(r'(\d+)² ',t)
    if m: return int(m[1])**2
    m=re.search(r'(\d+)/(\d+) de (\d+)',t)
    if m: return int(m[3])//int(m[2])*int(m[1])
    m=re.search(r'(\d+)% de (\d+)',t)
    if m: return int(m[2])*int(m[1])//100
    raise Exception(t)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('http://127.0.0.1:8771/'); pg.locator('nav button',has_text='Jogo da Velha').click()
        o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth'); print(name,'overflow',o)
        pg.screenshot(path=f'work/velha-{name}-setup.png',full_page=True)
        def play(mode,side,lvl,answer_ok=True):
            pg.get_by_role('button',name=re.compile('Trocar opções')).click() if pg.get_by_role('button',name=re.compile('Trocar opções')).count() else 0
            pg.get_by_role('button',name=re.compile('Matemático' if mode=='m' else 'Clássico')).click()
            pg.get_by_role('button',name='Jogar com '+side).click(); pg.get_by_role('button',name=lvl,exact=True).click()
            pg.get_by_role('button',name='Começar partida').click()
            for _ in range(30):
                if pg.get_by_role('button',name='Jogar de novo').count(): break
                cells=pg.locator('button[aria-label$="vazia"]')
                if cells.count()==0: break
                cells.nth(random.randrange(cells.count())).click()
                if mode=='m':
                    q=pg.locator('strong').filter(has_text=re.compile(r'=|Quanto|dobro|²|%')).first.inner_text()
                    a=solve(q)
                    opts=pg.locator('div[style*="grid-template-columns: repeat(2"] button')
                    texts=opts.all_inner_texts(); assert str(a) in texts,(q,texts)
                    if answer_ok: opts.nth(texts.index(str(a))).click()
                    else: opts.nth(texts.index(str(a))^1 if len(texts)>1 and texts.index(str(a))^1<4 else 0).click()
            return pg.locator('[role=status]').first.inner_text()
        print(name,'clássico X fácil:',play('c','X','Fácil'))
        print(name,'matemático O médio:',play('m','O','Médio'))
        print(name,'errando:',play('m','X','Fácil',False))
        res=[play('c',random.choice('XO'),'Difícil') for _ in range(12)]
        print(name,'difícil: vitórias do aluno =',sum('venceu!' in r and 'Bizuu' not in r for r in res), res[:3])
        pg.screenshot(path=f'work/velha-{name}-jogo.png',full_page=True)
        pg.reload(); pg.locator('nav button',has_text='Jogo da Velha').click(); print(name,'placar após reload:',pg.locator('main div[style*="font-size: 26px"]').all_inner_texts(), errs)
