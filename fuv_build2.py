# Fuvest 2027, 2024 e 2023: questoes de Matematica da 1a fase (prova V1 / V), gabarito oficial.
# Gera fuv_q2.json. As figuras ficam em work/q<ano>f_<num>.png e foram enviadas ao prototipo (ID = /_blob/<id>).
import json, os, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
PDF = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads/'
ID = {'2023_36': 'e774464311ca646d55a26df368919297', '2023_58': 'e9bbf6f911ae1950540dff443386be92', '2023_86': '52e7b076c98ad7d590ed7379baed5f25',
      '2023_88': '8d263dc06aa113c5c78bf6f4f5e9719f', '2023_89': '2edd6a121b95f20a649aa641551dd4fb', '2024_13': 'bd57e14bc082c712ef6d31cd91112afd',
      '2024_31': 'efa59fb5bbfa0bda11adbc498d63a64f', '2024_35': 'f40183f0c85edfc2a7f7a6ead1deba3c', '2024_49': '03e04a76eca453ab9081cf0b54877ba2',
      '2024_59': '40029237d43727014144e149bf26a33b', '2024_60A': '4d7fe0954b0e9aea9632546dbceffe80', '2024_60B': '33243a515dc8022c6a93b4f0bae8752f',
      '2024_60C': '12b91328db88897c011240f7822de3d3', '2024_60D': 'd1fa4937e7fc0de8094e08d493774023', '2024_60E': 'ffe8b3ab215cd1c9fc10fcb0efbecbb4',
      '2024_63': 'd53bfd63ed079a7080b0cee00b05a05b', '2024_84': '56ccab769910724ba7ddeba7a649832f', '2024_85': '7be2a9ecaa665ddd0f68400572508448',
      '2027_31': 'a361bfc98094b9e6807b277b6ade90bc', '2027_35': 'ed5094aa96e54ae11cb46f1c027dd4ba'}
FILES = {k: 'q%sf_%s' % tuple(k.split('_')) for k in ID}


def gab(f, cols):
    """Le a coluna da prova V/V1 do gabarito oficial (pdftotext -layout)."""
    t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout
    rows = {}
    for line in t.split('\n'):
        p = line.split()
        if len(p) >= 4 and p[0].isdigit():
            i = 1; l = ''
            while i < len(p) and not p[i].isdigit(): l += p[i]; i += 1
            rows.setdefault(int(p[0]), l)
            if i < len(p):
                n = int(p[i]); i += 1; l = ''
                while i < len(p) and not p[i].isdigit(): l += p[i]; i += 1
                rows.setdefault(n, l)
        if 'CORRESPOND' in line: break
    return rows


G = {2027: gab(PDF + 'fuvest2027-fase1-gabarito-retificado.pdf', 1), 2024: gab(PDF + 'fuvest2024_gabarito.pdf', 1),
     2023: gab(PDF + 'fuvest2023_gabarito_primeira_fase.pdf', 1)}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt='', imgs=None):
    assert G[year][num] == letter, (year, num, G[year][num], letter)
    Q.append(dict(exam='Fuvest', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCDE'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig else '', figalt=figalt,
                  imgs=['/_blob/' + ID[i] for i in imgs] if imgs else [], credit=''))


# ===== 2027 (Prova V1, 01/11/2026) =====
q(2027, 31, 'Médio', 'Trigonometria (tangente) e porcentagem',
  'Um telhado simétrico de duas águas foi construído em uma casa de 12 m de frente por 20 m de profundidade. A inclinação das telhas em relação à linha que passa pelas paredes é de 17,6%. Inclinação (i%) em termos de porcentagem é comum na área de construção civil e é calculada da seguinte forma: i = (x / y) · 100, em que x é uma distância vertical e y a respectiva distância horizontal, conforme imagens a seguir.\nCom o passar do tempo, em dias de fortes chuvas, a casa começou a apresentar infiltrações no telhado. Um técnico foi chamado para tentar resolver o problema e constatou que, para o tipo específico de telhas utilizado na construção, a inclinação estava incorreta. Desse modo, uma solução para resolver o problema das infiltrações é aumentar a inclinação do telhado para 25°.\nConsiderando essa solução, em quantos metros, aproximadamente, a cumeeira deverá se elevar, em relação à altura anterior, com essa mudança na inclinação do telhado?\nNote e adote: sen 25° ≅ 0,42; cos 25° ≅ 0,91; tg 25° ≅ 0,47',
  ['0,44', '1,06', '1,76', '2,82', '2,94'], 'C',
  'O telhado é simétrico: cada água cobre metade da frente, 6 m na horizontal. A altura da cumeeira é o cateto oposto; a inclinação em % e a tangente do ângulo são a mesma razão x/y.',
  'Distância horizontal de cada água: y = 12 / 2 = 6 m\nAltura atual: 17,6% de 6 → x = 0,176 · 6 = 1,056 m\nNova altura com 25°: tg 25° = x / 6 → x = 6 · 0,47 = 2,82 m\nElevação: 2,82 − 1,056 ≈ 1,76 m',
  'Sem tempo: inclinação em % é a tangente vezes 100. Faça 6 · (0,47 − 0,176) = 6 · 0,294 ≈ 1,76. A profundidade de 20 m é distração.',
  fig='2027_31', figalt='Casa com telhado de duas águas e a cumeeira no topo. Na visão frontal, a frente mede 12 m e um triângulo retângulo marca a altura x, a distância horizontal y e a inclinação i%.')
q(2027, 32, 'Médio', 'Progressão geométrica e base 3',
  'Em um campeonato de cartas, foi adotado o seguinte sistema de pontuação: quem vence a primeira rodada ganha 1 ponto e, a partir da segunda rodada, a pontuação é o triplo daquela da rodada anterior. Desse modo, o vencedor da primeira rodada ganha 1 ponto, o vencedor da segunda ganha 3 pontos, quem vencer na terceira ganha 9, e assim até o final do campeonato. O jogador pontua somente se vencer a rodada.\nConsiderando que um jogador acumulou 820 pontos durante todo o campeonato, quantas rodadas ele ganhou?',
  ['2', '3', '4', '5', '6'], 'C',
  'Os prêmios são potências de 3 (1, 3, 9, 27, 81, 243, 729, ...), cada uma valendo no máximo uma vez. Escrever 820 como soma de potências de 3 distintas é escrever 820 na base 3, e essa escrita é única.',
  'Potências de 3: 1, 3, 9, 27, 81, 243, 729\nMaior que cabe em 820: 729. Sobram 820 − 729 = 91\nMaior que cabe em 91: 81. Sobram 10\nMaior que cabe em 10: 9. Sobra 1, que é 3⁰\n820 = 729 + 81 + 9 + 1 = 3⁶ + 3⁴ + 3² + 3⁰\nSão 4 parcelas: ele venceu 4 rodadas (a 1ª, a 3ª, a 5ª e a 7ª).',
  'Sem tempo: tire sempre a maior potência de 3 que cabe (algoritmo guloso). 729, 81, 9 e 1: quatro vitórias.')
