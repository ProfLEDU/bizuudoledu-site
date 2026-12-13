# Unesp (Vunesp) 2027, 2026 e 2025: questoes de Matematica da 1a fase (Prova de Conhecimentos Gerais, versao 1), gabarito oficial.
# Gera unesp_q.json. Figuras em work/q<ano>u_<num>.png, enviadas ao prototipo (ID = /_blob/<id>).
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
PDF = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads/'
ID = {'2025_83': '6a8cab7cc72d45b534c3a9d2a1520c36', '2025_84A': '3b7786f4cab86d583a17e17571d3bdba', '2025_84B': 'c0c1f420c6e2d148e2bc38f87eb3eefa',
      '2025_84C': '45104f24aa923eca0912fae8d8964f76', '2025_84D': 'a4595e33ba4d9414facb9f07bd014059', '2025_84E': '5be7fcc7d7556f1a4b19e6c29bf1235b',
      '2025_86': 'b12c108303e946df786cab5cafb80062', '2025_87': '6dec9c9fadf8e539fe08093c75569dd9', '2025_88': '0ad7b7613655f30e7538fd99210ba1dd',
      '2025_89': 'df7e312b26cadce1f6bbcc8d8431e99a', '2025_90': '1cbd0042f479fa6bb7bd6ca36ef81f24', '2026_87': '279521188355f577bb25182a5d64b250',
      '2026_88': '2eeb6ea83c63ced49eb7418bf862a741', '2027_84': '2d79a0f1e190a4226bbffad98d353f94', '2027_88': '80b603e9a73069d1d2a5f253bfdff3ab',
      '2027_90': 'ec2dacfae81d59e628b6ec95c9daa3c2'}
FILES = {k: 'q%su_%s' % tuple(k.split('_')) for k in ID}


def gab(f):
    t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout
    return {int(n): l for n, l in re.findall(r'(\d+)\s*-\s*([A-E])', t)}


G = {y: gab(PDF + 'unesp%d_cg_gabarito.pdf' % y) for y in (2027, 2026, 2025)}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt='', imgs=None):
    assert G[year][num] == letter, (year, num, G[year][num], letter)
    Q.append(dict(exam='Unesp', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCDE'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig else '', figalt=figalt,
                  imgs=['/_blob/' + ID[i] for i in imgs] if imgs else [], credit=''))


# ===== Vestibular Unesp 2027 (1a fase, 22/11/2026) =====
q(2027, 83, 'Médio', 'Juros simples e porcentagem',
  'André investiu R$ 16.000,00 em uma aplicação financeira de resgate anual, sendo que parte do dinheiro rendeu juros de 4,5% ao ano e a outra parte rendeu juros de R$ 160,00 no mesmo período. Sabendo-se que o dinheiro aplicado por André rendeu 4,375% em um ano, a taxa de juros anual aplicada sobre a parte do investimento que rendeu R$ 160,00 foi de',
  ['3,5%.', '4,0%.', '3,8%.', '4,2%.', '3,6%.'], 'B',
  'O rendimento total é 4,375% de 16 000. Tirando os R$ 160 da segunda parte, o resto veio da parte a 4,5%, e isso revela quanto dinheiro estava em cada parte.',
  'Rendimento total: 4,375% de 16 000 = 0,04375 · 16 000 = R$ 700\nParte a 4,5%: rendeu 700 − 160 = R$ 540\nCapital dessa parte: 540 ÷ 0,045 = R$ 12 000\nOutra parte: 16 000 − 12 000 = R$ 4 000\nTaxa: 160 ÷ 4 000 = 0,04 = 4,0% ao ano',
  'Sem tempo: média ponderada. 4,375% fica a 0,125 de 4,5%; se a outra taxa for 4%, ela fica a 0,375. A razão 3 : 1 bate com 12 000 : 4 000.')
