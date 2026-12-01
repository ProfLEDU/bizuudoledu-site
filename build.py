import re, os, shutil, hashlib, glob, zipfile, subprocess, json
src=open('project/Main.dc.html',encoding='utf-8').read()
body=src.split('<x-dc>')[1].split('</x-dc>')[0]
helmet=body.split('<helmet>')[1].split('</helmet>')[0]
body=body.split('</helmet>')[1]
code=re.split(r'<script type="text/x-dc"[^>]*>',src)[1].split('</script>')[0]
# imagens: confere cada asset pelo hash
shutil.rmtree('site',ignore_errors=True); os.makedirs('site/img')
assets=json.load(open('assets.json'))
local={hashlib.sha256(open(f,'rb').read()).hexdigest()[:6]:f for f in glob.glob('work/q*.png')}
for i,h in assets.items():
    f=local[h]; shutil.copy(f,'site/img/'+os.path.basename(f))
    code=code.replace('/_blob/'+i,'img/'+os.path.basename(f)); body=body.replace('/_blob/'+i,'img/'+os.path.basename(f))
assert '_blob' not in code+body
# jogo: hospedado em /jogo/ dentro do proprio site
os.makedirs('site/jogo'); shutil.copy('jogo/index.html','site/jogo/index.html')
link='href="https://claude.ai/artifact/CNFYAvC6hqzJsEuxe65H5g" target="_blank"'
assert link in body; body=body.replace(link,'href="jogo/"')
body=body.replace('target="_blank"','target="_blank" rel="noopener"')
runtime=r'''
class DCLogic { setState(p) { const t = this.state.tab; Object.assign(this.state, p); render(this.state.tab !== t); } }
'''
boot=r'''
const app = new Component();
const tpl = document.getElementById('tpl');
const root = document.getElementById('app');
const TABS = ['inicio', 'agenda', 'sim', 'jogo', 'cursos', 'apostilas'];
const get = (scope, path) => path === 'true' ? true : path === 'false' ? false : path.split('.').reduce((o, k) => (o == null ? o : o[k]), scope);
const WHOLE = /^\{\{\s*([\w.]+)\s*\}\}$/;
const fill = (s, scope) => s.replace(/\{\{\s*([\w.]+)\s*\}\}/g, (m, p) => { const v = get(scope, p); return v == null ? '' : String(v); });
function build(node, scope, parent) {
  if (node.nodeType === 3) { parent.appendChild(document.createTextNode(fill(node.nodeValue, scope))); return; }
  if (node.nodeType !== 1) return;
  const tag = node.localName;
  if (tag === 'sc-if') { const m = node.getAttribute('value').match(WHOLE); if (get(scope, m[1])) node.childNodes.forEach((c) => build(c, scope, parent)); return; }
  if (tag === 'sc-for') {
    const m = node.getAttribute('list').match(WHOLE), as = node.getAttribute('as');
    (get(scope, m[1]) || []).forEach((item) => { const inner = Object.create(scope); inner[as] = item; node.childNodes.forEach((c) => build(c, inner, parent)); });
    return;
  }
  const el = document.createElementNS(node.namespaceURI, tag);
  for (const a of node.attributes) {
    if (a.name.startsWith('hint-')) continue;
    if (a.name.startsWith('on')) { const m = a.value.match(WHOLE); const fn = m && get(scope, m[1]); if (fn) el.addEventListener(a.name.slice(2), fn); continue; }
    el.setAttribute(a.name, fill(a.value, scope));
  }
  node.childNodes.forEach((c) => build(c, scope, el));
  parent.appendChild(el);
}
function render(changedTab) {
  const list = () => Array.from(root.querySelectorAll('button, a'));
  const focus = list().indexOf(document.activeElement);
  const y = window.scrollY;
  const frag = document.createDocumentFragment();
  const vals = app.renderVals();
  tpl.content.childNodes.forEach((c) => build(c, vals, frag));
  root.replaceChildren(frag);
  if (changedTab) {
    const hash = app.state.tab === 'inicio' ? location.pathname : '#' + app.state.tab;
    if (location.hash.slice(1) !== app.state.tab) history.pushState(null, '', hash);
    window.scrollTo(0, 0);
  } else {
    window.scrollTo(0, y);
    if (focus >= 0 && list()[focus]) list()[focus].focus({ preventScroll: true });
  }
}
const fromHash = () => { const h = location.hash.slice(1); app.state.tab = TABS.includes(h) ? h : 'inicio'; };
window.addEventListener('popstate', () => { fromHash(); render(false); window.scrollTo(0, 0); });
fromHash();
render(false);
'''
favicon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230B1F3A'/%3E%3Ctext x='32' y='46' font-size='42' font-family='Arial' font-weight='bold' text-anchor='middle' fill='%23F2B705'%3EB%3C/text%3E%3C/svg%3E"
html=f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bizuu do LEDÚ | Portal da Matemática</title>
<meta name="description" content="Simulados gratuitos de Matemática com demonstrações, datas de ENEM, vestibulares e concursos e dicas do Prof. LEDÚ.">
<meta property="og:title" content="Bizuu do LEDÚ | Portal da Matemática">
<meta property="og:description" content="Entenda o porquê. Acerte na prova.">
<meta property="og:url" content="https://bizuudoledu.com/">
<link rel="icon" href="{favicon}">
{helmet}<style>
*{{box-sizing:border-box}}
@media (max-width:600px){{h1{{font-size:30px !important}}nav[aria-label="Abas do portal"] button{{flex:1 1 40%}}nav[aria-label="Abas do portal"]{{width:100%}}}}
</style>
</head>
<body>
<div id="app"></div>
<noscript><p style="padding:20px">Ative o JavaScript para usar o portal.</p></noscript>
<template id="tpl">{body}</template>
<script>{runtime}{code}{boot}</script>
</body>
</html>
'''
open('site/index.html','w',encoding='utf-8').write(html)
with zipfile.ZipFile('bizuudoledu-site.zip','w',zipfile.ZIP_DEFLATED) as z:
    for d,_,fs in os.walk('site'):
        for f in fs: p=os.path.join(d,f); z.write(p,os.path.relpath(p,'site'))
print(len(os.listdir('site/img')),'imagens',os.path.getsize('bizuudoledu-site.zip'))