q(2027, 34, 'Médio', 'Função exponencial (paridade e valor numérico)',
  'Considere a equação f(x) = (2e^(x²) + C) / (3C · e^(−x²/2)), em que f é uma função real para todo número real x e uma constante C > 0. Com base na função f e na constante C, pode-se afirmar:',
  ['f(0) = 1 e f(x) = 0, para algum número real x e para C = 1.', 'f(0) = 1 e f(x) = f(−x), para todo número real x e para um C > 0.',
   'f(0) > 1 e f(x) < f(−x), para todo número real x e para todo C > 0.', 'f(1) < 0 e f(x) = f(−x), para algum número real x e para C = 1.',
   'f(1) = 0 e f(x) > f(−x), para todo número real x e para algum C > 0.'], 'B',
  'x só aparece como x², então f(−x) = f(x) para todo x: a função é par. Além disso, com C > 0, numerador e denominador são sempre positivos, logo f(x) > 0 sempre.',
  'Paridade: (−x)² = x², então f(−x) = f(x) para todo x real (isso elimina C e E)\nSinal: e^(algo) > 0 e C > 0, logo f(x) > 0 sempre (elimina A, D e E)\nf(0) = (2e⁰ + C) / (3C · e⁰) = (2 + C) / (3C)\nf(0) = 1 ⟺ 2 + C = 3C ⟺ C = 1, que é um C > 0\nLogo vale B: f(0) = 1 e f(x) = f(−x), para todo x e para um C > 0 (C = 1).',
  'Sem tempo: viu só x² na fórmula, a função é par (f(x) = f(−x)). Exponencial nunca é zero nem negativa. Sobra B.')
q(2027, 35, 'Difícil', 'Sistemas lineares (linearidade)',
  'Em um laboratório, um pesquisador realiza experimentos sobre um circuito elétrico composto por fios e resistores ideais não necessariamente iguais, conforme a imagem a seguir.\nQuando se colocam fontes de tensão tal que (c₁, c₂) = (5, 10) Volts, verifica-se que (x, y) = (5, 3) Volts. Repete-se o experimento com (c₁, c₂) = (3, 3) Volts, para medir (x, y) = (1, 2) Volts. Quando se coloca (c₁, c₂) = (2, 1) Volts, quanto deve valer 5(x + y), em Volts?',
  ['7', '10', '1', '5', '2'], 'A',
  'Um circuito só com resistores ideais é linear: a saída de uma combinação de entradas é a mesma combinação das saídas. Basta escrever (2, 1) como combinação de (5, 10) e (3, 3).',
  'Procure a e b com a · (5, 10) + b · (3, 3) = (2, 1)\n5a + 3b = 2\n10a + 3b = 1\nSubtraindo: 5a = −1 → a = −1/5\n3b = 2 − 5a = 2 + 1 = 3 → b = 1\nSaída: (x, y) = −1/5 · (5, 3) + 1 · (1, 2) = (−1 + 1; −0,6 + 2) = (0; 1,4)\n5(x + y) = 5 · 1,4 = 7',
  'Sem tempo: só interessa a soma s = x + y. As somas medidas são 8 e 3. (2, 1) = −1/5 · (5, 10) + (3, 3), então s = −8/5 + 3 = 7/5 e 5s = 7.',
  fig='2027_35', figalt='Circuito com fios e vários resistores entre dois trilhos, com as fontes c1 e c2 nas pontas e as tensões x (embaixo) e y (em cima) indicadas por setas.')
q(2027, 37, 'Médio', 'Matemática financeira e grandezas (energia)',
  'Um motorista está decidindo entre comprar um carro a gasolina ou um elétrico. No modelo elétrico, a ficha de especificação informa que, para manter uma velocidade constante de 100 km/h, o sistema opera com uma diferença de potencial de 400 V e uma corrente de 80 A.\nDados adicionais:\n• Preço do carro a gasolina: R$ 120.000,00.\n• Preço do carro elétrico: R$ 160.000,00.\n• Uso mensal e perfil: o motorista percorre 2.000 km por mês, mantendo uma velocidade média de 100 km/h.\n• Custo da gasolina: R$ 0,50 por km rodado para o perfil descrito.\n• Tarifa de energia elétrica: R$ 0,80 por kWh.\nNa comparação entre os dois modelos, considerando os dados apresentados e um tempo de posse do carro de 5 anos, é correto afirmar que, em termos financeiros,\nNote e adote: P = ΔE / Δt e P = V · i. Desprezar eventuais variações no preço da gasolina e da energia elétrica no período de cinco anos analisado.',
  ['o carro elétrico é o mais atrativo com bônus governamental de pelo menos R$ 11.000,00.', 'o carro elétrico é o mais atrativo com bônus governamental de pelo menos R$ 8.000,00.',
   'o carro elétrico é o mais atrativo com bônus governamental de pelo menos R$ 5.000,00.', 'o carro elétrico é o mais atrativo, independentemente de bônus governamental.',
   'o carro elétrico não é o mais atrativo, independentemente de bônus governamental.'], 'A',
  'Compare o custo total em 5 anos (compra + uso). A potência dá a energia gasta por hora; o tempo rodando sai de distância ÷ velocidade.',
  'Potência: P = V · i = 400 · 80 = 32 000 W = 32 kW\nTempo por mês: 2 000 km ÷ 100 km/h = 20 h\nEnergia por mês: 32 kW · 20 h = 640 kWh → 640 · 0,80 = R$ 512,00\nGasolina por mês: 2 000 · 0,50 = R$ 1 000,00\nEm 5 anos (60 meses): elétrico 160 000 + 60 · 512 = R$ 190 720; gasolina 120 000 + 60 · 1 000 = R$ 180 000\nDiferença: R$ 10 720 a favor da gasolina. O elétrico só compensa com bônus de pelo menos R$ 10 720, ou seja, dos valores das alternativas, R$ 11 000.',
  'Sem tempo: o elétrico economiza 1 000 − 512 = 488 por mês, 29 280 em 5 anos, mas custa 40 000 a mais. Faltam 10 720: bônus de 11 mil.')