q(2027, 84, 'Difícil', 'Polígonos regulares e trigonometria (apótema)',
  'Um computador foi programado com a seguinte sequência de três passos:\n1. Trace um segmento de reta vertical AB, de origem em A e 2 cm de comprimento;\n2. Em B, gire para a direita 36º;\n3. Trace um segmento de reta BC, de origem em B, na direção do giro feito no passo anterior e com 2 cm de comprimento.\nA sequência dos três passos descritos está representada na figura.\nIndependentemente das letras usadas na descrição dos passos, se a sequência dos três passos se repetir em laço (looping), sempre com a mesma estrutura descrita, o número de lados do polígono regular a ser formado e o raio, em cm, da circunferência inscrita a ele corresponderão, respectivamente, a',
  ['12 e sen 72º.', '10 e tg 36º.', '10 e tg 72º.', '12 e tg 36º.', '12 e cos 36º.'], 'C',
  'O giro de 36° em cada vértice é o ângulo externo do polígono. Os ângulos externos somam 360°, então n = 360° ÷ 36°. O raio da circunferência inscrita é o apótema.',
  'Número de lados: n = 360° ÷ 36° = 10 (decágono regular, lado 2 cm)\nLigue o centro O ao meio M de um lado: OM é o apótema a, e o ângulo central do lado é 360° ÷ 10 = 36°, logo o ângulo em O no triângulo retângulo é 18°\nMeio lado: 1 cm, oposto ao ângulo de 18°\ntg 18° = 1 / a → a = 1 / tg 18°\nComo 18° + 72° = 90°: 1 / tg 18° = tg 72°\nResposta: 10 lados e raio tg 72° cm (≈ 3,08 cm)',
  'Sem tempo: giro externo de 36° → 10 lados. O apótema é maior que o meio lado (1 cm), então tem de ser maior que 1: tg 36° ≈ 0,73 não serve; tg 72° ≈ 3,08 serve.',
  fig='2027_84', figalt='Segmento vertical AB de 2 cm e, a partir de B, o segmento BC de 2 cm girado 36 graus para a direita em relação à vertical.')
q(2027, 85, 'Médio', 'Regra de três composta',
  'Para que uma obra fosse finalizada em 18 dias, 40 funcionários de mesma produtividade foram contratados em regime de trabalho de 4 horas diárias. Após alguns dias de trabalho, o cronograma de execução da obra teve de ser reformulado, a fim de que ela fosse finalizada dali a 6 dias. Para que isso fosse possível, o mestre de obras concluiu que cada funcionário teria que passar a trabalhar 8 horas diárias. Nas condições descritas, que incluem a mudança proposta pelo mestre de obras, o tempo total que a obra levou para ser finalizada foi de',
  ['12 dias.', '11 dias.', '10 dias.', '13 dias.', '14 dias.'], 'A',
  'Meça a obra em “horas de trabalho” (funcionários × dias × horas). O total não muda; ele só é dividido entre a fase antiga e a nova.',
  'Obra inteira: 40 · 18 · 4 = 2 880 horas de trabalho\nFase nova: 40 · 6 · 8 = 1 920 horas\nFase antiga (d dias): 40 · d · 4 = 160d\n160d + 1 920 = 2 880 → d = 6\nTempo total: 6 + 6 = 12 dias',
  'Sem tempo: 6 dias a 8 h valem 12 dias a 4 h. Sobram 18 − 12 = 6 dias já feitos. Total: 6 + 6 = 12.')
q(2027, 86, 'Médio', 'Probabilidade e paridade',
  'Uma urna contém 10 bolas numeradas com os dez primeiros números primos. Retirando-se aleatoriamente duas bolas dessa urna, a probabilidade de que a soma dos números das bolas restantes na urna seja um número par é igual a:',
  ['12/25', '3/10', '1/4', '2/5', '1/5'], 'E',
  'Some os dez primos: o total é ímpar. Para sobrar uma soma par, a soma retirada precisa ser ímpar, e isso só acontece quando uma das bolas tiradas é o 2 (o único primo par).',
  'Primos: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 → soma = 129 (ímpar)\nRestante par ⟺ retirado ímpar ⟺ exatamente uma bola par entre as duas, ou seja, o 2 sai\nTotal de pares: C(10, 2) = 45\nPares com o 2: 9 (o 2 com cada um dos outros)\nP = 9 / 45 = 1/5',
  'Sem tempo: ímpar + ímpar = par. Só o 2 “estraga” a paridade. A chance de o 2 estar entre as 2 bolas tiradas é 2/10 = 1/5.')
q(2027, 87, 'Médio', 'Função quadrática e números inteiros',
  'No plano cartesiano, o número de pontos da parábola de equação y = −(1/2)x² + 4x cujas coordenadas são, ambas, números inteiros estritamente positivos é',
  ['4.', '9.', '8.', '3.', '6.'], 'D',
  'Para y ser inteiro, x²/2 precisa ser inteiro, então x é par. Para y > 0, x tem de estar entre as raízes 0 e 8.',
  'Raízes: −x²/2 + 4x = 0 → x = 0 ou x = 8. Logo y > 0 ⟺ 0 < x < 8\nx inteiro com y inteiro: x par → x = 2, 4 ou 6\nx = 2: y = −2 + 8 = 6\nx = 4: y = −8 + 16 = 8\nx = 6: y = −18 + 24 = 6\nSão 3 pontos: (2, 6), (4, 8) e (6, 6)',
  'Sem tempo: x par entre 0 e 8 (exclusivos): 2, 4, 6. Três pontos.')
