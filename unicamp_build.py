# Unicamp (Comvest): questoes de Matematica da 1a fase (Conhecimentos Gerais), 4 alternativas, gabarito oficial.
# 2027: prova Q/Y + gabarito QY. 2026 e 2025: prova comentada da Comvest (traz a "Alternativa Correta").
# Gera unicamp_q.json. Figuras em work/q<ano>c_<num>.png, enviadas ao prototipo (ID = /_blob/<id>).
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
PDF = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads/'
ID = {}  # preenchido apos o upload: chave 'AAAA_N' -> id do blob
FILES = {}


def _ids():
    p = R + 'unicamp_ids.json'
    if os.path.exists(p):
        ID.update(json.load(open(p)))
    FILES.update({k: 'q%sc_%s' % tuple(k.split('_')) for k in ID})


_ids()


def gab(y):
    if y == 2027:
        t = subprocess.run(['pdftotext', '-layout', PDF + 'unicamp2027_gab_QY.pdf', '-'], capture_output=True, text=True).stdout
        return {int(n): l for n, l in re.findall(r'(\d+)\s+([A-D])\b', t)}
    import pymupdf
    d = pymupdf.open(PDF + 'unicamp%d_f1.pdf' % y)
    t = '\n'.join(p.get_text() for p in d)
    # na prova comentada, cada questao tem "QUESTÃO n" e, no comentario, "Alternativa Correta: X"
    out = {}
    for n, body in re.findall(r'QUESTÃO\s+(\d+)\s*\n(.*?)(?=QUESTÃO\s+\d+\s*\n|\Z)', t, re.S):
        m = re.search(r'Alternativa\s+Correta:?\s*([A-D])', body)
        if m and int(n) not in out:
            out[int(n)] = m.group(1)
    return out


G = {}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt='', imgs=None):
    if year not in G:
        G[year] = gab(year)
    if year in CHECK:
        assert CHECK[year][num] == letter, (year, num, CHECK[year][num], letter)
    if year == 2027 or num in G[year]:
        assert G[year][num] == letter, (year, num, G[year].get(num), letter)
    assert len(alts) == 4
    Q.append(dict(exam='Unicamp', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCD'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig and fig in ID else ('PENDENTE:' + fig if fig else ''), figalt=figalt,
                  imgs=['/_blob/' + ID.get(i, 'PENDENTE:' + i) for i in imgs] if imgs else [], credit=''))


# Gabaritos conferidos a mao (2026 e 2025: "Alternativa Correta" da prova comentada oficial)
CHECK = {}

# ===== Vestibular Unicamp 2027 (1a fase, prova Q/Y) =====
q(2027, 15, 'Fácil', 'Sistemas lineares',
  'Um grupo de alunos que pratica judô vendeu pizzas para ajudar a pagar os custos de uma viagem para um campeonato.\nA pizza de calabresa custava R$ 45,00 e a pizza de brigadeiro custava R$ 40,00. O total arrecadado foi de R$ 8.750,00 pela venda de 205 pizzas. Quantas pizzas de brigadeiro foram vendidas?',
  ['95.', '100.', '105.', '110.'], 'A',
  'Duas incógnitas (calabresa e brigadeiro) e duas informações (quantidade e dinheiro): um sistema linear 2 × 2.',
  'c + b = 205 e 45c + 40b = 8 750\nSe todas fossem de calabresa: 45 · 205 = 9 225\nCada brigadeiro no lugar de uma calabresa reduz R$ 5: 9 225 − 8 750 = 475\nb = 475 ÷ 5 = 95 pizzas de brigadeiro',
  'Sem tempo: método da suposição. Supõe tudo do mais caro, vê a sobra e divide pela diferença de preço (5).')
q(2027, 16, 'Médio', 'Distância entre pontos',
  'No curling, uma rodada consiste num arremesso de quatro pedras por cada equipe, de maneira alternada. Vence a rodada a equipe que tiver a pedra cujo centro está mais próximo do centro do alvo. Para calcular a pontuação da equipe vencedora, considere d a distância do centro do alvo até o centro da pedra do adversário que está mais próxima do centro do alvo. A pontuação da equipe vencedora é a quantidade de pedras dela cuja distância ao centro do alvo, medido do centro da pedra, é menor do que d.\nConsidere que o alvo é composto por círculos de raios 1, 2, 3 e 4, todos centrados na origem de um plano cartesiano, conforme indicado pela figura.\nEm uma rodada em que foram lançadas 4 pedras por cada equipe, temos a seguinte situação:\nOs centros das pedras da equipe azul estão nos pontos (1, 2), (−3/2, −1), (−2, −3), (4, −1).\nOs centros das pedras da equipe vermelha estão nos pontos (1/2, 1/5), (2, 0), (−1, 1), (2, −2).\nQual das equipes venceu essa rodada e quantos pontos foram feitos pela equipe vencedora nessa rodada?',
  ['Azul venceu com 1 ponto.', 'Azul venceu com 2 pontos.', 'Vermelho venceu com 1 ponto.', 'Vermelho venceu com 2 pontos.'], 'D',
  'A distância de (x, y) até a origem é √(x² + y²). Basta comparar os quadrados das distâncias, sem tirar raiz.',
  'Distância² até o centro:\nAzul: (1, 2) → 5; (−3/2, −1) → 3,25; (−2, −3) → 13; (4, −1) → 17\nVermelho: (1/2, 1/5) → 0,29; (2, 0) → 4; (−1, 1) → 2; (2, −2) → 8\nMais perto de todas: vermelha (0,29) → vermelho vence\nd² = melhor azul = 3,25\nPedras vermelhas com distância² < 3,25: 0,29 e 2 → 2 pontos',
  'Sem tempo: compare x² + y², nunca a raiz. A pedra azul (−3/2, −1) é a régua: 3,25.',
  fig='2027_16', figalt='Alvo de curling: círculos de raios 1, 2, 3 e 4 centrados na origem de um plano cartesiano quadriculado de −5 a 5.')
