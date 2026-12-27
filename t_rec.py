# Aba "Prof. LEDÚ Recomenda": 13 cartoes, espacos reservados, links de afiliado, PC e celular.
from playwright.sync_api import sync_playwright
import http.server,threading,functools,os,re,sys
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site')
H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:%d/index.html'%srv.server_port
shots=sys.argv[1] if len(sys.argv)>1 else None
src=open('site/index.html',encoding='utf-8').read()
recs=src.split('const RECS = [')[1].split('\n];')[0]
links=re.findall(r"link: '([^']*)'",recs); pend=recs.count('pending: true'); filled=sum(bool(x) for x in links)
assert len(links)==13,len(links)
chrome=next((c for c in ('/usr/bin/google-chrome','/opt/pw-browsers/chromium') if os.path.exists(c)),None)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=chrome,args=['--no-sandbox'])
    for w in (1280,768,360):
        pg=b.new_page(viewport={'width':w,'height':800},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(U); pg.wait_for_timeout(800)
        if shots: pg.screenshot(path=f'{shots}/inicio_{w}.png')
        assert pg.locator('nav button').count()==9
        for t in pg.locator('nav button').all(): assert t.evaluate('e=>e.scrollWidth<=e.clientWidth&&e.scrollHeight<=e.clientHeight'),t.inner_text()
        pg.get_by_text('Ver recomendações').click(); pg.wait_for_timeout(200)
        assert pg.url.endswith('#recomenda') and pg.locator('h1').inner_text()=='O que o Prof. LEDÚ recomenda'
        assert pg.locator('article').count()==13
        assert pg.get_by_text('Modelo em breve').count()==pend
        assert pg.get_by_text('Link em breve').count()==13-pend-filled
        ls=pg.locator('article a').all(); assert len(ls)==filled
        for l in ls: assert l.get_attribute('href').startswith('https://') and 'sponsored' in l.get_attribute('rel')
        assert '{{' not in pg.locator('main').inner_text()
        assert pg.evaluate('document.documentElement.scrollWidth')<=w
        if shots: pg.screenshot(path=f'{shots}/recomenda_{w}.png',full_page=True)
        pg.reload(); pg.wait_for_timeout(400); assert pg.locator('article').count()==13
        for t in range(9):
            pg.locator('nav button').nth(t).click(); pg.wait_for_timeout(60); assert pg.evaluate('document.documentElement.scrollWidth')<=w,t
        assert not errs,errs
        print(w,'ok; com link:',filled,'reservados:',pend)
    b.close()
