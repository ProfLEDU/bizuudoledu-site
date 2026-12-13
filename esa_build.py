# ESA (Exército): Matemática do Exame Intelectual, Área Geral, Prova Tipo A (14 questões, 5 alternativas).
# Gabaritos definitivos (Tipo A): 2026 do site oficial esa.eb.mil.br; 2025 e 2024 cópias do documento oficial
# publicadas pelo Estratégia Militares (decisão do professor em 13/12/2026: pode usar, conferindo cada questão).
# Leitura das bolinhas: esa_gab_det.py sobre o PDF renderizado a 80 dpi (página 1). Anuladas ficam de fora.
# Gera esa_q.json. Figuras em work/q<ano>s_<num>.png; IDs dos blobs em esa_ids.json.
import json, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
ID = json.load(open(R + 'esa_ids.json')) if os.path.exists(R + 'esa_ids.json') else {}
FILES = {k: 'q%ss_%s' % tuple(k.split('_')) for k in ID}


def gab(s):
    return {i + 1: c for i, c in enumerate(s.split())}


G = {2026: gab('B B C E B B D E A C A A E D'),
     2025: gab('X C A X A A A E D X B D B B'),   # X = anulada (1, 4 e 10)
     2024: gab('A D C B B E D B E A C C A A')}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt='', imgs=None):
    assert G[year][num] == letter, (year, num, G[year].get(num), letter)
    assert len(alts) == 5
    Q.append(dict(exam='ESA', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCDE'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig in ID else ('PENDENTE:' + fig if fig else ''), figalt=figalt,
                  imgs=['/_blob/' + ID.get(i, 'PENDENTE:' + i) for i in imgs] if imgs else [], credit=''))


# ===== ESA 2026 (Concurso de Admissão 2026 aos CFGS 2027/28) =====
q(2026, 1, 'Médio', 'Função definida por partes e parábola',
  'Durante um exercício no Campo de Instrução da Escola de Sargentos das Armas, um robô, que se encontra na origem de um sistema cartesiano ortogonal, deve passar pelos pontos A(1, 1), B(2, 0) e C(4, 4). Inicialmente, ele deve caminhar em linha reta até o ponto A. Em seguida, deve ajustar sua trajetória para deslocar-se sobre um arco parabólico, a fim de passar pelos pontos B e C. Dessa forma, o robô deve ser programado para deslocar-se sobre o gráfico da função:\nf(x) = mx, se 0 ≤ x ≤ 1\nf(x) = ax² + bx + c, se x > 1\nNesse caso, a² + b² + c² + m² é igual a:',
  ['32', '34', '36', '38', '40'], 'B',
  'O trecho reto liga a origem a A, e a parábola continua a partir de A, passando por B e C. São três pontos para três incógnitas.',
  'Reta pela origem e por A(1, 1): m = 1\nParábola por A, B e C:\na + b + c = 1\n4a + 2b + c = 0\n16a + 4b + c = 4\nSubtraindo: 3a + b = −1 e 12a + 2b = 4 (ou 6a + b = 2) → 3a = 3 → a = 1, b = −4, c = 4\na² + b² + c² + m² = 1 + 16 + 16 + 1 = 34',
  'Sem tempo: subtraia as equações duas a duas para eliminar c. Confira: f(x) = x² − 4x + 4 = (x − 2)², vértice em B(2, 0).')
q(2026, 2, 'Fácil', 'Logaritmo e área de trapézio',
  'A figura representa o gráfico da função f: ℝ*₊ → ℝ definida por f(x) = log₂ x. A área da região sombreada é numericamente igual a:',
  ['10', '12', '16', '18', '20'], 'B',
  'A região sombreada é um trapézio: bases verticais f(2) e f(8), altura 8 − 2 no eixo x.',
  'f(2) = log₂ 2 = 1 e f(8) = log₂ 8 = 3\nTrapézio de bases 1 e 3 e altura 6\nÁrea = (1 + 3)/2 · 6 = 12',
  'Sem tempo: o lado de cima é a corda tracejada (reta), não a curva. É trapézio puro.',
  fig='2026_2', figalt='Gráfico de log na base 2 com o trapézio sombreado entre x = 2 e x = 8, abaixo da corda que liga os pontos da curva.')
q(2026, 3, 'Médio', 'Soluções inteiras positivas (combinação)',
  'A ESA oferece as qualificações militares nas armas de Infantaria, Cavalaria, Artilharia, Engenharia e Comunicações. O fuzil, o carro de combate, o obuseiro, as máquinas de engenharia e os rádios são objetos que caracterizam essas armas, respectivamente. A fim de divulgar o Exército Brasileiro, a ESA montará uma exposição com pelo menos um objeto de cada arma, num total de 12 objetos. Se a ESA possui objetos em número suficiente e os objetos de cada arma são idênticos, de quantas maneiras diferentes a exposição poderá ser montada se ela será em linha e obedecendo ao espaço reservado, conforme o esquema (Infantaria, Artilharia, Cavalaria, Engenharia, Comunicações)?',
  ['165', '215', '330', '495', '615'], 'C',
  'A ordem das armas é fixa; só importa quantos objetos de cada arma. É contar soluções de x₁ + x₂ + x₃ + x₄ + x₅ = 12 com cada xᵢ ≥ 1.',
  'x₁ + x₂ + x₃ + x₄ + x₅ = 12, xᵢ ≥ 1\nTroca yᵢ = xᵢ − 1 ≥ 0: y₁ + ... + y₅ = 7\nBolinhas e barras: 7 bolinhas e 4 barras → C(11, 4) = 330',
  'Sem tempo: “pelo menos um” → C(n − 1, k − 1) = C(11, 4) = 330.',
  fig='2026_3', figalt='Esquema da exposição em linha: Infantaria, Artilharia, Cavalaria, Engenharia e Comunicações.')