q(2027, 88, 'Médio', 'Geometria analítica (retas perpendiculares)',
  'A figura indica um quadrado PQRS em um sistema de coordenadas cartesianas, sendo que seus vértices P e S pertencem à reta de equação y = x (na figura, P tem abscissa 8 e S tem abscissa 10).\nA equação reduzida da reta t, que passa pelos vértices R e S do quadrado, é:',
  ['y = −(1/2)x + 10', 'y = −x + 5', 'y = −(1/2)x + 15', 'y = −x + 20', 'y = −2x + 30'], 'D',
  'PS é lado do quadrado e está sobre y = x. O lado RS é perpendicular a PS e passa por S.',
  'S está em y = x com abscissa 10: S = (10, 10)\nPS tem coeficiente angular 1; o lado RS é perpendicular: coeficiente −1\nReta por S com m = −1: y − 10 = −1(x − 10) → y = −x + 20',
  'Sem tempo: perpendicular a y = x tem m = −1 (elimina A, C, E). Teste S(10, 10): só y = −x + 20 passa.',
  fig='2027_88', figalt='Quadrado PQRS com P e S sobre a reta y = x, nas abscissas 8 e 10, e a reta t passando por R e S.')
q(2027, 90, 'Fácil', 'Razão e proporção (escala de áreas)',
  'Alguns estudantes estavam comparando os tamanhos da Groenlândia e da África em mapas-múndi feitos com duas projeções diferentes: a de Gall-Peters e a de Mercator. Sabe-se que a área real da África é de, aproximadamente, 30 milhões de km².\nNa atividade, os estudantes mediram as áreas desses dois locais em mapas impressos em cada uma das projeções e com escalas gráficas equivalentes, encontrando os resultados: Projeção de Gall-Peters: Groenlândia 8,4 cm², África 120 cm². Projeção de Mercator: Groenlândia 100 cm², África 120 cm².\nA área real aproximada da Groenlândia corresponde a',
  ['2,1 · 10⁴ km².', '2,5 · 10⁶ km².', '2,1 · 10⁶ km².', '2,1 · 10⁵ km².', '2,5 · 10⁷ km².'], 'C',
  'A projeção de Gall-Peters preserva a proporção entre as áreas (é equivalente); a de Mercator aumenta muito as regiões perto dos polos. Use a razão do mapa de Gall-Peters.',
  'Gall-Peters: Groenlândia / África = 8,4 / 120 = 0,07\nÁrea real: 0,07 · 30 000 000 = 2 100 000 km²\n= 2,1 · 10⁶ km²\n(Com Mercator daria 25 milhões de km², quase uma África: é a distorção perto dos polos.)',
  'Sem tempo: 8,4/120 = 7%. 7% de 30 milhões = 2,1 milhões. A alternativa 2,5 · 10⁷ é a armadilha do Mercator.',
  fig='2027_90', figalt='Dois mapas-múndi: Gall-Peters (Groenlândia 8,4 cm², África 120 cm²) e Mercator (Groenlândia 100 cm², África 120 cm²).')

# ===== Vestibular Unesp 2026 (1a fase, 02/11/2025) =====
q(2026, 83, 'Fácil', 'Porcentagem e média',
  'Pepe ganha R$ 40,00 por hora trabalhada; no entanto, precisa pagar uma taxa de 2,5% desse valor por cada uma das 6 primeiras horas de trabalho de um dia. O valor médio que Pepe paga por hora trabalhada em um dia de 8 horas de trabalho é',
  ['R$ 7,50.', 'R$ 3,50.', 'R$ 1,80.', 'R$ 0,45.', 'R$ 0,75.'], 'E',
  'A taxa só existe nas 6 primeiras horas. A média por hora é o total pago dividido pelas 8 horas do dia.',
  'Taxa por hora: 2,5% de 40 = R$ 1,00\nTotal pago no dia: 6 · 1,00 = R$ 6,00 (as horas 7 e 8 não pagam)\nMédia: 6,00 ÷ 8 = R$ 0,75 por hora',
  'Sem tempo: 1 real por hora em 6 de 8 horas: 6/8 = 0,75.')