# ===== 2024 (Prova V, 19/11/2023) =====
q(2024, 13, 'Difícil', 'Matrizes (produto de matrizes)',
  'Matrizes podem ser usadas para se obter informações sobre uma rede social. Para compreender como isso pode ser feito, consideremos como exemplo uma pequena rede social formada por 4 pessoas: P₁, P₂, P₃, P₄. A matriz associada a essa rede social é a matriz 4 × 4 M da figura.\nO valor 1 (um) na posição a₃₂ (linha 3, coluna 2) da matriz significa que a pessoa P₃ segue a pessoa P₂, ao passo que o valor 0 (zero) na posição a₂₄ (linha 2, coluna 4) significa que a pessoa P₂ não segue a pessoa P₄. O valor 0 (zero) será atribuído às posições aᵢᵢ. O significado do valor da posição bₘₙ da matriz produto M × M = M² é a quantidade de conexões da pessoa Pₘ até a pessoa Pₙ passando exatamente por uma pessoa, diferente delas duas, que chamaremos de conexão de grau 2.\nDessa forma, os valores das posições da matriz M² podem refletir o alcance da rede social, suas potencialidades e fraquezas, a influência de certos membros dela, dentre outros aspectos.\nCom relação à rede social apresentada, é correto afirmar que:\nNote e adote: a posição bₘₙ da matriz produto M × M = M² é dada pela expressão bₘₙ = aₘ₁a₁ₙ + aₘ₂a₂ₙ + aₘ₃a₃ₙ + aₘ₄a₄ₙ.',
  ['Existem 5 pares de pessoas diferentes (Pᵢ ≠ Pⱼ) que não possuem conexões de grau 2.', 'Existem 6 pares de pessoas diferentes (Pᵢ ≠ Pⱼ) que possuem apenas uma conexão de grau 2.',
   'Existem 3 pares de pessoas diferentes (Pᵢ ≠ Pⱼ) que possuem 2 conexões de grau 2 diferentes.', 'Existem 3 pessoas que possuem conexões de grau 2 com todas as outras pessoas da rede social.',
   'Existe apenas 1 pessoa Pᵢ (i ≠ 3) tal que Pᵢ e P₃ seguem-se mutuamente.'], 'B',
  'Calcule M² e conte, fora da diagonal, quantas posições valem 0, 1 e 2. Um atalho: a linha m de M² é a soma das linhas de M das pessoas que Pₘ segue.',
  'Linhas de M: L1 = (0 1 0 1), L2 = (0 0 1 0), L3 = (1 1 0 1), L4 = (1 0 1 0)\nP₁ segue P₂ e P₄: linha 1 de M² = L2 + L4 = (1 0 2 0)\nP₂ segue P₃: linha 2 = L3 = (1 1 0 1)\nP₃ segue P₁, P₂ e P₄: linha 3 = L1 + L2 + L4 = (1 1 2 1)\nP₄ segue P₁ e P₃: linha 4 = L1 + L3 = (1 2 0 2)\nFora da diagonal: zeros em b₁₂, b₁₄, b₂₃, b₄₃ → 4 pares (A falsa)\nValor 1 em b₂₁, b₂₄, b₃₁, b₃₂, b₃₄, b₄₁ → 6 pares (B verdadeira)\nValor 2 em b₁₃ e b₄₂ → 2 pares (C falsa)',
  'Sem tempo: monte M² somando linhas (quem eu sigo me “empresta” a linha dele). Conte os 1 fora da diagonal: 6.',
  fig='2024_13', figalt='Matriz M 4 por 4. Linha 1: 0, 1, 0, 1. Linha 2: 0, 0, 1, 0. Linha 3: 1, 1, 0, 1. Linha 4: 1, 0, 1, 0.')
q(2024, 31, 'Difícil', 'Geometria espacial (cilindro e segmento circular)',
  'O reservatório de um caminhão-pipa tem a forma de um cilindro circular reto com eixo horizontal e dimensões internas de 6 metros de comprimento e 2 metros de diâmetro. Uma escola contratou o serviço do caminhão-pipa para abastecer sua caixa d’água. Após o abastecimento, o motorista percebeu que o reservatório do caminhão estava cheio até 3/4 de sua altura, conforme ilustrado na figura.\nQual foi o volume, em metros cúbicos, de água utilizada para abastecer a caixa d’água da escola, sabendo que o reservatório do caminhão estava cheio antes do abastecimento?',
  ['2π − √3/4', '2π − 3√3/2', '2π + 3√3/2', '4π + √3/4', '4π + 3√3/2'], 'B',
  'A água usada é o volume da parte que ficou vazia: um segmento circular no topo da seção, de altura 2 − 1,5 = 0,5 m, vezes o comprimento de 6 m.',
  'Raio r = 1 m. A água está a 1,5 m do fundo, ou seja, 0,5 m acima do centro.\nA corda da superfície fica a 0,5 do centro: cos(θ/2) = 0,5/1 → θ/2 = 60° → ângulo central θ = 120° = 2π/3\nÁrea do segmento vazio = setor − triângulo = (1/2)r²θ − (1/2)r² sen θ\n= (1/2)(2π/3) − (1/2)(√3/2) = π/3 − √3/4\nVolume usado = 6 · (π/3 − √3/4) = 2π − 3√3/2 m³',
  'Sem tempo: o topo vazio tem 1/4 da altura, mas menos de 1/4 do volume (6π/4 ≈ 4,7 m³), porque o círculo é mais estreito em cima. 2π − 3√3/2 ≈ 6,28 − 2,60 ≈ 3,7: só B é menor que 4,7.',
  fig='2024_31', figalt='Caminhão-pipa com reservatório cilíndrico deitado; a seção circular mostra a água ocupando 3/4 da altura.')
q(2024, 33, 'Médio', 'Porcentagem e unidades',
  'Uma empresa farmacêutica produz certo medicamento, o qual é formado por quatro componentes, conforme indicado na tabela I. O custo do grama de cada um dos componentes desse medicamento também é apresentado nessa tabela.\nTabela I (quantidade em mg; custo em R$/g): Componente A: 200 mg, R$ 700/g. Componente B: 70 mg, R$ 500/g. Componente C: 130 mg, R$ 300/g. Componente D: 100 mg, R$ 120/g.\nPara a produção do próximo lote do medicamento, a empresa terá um gasto diferente para fabricá-lo, pois os custos de alguns componentes sofreram alterações, conforme mostra a tabela II.\nTabela II (variação no custo): A: +7%. B: −5%. C: 0%. D: +10%.\nQual é o aumento, em reais, no custo do medicamento?\nNote e adote: considere que os outros custos de produção permaneceram inalterados.',
  ['9,25', '12,00', '12,75', '36,00', '86,00'], 'A',
  'Primeiro o custo de cada componente (converta mg para g), depois aplique a variação percentual de cada um e some as variações.',
  'Converter: 200 mg = 0,2 g; 70 mg = 0,07 g; 130 mg = 0,13 g; 100 mg = 0,1 g\nCustos: A = 0,2 · 700 = 140; B = 0,07 · 500 = 35; C = 0,13 · 300 = 39; D = 0,1 · 120 = 12\nVariações: A: +7% de 140 = +9,80; B: −5% de 35 = −1,75; C: 0; D: +10% de 12 = +1,20\nAumento: 9,80 − 1,75 + 1,20 = R$ 9,25',
  'Sem tempo: a armadilha é somar as porcentagens (7 − 5 + 10 = 12%). Cada % vale sobre o custo do seu componente.')