q(2026, 4, 'Difícil', 'Teorema de Menelaus',
  'Em um triângulo equilátero (ΔDEF) de perímetro igual a 60 cm, traça-se um segmento de reta com origem no ponto médio do lado DE até o ponto R, que se encontra sobre o prolongamento do segmento EF (no sentido de E para F), sendo FR = 15 cm. Assim, o valor correto da medida de F até o ponto de interseção com o lado DF é:',
  ['30 cm', '24 cm', '15 cm', '8 cm', '6 cm'], 'E',
  'A reta MR corta os três lados (ou prolongamentos) do triângulo DEF: é o cenário do teorema de Menelaus.',
  'Lado: 60/3 = 20 cm. M é o ponto médio de DE (DM = ME = 10); ER = 20 + 15 = 35; P = interseção com DF\nMenelaus: (DM/ME) · (ER/RF) · (FP/PD) = 1\n1 · (35/15) · (FP/PD) = 1 → FP/PD = 3/7\nFP + PD = 20 → FP = 20 · 3/10 = 6 cm',
  'Sem tempo: Menelaus é “dar a volta no triângulo”: vértice, ponto, vértice, ponto... e o produto das razões dá 1.')
q(2026, 5, 'Médio', 'Conjuntos e probabilidade',
  'Visando à preparação para a MAREXAER, um número x de alunos da ESA foi selecionado para uma pesquisa sobre a preferência por três modalidades esportivas:\nBasquete: 28\nFutebol: 48\nVôlei: 32\nBasquete e Futebol: 16\nBasquete e Vôlei: 14\nFutebol e Vôlei: 20\nBasquete, Futebol e Vôlei: 6\nA probabilidade de se escolher um aluno que tenha preferência por, no máximo, uma modalidade analisada, entre os x alunos selecionados, é igual a 21/40. Nessas condições, o número de alunos entre os x selecionados que não manifestaram interesse por qualquer das modalidades analisadas é:',
  ['12', '16', '24', '32', '40'], 'B',
  '“No máximo uma” = exatamente uma ou nenhuma. Monte o diagrama de Venn e chame de n os que não gostam de nenhuma.',
  'Só basquete: 28 − 16 − 14 + 6 = 4; só futebol: 48 − 16 − 20 + 6 = 18; só vôlei: 32 − 14 − 20 + 6 = 4 → exatamente uma: 26\nPelo menos uma: 28 + 48 + 32 − 16 − 14 − 20 + 6 = 64 → x = 64 + n\n(26 + n)/(64 + n) = 21/40\n1040 + 40n = 1344 + 21n → 19n = 304 → n = 16',
  'Sem tempo: teste as alternativas: n = 16 → 42/80 = 21/40 ✓.')
q(2026, 6, 'Fácil', 'Estatística (média, moda e mediana)',
  'Um professor de Matemática aplicou uma prova com 5 questões, valendo 1 ponto cada uma, a 25 alunos. O gráfico relaciona o número de alunos às notas obtidas: nota 1: 4 alunos; nota 2: 6; nota 3: 5; nota 4: 7; nota 5: 3. A soma da média, da moda e da mediana das notas obtidas pelos alunos é igual a:',
  ['9,15', '9,96', '8,35', '8,15', '8,59'], 'B',
  'Média ponderada pelas frequências; moda = nota mais frequente; mediana = 13ª nota em ordem (25 alunos).',
  'Média: (1·4 + 2·6 + 3·5 + 4·7 + 5·3)/25 = 74/25 = 2,96\nModa: nota 4 (7 alunos)\nMediana: acumulado 4, 10, 15 → a 13ª nota é 3\nSoma: 2,96 + 4 + 3 = 9,96',
  'Sem tempo: com 25 dados a mediana é o 13º. Some as frequências até passar de 13.',
  fig='2026_6', figalt='Gráfico de barras: nota 1 com 4 alunos, nota 2 com 6, nota 3 com 5, nota 4 com 7 e nota 5 com 3.')
q(2026, 7, 'Médio', 'Polinômios (raiz conhecida)',
  'As raízes do polinômio p(x) = 2x³ − mx² + 17x − 6 são a, b e 2, com a > b. Nesse caso, é correto afirmar que aᵇ é igual a:',
  ['1', '√2', '2', '√3', '4'], 'D',
  'Como 2 é raiz, p(2) = 0 dá m. Depois divida por (x − 2) e resolva o 2º grau.',
  'p(2) = 16 − 4m + 34 − 6 = 0 → m = 11\n2x³ − 11x² + 17x − 6 = (x − 2)(2x² − 7x + 3)\n2x² − 7x + 3 = 0 → x = 3 ou x = 1/2\na = 3, b = 1/2 → aᵇ = 3^(1/2) = √3',
  'Sem tempo: Girard no produto: 2 · a · b = 6/2 = 3 → ab = 3/2. Com a = 3, b = 1/2.')
q(2026, 8, 'Médio', 'Volume de esferas e PG',
  'Um cilindro, cujo raio da base mede 20 cm, possui água em seu interior até a altura de 10 cm. Três esferas metálicas (E1, E2 e E3, nessa ordem) possuem os raios com medidas que seguem uma progressão geométrica. O raio da esfera E1 mede 3 cm. Quando essas esferas são colocadas no interior do cilindro, o nível da água sobe 6,57 cm. Assim, pode-se afirmar que o volume da esfera E2 é igual a:',
  ['36π cm³', '72π cm³', '180π cm³', '240π cm³', '288π cm³'], 'E',
  'O volume das três esferas é igual ao volume de água deslocado (cilindro de raio 20 e altura 6,57).',
  'Água deslocada: π · 20² · 6,57 = 2628π\nRaios 3, 3q, 3q² → volumes (4/3)π · 27 · (1 + q³ + q⁶) = 36π(1 + q³ + q⁶)\n36(1 + q³ + q⁶) = 2628 → 1 + q³ + q⁶ = 73 → q³ = 8 → q = 2\nRaio de E2: 6 → V = (4/3)π · 216 = 288π cm³',
  'Sem tempo: 1 + 8 + 64 = 73: reconheça as potências de 2 ao cubo.')