q(2026, 84, 'Médio', 'Função afim (taxa de variação)',
  'Segundo o livro Guinness World Records, a lâmpada conhecida como Centennial Light (luz do centenário), que está acesa desde 1901 em uma unidade do corpo de bombeiros da cidade de Livermore, na Califórnia, é a lâmpada incandescente que está há mais tempo em funcionamento contínuo no mundo. Essa lâmpada tinha potência efetiva aproximada de 60 watts quando entrou em uso contínuo. Em 2025, sua potência efetiva é de, aproximadamente, 4 watts.\nConsiderando que o decaimento da potência efetiva dessa lâmpada ao longo dos anos é linear, na ocasião em que ela completou 100 anos de funcionamento contínuo, sua potência efetiva era de, aproximadamente,',
  ['6,8 watts.', '8,7 watts.', '14,8 watts.', '10,8 watts.', '45,2 watts.'], 'C',
  'Decaimento linear é função afim: perde sempre a mesma quantidade por ano. Calcule a perda anual entre 1901 e 2025 e aplique em 100 anos.',
  'Tempo de 1901 a 2025: 124 anos\nPerda total: 60 − 4 = 56 W → perda anual: 56 / 124 ≈ 0,4516 W\nP(t) = 60 − (56/124) · t\nCom t = 100: P = 60 − 5 600/124 ≈ 60 − 45,16 ≈ 14,8 W',
  'Sem tempo: 100 anos são 100/124 ≈ 80,6% do período; a lâmpada perdeu ≈ 80,6% de 56 ≈ 45,2 W. Sobra 60 − 45,2 = 14,8 (cuidado: 45,2 é a perda, não a potência).')
q(2026, 85, 'Difícil', 'Porcentagem e razão (per capita)',
  'John Galbraith, no prefácio do Human Development Report do Programa de Desenvolvimento Humano das Nações Unidas, em 1998, documentou que os 20% mais pobres da população mundial consumiam 1,3% do PIB mundial. Em 2013, os 20% mais pobres da população mundial passaram a consumir 1% do PIB mundial. (Zygmunt Bauman, adaptado.)\nTabela: 1998: população mundial aproximada 6 × 10⁹; PIB mundial aproximado US$ 3,2 × 10¹³. 2013: população 7,3 × 10⁹; PIB US$ 7,8 × 10¹³.\nApesar de a tabela indicar um crescimento do PIB mundial em cerca de 144% de 1998 para 2013, as informações contidas no texto, em associação com os dados da tabela, indicam que o aumento do consumo do PIB mundial, per capita, dos 20% mais pobres da população mundial, no período de 1998 a 2013, esteve entre',
  ['70% e 80%.', '60% e 70%.', '80% e 90%.', '50% e 60%.', '90% e 100%.'], 'D',
  'Per capita = consumo do grupo ÷ número de pessoas do grupo. Compare a razão de 2013 com a de 1998: as potências de 10 se cancelam.',
  'Razão 2013/1998 = [0,01 · 7,8 / (0,2 · 7,3)] ÷ [0,013 · 3,2 / (0,2 · 6)]\nO 0,2 e as potências de 10 se cancelam: = (0,01 · 7,8 · 6) / (0,013 · 3,2 · 7,3)\n= 0,468 / 0,30368 ≈ 1,54\nAumento ≈ 54%, entre 50% e 60%\n(Em valores: ≈ US$ 347 por pessoa em 1998 e ≈ US$ 534 em 2013.)',
  'Sem tempo: o PIB foi multiplicado por 2,44, a fatia caiu de 1,3 para 1 (÷ 1,3) e a população cresceu 7,3/6 ≈ 1,22. 2,44 ÷ 1,3 ÷ 1,22 ≈ 1,54.')
q(2026, 86, 'Médio', 'Função quadrática (vértice)',
  'Para monitorar a presença de certa praga em uma lavoura de café ao longo dos 12 meses de um ano, os agrônomos modelaram a função quadrática f(x) = −(80/49)x² + (1280/49)x − 1200/49, em que x varia de 1 até 12.\nNessa função, f(x) indica a porcentagem da lavoura que possui a presença da praga e x indica o mês do ano em que foi feito o monitoramento da área, sendo x = 1 o início do mês de janeiro, x = 2 o início do mês de fevereiro, e assim sucessivamente até x = 12, que representa o início do mês de dezembro. Por exemplo, como f(2) = 1040/49 ≈ 21,2, sabe-se que a praga estava disseminada por cerca de 21,2% da lavoura no início de fevereiro.\nAvaliando-se o comportamento dessa função no intervalo em que x ∈ [1, 12], a menor porcentagem da lavoura que esteve livre da praga foi de',
  ['20% e ocorreu no início do mês de agosto.', '0% e ocorreu no início do mês de janeiro.', '40% e ocorreu no meio do mês de julho.',
   '50% e ocorreu no final do mês de julho.', '80% e ocorreu no início do mês de agosto.'], 'A',
  'A menor parte livre da praga acontece quando a praga está no máximo. A parábola tem a < 0, então o máximo está no vértice.',
  'x do vértice: xv = −b / (2a) = −(1280/49) / (2 · (−80/49)) = 1280 / 160 = 8\nx = 8 está em [1, 12]: início de agosto\nf(8) = (−80 · 64 + 1280 · 8 − 1200) / 49 = (−5 120 + 10 240 − 1 200) / 49 = 3 920 / 49 = 80%\nLivre da praga: 100% − 80% = 20%',
  'Sem tempo: o 49 só atrapalha. Vértice em x = 1280/160 = 8 (agosto). Praga 80%, livre 20%. Cuidado com a alternativa “80%”: é a praga, não a parte livre.')
