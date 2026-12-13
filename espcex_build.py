# EsPCEx (Exército): questões da Prova de Matemática (20 questões, 5 alternativas), gabarito oficial.
# 2025: Modelo D (2º dia) + gabarito_segundo_dia_final.pdf.
# Gera espcex_q.json. Figuras em work/q<ano>e_<num>.png; IDs dos blobs em espcex_ids.json.
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
PDF = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads/'
ID = json.load(open(R + 'espcex_ids.json')) if os.path.exists(R + 'espcex_ids.json') else {}
FILES = {k: 'q%se_%s' % tuple(k.split('_')) for k in ID}


def gab(y):
    t = subprocess.run(['pdftotext', '-layout', PDF + 'espcex%d_gab2.pdf' % y, '-'], capture_output=True, text=True).stdout
    part = re.split(r'Modelo D\s+Matemática', t)[1]
    part = re.split(r'Modelo D\s+Geografia', part)[0]
    out = {}
    for line in part.split('\n'):
        m = re.match(r'\s*(\d+)\s+([A-E])\b', line)  # primeira coluna = Modelo D
        if m:
            out[int(m.group(1))] = m.group(2)
    return out


G = {}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt='', imgs=None):
    if year not in G:
        G[year] = gab(year)
    assert G[year][num] == letter, (year, num, G[year].get(num), letter)
    assert len(alts) == 5
    Q.append(dict(exam='EsPCEx', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCDE'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig in ID else ('PENDENTE:' + fig if fig else ''), figalt=figalt,
                  imgs=['/_blob/' + ID.get(i, 'PENDENTE:' + i) for i in imgs] if imgs else [], credit=''))


# ===== EsPCEx 2025 (concurso de 2025, 2º dia, Modelo D) =====
q(2025, 1, 'Médio', 'Conjuntos (diagrama de Venn)',
  'Em uma escola, foi realizada uma entrevista com 500 (quinhentos) alunos, que deveriam declarar se gostavam das disciplinas de Física, Matemática e Química. Verificou-se que:\n- 170 (cento e setenta) não gostavam de nenhuma das 3 disciplinas;\n- 100 (cem) gostavam das 3 disciplinas;\n- 170 (cento e setenta) gostavam de Química;\n- 180 (cento e oitenta) gostavam de Matemática;\n- 300 (trezentos) gostavam de Física;\n- 80 (oitenta) gostavam somente de Física; e\n- Nenhum aluno gostava somente de Química.\nDe posse dessas informações, o número de alunos que gostavam somente de Matemática é igual a:',
  ['30', '20', '40', '50', '35'], 'A',
  'Monte o diagrama de dentro para fora: centro (100), regiões “somente” e as interseções duplas como incógnitas.',
  'Gostam de pelo menos uma: 500 − 170 = 330\nIncógnitas: x = F e M (só), y = F e Q (só), z = M e Q (só), m = só M\nFísica: 80 + x + y + 100 = 300 → x + y = 120\nQuímica: 0 + y + z + 100 = 170 → y + z = 70\nMatemática: m + x + z + 100 = 180 → m + x + z = 80\nTotal: 80 + 0 + m + x + y + z + 100 = 330 → m + x + y + z = 150\nCom x + y = 120: m + z = 30; então x = 80 − 30 = 50, y = 70, z = 0 e m = 30',
  'Sem tempo: comece pelo centro e use o total (330) como 4ª equação.')
q(2025, 2, 'Médio', 'Função logarítmica (domínio)',
  'Seja f uma função real definida por f(x) = log₂(x² − x − 2) − log₂(x² − x − 6). O valor da soma de todos os números inteiros para os quais f não está definida é igual a:',
  ['1', '2', '3', '4', '5'], 'C',
  'f só existe quando os dois logaritmandos são positivos ao mesmo tempo. Os inteiros fora desse domínio são os que faltam.',
  'x² − x − 2 = (x − 2)(x + 1) > 0 → x < −1 ou x > 2\nx² − x − 6 = (x − 3)(x + 2) > 0 → x < −2 ou x > 3\nDomínio (interseção): x < −2 ou x > 3\nInteiros fora: −2, −1, 0, 1, 2, 3 → soma = 3',
  'Sem tempo: o domínio mais restrito manda (o segundo log). Inteiros de −2 a 3 somam 3.')