q(2026, 9, 'Médio', 'Lei dos senos e área do triângulo',
  'O pelotão de obras da ESA recebeu a missão de calcular a área de um terreno triangular ABC (figura). Os pontos A e B foram acessados normalmente, mas o ponto C estava dentro de uma área minada, inacessível. O comandante do pelotão mediu os ângulos CÂB e CB̂A e a distância AB, obtendo, respectivamente, α, β e a. Qual a área do triângulo encontrada pelo comandante?',
  ['a² · sen α · sen β / (2 sen(α + β))', 'a² · sen α / (sen α + sen β)', 'a² · sen β / (sen α + sen β)', 'a² · sen(α + β) / (2 sen α · sen β)', 'a² · sen(α + β) / (sen α · sen β)'], 'A',
  'Ache o lado AC pela lei dos senos e use Área = (1/2) · AB · AC · sen Â.',
  'Ĉ = 180° − α − β → sen Ĉ = sen(α + β)\nLei dos senos: AC/sen β = AB/sen Ĉ → AC = a · sen β / sen(α + β)\nÁrea = (1/2) · a · AC · sen α = a² · sen α · sen β / (2 sen(α + β))',
  'Sem tempo: confira com α = β = 60° e a = 1 (equilátero): (3/4)/(2 · √3/2) = √3/4 ✓.',
  fig='2026_9', figalt='Triângulo ABC com base AB e vértice C acima.')
q(2026, 10, 'Fácil', 'Geometria de posição no paralelepípedo',
  'Observe o paralelepípedo ABCDEFGH (figura). Marque a única alternativa correta entre as afirmações abaixo:',
  ['As retas BE e FG são coplanares.', 'Os vértices A, B e G não definem um plano.', 'As retas BC e EF são ortogonais.', 'As retas AE e BF são reversas.', 'Os vértices C, E, H e G pertencem a um mesmo plano.'], 'C',
  'Ortogonais = reversas que formam 90°. Desloque uma das retas paralelamente até encontrar a outra e veja o ângulo.',
  'BC é aresta vertical; EF é paralela a AB (horizontal) → ângulo entre BC e AB é 90° e elas não se cortam: ortogonais ✓\nA: BE está no plano da base e FG sai dele sem cortar BE → reversas (falsa)\nB: três pontos não colineares sempre definem um plano (falsa)\nD: AE e BF são paralelas, logo coplanares (falsa)\nE: C, H e G estão na face de cima; E está embaixo (falsa)',
  'Sem tempo: três pontos não alinhados SEMPRE determinam um plano. Elimine a B na hora.',
  fig='2026_10', figalt='Paralelepípedo com a face da frente ABCD e a face de trás EFGH, com A e B embaixo, D e C em cima.')
q(2026, 11, 'Difícil', 'Logaritmos e PG (soma)',
  'Se log₍¹⁰⁸√(1/3)₎ ∜3, log₍¹⁸√3₎ √3 e log(√10)⁻⁶ formam, nessa ordem, uma PG, qual o valor aproximado da soma dos 8 primeiros termos? (As bases são a raiz de índice 108 de 1/3 e a raiz de índice 18 de 3.)',
  ['−20,25', '20,25', '25,25', '−25,25', '−23,25'], 'A',
  'Escreva tudo como potência de 3 (ou de 10) e use log_(b^p) (b^q) = q/p.',
  '1º termo: base 3^(−1/108), logaritmando 3^(1/4) → (1/4)/(−1/108) = −27\n2º termo: base 3^(1/18), logaritmando 3^(1/2) → (1/2)/(1/18) = 9\n3º termo: log 10^(−3) = −3\nPG: −27, 9, −3, ... com razão q = −1/3\nS₈ = −27 · (1 − (1/3)⁸)/(1 + 1/3) = −20,25 · (1 − 1/6561) ≈ −20,25',
  'Sem tempo: S∞ = a₁/(1 − q) = −27/(4/3) = −20,25, e S₈ já está praticamente nesse valor.')
q(2026, 12, 'Fácil', 'Probabilidade sem reposição',
  'Um baralho possui 52 cartas, divididas em 4 naipes (ouros, copas, paus e espadas), cada um com 13 cartas: 9 numéricas de “2 a 10”, Valete (J), Dama (Q), Rei (K) e Ás (A). A probabilidade de a primeira carta retirada ser um REI e a segunda carta NÃO ser REI nem DAMA é:',
  ['44/663', '45/663', '176/663', '48/663', '50/663'], 'A',
  'Sem reposição: depois de tirar um rei, sobram 51 cartas, com 3 reis e 4 damas.',
  '1ª carta rei: 4/52\n2ª carta nem rei nem dama: 51 − 3 − 4 = 44 cartas → 44/51\nP = (4/52) · (44/51) = 176/2652 = 44/663',
  'Sem tempo: 176/663 é a armadilha (não simplificou o 4/52 = 1/13).')
q(2026, 13, 'Fácil', 'Função modular',
  'A frequência de pessoas em um pequeno shopping pode ser expressa pela função f(x) = 700 + |225 − 15x|, sendo 1 ≤ x ≤ 30, em que x representa o dia do mês e f(x) a quantidade de pessoas que frequentam o shopping nesse dia. Avalie as afirmações em verdadeiro (V) ou falso (F):\nI. O dia mais frequentado nesse shopping é o 30º dia.\nII. O dia menos frequentado nesse shopping é o 15º dia.\nIII. No 15º dia, a quantidade de pessoas que frequentou esse shopping é zero.\nIV. No dia 30, a quantidade de pessoas que frequentou esse shopping foi de 225.\nV. No dia 25, a quantidade de pessoas que frequentou esse shopping foi de 850.\nA sequência correta é:',
  ['V – V – F – F – F', 'F – F – V – V – F', 'V – F – F – V – F', 'F – F – V – V – V', 'V – V – F – F – V'], 'E',
  'O módulo zera em x = 15 (225 − 15x = 0). Ali f é mínima; nos extremos do intervalo, f é máxima.',
  'f(15) = 700 + 0 = 700 (mínimo) → II V e III F\nf(1) = 700 + 210 = 910 e f(30) = 700 + 225 = 925 (máximo) → I V e IV F\nf(25) = 700 + |225 − 375| = 700 + 150 = 850 → V V\nSequência: V – V – F – F – V',
  'Sem tempo: |algo| ≥ 0, então f nunca é menor que 700. Isso já mata III e IV.')