q(2027, 17, 'Difícil', 'Determinantes e gráfico de função polinomial',
  'Considere a matriz A(x) dada na figura, em que x é um número real. Você que é fã do Vestibular Unicamp deve se lembrar dela: foi assunto da questão 7 da prova de matemática da segunda fase do Vestibular Unicamp de 1987.\nA opção que melhor representa o gráfico de y = det(A(x)) é',
  ['Gráfico A', 'Gráfico B', 'Gráfico C', 'Gráfico D'], 'B',
  'Calcule o determinante pela terceira linha (ela tem um zero). Sai um polinômio de grau 3 com coeficiente líder negativo.',
  'Laplace na 3ª linha: det = 0 − 3 · M₃₂ + (1 − x) · M₃₃\nM₃₂ = (2 − x) · 9 − (−3)(−7) = 18 − 9x − 21 = −3 − 9x → −3 · (−3 − 9x) = 9 + 27x\nM₃₃ = (2 − x)(−3 − x) − (1)(−7) = x² + x + 1 → (1 − x)(x² + x + 1) = 1 − x³\ndet = −x³ + 27x + 10\nCoeficiente de x³ negativo: começa em cima à esquerda e termina embaixo à direita\ny(0) = 10 > 0; mínimo em x = −3 (y = −44) e máximo em x = 3 (y = 64): gráfico B',
  'Sem tempo: grau 3 com “−x³” → sobe pela esquerda e desce pela direita. Só o gráfico B tem esse formato.',
  fig='2027_17M', figalt='Matriz A(x) de ordem 3: primeira linha 2 − x, 1, −3; segunda linha −7, −3 − x, 9; terceira linha 0, 3, 1 − x.',
  imgs=['2027_17A', '2027_17B', '2027_17C', '2027_17D'])
q(2027, 18, 'Difícil', 'Polinômios (relações de Girard)',
  'Seja p(x) = x³ + bx² + cx + 8, com b e c números reais.\nSabendo que todas as soluções de p(x) = 0 são inteiras, o maior valor possível para b é',
  ['6.', '7.', '10.', '13.'], 'C',
  'Pelas relações de Girard, o produto das raízes é −8 e a soma é −b. Maximizar b é minimizar a soma de três inteiros cujo produto é −8.',
  'Girard: r₁ · r₂ · r₃ = −8 e r₁ + r₂ + r₃ = −b\nTrês raízes negativas (módulos com produto 8): (1, 1, 8) → soma −10; (1, 2, 4) → −7; (2, 2, 2) → −6\nUma raiz negativa: a menor soma é −8 + 1 + 1 = −6\nMenor soma possível: −10 (raízes −1, −1, −8) → b = 10\nConferindo: (x + 1)²(x + 8) = x³ + 10x² + 17x + 8 ✓',
  'Sem tempo: para a soma ficar bem negativa, ponha tudo negativo e concentre o módulo numa raiz só: −1, −1, −8.')
q(2027, 19, 'Médio', 'Funções trigonométricas (mínimo)',
  'A tábua de marés consiste em uma tabela com informações sobre o horário e a altura das marés altas e baixas em algumas localidades litorâneas. Essa informação é muito utilizada no turismo, na visitação de piscinas naturais, atividade melhor aproveitada quando a maré está baixa.\nEm um determinado dia, a tábua de maré de uma praia é modelada pela função\nA(t) = (7/10) · sen( (π/12)(2t + 3) ) + 13/10,\ncom 0 ≤ t ≤ 24 em que A(t) é a altura da maré em metros no tempo t medido em horas. Considerando essas informações, a maré estava no ponto mais baixo às',
  ['06h e 18h.', '06h30 e 18h30.', '07h e 19h.', '07h30 e 19h30.'], 'D',
  'A altura é mínima quando o seno vale −1, ou seja, quando o arco é 3π/2 + 2kπ.',
  '(π/12)(2t + 3) = 3π/2 + 2kπ\n2t + 3 = 18 + 24k\nk = 0: 2t = 15 → t = 7,5 (7h30)\nk = 1: 2t = 39 → t = 19,5 (19h30)\nAltura mínima: 13/10 − 7/10 = 0,6 m',
  'Sem tempo: seno = −1 → 2t + 3 = 18 → t = 7,5 (7h30). O período é 2π ÷ (π/6) = 12 h, então a outra maré baixa é às 19h30.')
q(2027, 20, 'Médio', 'Progressão geométrica infinita',
  'Considere a região A = {(x, y) ∈ ℝ²; x ≥ 0, 0 ≤ y ≤ f(x)}, em que f(x) = 1/3ˣ, ilustrada na figura (primeiro gráfico).\nConsidere a região B formada pela união de infinitos retângulos de base 1 e altura f(n), com n ∈ ℤ, n ≥ 0, como ilustrado na figura (segundo gráfico).\nA região A está contida na região B, portanto, a área da região B é uma estimativa por excesso para a área da região A.\nA área da região B é',
  ['9/10.', '3/9.', '3/2.', '40/27.'], 'C',
  'Cada retângulo tem base 1, então sua área é a altura f(n) = (1/3)ⁿ. A soma é uma PG infinita de razão 1/3.',
  'Áreas: 1, 1/3, 1/9, 1/27, ...\nPG infinita com a₁ = 1 e q = 1/3 (|q| < 1)\nS = a₁ / (1 − q) = 1 / (2/3) = 3/2',
  'Sem tempo: 40/27 é a soma só dos 4 primeiros retângulos (armadilha). A soma infinita é 1/(1 − 1/3).',
  fig='2027_20', figalt='Dois gráficos: a região sob a curva y = 1/3 elevado a x, para x ≥ 0, e a mesma curva coberta por retângulos de base 1 e alturas 1, 1/3, 1/9, ...')
q(2027, 21, 'Médio', 'Matrizes, determinante e PA',
  'Considere a matriz M = [ a  b ; c  d ] em que as entradas a, b, c, d formam, nessa ordem, uma PA de razão negativa. Sabendo que o determinante de M é −8 e o traço de M, ou seja, a soma dos elementos da diagonal principal de M, vale −4, o valor de a é',
  ['1.', '−1.', '5.', '−5.'], 'A',
  'Escreva tudo em função de a e da razão r. O determinante fica só em função de r, o que facilita muito.',
  'b = a + r, c = a + 2r, d = a + 3r\ndet = a(a + 3r) − (a + r)(a + 2r) = a² + 3ar − a² − 3ar − 2r² = −2r²\n−2r² = −8 → r² = 4 → r = −2 (razão negativa)\nTraço: a + d = 2a + 3r = −4 → 2a − 6 = −4 → a = 1\nM = [1  −1 ; −3  −5]: det = −5 − 3 = −8 ✓',
  'Sem tempo: em qualquer PA a, b, c, d vale ad − bc = −2r². Guarde esse fato.')
