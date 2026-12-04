import re,json
from playwright.sync_api import sync_playwright
import http.server, threading, functools
src=open('project/Main.dc.html',encoding='utf-8').read()
QS=json.loads(re.search(r'^const QS = (\[.*\]);$',src,re.M).group(1))
y25=[q for q in QS if q.get('exam','ENEM')=='ENEM' and q.get('year',2025)==2025]
print(len(y25))
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
def run(pg,mode,year=2025,block=None):
    pg.goto('http://127.0.0.1:8769/'); pg.locator('nav button',has_text='Questões e Simulados').click()
    pg.get_by_role('button',name=str(year),exact=True).click()
    if block: pg.get_by_role('button',name=re.compile(block)).click()
    pg.get_by_role('button',name='Todas',exact=True).click()
    pg.get_by_role('button',name=re.compile('Começar|Iniciar')).first.click()
    qs=[q for q in QS if q.get('exam','ENEM')=='ENEM' and q.get('year',2025)==year]
    qs.sort(key=lambda q:QS.index(q))
    for n,q in enumerate(qs):
        t=pg.inner_text('#app'); m=re.search(r'Q(\d+)\n',t); num=int(re.search(r'ENEM \d+, Q(\d+)',t).group(1))
        qq=next(x for x in qs if x['num']==num)
        k=qq['correct'] if mode(qq) else (qq['correct']+1)%5
        pg.locator('#app button',has_text='ABCDE'[k]+') ').first.click()
        pg.get_by_role('button',name=re.compile('Próxima questão|Ver resultado')).click()
    t=pg.inner_text('#app'); return t
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        for lab,f in [('todas certas',lambda q:True),('30 acertos coerentes',lambda q:q['num']%3!=0 or q['level']=='Difícil' and False),('acerta só difíceis',lambda q:q['level']=='Difícil'),('tudo errado',lambda q:False)]:
            t=run(pg,f); m=re.search(r'Você acertou (\d+) de (\d+)',t); r=re.search(r'entre \d+ e \d+ pontos',t)
            print(name,lab,m.group(0),'|',r.group(0) if r else None,'| aviso' , 'NÃO É A NOTA OFICIAL' in t)
            if lab=='acerta só difíceis' : pg.screenshot(path=f'work/tri-{name}.png',full_page=True)
        pg.goto('http://127.0.0.1:8769/'); pg.locator('nav button',has_text='Questões e Simulados').click()
        pg.get_by_role('button',name=re.compile('Bloco 1')).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name=re.compile('Começar|Iniciar')).first.click()
        for _ in range(10):
            pg.locator('#app button',has_text='A) ').first.click(); pg.get_by_role('button',name=re.compile('Próxima questão|Ver resultado')).click()
        print(name,'parcial tem faixa:', 'faixa estimada' in pg.inner_text('#app').lower(), errs)