q(2026, 14, 'Médio', 'Elipse (propriedade refletora)',
  'A figura representa uma mesa de sinuca em forma elíptica de focos F₁ e F₂ e distância focal igual a 8. A sinuca possui uma única caçapa, localizada em F₂. Um jogador deseja jogar nessa caçapa a bola que se encontra no ponto A, mas não consegue fazer isso diretamente, pois existe uma bola em B entre A e F₂. Ele resolve fazer uma “tabela”: jogar a bola na parede da sinuca para que ela reflita em direção a F₂. Considerando que o sistema cartesiano tem origem no centro da elipse e que o ponto A tem coordenadas (−2, −2), qual das equações dá a direção para que o jogador cumpra seu objetivo?',
  ['2x + y + 8 = 0', '3x − y + 12 = 0', 'x + 2y + 6 = 0', 'x + y + 4 = 0', '3x − 2y + 2 = 0'], 'D',
  'Na elipse, todo raio que passa por um foco reflete na borda e vai para o outro foco. Basta mirar passando por F₁.',
  'Distância focal 2c = 8 → c = 4 → F₁(−4, 0) e F₂(4, 0)\nReta por A(−2, −2) e F₁(−4, 0): inclinação (0 + 2)/(−4 + 2) = −1\ny − 0 = −1 · (x + 4) → x + y + 4 = 0',
  'Sem tempo: substitua A e F₁ nas alternativas: só a D zera nos dois pontos.',
  fig='2026_14', figalt='Elipse centrada na origem com os focos F1 e F2 no eixo x; a bola A abaixo e à esquerda e a bola B entre A e F2.')

# ===== ESA 2025 (Concurso de Admissão 2025 aos CFGS 2026/27) - questões 1, 4 e 10 anuladas =====
q(2025, 2, 'Fácil', 'Paridade',
  'Sabendo-se que x é um número inteiro positivo e par e y é um número inteiro positivo e ímpar, analise as assertivas:\nI - x + y é um número ímpar.\nII - 2x + 3y é um número ímpar.\nIII - 3x + 2y é um número ímpar.\nIV - (x − y)² é um número ímpar.\nMarque a alternativa correta:',
  ['Todas as assertivas estão corretas.', 'Somente II e III estão corretas.', 'Somente I, II e IV estão corretas.', 'Somente I e II estão corretas.', 'Somente II e IV estão corretas.'], 'C',
  'Par + ímpar = ímpar; par + par = par; qualquer múltiplo de par é par; ímpar ao quadrado é ímpar.',
  'I: par + ímpar = ímpar ✓\nII: 2x é par e 3y é ímpar → ímpar ✓\nIII: 3x é par e 2y é par → par ✗\nIV: x − y é ímpar → (ímpar)² é ímpar ✓\nCorretas: I, II e IV',
  'Sem tempo: teste x = 2 e y = 1: 3, 7, 8, 1. Só o 8 é par.')
q(2025, 3, 'Fácil', 'Distância de ponto a reta',
  'Um Pelotão de Infantaria está no terreno representado pelo sistema de coordenadas (figura). Sua localização é o ponto P(3, 2). A Avenida “A” corta os eixos em (0, 9) e (12, 0), em km. Em que distância o Pelotão se encontra da Avenida “A”?',
  ['3,8 km', '2,7 km', '3,6 km', '2,4 km', '2,8 km'], 'A',
  'Escreva a equação da avenida pela forma segmentária e aplique a fórmula da distância de ponto a reta.',
  'Reta: x/12 + y/9 = 1 → 3x + 4y − 36 = 0\nd = |3 · 3 + 4 · 2 − 36|/√(3² + 4²) = |−19|/5 = 3,8 km',
  'Sem tempo: d = |ax₀ + by₀ + c|/√(a² + b²). Com 3 e 4 no denominador, aparece o 5.',
  fig='2025_3', figalt='Plano cartesiano em km com a Avenida A cortando o eixo y em 9 e o eixo x em 12, e o ponto P em (3, 2).')
q(2025, 5, 'Fácil', 'Equação do 2º grau (relações de Girard)',
  'Considere a equação x² − (9/4)x + m = 0. Sabendo que uma das raízes é o dobro da outra, marque a alternativa que apresenta o produto do numerador pelo denominador de m.',
  ['72', '36', '24', '18', '12'], 'A',
  'Chame as raízes de r e 2r e use soma = 9/4 e produto = m.',
  'Soma: r + 2r = 9/4 → r = 3/4\nProduto: m = r · 2r = 2 · 9/16 = 9/8\nNumerador × denominador: 9 · 8 = 72',
  'Sem tempo: raízes 3/4 e 3/2. Produto 9/8.')
q(2025, 6, 'Médio', 'Sistema linear (SPI)',
  'Dado o sistema linear nas incógnitas x, y e z, determine o(s) valor(es) de t, t ∈ ℝ, para que seja um sistema possível e indeterminado (SPI):\n2x + y + 8z = −2\n4x + 5y + z = 5\n6x + 3y + (t² − 1)z = t − 1',
  ['t = −5', 't = −1', 't = 0', 't = 1', 't = 5'], 'A',
  'SPI exige determinante zero E que as equações não se contradigam. Compare a 3ª equação com 3 vezes a 1ª.',
  '3ª − 3 · 1ª: (t² − 1 − 24)z = t − 1 + 6 → (t² − 25)z = t + 5\nPara não ter solução única: t² − 25 = 0 → t = 5 ou t = −5\nt = 5: 0 · z = 10 → impossível (SI)\nt = −5: 0 · z = 0 → sempre vale → SPI',
  'Sem tempo: det = 0 dá dois candidatos; o que zera também o lado direito é o SPI.')