q(2027, 22, 'Fácil', 'Módulo e regiões do plano',
  'Considere a região sombreada da figura a seguir consistindo de um quadrado com vértices nos pontos (0, 0), (1, 1), (−1, 1), (0, 2).\nO conjunto que descreve essa região é',
  ['{(x, y) ∈ ℝ² : |x| ≥ y ≥ 2 − |x|}.', '{(x, y) ∈ ℝ² : |x| ≤ y ≤ 2 − |x|}.', '{(x, y) ∈ ℝ² : |x| ≥ y ≥ 2 + |x|}.', '{(x, y) ∈ ℝ² : |x| ≤ y ≤ 2 + |x|}.'], 'B',
  'O quadrado fica acima do “V” y = |x| (lados de baixo) e abaixo do “V invertido” y = 2 − |x| (lados de cima).',
  'Lados de baixo: de (0, 0) até (1, 1) e até (−1, 1): y = |x|\nLados de cima: de (0, 2) até (1, 1) e até (−1, 1): y = 2 − |x|\nRegião entre eles: |x| ≤ y ≤ 2 − |x|\nTeste com o centro (0, 1): 0 ≤ 1 ≤ 2 ✓',
  'Sem tempo: teste o ponto (0, 1), que está dentro. Só B fica verdadeiro.',
  fig='2027_22', figalt='Quadrado sombreado com vértices em (0, 0), (1, 1), (0, 2) e (−1, 1).')
q(2027, 23, 'Médio', 'Função inversa e função quadrática',
  'Sejam A, B subconjuntos de ℝ. Considere a função f: A → B, f(x) = x² − x − 2, com x ∈ A. Considerando que essa função é invertível, qual das alternativas abaixo indica uma possibilidade para o conjunto A?',
  ['[0, 2].', '[−1, 2].', '[1, 2].', '[−2, 1].'], 'C',
  'Para ter inversa, f precisa ser injetora em A. A parábola muda de sentido no vértice x = 1/2, então A não pode conter pontos dos dois lados do vértice.',
  'Vértice: xv = −b/(2a) = 1/2\n[0, 2], [−1, 2] e [−2, 1] contêm o 1/2 no meio: por exemplo, f(0) = f(1) = −2 (não é injetora)\n[1, 2] fica todo à direita do vértice: f é crescente e injetora (com B = [−2, 0], também sobrejetora)',
  'Sem tempo: procure o intervalo que não “abraça” o vértice x = 1/2.')
q(2027, 24, 'Médio', 'Probabilidade (complementar)',
  'Para praticar seus conceitos de aritmética, Lúcio sorteia, sem reposição, duas bolinhas de uma urna com bolinhas numeradas de 1 até 100 e calcula o máximo divisor comum dos números sorteados. Qual a probabilidade do máximo divisor comum dos números sorteados ser um número ímpar?',
  ['1/2.', '50/198.', '100/199.', '149/198.'], 'D',
  'O mdc é par exatamente quando os dois números são pares. Calcule essa chance e use o complementar.',
  'mdc par ⟺ os dois sorteados são pares (2 divide os dois)\nP(dois pares) = (50/100) · (49/99) = 49/198\nP(mdc ímpar) = 1 − 49/198 = 149/198',
  'Sem tempo: “mdc ímpar” = “não são os dois pares”. Complementar sempre que o direto tiver muitos casos.')
q(2027, 25, 'Difícil', 'Área de triângulo e desigualdades',
  'Seja f: ℝ → ℝ uma função com a propriedade de que x³ < f(x) < x² para todo 0 < x < 1.\nConsidere o triângulo de vértices P = (0, 0), Q = (1/2, f(1/2)) e R = (1/2, 1/2).\nA respeito da área A desse triângulo, é correto afirmar que',
  ['0 < A < 3/128.', '3/128 < A < 1/32.', '1/32 < A < 1/16.', '1/16 < A < 3/32.'], 'D',
  'Q e R estão na mesma reta vertical x = 1/2: use QR como base. A altura é a distância de P até essa reta.',
  'Com x = 1/2: 1/8 < f(1/2) < 1/4\nBase QR = 1/2 − f(1/2), entre 1/2 − 1/4 = 1/4 e 1/2 − 1/8 = 3/8\nAltura = 1/2 (distância de P até x = 1/2)\nA = (1/2) · base · (1/2) = base/4\nLogo 1/16 < A < 3/32',
  'Sem tempo: base vertical e altura horizontal. A = (1/2 − f)/4, troque f pelos dois limites.')
q(2027, 26, 'Difícil', 'Geometria plana (ângulos na circunferência e lei dos cossenos)',
  'A figura a seguir, que também apareceu no Vestibular Unicamp 1987, exibe uma circunferência de centro O e raio r. Considere que o segmento BC mede r e o ângulo ABO mede 15 graus. Os pontos P, A, C estão na circunferência, e os pontos P, O, B e A, C, B são colineares.\nSe r = 1, determine o comprimento do segmento AP.',
  ['√(2 − √2).', '√(2 + √2).', '√(4 − √2).', '√(4 + √2).'], 'A',
  'BC = OC = r: o triângulo OCB é isósceles. Encadeando os triângulos isósceles e o ângulo externo, o ângulo central AÔP vale 3 · 15° = 45°.',
  'Triângulo OCB (OC = CB = 1): CÔB = 15° e OĈB = 150°\nOĈA = 180° − 150° = 30°; OA = OC, então OÂC = 30°\nÂngulo externo do triângulo AOB: AÔP = OÂB + OB̂A = 30° + 15° = 45°\nLei dos cossenos no triângulo AOP: AP² = 1² + 1² − 2 · 1 · 1 · cos 45° = 2 − √2\nAP = √(2 − √2)',
  'Sem tempo: o ângulo central é o triplo do ângulo em B (resultado clássico). Corda = √(2 − 2cos 45°).',
  fig='2027_26', figalt='Circunferência de centro O com diâmetro PO prolongado até B; a reta por B corta a circunferência em C e A; o raio OA está traçado.')