q(2026, 87, 'Difícil', 'Áreas (setor circular, quadrado e triângulo equilátero)',
  'A figura indica o pentágono UNESP, formado pelo quadrado UNSP e pelo triângulo equilátero NES, que compartilham o lado NS, de medida igual a 4 cm. Sabe-se, ainda, que a circunferência indicada na figura possui centro N e tangencia SE no ponto T.\nAdotando π/(4 + √3) = 0,548, da região do pentágono UNESP, aquela que está ocupada pelo setor circular de centro N, indicado na figura em azul, corresponde a',
  ['68,5%.', '66,5%.', '70,5%.', '72,5%.', '74,5%.'], 'A',
  'O raio é a distância de N ao lado SE, ou seja, a altura do triângulo equilátero. O setor azul vai de NU até NE: 90° do quadrado mais 60° do triângulo, 150°.',
  'Raio: altura do equilátero de lado 4 → r = 4√3/2 = 2√3, r² = 12\nÂngulo do setor: 90° (ângulo do quadrado em N) + 60° (ângulo do triângulo em N) = 150°\nÁrea do setor: (150/360) · π · 12 = 5π\nÁrea do pentágono: 4² + (4²√3)/4 = 16 + 4√3 = 4(4 + √3)\nRazão: 5π / [4(4 + √3)] = (5/4) · 0,548 = 0,685 = 68,5%',
  'Sem tempo: a dica π/(4 + √3) já mostra o caminho. Setor 5π, pentágono 4(4 + √3): razão 1,25 · 0,548.',
  fig='2026_87', figalt='Pentágono UNESP: quadrado UNSP e triângulo equilátero NES; circunferência de centro N tangente a SE em T; o setor azul vai do lado NU até o lado NE.')
q(2026, 88, 'Médio', 'Geometria espacial (pirâmide e semelhança)',
  'Um cilindro circular reto de altura h e raio da base igual a 1 m está apoiado na base quadrada de uma pirâmide reta, de aresta da base medindo 8 m e altura igual a 10 m, como mostra a figura (cilindro centrado na base).\nNa posição descrita, o maior valor possível de h, em metros, para que o cilindro não ultrapasse o interior da pirâmide, é igual a',
  ['7,5.', '6,0.', '6,5.', '5,5.', '7,0.'], 'A',
  'Corte a pirâmide por um plano vertical pelo centro, paralelo a uma aresta da base: aparece um triângulo de base 8 e altura 10. O topo do cilindro (meia-largura 1) tem de caber dentro dele.',
  'No corte: triângulo isósceles de base 8 (meia-base 4) e altura 10\nA face desce 10 m em 4 m horizontais. A 1 m do centro, sobra 4 − 1 = 3 m até a borda\nSemelhança: h / 10 = 3 / 4 → h = 7,5 m',
  'Sem tempo: a cada 1 m que se afasta do centro, a altura da pirâmide cai 10/4 = 2,5 m. Em 1 m: 10 − 2,5 = 7,5.',
  fig='2026_88', figalt='Pirâmide de base quadrada de aresta 8 m e altura 10 m com um cilindro de raio 1 m e altura h no centro da base.')