q(2025, 7, 'Médio', 'Conjuntos e probabilidade',
  'A Seção de Educação Física da ESA fez uma pesquisa entre 60 alunos sobre a preferência entre 3 modalidades: basquete (B), futebol (F) e vôlei (V). B: 27; F: 20; V: 25; B e F: 5; B e V: 8; F e V: 7; B, F e V: 2. Escolhendo-se aleatoriamente um aluno entre os 60 pesquisados, qual a probabilidade de ele preferir, no máximo, uma modalidade esportiva?',
  ['0,7333...', '0,7', '0,6555...', '0,4333...', '0,6'], 'A',
  '“No máximo uma” inclui quem gosta de exatamente uma E quem não gosta de nenhuma.',
  'Pelo menos uma: 27 + 20 + 25 − 5 − 8 − 7 + 2 = 54 → nenhuma: 60 − 54 = 6\nSó B: 27 − 5 − 8 + 2 = 16; só F: 20 − 5 − 7 + 2 = 10; só V: 25 − 8 − 7 + 2 = 12 → 38\nNo máximo uma: 38 + 6 = 44\nP = 44/60 = 0,7333...',
  'Sem tempo: 0,6333 (38/60) é a armadilha de esquecer os que não gostam de nenhuma.')
q(2025, 8, 'Fácil', 'Lógica (contrapositiva)',
  'Durante a prova de um concurso, um candidato deparou-se com a proposição composta P: “Se o candidato não foi eliminado da prova, então ele estudou e foi aprovado.” Com base em Noções de Lógica, pode-se afirmar que:',
  ['Se ele não estudou e não foi aprovado, então o candidato foi eliminado da prova.', 'O candidato foi eliminado da prova e ele estudou ou foi reprovado.', 'Se ele não estudou ou foi aprovado, então o candidato foi eliminado da prova.', 'Ele não estudou ou não foi aprovado, então o candidato não foi eliminado da prova.', 'Se ele não estudou ou não foi aprovado, então o candidato foi eliminado da prova.'], 'E',
  'p → q equivale a ~q → ~p (contrapositiva). A negação de “estudou E foi aprovado” é “não estudou OU não foi aprovado”.',
  'p: não foi eliminado; q: estudou e foi aprovado\nContrapositiva: ~q → ~p\n~q = não estudou ou não foi aprovado (De Morgan)\n~p = foi eliminado\n“Se ele não estudou ou não foi aprovado, então foi eliminado.”',
  'Sem tempo: contrapositiva = inverte e nega. Na negação, o “e” vira “ou”.')
q(2025, 9, 'Médio', 'PG infinita (quadrados inscritos)',
  'O lado de um quadrado mede 4 cm. Unindo os pontos médios de seus lados, obtém-se um novo quadrado. Unindo os pontos médios do novo quadrado, obtém-se outro quadrado, e assim sucessivamente. Calcule a soma dos perímetros, em centímetros, de todos os quadrados citados:',
  ['8 + 16√2', '16 + 8√2', '16 + 32√2', '32 + 16√2', '64 + 32√2'], 'D',
  'O lado do novo quadrado é a hipotenusa de um triângulo de catetos l/2 e l/2, ou seja, l/√2. Os perímetros formam uma PG de razão 1/√2.',
  'Lado novo = √((l/2)² + (l/2)²) = l/√2 → razão q = √2/2\nPerímetros: 16, 16/√2, 8, ...\nS = 16/(1 − √2/2) = 32/(2 − √2) = 32(2 + √2)/2 = 32 + 16√2',
  'Sem tempo: racionalize multiplicando por (2 + √2).')
q(2025, 11, 'Médio', 'Equação logarítmica (domínio)',
  'Observe a equação real (1/2) log₂(x + 5) + (1/2) log₂(x + 8) = 1/2. Sobre a equação, pode-se afirmar que:',
  ['Seu conjunto solução é o conjunto vazio.', 'Seu conjunto solução só possui uma raiz real irracional.', 'Seu conjunto solução possui exatamente três raízes reais.', 'Seu conjunto solução possui duas raízes reais, uma racional e a outra irracional.', 'A soma de suas raízes produz um número real e racional.'], 'B',
  'Multiplique por 2, junte os logs em um só e no fim confira a condição de existência: x > −5.',
  'log₂[(x + 5)(x + 8)] = 1 → (x + 5)(x + 8) = 2\nx² + 13x + 38 = 0 → x = (−13 ± √17)/2\n(−13 + √17)/2 ≈ −4,44 > −5 ✓\n(−13 − √17)/2 ≈ −8,56 < −5 ✗ (não serve)\nUma única raiz, irracional',
  'Sem tempo: equação de log sempre pede a checagem do domínio no final.')
q(2025, 12, 'Fácil', 'Determinante 3×3',
  'Considere a matriz real de linhas (x − 1, 2, 3), (−4, 3, 2) e (4, 5, 3). Sabendo-se que seu determinante é igual a −57 e que x ∈ ℝ, pode-se concluir que x é:',
  ['Um número negativo.', 'Um número múltiplo de 4.', 'Um número divisor de 9.', 'Um número primo.', 'Um número que possui 2 divisores inteiros.'], 'D',
  'Desenvolva pela primeira linha (Laplace) e iguale a −57.',
  'det = (x − 1)(3 · 3 − 2 · 5) − 2(−4 · 3 − 2 · 4) + 3(−4 · 5 − 3 · 4)\n= −(x − 1) + 40 − 96 = −x − 55\n−x − 55 = −57 → x = 2\n2 é primo',
  'Sem tempo: Sarrus também resolve. E cuidado: 2 tem 4 divisores inteiros (±1 e ±2).')