q(2024, 34, 'Difícil', 'Estatística (moda, mediana, média e amplitude) e contagem',
  'Os conceitos de moda, mediana, média e amplitude definem medidas utilizadas para estudar um conjunto de informações numéricas. Por exemplo, na lista de 5 números (2, 2, 4, 8, 14), temos que a moda é igual a 2, a mediana é igual a 4, a média é igual 6 e a amplitude é igual a 12.\nAssinale a alternativa que representa a quantidade de listas de 5 números inteiros positivos que cumprem a condição: moda = mediana = média = amplitude = 23.',
  ['8', '9', '11', '22', '44'], 'A',
  'Ordene a lista: a ≤ b ≤ c ≤ d ≤ e. Mediana 23 dá c = 23; média 23 dá soma 115; amplitude 23 dá e = a + 23; moda 23 exige o 23 repetido mais vezes que qualquer outro número.',
  'c = 23 e a + b + d + e = 115 − 23 = 92, com e = a + 23 → b + d = 69 − 2a\nTrês 23 não dá: a + e = 46 e e − a = 23 levariam a a = 11,5. Então o 23 aparece exatamente 2 vezes, e os outros números são todos diferentes.\nCaso b = 23 (lista a, 23, 23, d, a+23): d = 46 − 2a, com 23 < d < a + 23 → 23 < 46 − 2a e 46 − 2a < a + 23 → 7,67 < a < 11,5 → a = 8, 9, 10, 11: 4 listas\nCaso d = 23 (lista a, b, 23, 23, a+23): b = 46 − 2a, com a < b < 23 → a < 46 − 2a < 23 → 11,5 < a < 15,33 → a = 12, 13, 14, 15: 4 listas\nTotal: 4 + 4 = 8 listas. Ex.: (8, 23, 23, 30, 31) e (15, 16, 23, 23, 38).',
  'Sem tempo: o 23 tem de aparecer 2 vezes (3 vezes dá a = 11,5). Separe “23 em b e c” e “23 em c e d”: 4 valores de a em cada caso.')
q(2024, 35, 'Médio', 'Contagem (princípio multiplicativo) e simetria',
  'Um relógio digital utiliza os numerais da figura para representar um determinado horário. Esse relógio está colocado sobre uma mesa de vidro, de forma que o vidro reflete o horário em sua superfície. A figura mostra um exemplo dessa situação (18:02 aparece refletido como 18:05).\nDe 00:00 até as 23:59, quantas vezes o vidro refletirá um horário válido?',
  ['96', '360', '540', '640', '960'], 'B',
  'A reflexão na mesa vira cada algarismo de cabeça para baixo (simetria em relação a um eixo horizontal), sem trocar a ordem. Só servem algarismos cujo reflexo ainda é um algarismo, e o horário refletido também precisa existir.',
  'Reflexos válidos: 0→0, 1→1, 2→5, 3→3, 5→2, 8→8 (4, 6, 7 e 9 viram símbolos que não são algarismos)\nDezena da hora: 0, 1 ou 2; mas 2 vira 5 e “5x” horas não existe → só 0 ou 1: 2 opções\nUnidade da hora (com dezena 0 ou 1, qualquer uma serve): 0, 1, 2, 3, 5, 8 → 6 opções\nDezena dos minutos (0 a 5): 0, 1, 2, 3, 5, e os reflexos 0, 1, 5, 3, 2 também ≤ 5 → 5 opções\nUnidade dos minutos: 6 opções\nTotal: 2 · 6 · 5 · 6 = 360',
  'Sem tempo: liste quem “sobrevive” ao espelho de cabeça para baixo (0, 1, 2, 3, 5, 8) e multiplique as posições: 2 · 6 · 5 · 6.',
  fig='2024_35', figalt='Algarismos de 1 a 0 no estilo de relógio digital de sete segmentos e a foto de um relógio marcando 18:02 sobre um vidro, que reflete 18:05.')
q(2024, 49, 'Médio', 'Geometria plana (paralelogramo e trigonometria)',
  'No Código de Obras e Edificações da Prefeitura de São Paulo, encontra-se a regulamentação para vagas de estacionamento em um edifício para diferentes tipos de veículos. De acordo com o código, as dimensões de uma vaga de estacionamento são estabelecidas de acordo com o tipo de veículo (largura × comprimento, em metros): automóvel 2,20 × 4,50; carro para pessoa com deficiência 3,70 × 5,00; moto 1,00 × 2,00; utilitário 2,50 × 5,50; caminhão leve 3,10 × 8,00.\nNa figura, é apresentada parte de um projeto de garagem para um edifício. Foram projetadas vagas para automóveis e uma vaga para moto, no formato de paralelogramo, com ângulo α de medida 60°. (A imagem não está em escala.)\nApós a vaga da moto, restou um espaço na garagem. Os responsáveis pela obra estão avaliando a possibilidade de colocar algum objeto que possa ser utilizado pelos condôminos do edifício. Qual a medida do segmento destacado (tracejado) nesse espaço?\nNote e adote: cos 60° = 0,5; sen 60° = √3/2',
  ['0,75 m', '1,15 m', '1,25 m', '2,20 m', '2,25 m'], 'C',
  'Nos paralelogramos, a largura fica na horizontal e o comprimento no lado inclinado a 60°. Cada lado inclinado “avança” comprimento · cos 60° na horizontal. Compare onde termina a última vaga de automóvel em cima (na parede) com onde termina a moto embaixo.',
  'Lado inclinado do automóvel: 4,50 m, avanço horizontal 4,50 · cos 60° = 2,25 m\nEmbaixo, as duas vagas de automóvel ocupam 2 · 2,20 = 4,40 m; em cima, a 2ª vaga termina 2,25 m mais à direita, na parede: parede em 4,40 + 2,25 = 6,65 m\nA moto começa no pé da última linha inclinada (4,40 m) e tem largura 1,00 m na horizontal: termina em 5,40 m\nSegmento tracejado: 6,65 − 5,40 = 1,25 m',
  'Sem tempo: o “avanço” do lado de 4,5 m a 60° é metade dele, 2,25. O espaço é 2,25 − 1,00 (largura da moto) = 1,25.',
  fig='2024_49', figalt='Tabela de dimensões das vagas e projeto da garagem: duas vagas de automóvel em paralelogramo com ângulo alfa de 60 graus, a vaga da moto e um segmento tracejado entre a moto e a parede.')
