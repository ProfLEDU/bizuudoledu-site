import re
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site'); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,vp in [('pc',{'width':1280,'height':900}),('cel',{'width':360,'height':780})]:
        pg=b.new_page(viewport=vp); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('response',lambda r: r.status>=400 and errs.append(f'{r.status} {r.url}'))
        pg.goto('http://127.0.0.1:8765/')
        def over(tag):
            o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth')
            if o>0: errs.append(f'{tag} estoura {o}px')
            if '{{' in pg.inner_text('body'): errs.append(tag+' placeholder')
            pg.screenshot(path=f'work/{name}-{tag}.png',full_page=True)
        yt=pg.locator('a[href^="https://youtu.be/"], a[href*="youtube.com/playlist"]'); assert yt.count()==6 and len(set(yt.evaluate_all('a=>a.map(x=>x.href)')))==6; print(name,'videos home ok')
        over('home'); pg.locator('section button',has_text='A) ').first.click(); assert re.search('Acertou|Quase',pg.inner_text('#app')) and 'Resposta: alternativa' in pg.inner_text('#app'); t0=pg.locator('p',has_text='Qual').first.inner_text() if False else None; pg.get_by_role('button',name='Próximo desafio').click(); assert 'Resposta: alternativa' not in pg.inner_text('#app')
        for t in ['Notícias e Datas','Questões e Simulados','Jogo da Vida Adulta','Cursos','Apostilas']:
            pg.locator('nav button',has_text=t).click(); over(t.split()[0])
        pg.locator('nav button',has_text='Curiosidades').click(); assert pg.locator('article').count()==38; over('bizus')
        for k in range(38):
            a=pg.locator('article').nth(k); a.get_by_role('button',name='Ver por que funciona').click(); a=pg.locator('article').nth(k); a.get_by_role('button',name='Ver resposta').click()
        assert pg.get_by_role('button',name='Esconder resposta').count()==38 and pg.locator('article svg rect').count()==25; over('bizus-aberto')
        assert yt.count()==1 and yt.get_attribute('href')=='https://youtu.be/vkGYzToJopU'
        pg.get_by_role('button',name='Bizus rápidos').click(); assert pg.locator('article').count()==21
        pg.get_by_role('button',name='Curiosidades',exact=True).last.click(); assert pg.locator('article').count()==17; print(name,'bizus ok')
        pg.locator('nav button',has_text='Cursos').click(); assert pg.get_by_role('link',name='Ver curso na Hotmart').get_attribute('href')=='https://go.hotmart.com/E73876933P'; assert pg.get_by_role('link',name='Ver curso do ENEM na Hotmart').get_attribute('href')=='https://go.hotmart.com/M58944317H?dp=1'
        pg.locator('nav button',has_text='Jogo da Vida').click(); pg.get_by_role('link',name='Jogar agora').click(); pg.wait_for_url('**/jogo/'); over('jogo-inicio')
        pg.get_by_role('button',name='Jogar sozinho').click()
        for _ in range(5): pg.locator('#tn').click()
        pg.locator('#tn').click(); over('jogo-mapa')
        feitas=0
        for ph in range(8):
            for lv in range(3):
                pg.locator(f'.mis[data-ph="{ph}"][data-lv="{lv}"]').click()
                if pg.locator('#go5').count()==0 and pg.locator('[data-i]').count(): pg.locator('[data-i="2"]').click(); over('jogo-prof'); pg.locator('#go5').click(); pg.locator(f'.mis[data-ph="{ph}"][data-lv="{lv}"]').click()
                for k in range(2):
                    r=pg.evaluate('String(S.items[S.qi].ans).replace(".",",")'); pg.locator('#a').fill(r); pg.locator('#f button').click()
                    assert 'Correto' in pg.inner_text('#app'); over('jogo-q') ; feitas+=1; pg.locator('#next').click()
                if lv<2: pg.locator('#map').click()
            pg.locator('#ok').click(); pg.locator('#draw').click(); pg.locator('#nx').click()
        pg.locator('#fin').click(); over('jogo-fim'); print('FIM:',pg.inner_text('#app')[:300].replace(chr(10),' | ')); assert '96' in pg.inner_text('#app') and feitas==48
        pg.locator('#eback').click(); pg.go_back(); pg.wait_for_selector('.portal'); pg.locator('.portal').click(); pg.wait_for_url('**/#jogo'); print(name,'jogo',feitas,'desafios ok')
        pg.locator('nav button',has_text='Notícias').click()
        pg.get_by_role('button',name='Ver detalhes').first.click(); pg.get_by_role('button',name='Militares').click(); pg.get_by_role('button',name='EsPCEx').click()
        pg.get_by_role('button',name='JUROS COMPOSTOS').click(); over('news-aberto')
        assert '#agenda' in pg.url
        pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        gab='BEDABAABCD'+'ECAEECDCA'+'CCDCDDBDCE'+'DAEEBBBBBE'+'DDAAC'
        nums=list(range(136,146))+[146,147,148,149,150,151,152,154,155]+list(range(156,181))
        for k,L in enumerate(gab):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            assert f'ENEM 2026, Q{nums[k]}' in pg.inner_text('#app')
            over(f'26q{nums[k]}'); pg.locator('main button',has_text=f'{L}) ').first.click(); assert 'Acertou' in pg.inner_text('#app'), k
            if nums[k]==144:
                d=pg.get_by_role('button',name='Ver demonstração')
                if d.count(): d.click()
                assert yt.count()==1 and 'PLZbUGR0_FWJ' in yt.get_attribute('href')
            over(f'26r{nums[k]}')
            if k<43: pg.locator('main button',has_text='Próxima questão').click()
        pg.get_by_role('button',name='Ver resultado').click(); assert 'acertou 44 de 44' in pg.inner_text('#app'); print(name,'2026: 44/44 ok')
        pg.goto('http://127.0.0.1:8765/'); pg.reload(); pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2024',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        for k,L in enumerate('CECEBEDADC'+'AADECDBBCE'+'BDCCCACABB'+'ABBADDDCEA'+'DBBCE'):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            assert f'ENEM 2024, Q{136+k}' in pg.inner_text('#app')
            over(f'24q{136+k}'); pg.locator('main button',has_text=f'{L}) ').first.click(); assert 'Acertou' in pg.inner_text('#app'), ('2024',k)
            if k<44: pg.locator('main button',has_text='Próxima questão').click()
        pg.get_by_role('button',name='Ver resultado').click(); assert 'acertou 45 de 45' in pg.inner_text('#app'); print(name,'2024: 45/45 ok')
        pg.goto('http://127.0.0.1:8765/'); pg.reload(); pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2023',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        n23=list(range(136,177))+[178,179,180]
        for k,L in enumerate('DCECACCBDECBEEABEABDDAADDABBBCCBCCDDAEBDAEEB'):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            assert f'ENEM 2023, Q{n23[k]}' in pg.inner_text('#app'), ('2023',k)
            over(f'23q{n23[k]}'); pg.locator('main button',has_text=f'{L}) ').first.click(); assert 'Acertou' in pg.inner_text('#app'), ('2023',k)
            if k<43: pg.locator('main button',has_text='Próxima questão').click()
        pg.get_by_role('button',name='Ver resultado').click(); assert 'acertou 44 de 44' in pg.inner_text('#app'); print(name,'2023: 44/44 ok')
        pg.goto('http://127.0.0.1:8765/'); pg.reload(); pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2022',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        n22=list(range(136,175))+list(range(176,181))
        for k,L in enumerate('DBAAACEBEDAECCBECDEECBDCABECBEABDDCCDBDCBAAC'):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            assert f'ENEM 2022, Q{n22[k]}' in pg.inner_text('#app'), ('2022',k)
            over(f'22q{n22[k]}'); pg.locator('main button',has_text=f'{L}) ').first.click(); assert 'Acertou' in pg.inner_text('#app'), ('2022',k)
            if k<43: pg.locator('main button',has_text='Próxima questão').click()
        pg.get_by_role('button',name='Ver resultado').click(); assert 'acertou 44 de 44' in pg.inner_text('#app'); print(name,'2023: 44/44 ok')
        pg.goto('http://127.0.0.1:8765/'); pg.reload(); pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2021',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        n21=list(range(136,178))+[179,180]
        for k,L in enumerate('DDCABDCCAEDCEBBDBD'+'AEEBADCAECDBCCCCDDCEEBABEE'):
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
            assert f'ENEM 2021, Q{n21[k]}' in pg.inner_text('#app'), ('2021',k)
            over(f'21q{n21[k]}'); pg.locator('main button',has_text=f'{L}) ').first.click(); assert 'Acertou' in pg.inner_text('#app'), ('2021',k)
            if k<43: pg.locator('main button',has_text='Próxima questão').click()
        pg.get_by_role('button',name='Ver resultado').click(); assert 'acertou 44 de 44' in pg.inner_text('#app'); print(name,'2022: 44/44 ok')
        pg.goto('http://127.0.0.1:8765/'); pg.reload(); pg.locator('nav button',has_text='Simulados').click(); pg.get_by_role('button',name='2025',exact=True).click(); pg.get_by_role('button',name='Todas',exact=True).click(); pg.get_by_role('button',name='Começar simulado').click()
        n=0; imgs=set(); vids=[]
        while True:
            pg.wait_for_function('Array.from(document.images).every(i=>i.complete)')
            bad=pg.evaluate('Array.from(document.images).filter(i=>!i.naturalWidth).map(i=>i.src)'); errs+=bad
            imgs|=set(pg.evaluate('Array.from(document.images).map(i=>i.src)'))
            if n in (0,8): over(f'q{n}')
            pg.locator('main button',has_text='A) ').first.click(); n+=1
            demo=pg.get_by_role('button',name='Ver demonstração')
            if demo.count(): demo.click()
            if yt.count(): vids.append((re.search(r'ENEM 2025, Q(\d+)',pg.inner_text('#app'))[1],yt.get_attribute('href')[-11:])); over('q-video')
            o=pg.evaluate('document.documentElement.scrollWidth-window.innerWidth')
            if o>0: errs.append(f'q{n} estoura {o}')
            nx=pg.locator('main button',has_text='Próxima questão')
            if nx.count(): nx.click()
            else: pg.get_by_role('button',name='Ver resultado').click(); break
        txt=pg.inner_text('#app'); print(name,n,'questões',len(imgs),'imagens |',[l for l in txt.split('\n') if 'acertou' in l], 'erros:',errs[:8])
        assert sorted(vids)==[('139','IAXlK8Ladp_w'[-11:]),('146','FgEVAKxrpJw'),('152','FgEVAKxrpJw'),('157','IAXlK8Ladp_w'[-11:]),('171','vkGYzToJopU')], vids; print(name,'videos nas questoes ok')
        pg.go_back(); pg.reload(); pg.goto('http://127.0.0.1:8765/#agenda'); assert 'Notícias, datas' in pg.inner_text('#app')
        pg.close()
    b.close()
srv.shutdown()