# ===== Vestibular Unicamp 2026 (1a fase; gabarito da prova comentada oficial) =====
CHECK[2026] = {43: 'A', 44: 'D', 45: 'B', 46: 'C', 47: 'D', 48: 'C', 49: 'B', 50: 'A', 51: 'C', 52: 'B', 53: 'A'}
q(2026, 43, 'Médio', 'Porcentagem e juros compostos',
  'Rogério é funcionário de uma fábrica de automóveis. Em dezembro de 2024, seu gestor fez duas propostas de aumento salarial:\n• a proposta 1 consistia em um aumento de 50% do seu salário, a partir do salário a ser recebido em janeiro de 2025, mas sem nenhum tipo de reajuste nos próximos três anos, ou seja, até dezembro de 2027;\n• a proposta 2 consistia em um aumento de 20% a cada ano; o reajuste ocorreria no salário de janeiro de cada um dos próximos três anos, a partir de 2025.\nPara decidir a qual proposta aderir, Rogério calculou o montante total que receberia ao longo dos três anos em cada proposta, isto é, de janeiro de 2025 a dezembro de 2027. Ele concluiu que o total a ser recebido na proposta 1 é, aproximadamente,',
  ['3% maior que o total a ser recebido na proposta 2.', '1% maior que o total a ser recebido na proposta 2.', '3% menor que o total a ser recebido na proposta 2.', '1% menor que o total a ser recebido na proposta 2.'], 'A',
  'Chame o salário de dezembro de 2024 de S e some 12 salários de cada ano. Na proposta 2 os aumentos são compostos: 1,2; 1,2²; 1,2³.',
  'Proposta 1: 36 meses de 1,5S → 54S\nProposta 2: 12 · (1,2 + 1,44 + 1,728) · S = 12 · 4,368S = 52,416S\nRazão: 54 ÷ 52,416 ≈ 1,030\nA proposta 1 rende cerca de 3% a mais',
  'Sem tempo: compare só um mês médio. Proposta 1: 1,5. Proposta 2: (1,2 + 1,44 + 1,728)/3 = 1,456. 1,5/1,456 ≈ 1,03. Cuidado com a C: é a ordem invertida.')
q(2026, 44, 'Médio', 'Composição de funções e leitura de gráfico',
  'A figura a seguir mostra um trecho do gráfico de f(g(x)) em que f(x) = x³ + 2x² + ax − 1, g(x) = 3 − x e a é uma constante real.\nQual é o valor da constante a?',
  ['−2.', '−3.', '−4.', '−5.'], 'D',
  'O gráfico mostra o ponto (1, 5): f(g(1)) = 5. Como g(1) = 2, isso significa f(2) = 5.',
  'Do gráfico: f(g(1)) = 5\ng(1) = 3 − 1 = 2 → f(2) = 5\nf(2) = 8 + 8 + 2a − 1 = 15 + 2a\n15 + 2a = 5 → a = −5',
  'Sem tempo: não monte f(g(x)) inteira. Use só o ponto marcado no gráfico.',
  fig='2026_44', figalt='Gráfico decrescente de f(g(x)) passando pelo ponto (1, 5), marcado com tracejados até os eixos.')
q(2026, 45, 'Médio', 'Polinômios (grau)',
  'Sobre dois polinômios p(x) e q(x) de coeficientes reais sabe-se que:\n• p(x) + q(x) tem grau igual a 3.\n• p(x) · q(x) tem grau igual a 8.\nÉ correto afirmar que o grau de p(x) − q(x) é igual a',
  ['5.', '4.', '3.', '2.'], 'B',
  'O grau do produto é a soma dos graus. A soma só pode ter grau menor que os dois polinômios se os termos de maior grau se cancelarem.',
  'Graus n e m: n + m = 8\nSe n ≠ m, o maior deles (pelo menos 5) apareceria em p + q, que tem grau 3: impossível\nLogo n = m = 4 e os coeficientes de x⁴ são opostos (k e −k), cancelando na soma\nNa diferença: kx⁴ − (−k)x⁴ = 2kx⁴ ≠ 0 → grau 4',
  'Sem tempo: produto grau 8 e soma com grau menor → os dois têm grau 4 e “se anulam” na soma. Na diferença eles dobram: grau 4.')
q(2026, 46, 'Médio', 'Geometria analítica (reta e distância)',
  'A reta de equação y = ax + b faz um ângulo de 30 graus com o eixo y, conforme ilustrado na figura a seguir, e sua distância até a origem é √3.\nO valor de ab é',
  ['−4.', '−5.', '−6.', '−7.'], 'C',
  'Ângulo de 30° com o eixo y significa 60° com o eixo x: a = tg 60°. A distância da origem à reta dá |b|.',
  'Inclinação: 90° − 30° = 60° → a = tg 60° = √3\nReta: √3x − y + b = 0. Distância da origem: |b| / √(3 + 1) = |b|/2 = √3 → |b| = 2√3\nA reta corta o eixo y abaixo da origem: b = −2√3\nab = √3 · (−2√3) = −6',
  'Sem tempo: no triângulo retângulo da figura, a hipotenusa no eixo y é √3 ÷ sen 30° = 2√3. Então b = −2√3 e a = √3.',
  fig='2026_46', figalt='Reta crescente y = ax + b que corta o eixo y abaixo da origem formando 30 graus com ele; segmento tracejado de comprimento raiz de 3 da origem até a reta.')