q(2024, 59, 'Médio', 'Função exponencial e função inversa (logaritmo)',
  'Considere a função f, dada por f(x) = bˣ, com b > 0, b ≠ 1 e x ∈ ℝ, e a sua inversa f⁻¹. A figura destaca dois pontos, um pertencente ao gráfico de f, (3, 27/125), e outro ao gráfico de f⁻¹, (9/25, k). Determine b + k.',
  ['5/6', '1', '6/5', '13/5', '18/5'], 'D',
  'O ponto (3, 27/125) está na exponencial e dá a base. O ponto (9/25, k) está na inversa, então (k, 9/25) está em f: bᵏ = 9/25.',
  'f(3) = b³ = 27/125 = (3/5)³ → b = 3/5\nf⁻¹(9/25) = k ⟺ f(k) = 9/25 ⟺ (3/5)ᵏ = (3/5)² → k = 2\nb + k = 3/5 + 2 = 13/5',
  'Sem tempo: 27/125 é (3/5)³ e 9/25 é (3/5)². Na inversa, x e y trocam de lugar: k = 2.',
  fig='2024_59', figalt='Gráficos de uma exponencial decrescente e da sua inversa, com os pontos (9/25, k) e (3, 27/125) destacados.')
q(2024, 60, 'Fácil', 'Sistema linear (interpretação gráfica)',
  'Considere o sistema linear { x + 2y = 4 ; 3x − y = 5 }. Assinale a alternativa que representa graficamente esse sistema.',
  ['Gráfico A', 'Gráfico B', 'Gráfico C', 'Gráfico D', 'Gráfico E'], 'E',
  'Cada equação é uma reta; a solução do sistema é o ponto de encontro. Procure as interseções com os eixos e o ponto comum.',
  'Resolver: da 1ª, x = 4 − 2y. Na 2ª: 3(4 − 2y) − y = 5 → 12 − 7y = 5 → y = 1 e x = 2. Encontro em (2, 1).\nReta x + 2y = 4: passa por (0, 2) e (4, 0), decrescente\nReta 3x − y = 5: passa por (0, −5) e (5/3, 0), crescente e bem inclinada (coeficiente angular 3)\nO único gráfico com essas duas retas cruzando em (2, 1) é o E.',
  'Sem tempo: ache só os pontos com x = 0: y = 2 numa reta e y = −5 na outra. Confira o encontro em (2, 1).',
  imgs=['2024_60A', '2024_60B', '2024_60C', '2024_60D', '2024_60E'])
q(2024, 63, 'Difícil', 'Progressão geométrica e logaritmo',
  'Uma Árvore Pitagórica é uma figura plana que é construída por etapas. Na Etapa 1, ela começa com um quadrado de lado 1 cm. Na Etapa 2, constroem-se dois quadrados acima do quadrado da Etapa 1, de tal forma que a medida de seus lados seja igual à medida dos catetos do triângulo retângulo isósceles que possui hipotenusa igual ao lado do quadrado da Etapa 1. Na Etapa 3, aplica-se a Etapa 2 em cada um dos novos quadrados obtidos, e assim por diante. Ou seja, em cada nova etapa, aplica-se a etapa anterior em cada um dos novos quadrados obtidos. A figura exibe as quatro primeiras etapas da construção da Árvore Pitagórica.\nA partir de qual etapa da construção o lado de cada um dos novos quadrados obtidos fica, pela primeira vez, menor do que 1 décimo de milésimo do lado do quadrado da Etapa 1?\nNote e adote: log₁₀ 2 = 0,3',
  ['26', '27', '28', '29', '30'], 'C',
  'No triângulo retângulo isósceles de hipotenusa L, cada cateto mede L/√2. Então, a cada etapa, o lado é multiplicado por 1/√2: os lados formam uma PG.',
  'Lado na etapa n: ℓₙ = (1/√2)ⁿ⁻¹ = 2^(−(n−1)/2)\nCondição: ℓₙ < 10⁻⁴ ⟺ 2^((n−1)/2) > 10⁴\nAplicando log: ((n − 1)/2) · 0,3 > 4 ⟺ n − 1 > 26,67\nMenor inteiro: n − 1 = 27, logo n = 28',
  'Sem tempo: a cada 2 etapas o lado cai pela metade. 10⁻⁴ ≈ 2^(−13,3), então são 13,3 · 2 ≈ 26,7 “passos” depois da Etapa 1: Etapa 28.',
  fig='2024_63', figalt='Árvore Pitagórica nas etapas 1 a 4: um quadrado na base e, a cada etapa, dois quadrados menores apoiados sobre cada quadrado novo.')
q(2024, 84, 'Fácil', 'Leitura de gráfico (estatística)',
  'O Atlas da Violência, publicado em 2019 e organizado pelo Instituto de Pesquisa Econômica Aplicada e Fórum Brasileiro de Segurança Pública, apresenta um estudo para melhor compreender a violência no país. Os dados que ali constam referem-se ao período de 2007 a 2017. Um dos capítulos desse documento trata, especificamente, da violência contra a mulher. O gráfico mostra a evolução da taxa de homicídios de mulheres (equivalente ao número de homicídios por 100 mil mulheres), de 2007 a 2017, no Brasil e nas três unidades federativas com as menores taxas em 2017.\nDe acordo com os dados apresentados, é correto afirmar:',
  ['Dentre as unidades federativas citadas, a que teve maior decréscimo na taxa de homicídios de mulheres no período entre 2014 e 2017 foi São Paulo.',
   'As três unidades federativas indicadas tiveram um decréscimo na taxa de homicídios de mulheres em 2017 quando comparada com a taxa de 2007.',
   'A taxa de homicídios de mulheres no Brasil em 2017 é maior que a soma das taxas das três unidades federativas apresentadas neste mesmo ano.',
   'Dentre as unidades federativas apontadas, a que apresentou a maior taxa de homicídios de mulheres em 2017 é Santa Catarina, superando a taxa registrada nos demais estados da região Sul.',
   'Dentre as unidades federativas mencionadas, a maior redução na taxa de homicídios de mulheres, entre 2016 e 2017, registrada na pesquisa ocorreu no Distrito Federal.'], 'E',
  'Leia os valores aproximados de cada linha nos anos citados e teste cada alternativa. Cuidado com afirmações que vão além dos dados do gráfico.',
  'A) 2014 → 2017: DF ≈ 4,1 → 2,9 (queda ≈ 1,2); SP ≈ 2,7 → 2,2 (queda ≈ 0,5). A maior queda é do DF: falsa\nB) Santa Catarina: ≈ 2,3 em 2007 e ≈ 3,1 em 2017, aumentou: falsa\nC) 2017: Brasil ≈ 4,7; soma DF + SC + SP ≈ 2,9 + 3,1 + 2,2 = 8,2: falsa\nD) SC é a maior das três em 2017, mas o gráfico não traz os outros estados do Sul: não dá para concluir\nE) 2016 → 2017: DF ≈ 4,1 → 2,9, a maior redução (SC fica estável e SP cai pouco): verdadeira',
  'Sem tempo: olhe o último trecho do gráfico (2016 a 2017). A linha que mais despenca é a laranja, do Distrito Federal.',
  fig='2024_84', figalt='Gráfico de linhas de 2007 a 2017 com a taxa de homicídios de mulheres: Brasil em torno de 4 a 4,7; Distrito Federal oscilando e caindo para cerca de 2,9 em 2017; Santa Catarina perto de 3; São Paulo caindo de cerca de 3 para 2,2.')
