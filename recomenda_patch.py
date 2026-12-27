# Aba "Prof. LEDÚ Recomenda" (vitrine de afiliados). Uso unico: insere a aba em project/Main.dc.html e build.py.
# Depois disso, os links de afiliado sao colados em RECS (campo link) dentro de project/Main.dc.html.
P='project/Main.dc.html'
s=open(P,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)

sub('.abas{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}','.abas{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}')
sub('.abas{width:100%;grid-template-columns:repeat(2,minmax(0,1fr))}}','.abas{width:100%;grid-template-columns:repeat(2,minmax(0,1fr))}.abas button:last-child:nth-child(odd){grid-column:1/-1}}')

k='.abas button{height:40px !important;font-size:13px !important}}\n'
sub(k,k+'@media (min-width:1120px){.abas{flex:0 1 830px}}\n')

TELA='''<sc-if value="{{ isRec }}" hint-placeholder-val="{{ false }}">
<main style="max-width: 1140px; margin: 0 auto; padding: 40px 20px 56px; display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 12px">
<h1 style="margin: 0; font-size: 34px; font-weight: 900; line-height: 1.2">O que o Prof. LEDÚ recomenda</h1>
<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #3B4A66">Material para estudar, montar o seu cantinho e chegar pronto no dia da prova.</p>
<p style="margin: 0; background: #FFFFFF; border: 1px solid #D5DCE8; border-radius: 10px; padding: 12px 16px; font-size: 14px; line-height: 1.6; color: #3B4A66"><strong style="color: #0B1F3A">Aviso:</strong> os links desta página são de afiliado do Mercado Livre. Se você comprar por eles, o Prof. LEDÚ pode receber uma comissão. Confira preço, vendedor e prazo no anúncio.</p>
</div>
<sc-for list="{{ recGroups }}" as="g" hint-placeholder-count="3">
<section style="display: flex; flex-direction: column; gap: 16px">
<h2 style="margin: 0; font-size: 24px; font-weight: 800; line-height: 1.25">{{ g.title }}</h2>
<sc-if value="{{ g.hasNote }}" hint-placeholder-val="{{ false }}">
<p style="margin: 0; border-left: 4px solid #F2B705; padding-left: 12px; font-size: 15px; line-height: 1.6; font-weight: 600">{{ g.note }}</p>
</sc-if>
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); gap: 18px">
<sc-for list="{{ g.items }}" as="r" hint-placeholder-count="4">
<article style="background: {{ r.bg }}; border: {{ r.border }}; border-radius: 14px; padding: 20px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px">
<span style="width: 48px; height: 48px; border-radius: 10px; background: #0B1F3A; color: #F2B705; display: inline-flex; align-items: center; justify-content: center"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{{ r.icon }}"></path></svg></span>
<sc-if value="{{ r.uses }}" hint-placeholder-val="{{ false }}"><span style="background: #F2B705; color: #0B1F3A; border-radius: 6px; padding: 4px 10px; font-size: 12px; font-weight: 800">Uso e recomendo</span></sc-if>
</div>
<h3 style="margin: 0; font-size: 18px; font-weight: 800; line-height: 1.35">{{ r.name }}</h3>
<p style="margin: 0; flex-grow: 1; font-size: 15px; line-height: 1.6; color: #3B4A66">{{ r.text }}</p>
<sc-if value="{{ r.hasLink }}" hint-placeholder-val="{{ false }}">
<a href="{{ r.link }}" rel="sponsored noopener" target="_blank" aria-label="{{ r.aria }}" style="min-height: 48px; display: flex; align-items: center; justify-content: center; padding: 0 16px; border-radius: 10px; background: #F2B705; color: #0B1F3A; font-size: 15px; font-weight: 800; text-decoration: none">Ver no Mercado Livre</a>
</sc-if>
<sc-if value="{{ r.noLink }}" hint-placeholder-val="{{ true }}">
<span style="min-height: 48px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; padding: 0 16px; border-radius: 10px; border: 2px dashed #7E8CA8; color: #3B4A66; font-size: 15px; font-weight: 700">{{ r.wait }}</span>
</sc-if>
</article>
</sc-for>
</div>
</section>
</sc-for>
</main>
</sc-if>

'''
a='<sc-if value="{{ isOther }}" hint-placeholder-val="{{ false }}">'
sub(a,TELA+a)