q(2025, 3, 'Difícil', 'Teorema das bissetrizes (interna e externa)',
  'Em um triângulo ABC, traçam-se as bissetrizes interna AD e externa AE em relação ao vértice A, conforme figura.\nSabe-se que o perímetro do triângulo ABC mede 30 cm, o lado BC mede 10 cm e o segmento DE mede 24 cm. O valor, em cm, do módulo da diferença entre as medidas dos lados AB e AC é igual a:',
  ['2', '4', '6', '8', '12'], 'B',
  'Pelo teorema das bissetrizes, D e E dividem BC na razão AB : AC (interna e externamente). Com AB + AC = 20, monte a equação de DE.',
  'AB = c, AC = b, c + b = 20 e BC = 10\nBissetriz interna: BD/DC = c/b → DC = 10b/20 = b/2\nBissetriz externa: BE/CE = c/b, com BE = 10 + CE → CE = 10b/(c − b)\nDE = DC + CE = b/2 + 10b/(20 − 2b) = b/2 + 5b/(10 − b) = 24\nb(10 − b) + 10b = 48(10 − b) → b² − 68b + 480 = 0 → b = 8 (o outro, 60, não serve)\nc = 12 → |c − b| = 4 cm',
  'Sem tempo: teste as alternativas com b + c = 20. Diferença 4 → 12 e 8: DC = 4, CE = 80/4 = 20, DE = 24 ✓.',
  fig='2025_3', figalt='Triângulo ABC com a bissetriz interna AD e a bissetriz externa AE, com D entre B e C e E no prolongamento de BC além de C.')
q(2025, 4, 'Médio', 'Polinômios (teorema do resto)',
  'O resto da divisão do polinômio p(x) por (x − 1)(x² − 4) é o polinômio r(x). Sabendo-se que os restos das divisões de p(x) por (x − 1) e (x² − 4) são, respectivamente, −2 e (x + 3), o valor de r(−1) é igual a:',
  ['−4', '−3', '0', '3', '4'], 'A',
  'r(x) tem grau no máximo 2 e deixa o mesmo resto que p ao dividir por x² − 4. Então r(x) = a(x² − 4) + (x + 3).',
  'r(x) = a(x² − 4) + x + 3 (grau ≤ 2 e resto x + 3 na divisão por x² − 4)\nr(1) = p(1) = −2 → a(−3) + 4 = −2 → a = 2\nr(x) = 2x² + x − 5\nr(−1) = 2 − 1 − 5 = −4',
  'Sem tempo: escreva o resto “em cima” do divisor menor: r = a(x² − 4) + (x + 3). Só sobra achar a.')
q(2025, 5, 'Médio', 'Polinômios (raízes racionais)',
  'O polinômio p(x) = x⁴ − 2x³ − 6x² + 8x + 8 possui duas raízes racionais, a e b, e duas raízes irracionais, c e d (com c > d). O valor de c/d é igual a:',
  ['−2 + √3', '2 + √3', '1 − √3', '−2 − √3', '1 + √3'], 'D',
  'Teste divisores de 8 como raízes racionais. Depois divida e resolva a equação do 2º grau que sobra.',
  'p(2) = 16 − 16 − 24 + 16 + 8 = 0 e p(−2) = 16 + 16 − 24 − 16 + 8 = 0\np(x) = (x² − 4)(x² − 2x − 2)\nx² − 2x − 2 = 0 → x = 1 ± √3 → c = 1 + √3, d = 1 − √3\nc/d = (1 + √3)/(1 − √3) = (1 + √3)²/(1 − 3) = (4 + 2√3)/(−2) = −2 − √3',
  'Sem tempo: c > 0 e d < 0, então c/d é negativo (sobram A e D). |c| > |d|, então |c/d| > 1: D.')