q(2024, 85, 'Médio', 'Sequências (números triangulares e oblongos)',
  'Números figurados são números que expressam o total de pontos em certas configurações geométricas. Um exemplo de números figurados são os triangulares, os quais são números naturais que podem ser representados geometricamente na forma de um triângulo. Os quatro primeiros números triangulares estão ilustrados na figura I (1, 3, 6, 10). Apesar de o número 1 não representar um triângulo, ele é considerado um número triangular.\nOutro exemplo de número figurado é o número oblongo, o qual representa o total de pontos de um quadro retangular em que o número de colunas é uma unidade a mais do que o número de linhas. Os quatro primeiros números oblongos estão ilustrados na figura II (2, 6, 12, 20). Apesar de o número 2 não representar um quadro retangular, ele é considerado um número oblongo.\nA respeito de números triangulares e números oblongos, assinale a alternativa correta.',
  ['162 é o 15º número triangular.', 'O 13º número triangular é primo e o 30º número oblongo é ímpar.', '156 não é um número oblongo, nem triangular.',
   '210 é um número triangular e oblongo.', 'A diferença entre dois números triangulares consecutivos são termos de uma progressão geométrica.'], 'D',
  'Fórmulas: o n-ésimo oblongo é Oₙ = n(n + 1) (n linhas e n + 1 colunas) e o n-ésimo triangular é a metade disso, Tₙ = n(n + 1)/2 (soma 1 + 2 + ... + n).',
  'A) T₁₅ = 15 · 16 / 2 = 120, e não 162: falsa\nB) T₁₃ = 13 · 14 / 2 = 91 = 7 · 13, não é primo (e O₃₀ = 30 · 31 é par): falsa\nC) 156 = 12 · 13 = O₁₂, é oblongo: falsa\nD) 210 = 20 · 21 / 2 = T₂₀ e 210 = 14 · 15 = O₁₄: verdadeira\nE) Tₙ₊₁ − Tₙ = n + 1: as diferenças 2, 3, 4, ... formam uma PA, não uma PG: falsa',
  'Sem tempo: oblongo é “número vezes o seguinte”; triangular é a metade de um oblongo. 210 = 14 · 15 e 420 = 20 · 21.',
  fig='2024_85', figalt='Figura I: pontos em triângulo representando 1, 3, 6 e 10. Figura II: pontos em retângulos representando 2, 6, 12 e 20.')

# ===== 2023 (Prova V, 04/12/2022) =====
q(2023, 21, 'Fácil', 'Funções (crescimento e taxa)',
  'Em uma feira de produtos orgânicos é vendido arroz a granel. A gerente da feira decidiu oferecer descontos progressivos na venda de arroz, de acordo com os seguintes critérios:\n• Quem comprar exatamente 1 kg de arroz paga R$ 5,00.\n• Quanto maior for a quantidade que o cliente comprar, maior será o total a pagar.\n• Quanto maior for a quantidade que o cliente comprar, menor será o valor por quilo.\nCada uma das alternativas listadas apresenta uma possível fórmula para o total que o cliente irá pagar, em reais, se comprar uma quantidade x, em quilos, de arroz. A única alternativa que atende aos critérios estabelecidos é:',
  ['5x²', '5√x', '5/x', '5x', '5x − x²'], 'B',
  'São três condições: f(1) = 5, f crescente (total) e f(x)/x decrescente (preço por quilo).',
  'A) 5x²: preço por quilo 5x, cresce: falha\nB) 5√x: f(1) = 5; o total cresce; preço por quilo 5√x / x = 5/√x, diminui: atende tudo\nC) 5/x: o total diminui: falha\nD) 5x: preço por quilo constante (R$ 5): falha\nE) 5x − x²: f(1) = 4: falha',
  'Sem tempo: preço por quilo = f(x)/x. Só 5√x cresce no total e cai no quilo.')
q(2023, 22, 'Fácil', 'Progressão aritmética',
  'Joana comprou um celular e dividiu o pagamento em 24 parcelas mensais que formam uma progressão aritmética crescente. As três primeiras parcelas foram de R$ 120,00, R$ 126,00 e R$ 132,00. Sabendo que, ao final, constatou-se que Joana não pagou a 19ª parcela, o valor pago por ela foi:',
  ['R$ 3.954,00', 'R$ 4.026,00', 'R$ 4.200,00', 'R$ 4.308,00', 'R$ 4.382,00'], 'D',
  'PA com a₁ = 120 e r = 6. Some as 24 parcelas e retire a 19ª.',
  'a₂₄ = a₁ + 23r = 120 + 138 = 258\nS₂₄ = (a₁ + a₂₄) · 24 / 2 = 378 · 12 = 4 536\na₁₉ = 120 + 18 · 6 = 228\nValor pago: 4 536 − 228 = R$ 4 308,00',
  'Sem tempo: a soma de uma PA é “média do primeiro com o último vezes a quantidade”: 189 · 24 = 4 536. Tire 228.')