q(2026, 90, 'Difícil', 'Progressão geométrica (soma dos termos)',
  'Uma empresa de apostas lucra 7% de todo o dinheiro apostado pelos jogadores e repassa 93% do dinheiro apostado de volta aos jogadores. Admita que, inicialmente, o volume de dinheiro apostado pelos jogadores seja igual a R reais, e que todos eles reapostem, consecutivamente, x vezes todo o dinheiro que receberam de volta da empresa a cada nova aposta.\nConsiderando que a soma dos n termos iniciais de uma progressão geométrica de primeiro termo a₁ e razão q é dada por a₁(1 − qⁿ)/(1 − q), se G(x) é o ganho, em reais, acumulado dessa empresa de apostas após x vezes em que os jogadores fizeram suas apostas, a fórmula que calcula G(x) é:',
  ['G(x) = R · (1 − 0,07ˣ)', 'G(x) = R · (1 − 0,93ˣ)', 'G(x) = R · (1 − 0,93ˣ) / 0,07', 'G(x) = R · (1 − 0,07ˣ) / 0,93', 'G(x) = R · 0,93 · (1 − 0,07ˣ)'], 'B',
  'A cada rodada, o dinheiro apostado é 93% do anterior (PG de razão 0,93) e a empresa fica com 7% de cada aposta. O ganho é a soma de uma PG.',
  'Apostas: R, 0,93R, 0,93²R, ... (razão 0,93)\nGanhos: 0,07R, 0,07 · 0,93R, 0,07 · 0,93²R, ...\nSoma de x termos: G(x) = 0,07R · (1 − 0,93ˣ) / (1 − 0,93)\n= 0,07R · (1 − 0,93ˣ) / 0,07 = R · (1 − 0,93ˣ)',
  'Sem tempo: teste x = 1. O ganho tem de ser 0,07R. R(1 − 0,93) = 0,07R: alternativa B. (A daria 0,93R.)')

# ===== Vestibular Unesp 2025 (1a fase, 15/11/2024) =====
q(2025, 83, 'Fácil', 'Leitura de gráfico (preço por quilo)',
  'O gráfico, feito em papel quadriculado, exibe os preços praticados em reais (R$) por cinco mercados diferentes (I, II, III, IV e V), com comercialização, em quilogramas (kg), de um mesmo tipo de castanha-de-caju.\nO mercado com preço mais vantajoso para o consumidor na compra de uma grande quantidade dessa castanha e o mercado em que o consumidor consegue comprar o triplo dessa castanha ao mesmo preço praticado pelo mercado II são, respectivamente,',
  ['I e III.', 'I e IV.', 'I e V.', 'V e IV.', 'V e I.'], 'D',
  'Mais vantajoso é o menor preço por quilo (preço ÷ massa). “Triplo ao mesmo preço do II” é o ponto na mesma altura do II, com massa três vezes maior.',
  'Contando os quadradinhos (massa; preço): I (1; 5), II (1; 2), III (2; 4), IV (3; 2), V (5; 1)\nPreço por quilo: I = 5; II = 2; III = 2; IV ≈ 0,67; V = 0,2 → o menor é V\nMesmo preço que II (altura 2) e triplo da massa (3 em vez de 1): IV\nResposta: V e IV',
  'Sem tempo: no gráfico preço × massa, quanto “mais baixo e mais à direita”, mais barato o quilo: V. Na mesma linha do II, três casas à frente: IV.',
  fig='2025_83', figalt='Gráfico quadriculado de preço por massa com os pontos I (1, 5), II (1, 2), III (2, 4), IV (3, 2) e V (5, 1), em unidades do quadriculado.')
q(2025, 84, 'Difícil', 'Função modular e conversão de temperatura',
  'A fórmula de conversão entre a temperatura T_C, em graus Celsius, e a temperatura T_F, em graus Fahrenheit, é T_C = 5(T_F − 32)/9. Para cálculos rápidos, ainda que não totalmente precisos, pode-se usar a fórmula T\'_C = (T_F − 30)/2, em que T\'_C é a temperatura aproximada, em graus Celsius, da temperatura T_F, em graus Fahrenheit.\nConsiderando que o erro absoluto E(T_F), cometido pela fórmula de valores aproximados em relação à fórmula de valores precisos, seja dado pela função modular E(T_F) = |T_C − T\'_C|, seu gráfico pode ser representado por:',
  ['Gráfico A', 'Gráfico B', 'Gráfico C', 'Gráfico D', 'Gráfico E'], 'B',
  'Subtraia as duas fórmulas com denominador comum 18. O resultado é uma função afim dentro do módulo: o gráfico é um “V” com vértice onde ela zera.',
  'T_C − T\'_C = 5(T_F − 32)/9 − (T_F − 30)/2\n= [10(T_F − 32) − 9(T_F − 30)] / 18 = (10T_F − 320 − 9T_F + 270) / 18 = (T_F − 50) / 18\nE(T_F) = |T_F − 50| / 18\nZera em T_F = 50 e, em T_F = 0, vale 50/18 = 25/9\nGráfico com vértice em 50 e corte do eixo vertical em 25/9: B',
  'Sem tempo: teste T_F = 50: exato = 10 °C e aproximado = 10 °C, erro zero. Em T_F = 0: |−160/9 + 15| = 25/9.',
  imgs=['2025_84A', '2025_84B', '2025_84C', '2025_84D', '2025_84E'])