q(2025, 6, 'Médio', 'Funções (injetora, sobrejetora, bijetora)',
  'Considere as seguintes afirmações:\nI. A função f: ℝ₊ → ℝ₊ definida por f(x) = x² é bijetora.\nII. A função f: ℝ → ℝ definida por f(x) = √(x²) é sobrejetora.\nIII. Sejam f e g funções de ℝ em ℝ. Se f(g(x)) = x, então g é injetora.\nIV. Para todo número real x, (x − a)(x − b)/(x − a) = x − b.\nV. No conjunto dos números reais, temos que √4 = ±2.\nDentre as afirmativas feitas acima, estão corretas apenas:',
  ['I, II e III.', 'I e III.', 'IV e V.', 'II e V.', 'I, III e IV.'], 'B',
  'Analise cada item com a definição. Atenção a domínio (IV) e ao fato de que √ de número real dá sempre resultado não negativo (V).',
  'I: em ℝ₊, x² é crescente e atinge todo y ≥ 0 → bijetora (V)\nII: √(x²) = |x| nunca é negativo → não é sobrejetora em ℝ (F)\nIII: se g(a) = g(b), então a = f(g(a)) = f(g(b)) = b → g injetora (V)\nIV: em x = a a expressão não existe (F)\nV: √4 = 2; as raízes de x² = 4 é que são ±2 (F)\nCorretas: I e III',
  'Sem tempo: V e IV são “pegadinhas” clássicas (raiz não tem ±, e não se divide por zero). Isso já elimina C, D e E.')
q(2025, 7, 'Médio', 'Equações trigonométricas (soma em produto)',
  'A soma de todas as raízes em [0, 2π] da equação cos a + cos(3a) = 0 é igual a:',
  ['2π', '3π', '4π', '5π', '6π'], 'E',
  'Transforme a soma em produto: cos p + cos q = 2cos((p + q)/2)cos((p − q)/2).',
  'cos a + cos 3a = 2cos(2a)cos(a) = 0\ncos a = 0 → a = π/2 ou 3π/2 (soma 2π)\ncos 2a = 0 → 2a = π/2 + kπ → a = π/4, 3π/4, 5π/4, 7π/4 (soma 4π)\nTotal: 2π + 4π = 6π',
  'Sem tempo: as raízes vêm em pares simétricos em torno de π (a e 2π − a). São 6 raízes → soma 6 · π.')
q(2025, 8, 'Médio', 'Progressão aritmética e triângulo equilátero',
  'Os valores, em cm, do lado, da altura e, em cm², da área de um triângulo equilátero estão, nessa ordem, em PA. A medida, em cm, do lado desse triângulo é igual a:',
  ['(12 + 4√3)/3', '(12 + 2√3)/3', '(1 + √3)/3', '(12 − 4√3)/3', '(12 − 2√3)/3'], 'D',
  'Em uma PA, o termo do meio é a média dos vizinhos: 2h = ℓ + A.',
  'h = ℓ√3/2 e A = ℓ²√3/4\n2h = ℓ + A → ℓ√3 = ℓ + ℓ²√3/4\nDividindo por ℓ: √3 = 1 + ℓ√3/4 → ℓ = 4(√3 − 1)/√3 = 4(3 − √3)/3\nℓ = (12 − 4√3)/3 cm',
  'Sem tempo: três termos em PA → o do meio é a média. Divida tudo por ℓ logo de cara.')