q(2023, 24, 'Fácil', 'Razão e porcentagem (equação do 1º grau)',
  'André e Bianca possuem automóveis que podem ser abastecidos com etanol, gasolina ou uma mistura dos dois combustíveis. Em um mesmo posto de combustível, André abasteceu seu carro com 18 litros da bomba de etanol e 32 litros da bomba de gasolina; já Bianca abasteceu seu carro com 30 litros da bomba de etanol e 20 litros da bomba de gasolina. Sabendo que o valor total pago por André foi 10% maior do que o pago por Bianca, a razão entre os preços, por litro, de etanol e de gasolina é:',
  ['5/8', '2/3', '7/10', '3/4', '4/5'], 'B',
  'Chame de E e G os preços por litro. “10% maior” é multiplicar por 1,1. A equação fica homogênea e dá a razão E/G direto.',
  'André = 18E + 32G; Bianca = 30E + 20G\n18E + 32G = 1,1 · (30E + 20G) = 33E + 22G\n32G − 22G = 33E − 18E → 10G = 15E\nE/G = 10/15 = 2/3',
  'Sem tempo: teste as alternativas com G = 1. Com E = 2/3: André = 12 + 32 = 44; Bianca = 20 + 20 = 40; 44 = 1,1 · 40. Confere.')
q(2023, 36, 'Difícil', 'Potências e sistema linear (escala pitagórica)',
  'Na teoria musical, o intervalo entre duas notas é medido pela razão entre suas frequências (medidas em Hz). Na escala pitagórica, os intervalos de um tom e de um semitom correspondem, respectivamente, às razões 9/8 e 256/243. A soma de intervalos corresponde ao produto das razões. Por exemplo, no intervalo de dois tons, a razão entre as frequências é de 9/8 · 9/8 = 81/64.\nEm um instrumento afinado de acordo com a escala pitagórica, se o intervalo entre uma nota de 220 Hz e outra de 990 Hz é composto por n tons e m semitons, a soma m + n é igual a:',
  ['13', '14', '15', '16', '17'], 'C',
  'A razão total é 990/220 = 9/2. Escreva tudo em potências de 2 e de 3 e iguale os expoentes: aparece um sistema linear em n e m.',
  '990 / 220 = 9/2 = 3² · 2⁻¹\n9/8 = 3² · 2⁻³ e 256/243 = 2⁸ · 3⁻⁵\n(9/8)ⁿ · (256/243)ᵐ = 3^(2n − 5m) · 2^(8m − 3n)\nExpoente do 3: 2n − 5m = 2\nExpoente do 2: 8m − 3n = −1\nDa 1ª: n = (2 + 5m)/2. Na 2ª: 16m − 3(2 + 5m) = −2 → m = 4 e n = 11\nm + n = 15',
  'Sem tempo: no teclado, uma oitava (razão 2) tem 5 tons e 2 semitons. 990/220 = 4,5 = 4 · 9/8: duas oitavas (10 tons e 4 semitons) e mais 1 tom. n = 11, m = 4, soma 15.',
  fig='2023_36', figalt='Teclado de piano com as razões entre teclas vizinhas: 9/8, 9/8, 256/243, 9/8, 9/8, 9/8, 256/243.')
q(2023, 58, 'Médio', 'Leitura de gráfico (área sob a curva)',
  'O gráfico mostra a quantidade de emissão de CO₂ (em bilhões de toneladas) em função do ano.\nO total de emissão de CO₂, em bilhões de toneladas, entre os anos de 1950 e 1990, está entre',
  ['1 e 5.', '5 e 100.', '100 e 300.', '300 e 800.', '800 e 1000.'], 'D',
  'O gráfico dá a emissão por ano. O total do período é a soma ano a ano, que é a área sob a curva entre 1950 e 1990.',
  'Leitura: em 1950 ≈ 6 bilhões de t/ano; em 1990 ≈ 22 bilhões de t/ano\nA curva entre esses anos é quase uma reta: área ≈ trapézio\nTotal ≈ (6 + 22) / 2 · 40 = 14 · 40 = 560 bilhões de toneladas\n560 está entre 300 e 800.',
  'Sem tempo: média de ≈ 14 por ano durante 40 anos dá ≈ 560. Mesmo com erro de leitura, fica entre 300 e 800.',
  fig='2023_58', figalt='Gráfico de área da emissão total de CO2 por ano de 1750 a 2019, em bilhões de toneladas: perto de zero até 1900, cerca de 6 em 1950, cerca de 22 em 1990 e acima de 35 em 2019; a faixa de 1950 a 1990 está destacada.')
q(2023, 84, 'Fácil', 'Análise combinatória (combinações)',
  'Um professor precisa elaborar uma prova multidisciplinar que consta de duas questões de Matemática e seis de Física. Ele deve escolher questões de um banco de dados que contém três questões de Matemática e oito de Física. O número de provas distintas possíveis, sem levar em conta a ordem em que as questões aparecem, é:',
  ['42', '54', '62', '72', '84'], 'E',
  'A ordem não importa: são combinações. Escolha as de Matemática e as de Física de forma independente e multiplique.',
  'Matemática: C(3, 2) = 3\nFísica: C(8, 6) = C(8, 2) = 8 · 7 / 2 = 28\nTotal: 3 · 28 = 84 provas',
  'Sem tempo: escolher 6 de 8 é o mesmo que deixar 2 de fora: C(8, 2) = 28. Vezes 3.')
q(2023, 85, 'Médio', 'Função exponencial e logaritmo',
  'A FIFA (Federação Internacional de Futebol) implementou, em 2018, a versão mais recente do ranking das seleções. Suponha que as seleções A e B, com pontuações Pₐ e P_B, respectivamente, disputarão uma final de Copa do Mundo. A pontuação atualizada da seleção A após a partida será dada por\nPₐ\' = Pₐ + 60(Vₐ − Eₐ),\nonde Eₐ = 10^((Pₐ − P_B)/600) / (1 + 10^((Pₐ − P_B)/600)), e o valor de Vₐ depende do resultado da partida: vitória de A, Vₐ = 1; empate, Vₐ = 0,5; derrota de A, Vₐ = 0.\nSabendo que Pₐ − P_B = 360, se a seleção A vencer a partida, sua pontuação aumentará em\nNote e adote: log₁₀ 2 = 0,3',
  ['6 pontos.', '10 pontos.', '12 pontos.', '15 pontos.', '20 pontos.'], 'C',
  'Calcule o expoente (360/600 = 0,6) e use log 2 = 0,3 para descobrir que 10^0,6 = 4. Depois é só substituir.',
  'Expoente: 360 / 600 = 0,6\nlog 2 = 0,3 → 10^0,3 = 2 → 10^0,6 = 2² = 4\nEₐ = 4 / (1 + 4) = 0,8\nVitória: Vₐ = 1\nAumento: 60 · (1 − 0,8) = 60 · 0,2 = 12 pontos',
  'Sem tempo: 0,6 = 2 · 0,3, então 10^0,6 = 2² = 4. Eₐ = 4/5; o ganho é 60 · 1/5 = 12.')