q(2026, 47, 'Fácil', 'Escala e regra de três (área)',
  'Em 2025, a Comissão de Limites da Plataforma Continental (CLPC), da Organização das Nações Unidas (ONU), aprovou uma proposta do Brasil que pedia a ampliação da plataforma continental na costa do litoral norte, como indicado na figura. A decisão reconhece o direito do Brasil de explorar a Margem Equatorial, em uma área equivalente à área territorial da Alemanha.\nO cálculo de área de figuras planas irregulares envolve em geral noções complexas de matemática. No caso de áreas de figuras que estão impressas e/ou desenhadas em um papel, pode-se empregar um método prático, que considera a relação entre o peso do papel por unidade de área.\nPara calcular a área da região recentemente incorporada ao território brasileiro, um mapa contendo esta região, na escala 1:5.000.000 (isto é, 1 cm no papel equivale a 5.000.000 cm no local) foi impresso em um papel cuja relação peso/área é de 75 g/m². A seguir, a parte do mapa referente a esta região foi recortada e pesada, obtendo-se 1,0815 g.\nA partir desses dados, é correto afirmar que a área obtida foi:',
  ['359.900 km².', '360.100 km².', '360.300 km².', '360.500 km².'], 'D',
  'O peso dá a área do recorte no papel. Depois, a escala de áreas é o quadrado da escala de comprimentos.',
  'Área do recorte: 1,0815 ÷ 75 = 0,01442 m² = 144,2 cm²\nEscala: 1 cm ↔ 5 000 000 cm = 50 km → 1 cm² ↔ 50² = 2 500 km²\nÁrea real: 144,2 · 2 500 = 360 500 km²',
  'Sem tempo: escala de área = (escala linear)². 1 cm = 50 km, então 1 cm² = 2 500 km².',
  fig='2026_47', figalt='Mapa do litoral norte do Brasil com a antiga linha das 200 milhas, a nova fronteira e a nova área marítima pontilhada.')
q(2026, 48, 'Médio', 'Função quadrática (vértice)',
  'O movimento de ataque em um jogo de voleibol é mais eficiente se o atleta atingir a bola no ponto mais alto da trajetória do centro de massa da bola. A Figura 1 mostra a trajetória da bola que foi lançada pela Atleta A em direção à Atleta B.\nO centro de massa da bola, ao ser lançada pela Atleta A, está a 2 metros de altura em relação ao solo. Quando a Atleta B ataca, o centro de massa da bola está a 3 metros de altura em relação ao solo.\nAs jogadoras estão no mesmo plano da trajetória da bola e a distância entre as jogadoras é de 9 metros. Sabe-se que a trajetória do centro de massa da bola é uma parábola e que o ataque aconteceu justamente no ponto de maior altura da parábola, conforme representado na Figura 2 (abaixo).\nA equação da parábola que descreve a trajetória do centro de massa da bola é',
  ['y = (−1/9)x² + (10/9)x + 2.', 'y = (−1/99)x² + (20/99)x + 2.', 'y = (−1/81)x² + (2/9)x + 2.', 'y = (−1/4)x² + (9/2)x + 2.'], 'C',
  'O vértice é (9, 3) e a parábola passa por (0, 2). A forma canônica y = a(x − 9)² + 3 resolve rápido.',
  'y = a(x − 9)² + 3\nPassa por (0, 2): 2 = 81a + 3 → a = −1/81\ny = −(1/81)(x² − 18x + 81) + 3 = −x²/81 + 2x/9 − 1 + 3\ny = (−1/81)x² + (2/9)x + 2',
  'Sem tempo: teste o vértice. xv = −b/(2a) tem de dar 9: na C, (2/9) ÷ (2/81) = 9 ✓.',
  fig='2026_48', figalt='Figura 2: parábola começando na altura 2 no eixo y e atingindo o ponto mais alto, altura 3, em x = 9.')
q(2026, 49, 'Difícil', 'Probabilidade e permutações caóticas',
  'Em uma creche se realiza o “dia da troca do brinquedo”. Cada criança leva um brinquedo para a escola e o guarda na Caixa Divertida. Ao final do dia, cada criança retira um brinquedo da Caixa Divertida sem olhar, e o leva para brincar em casa.\nEm uma sala com cinco crianças, qual é a probabilidade de exatamente duas crianças retirarem da Caixa Divertida seus próprios brinquedos?',
  ['1/5.', '1/6.', '1/25.', '1/30.'], 'B',
  'Escolha quais duas crianças acertam. As outras três precisam errar todas: é uma permutação caótica de 3 elementos.',
  'Casos possíveis: 5! = 120\nEscolher as duas que pegam o próprio brinquedo: C(5, 2) = 10\nAs outras 3 não podem pegar o próprio: D₃ = 2 (ciclos BCA e CAB)\nCasos favoráveis: 10 · 2 = 20\nP = 20/120 = 1/6',
  'Sem tempo: “exatamente” obriga as outras a errarem. 1/5 · 1/5 = 1/25 é a armadilha (os eventos não são independentes).')
q(2026, 50, 'Difícil', 'Trigonometria e área de triângulo',
  'A figura a seguir mostra um quadrado ABCD de lado medindo x. O ponto médio do lado AB está representado por M. Os pontos P e Q, pertencentes ao lado CD, são tais que PD = QC. O ângulo PMQ, representado por θ na figura, é tal que cos(θ) = 2/3.\nA área do triângulo PMQ é',
  ['√5 x²/5.', '√3 x²/2.', '√2 x²/2.', '√3 x²/4.'], 'A',
  'O triângulo PMQ é isósceles com altura x. A altura divide θ ao meio, e tg(θ/2) sai de cos θ.',
  'Altura de M até CD: x. Meia base: (PQ/2) = x · tg(θ/2)\ntg²(θ/2) = (1 − cos θ)/(1 + cos θ) = (1/3)/(5/3) = 1/5 → tg(θ/2) = 1/√5\nPQ = 2x/√5\nÁrea = (1/2) · PQ · x = x²/√5 = √5 x²/5',
  'Sem tempo: a altura é o lado x. A D é a área do equilátero, que exigiria cos θ = 1/2.',
  fig='2026_50', figalt='Quadrado ABCD com M no meio de AB e os pontos P e Q no lado CD, formando o triângulo isósceles PMQ com ângulo θ em M.')
