# Bizuu do LEDÚ | Portal da Matemática: como retomar o projeto

Dono: Prof. LEDÚ (Luís Eduardo). Site: https://bizuudoledu.com (o .com.br redireciona para o .com).
Idioma de tudo: português do Brasil. O professor usa o celular e é leigo em informática: respostas curtas, começando pela resposta, com passo a passo simples.

## Regras combinadas (valem sempre)
1. Fluxo: ele pede, eu construo, testo e mostro no protótipo. **Só envio ao GitHub depois do "pode publicar"** (ou equivalente claro). "Show"/"legal" não é autorização.
2. Senhas, códigos de verificação e CAPTCHAs ficam com ele.
3. Questões: o gabarito oficial tem de bater; conferir antes de entregar. Resolução sempre em duas formas: passo a passo com demonstração + "bizu" (macete de prova).
4. Visual: azul-marinho (#0B1F3A) e dourado (#F2B705), fonte Montserrat.
5. Nada de números ou avisos oficiais inventados. A faixa de TRI é estimativa e sempre traz o aviso "não é a nota oficial".

## Onde está cada coisa
- Código-fonte (verdade única): `project/Main.dc.html` (artefato Claude Design, "DCLogic"). Protótipo: https://claude.ai/artifact/Q5v96DRKkk3AiQzZSSckiu (slug baf1e9a2-056a-4726-9807-590ab0dd78b2).
- Site publicado: `site/index.html`, gerado por `python3 build.py` (troca as imagens do protótipo `/_blob/<id>` por `img/<arquivo>` usando `assets.json` e `work/q*.png`).
- Hospedagem: repositório GitHub ProfLEDU/bizuudoledu-site, ramo main. O Cloudflare Pages publica sozinho a cada push (leva alguns minutos). Domínio bizuudoledu.com (e .com.br com redirecionamento).
- Jogo da Vida Adulta: pasta `jogo/` (página separada, PWA).
- Tarefa agendada: toda segunda às 14h23 (BRT) confere datas de provas e só relata (id trig_019PJDUnhLY25FmeyvJrCqnB).

## Como trabalhar (comandos)
1. Editar `project/Main.dc.html`. Muitas mudanças foram feitas com scripts `*_patch.py` (substituições exatas). Fazer cópia/leitura antes.
2. `python3 build.py` (gera o site) e `node tn.js` (checagem de sintaxe; deve terminar com "faltando []").
3. Testes (Playwright + Chrome): `e2e.py` (simulado ENEM completo, demora), `t_fuv.py` (Fuvest), `t_tri.py` (faixa de TRI), `t_velha.py` (jogo da velha), `t_xp.py`, `t_cur.py`, `t_ag.py`, `t_ch.py`, `t_rel.py`. Testar em PC (1280) e celular (360).
4. Mostrar no protótipo: publicar `project/Main.dc.html` no artefato (publish_files, modo patch, com o base_version atual).
5. Só após "pode publicar": `git add -A project site ...`, commit com mensagem clara, `git push`.

## O que existe no site (abas)
Início (desafio do dia, atalhos) | Notícias e Datas (plano de estudos, datas de provas, tag oficial/previsto) | Questões e Simulados | Curiosidades e Bizus (38 itens, rotação diária) | Jogo da Vida Adulta | Jogo da Velha | Cursos (Hotmart) | Apostilas (em construção).
- Menu: grade 4×2 no PC e 2×4 no celular, nomes completos. Cabeçalho compacto no PC.
- XP/níveis (localStorage `bizuu_xp_v1`): Calouro 0, Aprendiz 100, Estudioso 300, Avançado 600, Rumo ao 1000 em 1000. Questão: Fácil 10 / Médio 20 / Difícil 30, uma vez por questão (chave `q<ano>-<num>`; Fuvest `f<ano>-<num>`). Bônus +10 por simulado concluído; desafio do dia +25; sequência de dias.
- Jogo da Velha: modo matemático (cálculo de cabeça, 4 opções; errar = perde a vez e o Bizuu joga) e clássico; níveis fácil/médio/difícil (difícil é imbatível); placar em `bizuu_velha_v1`; XP só no modo matemático (primeira vitória do dia por nível: 10/15/20); mensagem e destaque da jogada do Bizuu.

## Simulados
- ENEM: 2026, 2025, 2024, 2023, 2022, 2021 (Matemática, 2º dia, caderno amarelo), ~265 questões em `QS`. Questão anulada tratada em cada ano. Relatório por assunto (regex `GR`).
- Fuvest (1ª fase, Prova V1, gabarito oficial): 2026 (9 questões: 6, 7, 18, 30, 36, 37, 55, 74, 76) e 2025 (11: 16, 17, 25, 45, 48, 52, 69, 70, 75, 76, 77). Dados em `fuv_q.json`, gerados por `fuv_build.py`, inseridos por `fuv_patch.py`.
- Entrada de `QS`: {exam, year, num, level, topic, statement, alts[5], correct 0–4, why, steps ("\n"), tip, fig, figalt, imgs, credit}.
- Faixa estimada de TRI (só ENEM completo): tabela aproximada acertos×nota, ponderada por nível, faixa ± coerência. Aviso obrigatório "ESTIMATIVA, NÃO É A NOTA OFICIAL". Aviso prévio na tela de configuração.
- Fonte oficial da Fuvest: https://www.fuvest.br/acervo-vestibular (o servidor não baixa; o professor baixa os PDFs e eu leio por imagem, pois o texto vem com glifos quebrados).

## Pendências / ideias
- Fuvest 2024 e anteriores (o professor baixa prova e gabarito); depois Unicamp, Unesp, militares.
- Ativar Cloudflare Web Analytics (ele ativa no painel; se preferir, passa o token e eu coloco o script).
- Apostilas (aba em construção), mapeamento de vídeos para a Fuvest.
- Domínio novo pode ser bloqueado em redes escolares (Prodesp: "Newly Observed Domain"); depende de a TI liberar ou do tempo.
- Progresso do Jogo da Vida Adulta não é salvo ao recarregar (conhecido).
- Itens do ENEM de terceiros: manter créditos e avisos já existentes.
