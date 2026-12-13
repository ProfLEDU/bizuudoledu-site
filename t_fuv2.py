# Testa os simulados Fuvest 2027, 2024 e 2023 (PC e celular): responde certo em todas e confere acertos, figuras e erros.
import re, json
from playwright.sync_api import sync_playwright
import http.server, threading, functools
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory='site'); H.log_message = lambda *a: None
http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8767), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
Q = json.load(open('fuv_q2.json', encoding='utf-8'))
ANS = {(x['year'], x['num']): 'ABCDE'[x['correct']] for x in Q}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, vp in [('pc', {'width': 1280, 'height': 900}), ('cel', {'width': 360, 'height': 780})]:
        pg = b.new_page(viewport=vp); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: r.status >= 400 and errs.append(f'{r.status} {r.url}'))
        pg.goto('http://127.0.0.1:8767/'); pg.locator('nav button', has_text='Questões e Simulados').click()
        pg.get_by_role('button', name='Fuvest', exact=True).click()
        t = pg.inner_text('#app'); assert 'Fuvest 2027' in t and 'anulada' in t, t[:400]
        for year in (2027, 2024, 2023):
            pg.get_by_role('button', name=str(year), exact=True).click()
            t = pg.inner_text('#app'); assert f'Fuvest {year}' in t
            assert ('Prova V1' if year == 2027 else 'Prova V.') in t, t[:600]
            pg.get_by_role('button', name='Todas', exact=True).click()
            info = re.search(r'Seu simulado terá[^.]*\.', pg.inner_text('#app')).group(0)
            pg.get_by_role('button', name=re.compile('Começar|Iniciar')).first.click()
            n = 0; seen = []
            while True:
                t = pg.inner_text('#app')
                m = re.search(rf'Fuvest {year}, Q(\d+)', t)
                if not m: break
                num = int(m.group(1)); seen.append(num); n += 1
                pg.wait_for_function("[...document.querySelectorAll('#app img')].every(i => i.complete)", timeout=10000)
                broken = pg.evaluate("[...document.querySelectorAll('#app img')].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
                assert not broken, (year, num, broken)
                if (year, num) == (2024, 60): assert pg.locator('#app img').count() >= 5
                pg.locator('#app button', has_text=ANS[(year, num)] + ') ').first.click()
                assert 'Bizu' in pg.inner_text('#app') or 'bizu' in pg.inner_text('#app').lower()
                if n in (1, 3): pg.screenshot(path=f'work/fuv2-{name}-{year}-{n}.png', full_page=True)
                pg.get_by_role('button', name=re.compile('Próxima questão|Ver resultado')).click()
            t = pg.inner_text('#app')
            exp = sorted(k[1] for k in ANS if k[0] == year)
            assert sorted(seen) == exp, (year, seen, exp)
            pg.screenshot(path=f'work/fuv2-{name}-{year}-fim.png', full_page=True)
            print(name, year, info, '| respondidas:', n, '| resultado:', re.search(r'\d+ de \d+|\d+ acertos?|\d+/\d+', t).group(0) if re.search(r'\d+ de \d+|\d+ acertos?|\d+/\d+', t) else t[:200].replace('\n', ' '))
            # volta para a configuracao
            btn = pg.get_by_role('button', name='Novo simulado', exact=True)
            btn.first.click()
            if 'Fuvest' not in pg.inner_text('#app'):
                pg.get_by_role('button', name='Fuvest', exact=True).click()
        print(name, 'erros:', errs)