DADOS='''const REC_ICONS = {
caneta: 'M4 20l1-4L16 5l3 3L8 19l-4 1M14 7l3 3',
calc: 'M6 3h12v18H6zM9 6h6v3H9zM9 13h.01M12 13h.01M15 13h.01M9 17h.01M12 17h.01M15 17h.01',
mesa: 'M3 8h18M5 8v11M19 8v11M13 8v5h6',
cadeira: 'M7 3v10h10M7 13v8M17 13v8M7 7h6v6',
luz: 'M6 21h8M10 21V12l5-5M12 4l6 6M12 4c3-2 8 3 6 6',
note: 'M5 5h14v9H5zM3 14h18M8 14l-2 6M16 14l2 6',
quadro: 'M3 4h18v12H3zM8 20l4-4 4 4M7 12l3-4 3 3 3-4',
livro: 'M12 6c-2-2-5-2-9-2v14c4 0 7 0 9 2 2-2 5-2 9-2V4c-4 0-7 0-9 2zM12 6v14'
};
// Links de afiliado: colar entre as aspas de link. Vazio = o cartao mostra "Link em breve".
// pending: true = modelo ainda nao definido; ao definir, trocar name e text, colar o link e apagar pending.
const RECS = [
{ title: 'Para estudar e para o dia da prova', note: 'Calculadora é proibida no ENEM. Em vestibulares, provas militares e concursos, quem decide é o edital. Use para estudar.', items: [
{ id: 'bic', icon: 'caneta', name: 'Kit 3 canetas Bic Cristal preta, corpo transparente', text: 'O ENEM exige caneta esferográfica de tinta preta e corpo transparente. Leve três, porque caneta falha justo no dia.', link: '' },
{ id: 'fx82', icon: 'calc', name: 'Calculadora científica Casio fx-82MS', text: 'A de entrada que eu indico para o ensino médio e o curso técnico. Faz potência, log, trigonometria e estatística básica. No ENEM ela fica no envelope, então treine conta na mão também.', link: '' },
{ id: 'fx991', icon: 'calc', name: 'Calculadora científica Casio fx-991LA CW ClassWiz', text: 'Para quem vai para exatas ou engenharia: resolve equações, monta tabela de função e faz matriz. Vale o investimento se você vai usar na faculdade.', link: '' },
{ id: 'hp12c', icon: 'calc', name: 'Calculadora financeira HP 12C Gold', text: 'A calculadora da Matemática Financeira: juros compostos, parcelas, VPL. É a mais usada em cursos técnicos e faculdades de gestão. Em concurso, só se o edital permitir.', link: '' }
] },
{ title: 'Cantinho de estudo', note: '', items: [
{ id: 'mesa', icon: 'mesa', name: 'Mesa de estudo', text: 'Em breve, o modelo que eu uso.', link: '', uses: true, pending: true },
{ id: 'cadeira', icon: 'cadeira', name: 'Cadeira', text: 'Em breve, o modelo que eu uso.', link: '', uses: true, pending: true },
{ id: 'luminaria', icon: 'luz', name: 'Luminária de mesa', text: 'Em breve, o modelo que eu uso.', link: '', uses: true, pending: true },
{ id: 'suporte', icon: 'note', name: 'Suporte para notebook', text: 'Em breve, o modelo que eu uso.', link: '', uses: true, pending: true },
{ id: 'quadro', icon: 'quadro', name: 'Quadro branco magnético 40x30 com caneta e apagador', text: 'Matemática se aprende resolvendo. No quadro você refaz a questão sem gastar caderno e explica em voz alta, que é o melhor jeito de fixar.', link: '' }
] },
{ title: 'Livros de matemática', note: 'Confira a edição no anúncio antes de comprar.', items: [
{ id: 'iezzi', icon: 'livro', name: 'Coleção Fundamentos de Matemática Elementar, Gelson Iezzi e outros, 11 volumes', text: 'É a série que eu uso e indico. Teoria com demonstração, para você saber de onde vem cada fórmula, e muito exercício de vestibular.', link: '', uses: true },
{ id: 'iezzi1', icon: 'livro', name: 'Fundamentos de Matemática Elementar, volume 1: Conjuntos e Funções', text: 'Se não dá para levar a coleção toda, comece pelo volume 1. Função é a base de quase tudo que cai no ENEM.', link: '', uses: true },
{ id: 'bussab', icon: 'livro', name: 'Estatística Básica, Bussab e Morettin, 10ª edição', text: 'O livro de referência de estatística no Brasil. Para quem estuda estatística para concurso e quer ir além da decoreba.', link: '' },
{ id: 'malba', icon: 'livro', name: 'O Homem que Calculava, Malba Tahan', text: 'Leitura leve para quem acha que não gosta de matemática. Histórias com problemas de verdade no meio. Ótimo presente.', link: '' }
] }
];
'''
sub('const pages = [\n',DADOS+'const pages = [\n')
sub("text: 'Matemática e Educação Financeira.' }\n];","text: 'Matemática e Educação Financeira.' },\n{ id: 'recomenda', label: 'Prof. LEDÚ Recomenda', text: 'Produtos para estudantes.' }\n];")
sub("isOther: cur.id === 'apostilas',","""isRec: cur.id === 'recomenda',
recGroups: RECS.map((g) => ({ title: g.title, note: g.note, hasNote: !!g.note, items: g.items.map((r) => {
const hasLink = !r.pending && !!r.link;
return { name: r.name, text: r.text, link: r.link, uses: !!r.uses, icon: REC_ICONS[r.icon], hasLink, noLink: !hasLink, wait: r.pending ? 'Modelo em breve' : 'Link em breve', aria: 'Ver no Mercado Livre: ' + r.name, bg: r.pending ? '#F4F6FA' : '#FFFFFF', border: r.pending ? '2px dashed #7E8CA8' : '1px solid #D5DCE8' };
}) })),
isOther: cur.id === 'apostilas',""")
sub("action: 'Ver materiais', pick: go('apostilas') }","action: 'Ver materiais', pick: go('apostilas') },\n{ title: 'Prof. LEDÚ Recomenda', text: 'Calculadoras, livros e itens para o seu cantinho de estudo.', action: 'Ver recomendações', pick: go('recomenda') }")
open(P,'w',encoding='utf-8').write(s)
b=open('build.py',encoding='utf-8').read(); k="'cursos', 'apostilas']"
assert b.count(k)==1
open('build.py','w',encoding='utf-8').write(b.replace(k,"'cursos', 'apostilas', 'recomenda']"))