q(2025, 85, 'Difícil', 'Contagem (princípio da casa dos pombos)',
  'Em uma urna, são colocados cartões idênticos: um cartão com o número 1, dois cartões com o número 2, três cartões com o número 3, e assim sucessivamente, até cem cartões com o número 100, totalizando 1 + 2 + 3 + … + 100 = 5 050 cartões. A quantidade mínima de cartões que devem ser retirados aleatoriamente dessa urna para que se tenha certeza de que pelo menos 10 dos cartões retirados tenham um mesmo número é',
  ['865.', '253.', '55.', '1 001.', '11.'], 'A',
  'Pense no pior caso: tirar o máximo possível de cartões sem que nenhum número apareça 10 vezes. Um cartão a mais garante os 10 iguais (casa dos pombos).',
  'Números 1 a 8 têm menos de 10 cartões: dá para tirar todos: 1 + 2 + ... + 8 = 36\nNúmeros 9 a 100 (92 números): no máximo 9 de cada → 92 · 9 = 828\nPior caso sem 10 iguais: 36 + 828 = 864 cartões\nO próximo cartão força 10 iguais: 864 + 1 = 865',
  'Sem tempo: “ter certeza” = pior caso + 1. Não esqueça que de 1 a 8 não há 9 cartões de cada.')
q(2025, 86, 'Médio', 'Polígonos (soma dos ângulos internos) e triângulo isósceles',
  'A figura indica as medidas de três ângulos internos do pentágono convexo UNESP (P = 102°, S = 120°, E = 76°), além da medida do seu ângulo interno NÛP, indicada por x. A partir desse pentágono, foram traçadas as semirretas PU e EN, que se intersectam no ponto V.\nSabendo-se que UV e UN são congruentes, x é igual a',
  ['122º.', '120º.', '118º.', '128º.', '124º.'], 'E',
  'Duas equações: a soma dos ângulos internos do pentágono (540°) e o triângulo isósceles UVN, cujos ângulos usam os suplementos de x e de N.',
  'Soma interna: (5 − 2) · 180° = 540° → x + N = 540 − (102 + 120 + 76) = 242°\nNo triângulo UVN: ângulo em U = 180° − x; ângulo em N = 180° − N\nUV = UN → ângulos opostos iguais: ângulo em V = ângulo em N = 180° − N\nSoma: (180 − x) + 2(180 − N) = 180 → x + 2N = 360\nSubtraindo: N = 360 − 242 = 118° e x = 242 − 118 = 124°',
  'Sem tempo: x + N = 242 e x + 2N = 360. Diferença: N = 118, então x = 124.',
  fig='2025_86', figalt='Pentágono UNESP com ângulos de 102 graus em P, 120 graus em S, 76 graus em E e x em U; os prolongamentos de PU e EN se encontram em V.')
q(2025, 87, 'Difícil', 'Geometria analítica (quadrados e interseção de retas)',
  'A figura indica dois quadrados, ABCD e AEFG, no plano cartesiano de eixos ortogonais. Os pontos A(0, 1) e P(x, y) são pontos comuns aos dois quadrados, e os vértices B e E têm coordenadas (6, 0) e (2, 0), respectivamente.\nNessas condições, a ordenada do ponto P é',
  ['−34/25', '−33/25', '−13/10', '−17/13', '−27/20'], 'D',
  'Gire os vetores AB e AE de 90° para achar os outros vértices. P é o cruzamento do lado AD (quadrado grande) com o lado GF (quadrado pequeno).',
  'AB = (6, −1). Girando 90° (sentido horário, como na figura): (−1, −6) → D = A + (−1, −6) = (−1, −5)\nAE = (2, −1). Girando 90°: (−1, −2) → G = (−1, −1) e F = E + (−1, −2) = (1, −2)\nReta AD: passa por (0, 1) com inclinação 6: y = 6x + 1\nReta GF: de (−1, −1) a (1, −2), inclinação −1/2: y = −x/2 − 3/2\nIgualando: 6x + 1 = −x/2 − 3/2 → 13x/2 = −5/2 → x = −5/13\ny = 6 · (−5/13) + 1 = −17/13',
  'Sem tempo: girar 90° no plano é trocar (a, b) por (b, −a) ou (−b, a). Monte só as retas AD e GF e resolva o sistema.',
  fig='2025_87', figalt='Plano cartesiano quadriculado com o quadrado grande ABCD e o quadrado pequeno AEFG, ambos com vértice em A(0, 1); B em (6, 0), E em (2, 0); o ponto P é onde os lados AD e GF se cruzam.')