q(2025, 13, 'Difícil', 'Permutação circular',
  'O COTER é formado por 8 Comandos Militares: CMO, CMP, CMNE, CMN, CMSE, CML, CMS e CMA. Para caracterizar essa situação, foi criado um slogan circular como o da figura. Permutando-se as siglas dos Comandos Militares e sabendo que CMA e CMO devem ficar juntas e CMNE e CMSE devem ficar separadas, quantos slogans diferentes podem ser formados?',
  ['720', '960', '1440', '2520', '5040'], 'B',
  'As siglas ficam em círculo: permutação circular (n − 1)!. Junte CMA e CMO num bloco e tire os casos em que CMNE e CMSE ficam juntas.',
  'CMA e CMO juntas: 7 elementos em círculo → (7 − 1)! · 2 = 1440\nCMNE e CMSE também juntas: 6 elementos → (6 − 1)! · 2 · 2 = 480\nSeparadas: 1440 − 480 = 960',
  'Sem tempo: em círculo, fixe um e permute o resto: (n − 1)!.',
  fig='2025_13', figalt='Slogan circular com o brasão da ESA no centro e as oito siglas em volta.')
q(2025, 14, 'Médio', 'Quadrado inscrito (mínimo de função quadrática)',
  'O quadrado externo tem lados de medida 5 u.c. e o segmento indicado mede x (figura). Marque a alternativa que apresenta o valor mínimo do lado do quadrado que está inscrito.',
  ['√2/2', '5√2/2', '5/2', '2/5', '1/2'], 'B',
  'Cada vértice do quadrado interno divide o lado externo em x e 5 − x. O lado interno é a hipotenusa desses dois catetos.',
  'Lado² = x² + (5 − x)² = 2x² − 10x + 25\nMínimo no vértice: x = 10/4 = 5/2\nLado² = 25/4 + 25/4 = 25/2 → lado = 5/√2 = 5√2/2',
  'Sem tempo: por simetria o mínimo ocorre nos pontos médios.',
  fig='2025_14', figalt='Quadrado de lado 5 com um quadrado inscrito girado; o segmento x vai do canto até o vértice do quadrado interno.')

# ===== ESA 2024 (Concurso de Admissão 2024 aos CFGS 2025/26) =====
q(2024, 1, 'Fácil', 'Números complexos (fórmula de De Moivre)',
  'Dado o número complexo z = 3(cos π/3 + i sen π/3), em que i é a unidade imaginária, marque a alternativa que indica a potência z⁴.',
  ['81(−1/2 − i√3/2)', '∜3 (√2/2 − i√2/2)', '81(√3/2 + i/2)', '27(−1/2 + i√3/2)', '∜3 (−√2/2 − i√2/2)'], 'A',
  'De Moivre: eleva o módulo à potência e multiplica o argumento.',
  'z⁴ = 3⁴ (cos 4π/3 + i sen 4π/3)\n= 81 (−1/2 − i√3/2)',
  'Sem tempo: módulo 3⁴ = 81 já deixa só A e C; 4π/3 está no 3º quadrante (seno e cosseno negativos).')
q(2024, 2, 'Difícil', 'Circunferência inscrita e comprimento de arco',
  'A figura mostra o triângulo ABC circunscrito a uma circunferência de centro O e raio 3 cm. Determine o perímetro da região sombreada. Considere: BÂC = 90º, α = 30º e π = 3,14.',
  ['5,495 cm', '11,495 cm', '13,345 cm', '19,345 cm', '20,017 cm'], 'D',
  'O incentro O está nas bissetrizes: OA divide o ângulo reto e OB é a bissetriz do ângulo B (α é a metade dele). A parte branca é o setor AÔB.',
  'Ângulo OÂB = 45° e OB̂A = α = 30° → AÔB = 180° − 45° − 30° = 105°\nSetor sombreado: 360° − 105° = 255°\nArco: (255/360) · 2 · 3,14 · 3 = 13,345 cm\nPerímetro: arco + 2 raios = 13,345 + 6 = 19,345 cm',
  'Sem tempo: não esqueça os dois raios no perímetro. 13,345 é a armadilha.',
  fig='2024_2', figalt='Triângulo retângulo em A com a circunferência inscrita de centro O; a região sombreada é o setor maior entre os raios na direção de A e de B.')
q(2024, 3, 'Médio', 'Binômio de Newton',
  'Sejam a ∈ ℤ e n ∈ ℕ. Sabendo que no desenvolvimento de (x + a)ⁿ o terceiro termo é igual a 60x⁴ e a soma de todos os números binomiais é igual a 64, marque a alternativa que indica o valor de a² + 2n.',
  ['13', '15', '16', '21', '37'], 'C',
  'Soma dos binomiais de ordem n é 2ⁿ. O termo geral é T(k+1) = C(n, k) · xⁿ⁻ᵏ · aᵏ.',
  '2ⁿ = 64 → n = 6\n3º termo (k = 2): C(6, 2) · x⁴ · a² = 15a²x⁴ = 60x⁴ → a² = 4\na² + 2n = 4 + 12 = 16',
  'Sem tempo: nem precisa saber o sinal de a: a pergunta pede a².')
q(2024, 4, 'Fácil', 'Soma dos coeficientes',
  'Observe o polinômio p(x) = (x³ + 2x² + 3x − 3)^(n²) · (x² + x + 1)ⁿ. Qual o valor do número natural n para que a soma dos coeficientes do polinômio seja 729?',
  ['1', '2', '4', '5', '7'], 'B',
  'A soma dos coeficientes de um polinômio é p(1).',
  'p(1) = (1 + 2 + 3 − 3)^(n²) · (1 + 1 + 1)ⁿ = 3^(n²) · 3ⁿ = 3^(n² + n)\n729 = 3⁶ → n² + n = 6 → n = 2 (n natural)',
  'Sem tempo: soma dos coeficientes = troque x por 1.')