q(2025, 9, 'Difícil', 'Números complexos (lugar geométrico e argumento)',
  'O módulo do número complexo z de maior argumento, tal que |z + 50| ≤ 30, é igual a:',
  ['25', '30', '35', '40', '45'], 'D',
  '|z + 50| ≤ 30 é um disco de centro (−50, 0) e raio 30. O argumento extremo acontece na reta que sai da origem tangente ao disco.',
  'Centro C = −50, raio 30, origem O\nO z de argumento extremo é o ponto de tangência T da reta OT com a circunferência\nNo triângulo OTC, o ângulo em T é reto: OC = 50, CT = 30\n|z| = OT = √(50² − 30²) = 40',
  'Sem tempo: tangente + raio = ângulo reto. Triângulo 30-40-50 de novo!')
q(2025, 10, 'Médio', 'Análise combinatória (permutações com restrição)',
  'Alex, Bruno, Carla, Daniela, Eduardo e Mônica vão ao cinema e pretendem se sentar em uma única fileira. Eduardo e Mônica estão namorando e querem se sentar juntos. Alex e Bruno brigaram e não desejam se sentar juntos. O número de maneiras diferentes que todos podem se sentar de modo que a configuração acima ocorra é igual a:',
  ['24', '96', '120', '144', '240'], 'D',
  'Faça Eduardo e Mônica juntos (bloco) e tire os casos em que Alex e Bruno também ficam juntos.',
  'E e M juntos: bloco + 4 pessoas = 5 elementos → 5! · 2 = 240\nE e M juntos e A e B juntos: 2 blocos + 2 pessoas = 4 elementos → 4! · 2 · 2 = 96\nResposta: 240 − 96 = 144',
  'Sem tempo: “não juntos” = total − juntos. Cada bloco multiplica por 2 (troca interna).')
q(2025, 11, 'Fácil', 'Probabilidade (escolhas em etapas)',
  'Um professor dividiu sua turma em três grupos de alunos. No grupo A existem 5 (cinco) meninos e 3 (três) meninas. No grupo B existem 3 (três) meninos e 5 (cinco) meninas. No grupo C existem 4 (quatro) meninos e 5 (cinco) meninas. O professor resolveu escolher aleatoriamente um grupo e, deste grupo, escolher, ao acaso, uma pessoa para responder a uma pergunta. A probabilidade de ter sido escolhida uma menina do grupo B é igual a:',
  ['13/25', '13/75', '5/8', '5/24', '5/16'], 'D',
  'São duas etapas em sequência: escolher o grupo B e, dentro dele, escolher uma menina. Multiplique.',
  'P(grupo B) = 1/3\nP(menina | grupo B) = 5/8\nP = (1/3) · (5/8) = 5/24',
  'Sem tempo: “e depois” → multiplica. Não some as meninas de todos os grupos.')
q(2025, 12, 'Difícil', 'Determinantes e logaritmos',
  'Uma matriz A = (aᵢⱼ) 3×3 tem seus elementos fornecidos pela seguinte expressão:\naᵢⱼ = (log₄ x)², se i = j = 1;\naᵢⱼ = log₂ x, se i = 1 e j = 3;\naᵢⱼ = 1 + (−1)^(i+j), nos demais valores possíveis de i, j.\nO maior valor de x que satisfaz a equação det(A) = −log₃ 27 pertence ao conjunto:',
  ['(0, 4]', '(4, 8]', '(8, 10]', '(10, 12]', '(12, 14]'], 'B',
  'Monte a matriz: 1 + (−1)^(i+j) vale 2 quando i + j é par e 0 quando é ímpar. Escreva log₂ x = 2 log₄ x.',
  'Com L = log₄ x (e log₂ x = 2L):\nA = [ L²  0  2L ; 0  2  0 ; 2  0  2 ]\ndet A (pela 2ª linha) = 2 · (L² · 2 − 2L · 2) = 4L² − 8L\n−log₃ 27 = −3 → 4L² − 8L + 3 = 0 → L = 3/2 ou L = 1/2\nx = 4^(3/2) = 8 ou x = 4^(1/2) = 2\nMaior: 8 ∈ (4, 8]',
  'Sem tempo: a linha 2 tem dois zeros. Laplace nela e troque log₂ por 2 log₄.')