q(2025, 88, 'Médio', 'Geometria espacial (sólido de revolução: cones)',
  'O retângulo ABCD, com AB = 20 cm e AD = 15 cm, será espacialmente girado de 180º, tendo como eixo de rotação a reta r, que passa por seus vértices B e D, como mostra a figura.\nO sólido espacial gerado após essa rotação tem volume igual a',
  ['2 400π cm³.', '1 200π cm³.', '3 000π cm³.', '3 200π cm³.', '4 500π cm³.'], 'B',
  'A diagonal BD divide o retângulo em dois triângulos iguais, um de cada lado do eixo. Girando 180°, cada triângulo varre “meia volta”, e as duas metades juntas equivalem a um giro completo de um triângulo: dois cones unidos pela base.',
  'Diagonal: BD = √(20² + 15²) = 25 cm\nDistância de A até BD (raio): r = 20 · 15 / 25 = 12 cm\nGirando o triângulo ABD 360°: dois cones de raio 12 cujas alturas somam 25\nV = (1/3) · π · 12² · 25 = 1 200π cm³\nNo giro de 180°, cada triângulo faz meia volta: ½ · 1 200π + ½ · 1 200π = 1 200π cm³',
  'Sem tempo: raio = (20 · 15)/25 = 12. Dois cones com alturas somando 25: (1/3)π · 144 · 25 = 1 200π. A armadilha é dobrar (2 400π).',
  fig='2025_88', figalt='Retângulo ABCD com AB = 20 cm e AD = 15 cm e a reta r passando pela diagonal BD, com setas indicando a rotação.')
q(2025, 89, 'Médio', 'Função logarítmica (assíntota e valor numérico)',
  'A figura indica o gráfico da função f(x) = log₂(x − 1), sendo P e Q os pontos de intersecção da assíntota e do gráfico com o eixo x, respectivamente.\nSabendo-se que M(x_M, y_M) pertence ao gráfico de y = f(x) e que x_M é ponto médio de PQ, então y_M é igual a',
  ['−0,8.', '−1,1.', '−1.', '−0,9.', '−1,2.'], 'C',
  'A assíntota vertical fica onde o logaritmando zera (x = 1). O gráfico corta o eixo x onde o logaritmando vale 1 (x = 2).',
  'Assíntota: x − 1 = 0 → x = 1 → P = (1, 0)\nCorte com o eixo x: log₂(x − 1) = 0 → x − 1 = 1 → Q = (2, 0)\nPonto médio: x_M = (1 + 2)/2 = 1,5\ny_M = log₂(1,5 − 1) = log₂(1/2) = −1',
  'Sem tempo: log₂(meio) = −1. Basta achar x_M − 1 = 0,5.',
  fig='2025_89', figalt='Gráfico crescente de f(x) = log2(x − 1) com a assíntota vertical tracejada, os pontos P e Q no eixo x e o ponto M do gráfico abaixo do ponto médio de PQ.')
q(2025, 90, 'Médio', 'Progressão geométrica (soma) e velocidade',
  'Uma partícula desloca-se sobre os lados de um triângulo equilátero ABC, de lado 10 cm, partindo do vértice A no sentido horário, conforme a figura. A intensidade da velocidade inicial dessa partícula, que é de 6 m/min, sempre dobra após a partícula percorrer um lado inteiro do triângulo e, durante o percurso de cada lado do triângulo, ela permanece constante.\nNessas condições, e desconsiderando os intervalos de tempo de aceleração dessa partícula, ela terá dado 10 voltas completas ao longo do perímetro do triângulo em, aproximadamente,',
  ['2 s.', '12 s.', '6 s.', '3 s.', '1 s.'], 'A',
  'Converta 6 m/min para cm/s. Como a velocidade dobra a cada lado, o tempo de cada lado cai pela metade: os tempos formam uma PG de razão 1/2.',
  '6 m/min = 600 cm / 60 s = 10 cm/s\n1º lado: 10 cm ÷ 10 cm/s = 1 s; depois 1/2 s, 1/4 s, ...\n10 voltas = 30 lados: T = 1 + 1/2 + 1/4 + ... (30 termos)\nT = 1 · (1 − (1/2)³⁰) / (1 − 1/2) = 2 · (1 − 2⁻³⁰) ≈ 2 s',
  'Sem tempo: 1 + 1/2 + 1/4 + ... nunca passa de 2. Com 30 termos já é praticamente 2 s.',
  fig='2025_90', figalt='Triângulo equilátero ABC de lado 10 cm com setas indicando o sentido horário a partir de A.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'unesp_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes', sorted({(x['year'], x['num']) for x in Q}))