q(2026, 51, 'Médio', 'Inequações modulares e números primos',
  'Considere A = { x ∈ ℕ : |x − 5| ≥ 2 e |x − 11| ≤ 9 }.\nQuantos números primos pertencem ao conjunto A?',
  ['5.', '6.', '7.', '8.'], 'C',
  'Resolva cada inequação modular, faça a interseção e conte os primos.',
  '|x − 5| ≥ 2 → x ≤ 3 ou x ≥ 7\n|x − 11| ≤ 9 → 2 ≤ x ≤ 20\nA = {2, 3} ∪ {7, 8, ..., 20}\nPrimos: 2, 3, 7, 11, 13, 17, 19 → 7 primos',
  'Sem tempo: |x − a| ≥ k é “longe de a”; |x − a| ≤ k é “perto de a”. Não esqueça o 2 e o 3.')
q(2026, 52, 'Fácil', 'Sistemas lineares',
  'Em um jogo de videogame sobre guerra, cada jogador deve montar sua tropa escolhendo 100 combatentes. Ele tem à sua disposição dois tipos de combatentes, soldados e estrategistas, que possuem duas habilidades, astúcia e força, com as seguintes pontuações:\n• o soldado tem 30 pontos de astúcia e 70 pontos de força.\n• o estrategista tem 80 pontos de astúcia e 20 pontos de força.\nA força total da tropa é a soma das pontuações de força de cada um dos combatentes, e a astúcia total da tropa é a soma das pontuações de astúcia de cada um dos combatentes.\nPara montar uma tropa de modo a obter as mesmas pontuações de força total e de astúcia total, quantos soldados e quantos estrategistas devem ser escolhidos?',
  ['70 soldados e 30 estrategistas.', '60 soldados e 40 estrategistas.', '50 soldados e 50 estrategistas.', '40 soldados e 60 estrategistas.'], 'B',
  'Monte um sistema: total de 100 combatentes e força total igual à astúcia total.',
  'x soldados e y estrategistas: x + y = 100\nForça = astúcia: 70x + 20y = 30x + 80y → 40x = 60y → 2x = 3y\nx = 1,5y → 2,5y = 100 → y = 40 e x = 60',
  'Sem tempo: teste as alternativas. Na B: força 4 200 + 800 = 5 000 e astúcia 1 800 + 3 200 = 5 000 ✓.')
q(2026, 53, 'Difícil', 'Geometria plana (semelhança e área)',
  'Na figura a seguir, ABCD é um quadrado com lado medindo 6, e P, Q, R e S são pontos sobre os lados deste quadrado, em que AS = BQ = 2, PB = 3 e DR = 1.\nO valor da área sombreada é igual a',
  ['11/3.', '13/3.', '15/4.', '17/4.'], 'A',
  'Coloque o quadrado no plano cartesiano. O triângulo sombreado tem base sobre o segmento SQ (horizontal) e vértice em P.',
  'D(0, 0), C(6, 0), B(6, 6), A(0, 6) → P(3, 6), Q(6, 4), S(0, 4), R(1, 0)\nReta PR: x = 1 + 2 · (y/6). Em y = 4: x = 1 + 4/3 = 7/3 → T(7/3, 4)\nBase TQ = 6 − 7/3 = 11/3; altura = 6 − 4 = 2\nÁrea = (1/2) · (11/3) · 2 = 11/3',
  'Sem tempo: semelhança. De R até P a reta sobe 6 e anda 2; até a altura 4 anda 4/3. Base 6 − 1 − 4/3 = 11/3, altura 2.',
  fig='2026_53', figalt='Quadrado ABCD de lado 6 com P em AB (PB = 3), Q em BC e S em AD (AS = BQ = 2) e R em DC (DR = 1); triângulo sombreado entre P, Q e o cruzamento de PR com SQ.')

# ===== Vestibular Unicamp 2025 (1a fase; gabarito da prova comentada oficial; a 53 foi anulada) =====
CHECK[2025] = {47: 'A', 48: 'A', 49: 'B', 50: 'A', 51: 'A', 52: 'C', 54: 'B', 55: 'B', 56: 'B', 57: 'D', 58: 'A'}
q(2025, 47, 'Fácil', 'Leitura de gráfico (estatística)',
  'O texto e o gráfico a seguir foram adaptados do documento “Notas sobre o Brasil no PISA 2022”, do INEP/MEC:\nNo Brasil, 27% dos estudantes atingiram pelo menos o Nível 2 de proficiência em matemática, percentagem significativamente menor do que a média dos estudantes entre os países da OCDE, que é de 69%. No mínimo, esses estudantes podem interpretar e reconhecer, sem instruções diretas, como uma situação simples pode ser representada matematicamente (por exemplo, comparar a distância total de duas rotas alternativas ou converter preços em uma moeda diferente).\nConsiderando o texto e o gráfico (que tratam do desempenho dos estudantes brasileiros no PISA 2022), é correto afirmar que o percentual de alunos do Brasil',
  ['que atingiu pelo menos o nível 2 de proficiência em ciências é de 45%.', 'que tem baixo desempenho em leitura é maior do que o percentual de alunos com baixo desempenho em ciências.',
   'com baixo desempenho em Matemática é o dobro do percentual da média da OCDE.', 'que teve alto desempenho em Leitura é de 5%.'], 'A',
  'Barra cinza = abaixo do Nível 2. Quem atingiu pelo menos o Nível 2 é o complementar: 100% menos a barra cinza.',
  'Ciências, Brasil: 55% abaixo do Nível 2 → 100 − 55 = 45% atingiram pelo menos o Nível 2 (A, correta)\nB: leitura 50% < ciências 55% (falsa)\nC: 73% não é o dobro de 31% (seria 62%) (falsa)\nD: alto desempenho em leitura no Brasil é 2% (falsa)',
  'Sem tempo: “pelo menos o nível 2” = 100% − barra cinza. O texto confirma: matemática 100 − 73 = 27%.',
  fig='2025_47', figalt='Gráfico de barras do PISA 2022: baixo desempenho no Brasil 73% em Matemática, 50% em Leitura e 55% em Ciências; na OCDE 31%, 26% e 24%; alto desempenho no Brasil 1%, 2% e 1%, na OCDE 9%, 7% e 7%.')