q(2025, 13, 'Fácil', 'Produtos notáveis',
  'Sabendo que x é um número real e que (x + 1/x) = 5, o valor de x³ + 1/x³ é igual a:',
  ['110', '120', '125', '140', '250'], 'A',
  'Eleve x + 1/x ao cubo: (a + b)³ = a³ + b³ + 3ab(a + b), com ab = 1.',
  '(x + 1/x)³ = x³ + 1/x³ + 3(x + 1/x)\n125 = x³ + 1/x³ + 15\nx³ + 1/x³ = 110',
  'Sem tempo: decore s³ − 3s. Com s = 5: 125 − 15 = 110.')
q(2025, 14, 'Médio', 'Inequação quociente',
  'Os possíveis valores reais de x que validam a desigualdade x/(x³ − x² + x − 1) ≥ 0 são tais que x ≤ p ou x > q. O valor de p + q é igual a:',
  ['0', '1', '2', '3', '4'], 'B',
  'Fatore o denominador por agrupamento. O fator x² + 1 é sempre positivo e não muda o sinal.',
  'x³ − x² + x − 1 = x²(x − 1) + (x − 1) = (x − 1)(x² + 1)\nO sinal é o de x/(x − 1) (com x ≠ 1)\nx/(x − 1) ≥ 0 → x ≤ 0 ou x > 1\np = 0 e q = 1 → p + q = 1',
  'Sem tempo: x² + 1 > 0 sempre, pode “sumir” do estudo de sinal. O 1 nunca entra (zera o denominador).')
q(2025, 15, 'Fácil', 'Sistemas lineares',
  'Adicionando-se três números inteiros x, y, z, dois a dois, em que x < y < z, obtemos os valores 1380, 1588 e 1666. O valor de x − y + z é igual a:',
  ['433', '634', '859', '911', '1015'], 'C',
  'A menor soma é x + y, a maior é y + z. Somando as três, cada número aparece duas vezes.',
  'x + y = 1380, x + z = 1588, y + z = 1666\nSomando: 2(x + y + z) = 4634 → x + y + z = 2317\nz = 2317 − 1380 = 937; y = 2317 − 1588 = 729; x = 2317 − 1666 = 651\nx − y + z = 651 − 729 + 937 = 859',
  'Sem tempo: x − y + z = (x + z) − y. Só precisa de y = 2317 − 1588.')
q(2025, 16, 'Médio', 'Função modular (interseção de gráficos)',
  'Considere as funções reais f(x) = x e g(x) = |x² − 1|. A soma das abscissas dos pontos em comum aos gráficos dessas funções é igual a:',
  ['−1', '0', '1', '(1 + √5)/2', '√5'], 'E',
  'x = |x² − 1| exige x ≥ 0. Abra o módulo em dois casos.',
  'Caso 1: x² − 1 = x → x² − x − 1 = 0 → x = (1 + √5)/2 (a raiz negativa não serve)\nCaso 2: 1 − x² = x → x² + x − 1 = 0 → x = (−1 + √5)/2 (a negativa não serve)\nSoma: (1 + √5)/2 + (−1 + √5)/2 = √5',
  'Sem tempo: módulo = x obriga x ≥ 0. Descarte as raízes negativas antes de somar.')
q(2025, 17, 'Difícil', 'Circunferência inscrita e áreas',
  'Considere ABC um triângulo retângulo em B e uma circunferência λ a ele inscrita, sendo D ∈ AB, E ∈ BC e F ∈ AC os pontos de tangência entre os lados do triângulo e a circunferência. Sabendo-se que os catetos AB e BC medem, respectivamente, 16 cm e 12 cm, calcule, em cm², a área do quadrilátero DBEF.',
  ['136/5', '216/5', '480/5', '128/5', '96/5'], 'A',
  'Segmentos tangentes de um mesmo ponto são iguais. Coloque B na origem e calcule as coordenadas de D, E e F.',
  'Hipotenusa AC = 20; raio r = (12 + 16 − 20)/2 = 4 → BD = BE = 4\nAF = AD = 16 − 4 = 12\nB(0, 0), A(0, 16), C(12, 0): D(0, 4), E(4, 0)\nF fica a 12/20 do caminho de A até C: F = (0, 16) + 0,6 · (12, −16) = (7,2; 6,4)\nShoelace em D, B, E, F: (4 · 6,4 + 7,2 · 4)/2 = (25,6 + 28,8)/2 = 27,2 = 136/5 cm²',
  'Sem tempo: divida DBEF pela diagonal BF: triângulos BDF e BEF com bases 4 e alturas 7,2 e 6,4. (4 · 7,2 + 4 · 6,4)/2 = 27,2.')