q(2023, 86, 'Fácil', 'Geometria espacial (volume do cilindro)',
  'Para medir o volume de uma pedra com formato irregular, Ana utilizou um recipiente cilíndrico de raio r = 8 cm e com água até a altura de 20 cm. Após colocar a pedra no recipiente, a altura da água subiu para 23,5 cm.\nO volume da pedra é:',
  ['128π cm³', '224π cm³', '240π cm³', '282π cm³', '320π cm³'], 'B',
  'A pedra ocupa exatamente o volume de água que “subiu” (princípio de Arquimedes): um cilindro de raio 8 cm e altura 3,5 cm.',
  'Subida: 23,5 − 20 = 3,5 cm\nV = π r² h = π · 8² · 3,5 = π · 64 · 3,5 = 224π cm³',
  'Sem tempo: só a diferença de altura importa. 64 · 3,5 = 224.',
  fig='2023_86', figalt='Dois cilindros com água: no primeiro, água até 20 cm e raio r; no segundo, com a pedra no fundo, água até 23,5 cm.')
q(2023, 87, 'Fácil', 'Números primos',
  'Dado um número natural n ≥ 2, o primorial de n, denotado por n#, é o produto de todos os números primos menores que ou iguais a n. Por exemplo, 6# = 2 · 3 · 5 = 30.\nO menor número da forma n# que é maior que 2000 é:',
  ['2300', '2305', '2310', '2312', '2322'], 'C',
  'O primorial só muda quando n passa por um primo. Multiplique os primos em ordem até passar de 2000.',
  '2# = 2\n3# = 2 · 3 = 6\n5# = 6 · 5 = 30\n7# = 30 · 7 = 210\n11# = 210 · 11 = 2 310 > 2 000\nO menor primorial maior que 2000 é 2 310.',
  'Sem tempo: um primorial grande é divisível por 2, 3, 5, 7 e 11. Só 2310 termina em 0 e é múltiplo de 3 e de 7.')
q(2023, 88, 'Médio', 'Geometria plana (polígonos regulares e ângulos)',
  'Um ladrilhamento é chamado de uniforme se é composto por polígonos regulares que preenchem todo o plano sem sobreposição e, além disso, o padrão é o mesmo em cada vértice. Para classificá-los, utilizamos uma notação dada por uma sequência de números que é definida desta forma: escolhemos um vértice qualquer e indicamos o número de lados de cada polígono que contém este vértice, seguindo o sentido anti-horário, iniciando com os polígonos de menos lados, conforme os exemplos (3.3.3.3.6) e (3.6.3.6).\nA foto mostra o piso de um museu em Sevilha. A notação que representa o padrão do ladrilhamento do piso é:',
  ['(3 . 3 . 3 . 4)', '(3 . 3 . 4 . 6)', '(3 . 4 . 4 . 4)', '(3 . 4 . 4 . 6)', '(3 . 4 . 6 . 4)'], 'E',
  'Em cada vértice do piso encontram-se um triângulo, dois quadrados e um hexágono, com os quadrados separando o triângulo do hexágono. A soma dos ângulos em volta do vértice tem de dar 360°.',
  'Ângulos internos: triângulo 60°, quadrado 90°, hexágono 120°\nNo piso, em volta de cada vértice: triângulo, quadrado, hexágono, quadrado\nSoma: 60 + 90 + 120 + 90 = 360° ✓\nNotação começando pelo de menos lados e girando: (3 . 4 . 6 . 4)\nA (3.3.3.4) soma 270° e C (3.4.4.4) soma 330°: nem fecham o vértice. B e D usam a ordem errada (na foto, os triângulos não tocam os hexágonos).',
  'Sem tempo: confira 360° e a ordem. O triângulo nunca encosta no hexágono: entre eles sempre há um quadrado.',
  fig='2023_88', figalt='Exemplos de ladrilhamentos (3.3.3.3.6) e (3.6.3.6) e a foto de um piso com hexágonos vermelhos, quadrados brancos e triângulos azuis.')
q(2023, 89, 'Difícil', 'Geometria analítica (regiões e áreas)',
  'Considere a região do plano cartesiano A = {(x, y) ∈ ℝ²: |x| + |y| ≤ 1}, esboçada na figura.\nDado B = {(x, y) ∈ ℝ²: (x + 1)² + y² ≥ 1}, a área da região A ∩ B é:',
  ['2 − π/4', '2 − π/2', '4 + π/2', '4 − π/4', '2 + π/2'], 'A',
  'A é um quadrado (losango) de vértices (±1, 0) e (0, ±1). B é o lado de fora do círculo de centro (−1, 0) e raio 1. A ∩ B é o quadrado menos a parte do círculo que cai dentro dele.',
  'Área de A: diagonais 2 e 2 → (2 · 2) / 2 = 2\nO círculo tem centro no vértice (−1, 0) do quadrado, onde o ângulo é 90°\nOs lados do quadrado medem √2 > 1, e a origem está a distância 1 do centro: dentro de A fica exatamente um setor de 90° do círculo\nÁrea do setor: (1/4) · π · 1² = π/4\nA ∩ B: 2 − π/4',
  'Sem tempo: a área tem de ser menor que 2 (a área do losango). Só A e B; e o pedaço retirado é 1/4 de círculo de raio 1, π/4.',
  fig='2023_89', figalt='Região A: losango hachurado com vértices em (1, 0), (0, 1), (−1, 0) e (0, −1).')
q(2023, 90, 'Médio', 'Função logarítmica',
  'No plano cartesiano, os pontos (3, 2) e (5, 4) pertencem ao gráfico da função dada por y = log₂(ax + b). O valor de a + b é:',
  ['−8', '−6', '0', '4', '8'], 'A',
  'Substitua os dois pontos e use a definição de logaritmo: log₂ N = k ⟺ N = 2ᵏ. Sai um sistema linear simples.',
  '(3, 2): log₂(3a + b) = 2 → 3a + b = 4\n(5, 4): log₂(5a + b) = 4 → 5a + b = 16\nSubtraindo: 2a = 12 → a = 6; b = 4 − 18 = −14\na + b = 6 − 14 = −8\nConferindo: 3 · 6 − 14 = 4 > 0 e 5 · 6 − 14 = 16 > 0 (logaritmandos positivos)',
  'Sem tempo: log vira potência: 4 e 16. Sistema 3a + b = 4 e 5a + b = 16.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'fuv_q2.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes', sorted({(x['year'], x['num']) for x in Q}))