q(2025, 48, 'Médio', 'Probabilidade e contagem (inclusão-exclusão)',
  'Márcia vai sortear um número entre 1 e 2025. Qual a probabilidade de o número sorteado ser múltiplo de 3 ou de 7?',
  ['868/2025.', '289/2025.', '675/2025.', '951/2025.'], 'A',
  'Conte os múltiplos de 3, os de 7 e tire os múltiplos de 21, que foram contados duas vezes.',
  'Múltiplos de 3: ⌊2025/3⌋ = 675\nMúltiplos de 7: ⌊2025/7⌋ = 289\nMúltiplos de 21 (dos dois): ⌊2025/21⌋ = 96\nn(3 ou 7) = 675 + 289 − 96 = 868\nP = 868/2025',
  'Sem tempo: “ou” = soma menos a interseção. 675 + 289 = 964 (não está nas alternativas); tirando 96, 868.')
q(2025, 49, 'Fácil', 'Porcentagem (aumentos e descontos sucessivos)',
  'Um telefone celular custava R$ 2.000,00 em janeiro. Em abril, seu preço foi reajustado em 10%. Em junho, o preço foi novamente reajustado em 10%. Numa promoção, em novembro, Rogério finalmente comprou, com um desconto de 20%, o celular. Quanto ele pagou pelo aparelho?',
  ['R$ 1.896,00.', 'R$ 1.936,00.', 'R$ 2.000,00.', 'R$ 2.052,00.'], 'B',
  'Variações sucessivas se multiplicam: 1,10 · 1,10 · 0,80.',
  'Fator total: 1,1 · 1,1 · 0,8 = 1,21 · 0,8 = 0,968\nPreço pago: 2 000 · 0,968 = R$ 1.936,00',
  'Sem tempo: +10% +10% −20% NÃO dá zero. Multiplique os fatores: 0,968, ou seja, 3,2% mais barato.')
q(2025, 50, 'Médio', 'Trigonometria (arco metade)',
  'As funções trigonométricas cos(x) e sen(x) são muito estudadas no Ensino Médio. A exposição deste importante conteúdo costuma contar, nas aulas, com a apresentação de gráficos e tabelas que expõem em arcos (chamados “arcos notáveis”, como por exemplo π/3, π/4 e π/6) os valores dessas funções.\nÉ possível, no entanto, calcular, em outros arcos, os valores destas funções, utilizando algumas identidades trigonométricas. Considerando a relação cos(x/2) = √((1 + cos(x))/2) e a identidade fundamental da trigonometria, é possível afirmar que o valor de sen(π/12) é',
  ['√(2 − √3)/2.', '√(2 + √3)/2.', '√(3 − √3)/2.', '√(3 + √3)/2.'], 'A',
  'π/12 é a metade de π/6. Calcule cos(π/12) pela fórmula dada e depois use sen² + cos² = 1.',
  'cos(π/12) = √((1 + cos(π/6))/2) = √((1 + √3/2)/2) = √(2 + √3)/2\nsen²(π/12) = 1 − (2 + √3)/4 = (2 − √3)/4\nsen(π/12) > 0 → sen(π/12) = √(2 − √3)/2',
  'Sem tempo: sen 15° ≈ 0,26. √(2 − 1,73)/2 = √0,27/2 ≈ 0,26 ✓. A B (≈ 0,97) é o cosseno.')
q(2025, 51, 'Fácil', 'Conjuntos (diagrama de Venn) e probabilidade',
  'Uma lanchonete recebeu uma encomenda de 65 copos de sucos de frutas. Até 3 sabores podem ser misturados dentro do copo, sendo eles: abacaxi, laranja e morango.\nO diagrama a seguir representa algumas quantidades produzidas de cada tipo de suco. Por exemplo, foram pedidos 10 sucos exclusivamente de abacaxi e 6 sucos usando somente laranja e morango.\nOs sucos foram colocados em copos não rotulados. Se uma pessoa escolher um copo ao acaso, qual a probabilidade de que ela tome um suco que tenha exatamente dois sabores?',
  ['5/13.', '1/10.', '7/22.', '2/7.'], 'A',
  'Não é preciso descobrir cada “?” separadamente: basta a soma deles, que sai do total de 65.',
  'Conhecidos: 10 + 15 + 8 (um sabor) + 7 (três sabores) + 6 (laranja e morango) = 46\nOs dois “?” somam 65 − 46 = 19\nExatamente dois sabores: 19 + 6 = 25\nP = 25/65 = 5/13',
  'Sem tempo: “exatamente dois” = as três regiões de interseção dupla, sem o centro. Soma dos “?” pelo total.',
  fig='2025_51', figalt='Diagrama de Venn com Abacaxi (10 só abacaxi), Laranja (15 só laranja) e Morango (8 só morango); 7 nos três; 6 em laranja e morango; as regiões abacaxi-laranja e abacaxi-morango estão com ponto de interrogação.')
q(2025, 52, 'Médio', 'Inequações modulares',
  'Ana está treinando as habilidades matemáticas de seu irmão mais novo. Ela escolheu dois números reais x, y e avisou para seu irmão que os números satisfazem às desigualdades |x − 2| ≤ 2 e |y − 3| ≤ 1. O que o irmão de Ana pode concluir corretamente sobre esses números?',
  ['x² + y² ≤ 1.', 'x + y ≥ 10.', 'x + y ≤ 8.', 'x² + y² ≥ 36.'], 'C',
  'Transforme cada módulo em um intervalo e teste os valores extremos em cada alternativa.',
  '|x − 2| ≤ 2 → 0 ≤ x ≤ 4\n|y − 3| ≤ 1 → 2 ≤ y ≤ 4\nx + y fica entre 2 e 8 → x + y ≤ 8 sempre (C)\nA falha: y ≥ 2 → y² ≥ 4\nB falha: x + y ≤ 8\nD falha: x² + y² ≤ 16 + 16 = 32 < 36',
  'Sem tempo: pegue os maiores valores (x = 4, y = 4). A soma máxima é 8.')