q(2024, 5, 'Fácil', 'Conjuntos e probabilidade',
  'Entre os 120 militares da 1ª Bateria de Obuses, 50 são habilitados no idioma Inglês, 65 no idioma Espanhol e 20 não são habilitados nem em Inglês nem em Espanhol. Sorteando aleatoriamente um destes militares, qual a probabilidade de se selecionar alguém habilitado em ambos os idiomas?',
  ['0,1', '0,125', '0,15', '0,175', '0,2'], 'B',
  'n(I ∪ E) = n(I) + n(E) − n(I ∩ E).',
  'Habilitados em pelo menos um: 120 − 20 = 100\n100 = 50 + 65 − n(ambos) → n(ambos) = 15\nP = 15/120 = 0,125',
  'Sem tempo: 50 + 65 = 115 e só cabem 100. O excesso (15) são os dois idiomas.')
q(2024, 6, 'Médio', 'Progressão geométrica (frações de figuras)',
  'As figuras foram desenhadas segundo uma progressão geométrica (figura). Seguindo este padrão, qual é a fração que representa a região não sombreada da FIGURA 8?',
  ['1/512', '1/256', '1/128', '127/128', '255/256'], 'E',
  'Conte a fração sombreada em cada figura: ela cai pela metade a cada passo.',
  'Figura 1: 1/2 sombreada\nFigura 2: 2 de 8 triângulos = 1/4\nFigura 3: 4 de 32 triângulos = 1/8\nPG de razão 1/2: Figura n sombreada = (1/2)ⁿ\nFigura 8: sombreada 1/256 → não sombreada 1 − 1/256 = 255/256',
  'Sem tempo: a pergunta é a parte NÃO sombreada. 1/256 é a armadilha.',
  fig='2024_6', figalt='Figuras 1, 2 e 3: quadrados divididos em triângulos, com a parte preta caindo pela metade a cada figura; a Figura 8 aparece em branco.')
q(2024, 7, 'Fácil', 'Geometria espacial de posição',
  'Sobre o estudo da Geometria Espacial de Posição, analise as assertivas:\nI- Se duas retas de um plano, distintas e concorrentes, são paralelas a outro plano, então os dois planos são paralelos entre si.\nII- Se um sistema linear é classificado como possível e indeterminado, então as retas que o constituem são ditas coincidentes.\nIII- Duas ou mais retas são coplanares quando existe um plano que contém todas elas.\nIV- Quando uma reta é perpendicular a um plano, todos os planos que a contêm são perpendiculares a este plano.\nV- Projeção ortogonal de um segmento sobre um plano: pode ser um segmento ou um ponto.\nMarque a alternativa correta:',
  ['Apenas os itens I, II e V são verdadeiros.', 'Apenas os itens II e V são falsos.', 'Os itens III, IV e V não são verdadeiros.', 'Todos os itens são verdadeiros.', 'Apenas o item I é verdadeiro.'], 'D',
  'Revise os teoremas clássicos de paralelismo e perpendicularismo entre planos.',
  'I: verdadeira (critério de paralelismo de planos)\nII: verdadeira (no sistema 2×2, SPI = retas coincidentes)\nIII: verdadeira (definição de coplanares)\nIV: verdadeira (critério de perpendicularismo de planos)\nV: verdadeira (se o segmento é perpendicular ao plano, vira ponto)\nTodas verdadeiras',
  'Sem tempo: a V pega quem esquece o caso do segmento perpendicular ao plano (projeção = ponto).')
q(2024, 8, 'Médio', 'Arco duplo (tangente)',
  'A ESA terá que elevar a cumeeira do telhado de sua garagem do ponto “C” para o ponto “B”, de modo que a inclinação α do telhado seja dobrada (figura). Sabe-se que AD = 5 m, CD = 1 m e CÂD = α. Em quantos metros, aproximadamente, a cumeeira do telhado deverá ser elevada?',
  ['1,02', '1,08', '1,15', '1,18', '1,21'], 'B',
  'tg α = CD/AD. A nova altura BD vem de tg 2α = BD/AD, com a fórmula do arco duplo.',
  'tg α = 1/5\ntg 2α = 2 tg α/(1 − tg² α) = (2/5)/(24/25) = 5/12\nBD = 5 · 5/12 = 25/12 ≈ 2,08 m\nElevação: BD − CD = 2,08 − 1 ≈ 1,08 m',
  'Sem tempo: dobrar o ângulo NÃO dobra a tangente: tg 2α = 2tg α/(1 − tg² α).',
  fig='2024_8', figalt='Garagem com telhado: A na beirada, D no meio da laje, C a 1 m acima de D e B mais acima, na mesma vertical.')
q(2024, 9, 'Médio', 'Função quadrática e reta',
  'Numa competição de tiro, a trajetória do alvo foi dada por f(t) = −(2/9)t² + (4/3)t, em que t é o tempo, em segundos, e f(t) é a altura do alvo, em km. Após um segundo, e do mesmo local de onde o alvo foi lançado, o atirador inclinou sua arma 45º, realizou um disparo retilíneo e acertou o alvo. Qual a altura do alvo quando ele foi atingido?',
  ['1,6 km', '1,7 km', '1,8 km', '1,9 km', '2,0 km'], 'E',
  'O disparo é uma reta de inclinação 45° (coeficiente angular 1) que começa em t = 1 no chão: g(t) = t − 1. Iguale com a parábola.',
  '−(2/9)t² + (4/3)t = t − 1\nMultiplicando por −9: 2t² − 12t = −9t + 9 → 2t² − 3t − 9 = 0\nt = (3 ± 9)/4 → t = 3 (t > 1)\nAltura: f(3) = −2 + 4 = 2,0 km',
  'Sem tempo: tg 45° = 1, então a reta é y = t − 1.')