q(2025, 18, 'Médio', 'Prisma hexagonal (volume)',
  'Considere o prisma hexagonal regular de altura 12 cm e o segmento DM que une os vértices D e M formando um ângulo de 60° com o plano da base, como indicado na figura.\nDetermine, em cm³, o volume do prisma.',
  ['144√3', '168√3', '192√3', '216√3', '225√3'], 'D',
  'A projeção de DM na base é a diagonal maior do hexágono (2ℓ). A altura 12 e o ângulo de 60° dão essa projeção.',
  'tg 60° = 12 / projeção → projeção = 12/√3 = 4√3\nProjeção = diagonal maior = 2ℓ → ℓ = 2√3\nÁrea da base: 6 · ℓ²√3/4 = 6 · 12√3/4 = 18√3\nV = 18√3 · 12 = 216√3 cm³',
  'Sem tempo: no hexágono regular, a diagonal maior é 2ℓ e a base é 6 triângulos equiláteros.',
  fig='2025_18', figalt='Prisma hexagonal regular com o segmento DM ligando um vértice da base de cima a um vértice oposto da base de baixo, com 60 graus entre DM e a base.')
q(2025, 19, 'Médio', 'Geometria analítica (triângulo retângulo isósceles)',
  'No plano cartesiano, A(−2, 1) e B(4, 7) são dois vértices de um triângulo retângulo isósceles ABC. Sabendo que AB é a hipotenusa, que a abscissa do ponto C é um número positivo, e que y = mx + n é a reta que passa pelo vértice C e pelo ponto médio de AB, a soma m + n é igual a:',
  ['2', '3', '4', '5', '6'], 'C',
  'No triângulo retângulo isósceles, C está na mediatriz da hipotenusa, à distância de meia hipotenusa do ponto médio.',
  'Ponto médio de AB: M(1, 4); AB = 6√2, metade = 3√2\nAB tem direção (1, 1); a mediatriz tem direção (1, −1)\nC = M ± 3 · (1, −1) → (4, 1) ou (−2, 7); abscissa positiva: C(4, 1)\nReta CM: m = (4 − 1)/(1 − 4) = −1; y = −x + 5\nm + n = −1 + 5 = 4',
  'Sem tempo: a reta CM é a mediatriz de AB: perpendicular a AB (m = −1) e passa por M(1, 4).')
q(2025, 20, 'Médio', 'Retas perpendiculares e área',
  'Considere as retas r: 4x + 5y = 0 e s: y = ax + b. Sabendo-se que b < 0, r é perpendicular a s e que a reta s forma com os eixos coordenados um triângulo de área 10 u.a. (unidade de área), o valor de a + b é igual a:',
  ['−21/5', '25/4', '−25/4', '15/4', '−15/4'], 'E',
  'Perpendicular: produto dos coeficientes angulares é −1. A área usa os dois interceptos de s.',
  'r: y = −4x/5 → m_r = −4/5 → a = 5/4\ns corta o eixo y em b e o eixo x em −4b/5\nÁrea = (1/2) · |b| · |4b/5| = 2b²/5 = 10 → b² = 25 → b = −5\na + b = 5/4 − 5 = −15/4',
  'Sem tempo: a é positivo (5/4) e b = −5. A soma é negativa e “quebrada” em quartos: E.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'espcex_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes')