q(2025, 54, 'Difícil', 'Composição de funções e inequação do 2º grau',
  'Sejam f(x) = x − 2 e g(x) = x² − 4x funções reais. A quantidade de números x ∈ ℤ que satisfazem à inequação g(f(x)) < 0 é:',
  ['2.', '3.', '4.', '5.'], 'B',
  'Substitua f(x) dentro de g e fatore: g(u) = u(u − 4).',
  'g(f(x)) = (x − 2)² − 4(x − 2) = (x − 2)(x − 2 − 4) = (x − 2)(x − 6)\n(x − 2)(x − 6) < 0 → 2 < x < 6 (entre as raízes, parábola com a > 0)\nInteiros: 3, 4, 5 → 3 números',
  'Sem tempo: g(u) < 0 ⟺ 0 < u < 4. Com u = x − 2: 2 < x < 6. Desigualdade estrita: 2 e 6 ficam de fora.')
q(2025, 55, 'Difícil', 'Semelhança de triângulos e teorema de Pitágoras',
  'A figura a seguir mostra um triângulo ABC que contém dois quadrados em seu interior.\nO segmento GH é lado de um dos quadrados e está contido no segmento AB. O segmento EF, contido no segmento AC, é lado do outro quadrado. Sabendo que AG mede 4 cm e que o lado GH do quadrado menor mede 3 cm, o comprimento do segmento EF é:',
  ['121/20.', '111/20.', '102/15.', '98/15.'], 'B',
  'O triângulo AGD (D no lado AC) é retângulo com catetos 4 e 3: ele dá o ângulo A. O vértice do quadrado menor abaixo de H fica no lado vertical do quadrado maior.',
  'Triângulo AGD: AG = 4, GD = 3 → AD = 5; sen A = 3/5, cos A = 4/5, tg A = 3/4\nCom A na origem e AC no eixo x: H = 7 · (4/5, 3/5) = (28/5, 21/5)\nVértice do quadrado menor abaixo de H: H + 3 · (3/5, −4/5) = (37/5, 9/5); ele está no lado esquerdo do quadrado maior → AE = 37/5\nO canto superior esquerdo do quadrado maior está em AB: lado = AE · tg A = (37/5) · (3/4) = 111/20 cm',
  'Sem tempo: triângulo 3-4-5 → tg A = 3/4. Lado do quadrado grande = (distância de A até E) · 3/4.',
  fig='2025_55', figalt='Triângulo ABC com o quadrado menor de lado GH apoiado em AB (vértice D em AC) e o quadrado maior de lado EF apoiado em AC, com o vértice superior esquerdo em AB e o superior direito em BC.')
q(2025, 56, 'Médio', 'Progressão aritmética (soma dos termos)',
  'Seja (aₙ) = (a₁, a₂, a₃, ...) uma progressão aritmética de razão r e seja (s₁, s₂, s₃, ...) a sequência definida por sₙ = a₁ + ⋯ + aₙ, isto é, o seu n-ésimo termo é a soma dos n primeiros termos da sequência (aₙ). Sabendo que 168, 220 e 279 são termos consecutivos da sequência (sₙ), a razão da progressão aritmética (aₙ) é:',
  ['5.', '7.', '9.', '11.'], 'B',
  'A diferença entre duas somas consecutivas é exatamente o termo que entrou: s₍ₖ₊₁₎ − sₖ = a₍ₖ₊₁₎.',
  'a₍ₖ₊₁₎ = 220 − 168 = 52\na₍ₖ₊₂₎ = 279 − 220 = 59\nr = 59 − 52 = 7',
  'Sem tempo: diferença das diferenças. 52 e 59 → razão 7.')
q(2025, 57, 'Médio', 'Função quadrática (sistema linear)',
  'O gráfico de uma parábola de equação y = ax² + bx + c passa pelos pontos P = (0, −4), Q = (2, −1) e M = (−2, 5). O valor do produto a · b · c é:',
  ['6.', '7.', '8.', '9.'], 'D',
  'O ponto com x = 0 dá c direto. Os outros dois pontos são simétricos em x (2 e −2), o que facilita o sistema.',
  'P(0, −4): c = −4\nQ(2, −1): 4a + 2b − 4 = −1 → 4a + 2b = 3\nM(−2, 5): 4a − 2b − 4 = 5 → 4a − 2b = 9\nSomando: 8a = 12 → a = 3/2; subtraindo: 4b = −6 → b = −3/2\na · b · c = (3/2) · (−3/2) · (−4) = 9',
  'Sem tempo: x = 2 e x = −2 → some e subtraia as equações; os termos em b ou em a somem.')
q(2025, 58, 'Difícil', 'Funções trigonométricas (gráfico)',
  'A poluição de rios, lagos e lagoas é um dos grandes problemas enfrentados pela sociedade moderna. Ao longo das últimas décadas, vários mecanismos têm sido utilizados para minimizar os danos causados por ela.\nUma indústria despeja numa lagoa, de forma indevida, água contaminada por um poluente a uma certa taxa. Dependendo da vazão da lagoa e da concentração do poluente, é possível verificar que a quantidade total desse contaminante na lagoa num tempo t, denotada por Q(t), é dada por\nQ(t) = 20 + 2 sen(t) − 4 cos(t),\nem que t representa o tempo medido em anos e Q(t) é medido em quilos. O gráfico que melhor representa a função Q(t), ou seja, a quantidade total do poluente na lagoa num tempo t é:',
  ['Gráfico A', 'Gráfico B', 'Gráfico C', 'Gráfico D'], 'A',
  'Três pistas: o valor inicial Q(0), o período (2π ≈ 6,3) e a amplitude √(2² + 4²).',
  'Q(0) = 20 + 0 − 4 = 16 → elimina C e D (começam em 20)\n2 sen t − 4 cos t = √20 · sen(t − φ), com √20 ≈ 4,5\nQ oscila entre 20 − 4,5 ≈ 15,5 e 20 + 4,5 ≈ 24,5, com período 2π ≈ 6,3\nO gráfico B não é periódico (os picos diminuem); o A começa em 16, sobe até ≈ 24,5 e volta, repetindo a cada ≈ 6,3: gráfico A',
  'Sem tempo: Q(0) = 16 elimina dois gráficos. Entre os que sobram, só um se repete igualzinho (periódico).',
  imgs=['2025_58A', '2025_58B', '2025_58C', '2025_58D'])

if __name__ == '__main__':
    json.dump(Q, open(R + 'unicamp_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes', sorted({(x['year'], x['num']) for x in Q}))