q(2024, 10, 'Médio', 'Combinação (identidade de Vandermonde)',
  'O Batalhão de Comando e Serviços da ESA é composto por n homens e m mulheres. O Comandante deve formar um grupamento com r militares, r ≤ n e r ≤ m. Assim, o número de grupamentos que podem ser formados é dado por (C(a, b) indica o número binomial “a sobre b”):',
  ['Σ (k = 0 até r) C(n, k) · C(m, r − k)', 'Σ (k = 0 até r) C(m, k) · C(m, r − k)', 'Σ (k = 0 até r) C(n, k) · C(m, r)', 'Σ (k = 0 até r) C(n, k) · C(n, r − k)', 'Σ (k = 0 até r) C(n, k) · C(m, k)'], 'A',
  'Separe pelos casos: k homens e r − k mulheres, com k indo de 0 a r.',
  'Grupamento com k homens: C(n, k) modos\nCompletar com r − k mulheres: C(m, r − k) modos\nSomando todos os casos: Σ C(n, k) · C(m, r − k), k = 0 até r\n(Isso dá C(n + m, r): identidade de Vandermonde)',
  'Sem tempo: os índices de baixo precisam somar r (k + r − k), e cada binomial usa um grupo diferente (n e m).')
q(2024, 11, 'Fácil', 'Determinante 2×2 (autovalores)',
  'Em engenharia de controle, os engenheiros avaliam o comportamento do sistema pelas raízes do polinômio dado por det(A − λI) = 0. Dada a equação det([[2, 1], [1, 2]] − [[λ, 0], [0, λ]]) = 0, os valores de λ que satisfazem a igualdade são:',
  ['λ₁ = 1 + 2i; λ₂ = 1 − 2i', 'λ₁ = −2; λ₂ = −2', 'λ₁ = 1; λ₂ = 3', 'λ₁ = 2; λ₂ = 2', 'λ₁ = 1; λ₂ = 1'], 'C',
  'Subtraia as matrizes e calcule o determinante 2×2 (diagonal principal menos secundária).',
  'A − λI = [[2 − λ, 1], [1, 2 − λ]]\ndet = (2 − λ)² − 1 = 0 → 2 − λ = ±1\nλ = 1 ou λ = 3',
  'Sem tempo: a soma dos autovalores é o traço (2 + 2 = 4) e o produto é o determinante (4 − 1 = 3): 1 e 3.')
q(2024, 12, 'Médio', 'Probabilidade sem reposição',
  'Em uma urna existem 10 bolas vermelhas, 06 bolas azuis e 08 bolas brancas, idênticas exceto pela cor. Retirando as bolas uma a uma, por sorteio e sem reposição, é correto afirmar que:',
  ['Retirando 11 bolas da urna, certamente uma das bolas sorteadas será vermelha.', 'Retirando 3/4 das bolas da urna, certamente uma das bolas sorteadas será azul.', 'A probabilidade de que as duas primeiras bolas sorteadas sejam brancas é maior que 1/10.', 'A probabilidade de que as três primeiras bolas sorteadas tenham cores distintas é de 0,125.', 'A probabilidade de que a primeira bola sorteada seja branca é de 1/4.'], 'C',
  'Para “certamente”, pense no pior caso. Para as probabilidades, multiplique as frações sem reposição.',
  'A: há 14 bolas não vermelhas; 11 podem ser todas não vermelhas (falsa)\nB: 3/4 de 24 = 18 = exatamente as não azuis (falsa)\nC: (8/24) · (7/23) = 7/69 ≈ 0,101 > 0,1 (verdadeira)\nD: 3! · 10 · 6 · 8/(24 · 23 · 22) ≈ 0,237 (falsa)\nE: 8/24 = 1/3 (falsa)',
  'Sem tempo: 7/69 vs 1/10: compare 70 com 69. 70 > 69, então 7/69 > 1/10.')
q(2024, 13, 'Médio', 'Cone (semelhança de volumes)',
  'Um cone circular reto de altura H e raio R deverá ser seccionado por um plano α paralelo à base. A secção determina dois sólidos de mesmo volume. Qual a distância entre α e o plano da base do cone?',
  ['(∛2 − 1)/∛2 · H', '(∛2 − 1)/2 · H', '∛2/2 · H', '(∛2 + 1)/∛2 · H', '(∛2 + 1)/2 · H'], 'A',
  'O cone pequeno de cima é semelhante ao inteiro. Volume na razão k³, onde k é a razão das alturas.',
  'Cone de cima com metade do volume: (h/H)³ = 1/2 → h = H/∛2\nDistância de α à base: H − H/∛2 = (∛2 − 1)/∛2 · H',
  'Sem tempo: volumes → raiz cúbica da razão. A distância pedida é até a BASE, não até o vértice.')
q(2024, 14, 'Médio', 'Hipérbole (propriedade refletora)',
  'A figura ilustra a propriedade refletora da hipérbole: se um raio parte de um ponto A e segue em direção a F₂, ele é refletido pela hipérbole, no ponto P, e segue em direção a F₁. Considere a hipérbole 4x² − 5y² = 20 de focos F₁ e F₂, com F₁ à esquerda de F₂. Qual das retas dá a direção do raio que deve partir do ponto A(1, 3) para ser refletido no ramo da direita da hipérbole e caminhar em direção a F₁?',
  ['3x + 2y − 9 = 0', '2x + 2y − 7 = 0', 'x + 2y − 8 = 0', '2x − y + 7 = 0', 'x − 2y + 8 = 0'], 'A',
  'Pela propriedade refletora, o raio deve partir de A mirando em F₂. Ache F₂ e escreva a reta AF₂.',
  'Forma reduzida: x²/5 − y²/4 = 1 → c² = 5 + 4 = 9 → F₂(3, 0)\nReta por A(1, 3) e F₂(3, 0): inclinação (0 − 3)/(3 − 1) = −3/2\ny − 3 = −(3/2)(x − 1) → 3x + 2y − 9 = 0',
  'Sem tempo: na hipérbole c² = a² + b². Confira: A(1, 3) → 3 + 6 − 9 = 0 ✓ e F₂(3, 0) → 9 − 9 = 0 ✓.',
  fig='2024_14', figalt='Hipérbole com os ramos esquerdo e direito; o raio parte de A rumo a F2, bate no ramo direito em P e segue para F1.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'esa_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes')
