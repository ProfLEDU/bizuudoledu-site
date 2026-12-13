# EsPCEx (Exército): questões da Prova de Matemática (20 questões, 5 alternativas), gabarito oficial.
# 2025: Modelo D (2º dia) + gabarito_segundo_dia_final.pdf.
# Gera espcex_q.json. Figuras em work/q<ano>e_<num>.png; IDs dos blobs em espcex_ids.json.
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
PDF = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Downloads/'
ID = json.load(open(R + 'espcex_ids.json')) if os.path.exists(R + 'espcex_ids.json') else {}
FILES = {k: 'q%se_%s' % tuple(k.split('_')) for k in ID}


def gab(y):
    f = PDF + 'espcex%d_gab2.pdf' % y
    if not os.path.exists(f):
        f = '/mnt/project-files/militares/espcex%d_gab2.pdf' % y
    t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout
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

# ===== EsPCEx 2024 (concurso de 2024, 2º dia, Modelo D) =====
q(2024, 1, 'Médio', 'Inequação exponencial',
  'No universo dos números reais, o conjunto solução da inequação 3^(2x+1) < (10/9) · 3^(x+2) − 3 é o conjunto:',
  ['(−1/3, 3)', '(−1, 1)', '(0, 1)', '(1/3, 3)', '(1, 10)'], 'B',
  'Troque 3ˣ por t: a inequação vira do 2º grau em t. Depois volte para x.',
  '3^(2x+1) = 3t² e (10/9) · 3^(x+2) = (10/9) · 9t = 10t, com t = 3ˣ > 0\n3t² < 10t − 3 → 3t² − 10t + 3 < 0 → (3t − 1)(t − 3) < 0\n1/3 < t < 3 → 3⁻¹ < 3ˣ < 3¹ → −1 < x < 1',
  'Sem tempo: teste x = 0: 3 < 10 − 3 = 7 ✓. Teste x = 2 (está em A e D): 243 < 90 − 3? ✗. Sobram B e C; teste x = −0,5: vale, então B.')
q(2024, 2, 'Fácil', 'Progressão geométrica infinita',
  'Um determinado objeto se desloca horizontalmente por uma distância d e para. Em seguida, volta a se mover na mesma direção e sentido, desta vez percorrendo uma distância igual a 4/5 da distância anterior, até parar. Depois, começa a se mover na horizontal novamente, percorrendo 4/5 da distância imediatamente anterior. Supondo que esse padrão continue infinitamente, a distância total percorrida pelo objeto será de:',
  ['5d/4', '5d/2', '5d', '7d', '9d'], 'C',
  'As distâncias formam uma PG infinita de razão 4/5.',
  'Distâncias: d, (4/5)d, (4/5)²d, ...\nS = a₁/(1 − q) = d/(1 − 4/5) = d/(1/5) = 5d',
  'Sem tempo: PG infinita → divide o primeiro termo por (1 − q).')
q(2024, 3, 'Médio', 'Logaritmos (mudança de base)',
  'Sendo x a solução da equação log₄ x + log₁₆ x − log₂ x = −3/2, o valor de ∛x é:',
  ['4', '8', '16', '32', '64'], 'A',
  'Escreva tudo na base 2: log₄ x = (log₂ x)/2 e log₁₆ x = (log₂ x)/4.',
  'Com L = log₂ x: L/2 + L/4 − L = −3/2\n−L/4 = −3/2 → L = 6 → x = 2⁶ = 64\n∛64 = 4',
  'Sem tempo: log de base 2ⁿ = (log₂)/n. Cuidado: a pergunta é ∛x, não x (64 é a armadilha).')
q(2024, 4, 'Médio', 'Polinômios (fatoração e simplificação)',
  'Para todo x ∈ ℝ − {−1, 5/2, 2}, a expressão (−3x⁵ + 2x⁴ + 12x³ − 13x² + 20)/(2x³ − 7x² + x + 10) equivale a:',
  ['(3x³ − x² + 5x − 10)/(2x − 5)', '(3x³ − x² + 5x − 10)/(−2x + 5)', '(−3x³ − x² + 5x + 10)/(2x − 5)', '(−3x³ − x² + 5x − 10)/(2x − 5)', '(−3x³ − x² + 5x − 10)/(2x + 5)'], 'D',
  'Os valores excluídos são as raízes do denominador: −1, 5/2 e 2. Então ele é (x + 1)(x − 2)(2x − 5), e o numerador deve ser divisível por (x + 1)(x − 2).',
  'Denominador: (x + 1)(x − 2)(2x − 5) = 2x³ − 7x² + x + 10 ✓\nNumerador ÷ (x² − x − 2) = −3x³ − x² + 5x − 10 (divisão sem resto)\nConferindo: (x² − x − 2)(−3x³ − x² + 5x − 10) = −3x⁵ + 2x⁴ + 12x³ − 13x² + 20 ✓\nSimplificando: (−3x³ − x² + 5x − 10)/(2x − 5)',
  'Sem tempo: o coeficiente líder do numerador é −3 e o termo independente, depois de dividir por −2, fica −10. Só a D tem −3x³ e −10.')
q(2024, 5, 'Fácil', 'Sistemas lineares',
  'Rafael fez uma pesquisa de preços para a aquisição de uma TV, de um aparelho de som e de um celular. Terminada a pesquisa, constatou que pagaria:\n- R$ 1.900,00 por uma TV e um aparelho de som;\n- R$ 1.700,00 por um celular e um aparelho de som; e\n- R$ 2.000,00 por uma TV e um celular.\nRafael decidiu comprar somente o celular, pagando por esta compra o valor de:',
  ['R$ 850,00', 'R$ 900,00', 'R$ 950,00', 'R$ 1.000,00', 'R$ 1.050,00'], 'B',
  'Some as três equações: cada item aparece duas vezes.',
  'T + S = 1900, C + S = 1700, T + C = 2000\nSomando: 2(T + S + C) = 5600 → T + S + C = 2800\nC = 2800 − (T + S) = 2800 − 1900 = R$ 900,00',
  'Sem tempo: total dos três menos o par que não tem o celular.')
q(2024, 6, 'Fácil', 'Probabilidade sem reposição',
  'Alex coleciona figurinhas de jogadores de futebol. Ele possui 10 figurinhas de jogadores do Palmeiras, 15 figurinhas de jogadores do Flamengo e 20 figurinhas de jogadores do Grêmio. Como ele é desorganizado, as figurinhas estão todas misturadas em uma caixa. Alex quer presentear um amigo com 2 figurinhas. Para isso, ele retira aleatoriamente da caixa, sucessivamente e sem reposição, 2 figurinhas. A probabilidade de que essas 2 figurinhas retiradas sejam de jogadores do Flamengo é igual a:',
  ['7/66', '1/9', '2/15', '2/45', '3/22'], 'A',
  'Sem reposição: na segunda retirada há uma figurinha do Flamengo a menos e uma figurinha a menos no total.',
  'Total: 10 + 15 + 20 = 45\nP = (15/45) · (14/44) = (1/3) · (7/22) = 7/66',
  'Sem tempo: 1/9 = (1/3)² seria COM reposição. Sem reposição, o segundo fator cai para 14/44.')
q(2024, 7, 'Médio', 'Equação modular',
  'A soma dos números reais que satisfazem a equação √((x² − x − 1)²) = 1 é igual a:',
  ['−2', '−1', '0', '1', '2'], 'E',
  '√(a²) = |a|. A equação é |x² − x − 1| = 1, que se abre em dois casos.',
  '|x² − x − 1| = 1\nx² − x − 1 = 1 → x² − x − 2 = 0 → x = 2 ou x = −1\nx² − x − 1 = −1 → x² − x = 0 → x = 0 ou x = 1\nSoma: 2 − 1 + 0 + 1 = 2',
  'Sem tempo: cada caso é uma equação com soma das raízes = 1 (Girard). 1 + 1 = 2.')
q(2024, 8, 'Difícil', 'Polinômios e números complexos',
  'O valor do módulo da diferença entre as duas raízes complexas não-reais da equação x⁵ − 4x⁴ + 5x³ − 6x + 4 = 0 é igual a:',
  ['1', '2', '3', '4', '5'], 'B',
  'Procure raízes inteiras entre os divisores de 4. Depois de baixar o grau, sobra uma equação do 2º grau com raízes complexas conjugadas.',
  'x = 1: 1 − 4 + 5 − 6 + 4 = 0 ✓; x = 2: 32 − 64 + 40 − 12 + 4 = 0 ✓\nDividindo por (x − 1)(x − 2): quociente x³ − x² + 2\nx = −1 é raiz: x³ − x² + 2 = (x + 1)(x² − 2x + 2)\nx² − 2x + 2 = 0 → x = 1 ± i\n|(1 + i) − (1 − i)| = |2i| = 2',
  'Sem tempo: raízes conjugadas a ± bi têm diferença 2bi, módulo 2|b|.')
q(2024, 9, 'Fácil', 'Geometria espacial de posição',
  'Sabendo que os pontos, as retas e os planos estão no espaço, considere as afirmações:\nI. Dois planos distintos que se intersectam são chamados de planos secantes.\nII. Se duas retas não têm ponto em comum, então elas só podem ser paralelas.\nIII. Se dois planos não coincidentes têm um ponto em comum, então eles têm uma reta em comum.\nIV. Se uma reta é paralela a um plano, ela é paralela a qualquer reta desse plano.\nDestas, é(são) correta(s) apenas:',
  ['I', 'II e IV', 'I e IV', 'III', 'I e III'], 'E',
  'No espaço existem retas reversas (sem ponto comum e não paralelas). Lembre disso para julgar II e IV.',
  'I: verdadeira (definição de planos secantes)\nII: falsa: podem ser reversas\nIII: verdadeira: planos distintos com ponto comum se cortam numa reta\nIV: falsa: a reta pode ser reversa a retas do plano\nCorretas: I e III',
  'Sem tempo: “só podem ser paralelas” e “qualquer reta” no espaço costumam ser falsas por causa das reversas.')
q(2024, 10, 'Fácil', 'Área de quadrilátero (diagonais perpendiculares)',
  'Um quadrilátero ABCD tem as diagonais perpendiculares entre si medindo 5 cm e 7 cm. A área do quadrilátero, em cm², é igual a:',
  ['6', '7', '12', '17,5', '35'], 'D',
  'As diagonais perpendiculares dividem o quadrilátero em triângulos; somando, a área é metade do produto das diagonais.',
  'Diagonal AC = 5 dividida pela diagonal BD em partes; os triângulos ABD e CBD têm base BD = 7\nÁrea = (1/2) · 7 · (parte 1) + (1/2) · 7 · (parte 2) = (1/2) · 7 · 5\nÁrea = 35/2 = 17,5 cm²',
  'Sem tempo: diagonais perpendiculares → A = d₁ · d₂ / 2 (vale para losango, pipa e qualquer quadrilátero assim).')
q(2024, 11, 'Médio', 'Prisma (volume com base paralelogramo)',
  'Um paralelepípedo reto tem como seção reta um paralelogramo ABCD, cujos lados AB e BC medem, respectivamente, 20 cm e 10 cm, e o ângulo DÂB mede 30°. Sabendo que a altura do paralelepípedo é igual a dois terços do perímetro da seção reta, o seu volume é:',
  ['2000 cm³', '4000 cm³', '6000 cm³', '2000√3 cm³', '4000√3 cm³'], 'B',
  'Volume = área da base · altura. A área do paralelogramo é lado · lado · seno do ângulo entre eles.',
  'Área da base: 20 · 10 · sen 30° = 200 · 1/2 = 100 cm²\nPerímetro: 2 · (20 + 10) = 60 cm → altura = (2/3) · 60 = 40 cm\nV = 100 · 40 = 4000 cm³',
  'Sem tempo: sen 30° = 1/2 não deixa raiz. Elimine D e E de cara.')
q(2024, 12, 'Médio', 'Semelhança (quadrado inscrito em triângulo)',
  'Um fazendeiro possui, dentro de sua área, um terreno triangular disponível. Pretende-se utilizá-lo para a construção de um lago, que deverá ter o formato quadrado (de lado ℓ). A figura ilustra a situação.\nO triângulo ABC representa o terreno, com a base AB medindo 35 m e a altura correspondente igual a 15 m; o quadrado DEFG representa o futuro lago. Sabendo que DE é parte de AB e que os vértices F e G do quadrado pertencem, respectivamente, aos lados BC e CA do triângulo, a medida ℓ dos lados do lago deverá ser igual a:',
  ['10 m', '10,5 m', '12 m', '20 m', '26,25 m'], 'B',
  'O triângulo CGF (acima do quadrado) é semelhante a CAB. A razão entre as bases é a razão entre as alturas.',
  'Triângulo CGF ~ CAB: GF/AB = (altura de C até GF)/(altura de C até AB)\nℓ/35 = (15 − ℓ)/15\n15ℓ = 525 − 35ℓ → 50ℓ = 525 → ℓ = 10,5 m',
  'Sem tempo: fórmula do quadrado inscrito: ℓ = b · h/(b + h) = 35 · 15/50 = 10,5.',
  fig='2024_12', figalt='Triângulo ABC com base AB e o quadrado DEFG apoiado na base, com G no lado AC e F no lado BC.')
q(2024, 13, 'Difícil', 'Hipérbole (assíntotas)',
  'A reta r dada pela equação y = x − 1 não intersecta a hipérbole cuja equação reduzida é (x − 3)²/2 − (y − 2)²/2 = 1. Seja s a reta que passa pelo centro dessa hipérbole e é perpendicular a r. É correto inferir que s:',
  ['não tem interseção com a hipérbole e intersecta o eixo das ordenadas em y = 5.', 'tem interseção com a hipérbole e intersecta o eixo das ordenadas em y = 5.', 'não tem interseção com a hipérbole e intersecta o eixo das ordenadas em y = −1.', 'tem interseção com a hipérbole e intersecta o eixo das ordenadas em y = −1.', 'tem interseção com a hipérbole e intersecta o eixo das ordenadas em y = 2.'], 'A',
  'A hipérbole é equilátera (a = b), com centro (3, 2). Suas assíntotas têm inclinação ±1 e passam pelo centro.',
  'Centro (3, 2), a² = b² = 2 → assíntotas: y − 2 = ±(x − 3)\nAssíntota 1: y = x − 1 (é a própria reta r, por isso não corta)\nAssíntota 2: y = −x + 5\ns ⊥ r pelo centro: inclinação −1 e passa por (3, 2) → y = −x + 5, a outra assíntota\nAssíntota não corta a hipérbole; corta o eixo y em y = 5',
  'Sem tempo: em hipérbole equilátera as assíntotas são perpendiculares. Se r é uma, s é a outra.')
q(2024, 14, 'Médio', 'Operações com conjuntos',
  'Sejam A, B e C subconjuntos de um conjunto universo U, e B̄ o complementar de B com relação a U. Independentemente das relações entre os subconjuntos A, B e C, a operação (B ∪ C) − (A ∪ B̄) sempre é equivalente a:',
  ['A − B', 'B ∩ C', 'B − A', 'C − B', 'A ∪ B'], 'C',
  'Diferença X − Y = X ∩ Ȳ. Use De Morgan no complementar de A ∪ B̄.',
  '(B ∪ C) − (A ∪ B̄) = (B ∪ C) ∩ (Ā ∩ B)\n= (B ∪ C) ∩ B ∩ Ā = B ∩ Ā (pois (B ∪ C) ∩ B = B)\n= B − A',
  'Sem tempo: só sobra o que está em B (tira B̄) e fora de A. Isso é B − A.')
q(2024, 15, 'Médio', 'Funções trigonométricas (gráfico)',
  'Considerando o gráfico, a alternativa que contém a lei de uma possível função a ele correspondente é:',
  ['y = 2 sen x + 3', 'y = 3 sen x − 2', 'y = 2 cos x + 3', 'y = 3 cos x + 2', 'y = 3 cos x − 5'], 'B',
  'Leia no gráfico: máximo 1, mínimo −5 e o valor em x = 0 (−2). Amplitude = (máx − mín)/2 e eixo = (máx + mín)/2.',
  'Amplitude: (1 − (−5))/2 = 3; eixo: (1 + (−5))/2 = −2\nEm x = 0, y = −2 (no eixo) e subindo → é seno: y = 3 sen x − 2\nConferindo: x = π/2 → 3 − 2 = 1 (máximo) ✓; x = 3π/2 → −3 − 2 = −5 (mínimo) ✓',
  'Sem tempo: y(0) = −2. Só a B dá −2 em x = 0.',
  fig='2024_15', figalt='Gráfico de uma senoide com máximo 1 em x = π/2, mínimo −5 em x = 3π/2 e passando por −2 em x = 0.')
q(2024, 16, 'Médio', 'Combinação simples',
  'Uma determinada guarnição do Exército Brasileiro possui n Capitães de Infantaria. Do universo possível, 2 serão escolhidos para a realização de um curso no exterior, sendo que 4 destes estão impedidos por já estarem envolvidos em outra missão. Existem 378 maneiras de se formar a dupla que será designada para o curso (já excluídos os militares impedidos). Marque a opção que contém o número de Capitães de Infantaria que integram a guarnição:',
  ['28', '29', '30', '31', '32'], 'E',
  'Dupla não tem ordem: combinação de (n − 4) tomados 2 a 2.',
  'C(n − 4, 2) = (n − 4)(n − 5)/2 = 378\n(n − 4)(n − 5) = 756 = 28 · 27\nn − 4 = 28 → n = 32',
  'Sem tempo: dois inteiros consecutivos com produto 756 → 27 e 28. Não esqueça de somar os 4 impedidos.')
q(2024, 17, 'Médio', 'Trigonometria e logaritmos',
  'Para todo x ∈ ℝ, a expressão cos(log((x² + 7)/(x⁴ + 5))) equivale a:',
  ['cos(log((x⁴ + 5)/(x² + 7)))', 'sen(log((x² + 7)/(x⁴ + 5)))', '−cos(log((x² + 7)/(x⁴ + 5)))', 'sen(log((x⁴ + 5)/(x² + 7)))', '−cos(log((x⁴ + 7)/(x² + 5)))'], 'A',
  'Inverter a fração troca o sinal do logaritmo, e o cosseno é uma função par.',
  'log(q/p) = −log(p/q)\ncos(−θ) = cos θ (cosseno é par)\ncos(log((x² + 7)/(x⁴ + 5))) = cos(−log((x⁴ + 5)/(x² + 7))) = cos(log((x⁴ + 5)/(x² + 7)))',
  'Sem tempo: fração invertida = log com sinal trocado; cosseno “não liga” para o sinal.')
q(2024, 18, 'Médio', 'Inequação quociente com raiz',
  'A quantidade de números inteiros que satisfazem a inequação √(x − 1)/(x² − 4x) ≤ 0 é igual a:',
  ['1', '2', '3', '4', '5'], 'C',
  'Domínio: x ≥ 1 (raiz) e x² − 4x ≠ 0. A raiz é sempre ≥ 0; a fração é ≤ 0 se o numerador é zero ou o denominador é negativo.',
  'Domínio: x ≥ 1, x ≠ 4 (e x ≠ 0)\nNumerador zero: x = 1 → 0/(−3) = 0 ✓\nNumerador positivo: precisa x² − 4x < 0 → 0 < x < 4\nSolução: 1 ≤ x < 4 → inteiros 1, 2, 3 → 3 inteiros',
  'Sem tempo: não esqueça o x = 1, que zera a raiz e satisfaz o “igual a zero”.')
q(2024, 19, 'Fácil', 'Teorema da bissetriz interna',
  'Observe o triângulo ABC (figura). Sabendo que o segmento de reta AD é a bissetriz do ângulo do vértice A, que o perímetro do triângulo ABC é igual a 54 cm e que as medidas dos segmentos de retas BD e DC valem, respectivamente, 8 cm e 16 cm, o produto das medidas dos lados AB e AC, em cm², é igual a:',
  ['125', '151', '176', '200', '225'], 'D',
  'A bissetriz interna divide o lado oposto na mesma razão dos lados adjacentes: AB/AC = BD/DC.',
  'BC = 8 + 16 = 24 → AB + AC = 54 − 24 = 30\nAB/AC = 8/16 = 1/2 → AC = 2AB\n3AB = 30 → AB = 10 e AC = 20\nAB · AC = 200',
  'Sem tempo: razão 1 : 2 e soma 30 → 10 e 20.',
  fig='2024_19', figalt='Triângulo ABC com a bissetriz AD; BD = 8 cm e DC = 16 cm.')
q(2024, 20, 'Médio', 'Polinômios (teorema de D’Alembert)',
  'Considere os polinômios P(x) = (3a + b)x⁵ − (4a + 2b)x³ − (a − 1)x + 2 e Q(x) = (2a)x⁴ + (2b)x² + bx − 1. Sabendo que ambos são divisíveis por (x − 1), assinale a alternativa que contém o correto valor de a + b:',
  ['−3', '−1', '0', '1', '3'], 'D',
  'Divisível por (x − 1) significa P(1) = 0 e Q(1) = 0.',
  'P(1) = 3a + b − 4a − 2b − a + 1 + 2 = −2a − b + 3 = 0 → b = 3 − 2a\nQ(1) = 2a + 2b + b − 1 = 2a + 3b − 1 = 0\n2a + 9 − 6a − 1 = 0 → a = 2 e b = −1\na + b = 1',
  'Sem tempo: D’Alembert: o resto da divisão por (x − a) é P(a). Substitua x = 1 nos dois.')

# ===== EsPCEx 2023 (concurso de 2023, 2º dia, Modelo D) =====
q(2023, 1, 'Médio', 'Sistemas lineares (combinação das equações)',
  'Dado o sistema:\n10x + 50y + 30z = 300\n20x + 140y + 80z = 500\nSendo x, y, z ∈ ℝ, então o valor de x + y + z é igual a:',
  ['20', '30', '40', '50', '60'], 'C',
  'O sistema tem 3 incógnitas e 2 equações, mas não é preciso achar x, y e z: basta combinar as equações para formar x + y + z.',
  'Simplificando: x + 5y + 3z = 30 e x + 7y + 4z = 25\nProcure α e β com α(x + 5y + 3z) + β(x + 7y + 4z) = x + y + z\nα + β = 1, 5α + 7β = 1 → α = 3, β = −2 (confere: 3α + 4β = 9 − 8 = 1 ✓)\nx + y + z = 3 · 30 − 2 · 25 = 90 − 50 = 40',
  'Sem tempo: quando pedem uma combinação (x + y + z) num sistema “incompleto”, combine as equações em vez de resolver.')
q(2023, 2, 'Fácil', 'Números complexos (divisão)',
  'Sendo i a unidade imaginária, a correta forma algébrica do número (4 − 2i)/(−2 + i) é:',
  ['−2 − (8/5)i', '−2 + (8/5)i', '2 − (8/5)i', '2', '−2'], 'E',
  'Antes de multiplicar pelo conjugado, olhe o numerador: 4 − 2i é múltiplo de −2 + i.',
  '4 − 2i = −2 · (−2 + i)\n(4 − 2i)/(−2 + i) = −2 · (−2 + i)/(−2 + i) = −2\nConferindo pelo conjugado: (4 − 2i)(−2 − i)/((−2)² + 1²) = (−8 − 4i + 4i + 2i²)/5 = −10/5 = −2',
  'Sem tempo: sempre teste se o numerador é múltiplo do denominador. Economiza a conta toda.')
q(2023, 3, 'Médio', 'Combinação e triângulo inscrito na semicircunferência',
  'Sobre uma semicircunferência de diâmetro AB, são dispostos 10 pontos distintos, incluindo A e B. Tomando-se quaisquer três pontos distintos dentre os 10, quantos triângulos não retângulos podem ser formados?',
  ['8', '10', '30', '112', '120'], 'D',
  'Três pontos de uma circunferência nunca são colineares. O triângulo é retângulo quando dois vértices são A e B (o ângulo inscrito que enxerga o diâmetro mede 90°).',
  'Total de triângulos: C(10, 3) = 120\nRetângulos: os que têm A e B como vértices; o terceiro é qualquer um dos outros 8 → 8 triângulos\n(sem A e B, o lado maior não é diâmetro, então não há ângulo reto)\nNão retângulos: 120 − 8 = 112',
  'Sem tempo: ângulo inscrito numa semicircunferência é reto. Total menos os que usam o diâmetro.')
q(2023, 4, 'Difícil', 'PG infinita e equação',
  'Qual o valor da soma das raízes da equação (x² + 2) + 2 + 4/(x² + 2) + 8/(x² + 2)² + ... = 8?',
  ['−1', '0', '1', '2', '3'], 'B',
  'Chame u = x² + 2. O primeiro membro é uma PG infinita de primeiro termo u e razão 2/u.',
  'PG: u, 2, 4/u, 8/u², ... com razão q = 2/u (converge se u > 2)\nSoma: u/(1 − 2/u) = u²/(u − 2) = 8\nu² = 8u − 16 → u² − 8u + 16 = 0 → (u − 4)² = 0 → u = 4 (e 4 > 2 ✓)\nx² + 2 = 4 → x = √2 ou x = −√2\nSoma das raízes: 0',
  'Sem tempo: a equação só depende de x², então as raízes reais vêm em pares ±. Soma 0.')
q(2023, 5, 'Difícil', 'Polígono regular (ângulo central e diagonais)',
  'Em um polígono regular ABCDEFG..., as interseções da mediatriz relativa ao lado CD com a bissetriz interna relativa ao vértice A e com o lado CD são, respectivamente, os pontos O₁ e M₁. Sabendo que o ângulo AÔ₁M₁ é igual a 75° e que o lado BC está contido no interior do ângulo AÔ₁M₁, o número de diagonais do polígono ABCDEFG... é igual a:',
  ['35', '44', '54', '65', '77'], 'C',
  'Num polígono regular, a mediatriz de um lado e a bissetriz de um ângulo interno passam pelo centro. Então O₁ é o centro e M₁ é o ponto médio de CD.',
  'O₁ = centro do polígono; ângulo central de cada lado: a = 360°/n\nDe OA até OM₁ passam os lados AB e BC inteiros e meio lado CD: 2,5 · a = 75° → a = 30°\nn = 360°/30° = 12 lados\nDiagonais: d = n(n − 3)/2 = 12 · 9/2 = 54',
  'Sem tempo: conte quantos “ângulos centrais” cabem no ângulo dado (aqui 2,5). Depois d = n(n − 3)/2.')
q(2023, 6, 'Médio', 'Domínio e imagem pelo gráfico',
  'Analise o gráfico da função f(x) (figura). Pode-se afirmar que os conjuntos domínio e imagem de f, respectivamente chamados de D(f) e Im(f), são:',
  ['D(f) = [1, 3) e Im(f) = [−2, −1] ∪ [1, 2]', 'D(f) = [1, 3) e Im(f) = (−2, −1] ∪ [1, 2]', 'D(f) = [1, 3) e Im(f) = [−2, −1] ∪ (1, 2]', 'D(f) = [1, 2) ∪ (2, 3] e Im(f) = (−2, −1] ∪ [1, 2]', 'D(f) = [1, 2) ∪ (2, 3] e Im(f) = [−2, 2]'], 'A',
  'Domínio: projete o gráfico no eixo x. Imagem: projete no eixo y. Bolinha cheia entra; vazia não entra, a não ser que outro ponto alcance o mesmo valor.',
  'Eixo x: o trecho de cima vai de 1 (cheia) até 2 (vazia); o de baixo começa em 2 (cheia) e vai até 3 (vazia) → D(f) = [1, 3)\nTrecho de cima: começa em 1 (cheia) e chega a 2 no pico → [1, 2]\nTrecho de baixo: começa em −1 (cheia) e desce até −2 (atingido) → [−2, −1]\nIm(f) = [−2, −1] ∪ [1, 2]',
  'Sem tempo: o x = 2 está no domínio pela bolinha cheia de baixo. Os valores −2 e 2 são atingidos (bicos do gráfico).',
  fig='2023_6', figalt='Gráfico de f: trecho de cima de (1, 1) até (2; 1,5) aberto, com pico em 2; trecho de baixo de (2, −1) até (3; −1,8) aberto, descendo até −2.')
q(2023, 7, 'Difícil', 'Tronco de pirâmide com esfera inscrita',
  'Uma esfera está inscrita em um tronco de pirâmide quadrangular regular cujas arestas das bases medem 4 cm e 5 cm, respectivamente. A área total do tronco de pirâmide, em cm², é igual a:',
  ['41', '81', '122', '160', '181'], 'C',
  'Corte o tronco por um plano vertical pelos pontos médios de lados opostos: aparece um trapézio isósceles de bases 4 e 5, cujos lados oblíquos são o apótema g do tronco, com um círculo inscrito.',
  'Trapézio com círculo inscrito: soma dos lados opostos é igual (teorema de Pitot) → g + g = 4 + 5 → g = 4,5 cm\nCada face lateral é um trapézio: (4 + 5)/2 · 4,5 = 20,25 → área lateral = 4 · 20,25 = 81\nBases: 4² + 5² = 16 + 25 = 41\nÁrea total: 81 + 41 = 122 cm²',
  'Sem tempo: esfera inscrita no tronco → apótema = (soma das arestas das bases)/2. Cuidado: 81 é só a lateral.')
q(2023, 8, 'Médio', 'Função quadrática (máximo)',
  'Um depósito de munições no formato retangular será construído em um campo de instrução do Exército Brasileiro. A planta da construção prevê que esse retângulo esteja inscrito em uma área cujo formato é de um triângulo isósceles de base 24 m e altura 16 m. A área máxima do depósito que atende a essas condições é igual a:',
  ['32 m²', '48 m²', '64 m²', '72 m²', '96 m²'], 'E',
  'Retângulo de altura h apoiado na base: o triângulo acima dele é semelhante ao grande, o que dá a largura em função de h.',
  'Semelhança: largura/24 = (16 − h)/16 → largura = 24 − 1,5h\nÁrea: A(h) = h(24 − 1,5h) = 24h − 1,5h²\nVértice: h = 24/(2 · 1,5) = 8 m → largura = 12 m\nA máx = 8 · 12 = 96 m²',
  'Sem tempo: o maior retângulo inscrito num triângulo tem metade da área do triângulo: (24 · 16/2)/2 = 96.')
q(2023, 9, 'Fácil', 'Retas perpendiculares',
  'Considere as retas r: −x/2 + 2y − 3 = 0 e s: ax + by + c = 0. Sabendo que r ⊥ s e que P(2, 2) ∈ s, assinale a opção que contém valores corretos possíveis para a, b e c respectivamente:',
  ['4, 1, 10', '4, 1, −10', '−4, −1, −10', '−4, 1, 10', '4, −1, 10'], 'B',
  'Retas perpendiculares: o produto dos coeficientes angulares é −1. Depois use o ponto P para achar c.',
  'r: 2y = x/2 + 3 → y = x/4 + 3/2 → mᵣ = 1/4\ns ⊥ r → mₛ = −4 → −a/b = −4 → a = 4b (com b = 1: a = 4)\nP(2, 2) ∈ s: 4 · 2 + 1 · 2 + c = 0 → c = −10\n(a, b, c) = (4, 1, −10)',
  'Sem tempo: teste o ponto nas alternativas: só a B dá 2a + 2b + c = 0 com a = 4b.')
q(2023, 10, 'Difícil', 'Sólidos de revolução (área lateral)',
  'Foi construído na EsPCEx um reservatório de água cuja seção reta do sólido que o representa e que passa pelo seu eixo de simetria é mostrada na figura. O formato tridimensional desse reservatório foi obtido pelo giro completo da seção reta em torno do eixo de simetria. Desejando-se realizar a pintura da área lateral do reservatório, a Prefeitura Militar da EsPCEx adquiriu uma tinta que tem rendimento de 5 metros quadrados por litro. Serão dadas duas demãos e não haverá desperdício nem mistura com água. Considerando π = 3, o mínimo número inteiro de litros de tinta necessários para a pintura é igual a:',
  ['74', '75', '76', '77', '78'], 'B',
  'O sólido é um cilindro grande (raio 2,5 e altura 6), um tronco de cone e um cilindro fino (raio 1,5 e altura 8). Some as três áreas laterais.',
  'Cilindro de cima: 2π · 2,5 · 6 = 30π\nCilindro de baixo: 2π · 1,5 · 8 = 24π\nTronco: raios 2,5 e 1,5; a geratriz g faz 60° com a horizontal e avança 1 m na horizontal → g = 1/cos 60° = 2 m\nLateral do tronco: π(R + r)g = π · 4 · 2 = 8π\nTotal: 62π = 62 · 3 = 186 m²; duas demãos: 372 m²\nTinta: 372/5 = 74,4 litros → no mínimo 75 litros',
  'Sem tempo: litros “mínimo inteiro” → arredonde para cima. 74 é a armadilha.',
  fig='2023_10', figalt='Seção do reservatório: retângulo de cima com 5 m de largura e 6 m de altura, trecho inclinado a 60°, e retângulo de baixo com 3 m de largura e 8 m de altura.')
q(2023, 11, 'Difícil', 'Probabilidade geométrica',
  'Um segmento de reta de 2 cm deve ser dividido em três partes. Qual a probabilidade dessas três partes formarem um triângulo?',
  ['1/8', '1/5', '1/4', '1/3', '1/2'], 'C',
  'Chame as partes de x, y e 2 − x − y. Todas as divisões possíveis formam uma região no plano xy; os casos favoráveis são os que respeitam a desigualdade triangular.',
  'Possíveis: x > 0, y > 0, x + y < 2 → triângulo de área 2 · 2/2 = 2\nDesigualdade triangular: cada parte < metade do total = 1\nx < 1, y < 1 e 2 − x − y < 1 → x + y > 1\nFavorável: triângulo de vértices (1, 0), (0, 1), (1, 1) → área 1/2\nP = (1/2)/2 = 1/4',
  'Sem tempo: resultado clássico: quebrar um segmento em 3 partes ao acaso forma triângulo com probabilidade 1/4.')
q(2023, 12, 'Médio', 'Equação trigonométrica',
  'Sabendo que x ∈ [0, 2π], o número de soluções da equação cos(3x − π/4) = 0 é igual a:',
  ['2', '3', '4', '5', '6'], 'E',
  'cos θ = 0 quando θ = π/2 + kπ. Isole x e conte os k que caem em [0, 2π].',
  '3x − π/4 = π/2 + kπ → 3x = 3π/4 + kπ → x = π/4 + kπ/3\nx ≤ 2π → kπ/3 ≤ 7π/4 → k ≤ 5,25\nk = 0, 1, 2, 3, 4, 5 → 6 soluções',
  'Sem tempo: cos(3x + ...) tem 3 períodos em [0, 2π], e cada período tem 2 zeros → 6.')
q(2023, 13, 'Difícil', 'Equação exponencial',
  'Sabendo que x ∈ ℝ, o conjunto solução S da equação 4ˣ + 10ˣ = 25ˣ é:',
  ['S = {(−1 + √5)/2}', 'S = {(−1 − √5)/2}', 'S = {(−1 + √5)/2, (−1 − √5)/2}', 'S = {log₂/₅((−1 + √5)/2)}', 'S = {log₂/₅((−1 − √5)/2)}'], 'D',
  '4 = 2², 10 = 2 · 5 e 25 = 5². Divida tudo por 25ˣ e use u = (2/5)ˣ.',
  'Dividindo por 25ˣ: (2/5)²ˣ + (2/5)ˣ = 1\nu = (2/5)ˣ > 0: u² + u − 1 = 0 → u = (−1 ± √5)/2\nComo u > 0: u = (−1 + √5)/2\n(2/5)ˣ = (−1 + √5)/2 → x = log₂/₅((−1 + √5)/2)',
  'Sem tempo: A e C dão o valor de u, não de x. E é log de número negativo (não existe).')
q(2023, 14, 'Médio', 'Determinante e módulo',
  'Sabendo que x ∈ ℝ, o produto dos valores de x que tornam nulo o determinante da matriz de linhas (1, 2, 7), (0, 1, 2) e (1, |x|, x²) é igual a:',
  ['−9', '−3', '0', '3', '9'], 'A',
  'Desenvolva pela primeira coluna (tem um zero) e lembre que x² = |x|².',
  'det = 1 · (1 · x² − 2|x|) + 1 · (2 · 2 − 7 · 1) = x² − 2|x| − 3\nCom t = |x|: t² − 2t − 3 = 0 → t = 3 ou t = −1 (não serve)\n|x| = 3 → x = 3 ou x = −3\nProduto: 3 · (−3) = −9',
  'Sem tempo: equação em |x| dá raízes simétricas; o produto é −(raiz)².')
q(2023, 15, 'Difícil', 'Conjuntos e domínio de funções',
  'Dados os conjuntos A ⊂ ℝ, B ⊂ ℝ e C ⊂ (A ∪ B). Se A ∪ B, A ∩ C e B ∩ C são, respectivamente, os domínios das funções reais definidas por: log(2x − √π/2), √(−x² + 7x − 12) e √((x − 2π/3)/(7/2 − x)), é correto afirmar que:',
  ['C = [π/3, 3]', 'C = [2π/3, 4]', 'C = [2π/3, 7/2]', 'C = [√π/4, 2π/3]', 'C = [√π/4, 7/2]'], 'B',
  'Como C ⊂ A ∪ B, vale C = (A ∩ C) ∪ (B ∩ C). Basta achar os dois domínios das raízes e unir.',
  'A ∩ C: −x² + 7x − 12 ≥ 0 → x² − 7x + 12 ≤ 0 → 3 ≤ x ≤ 4 → [3, 4]\nB ∩ C: (x − 2π/3)/(7/2 − x) ≥ 0 → 2π/3 ≤ x < 7/2 → [2π/3, 7/2)\nC = C ∩ (A ∪ B) = (A ∩ C) ∪ (B ∩ C) = [2π/3, 7/2) ∪ [3, 4]\n2π/3 ≈ 2,09 → C = [2π/3, 4]',
  'Sem tempo: o domínio do log nem é necessário. C é a união dos outros dois domínios.')
q(2023, 16, 'Fácil', 'Equação com função',
  'Dada a função real f(x) = x² + 1, a solução de f(x) = f(2√x) + 5 pertence ao conjunto:',
  ['(−∞, −5]', '(−5, −1]', '(−1, 1]', '(1, 5]', '(5, +∞)'], 'D',
  'Substitua 2√x na lei da função e lembre que √x exige x ≥ 0.',
  'f(2√x) = (2√x)² + 1 = 4x + 1\nx² + 1 = 4x + 1 + 5 → x² − 4x − 5 = 0 → x = 5 ou x = −1\nx ≥ 0 por causa de √x → x = 5\n5 ∈ (1, 5]',
  'Sem tempo: −1 é a armadilha; a raiz quadrada não aceita x negativo.')
q(2023, 17, 'Fácil', 'Posição relativa de circunferências',
  'Considere as circunferências λ₁: x² + y² − 2x − 4y + 1 = 0 e λ₂: x² + y² + 4x − 10y + 13 = 0. Qual a posição relativa de λ₁ e λ₂?',
  ['Uma interior à outra.', 'Tangentes interiormente.', 'Exteriores.', 'Tangentes exteriormente.', 'Secantes.'], 'E',
  'Ache centros e raios completando quadrados; compare a distância entre os centros com r₁ + r₂ e |r₁ − r₂|.',
  'λ₁: (x − 1)² + (y − 2)² = 4 → C₁(1, 2), r₁ = 2\nλ₂: (x + 2)² + (y − 5)² = 16 → C₂(−2, 5), r₂ = 4\nd = √(3² + 3²) = 3√2 ≈ 4,24\n|r₁ − r₂| = 2 < d < 6 = r₁ + r₂ → secantes',
  'Sem tempo: centro (−D/2, −E/2) e r² = a² + b² − F.')
q(2023, 18, 'Médio', 'Elipse (eixos e focos)',
  'A fim de proporcionar a seus militares melhores condições para a prática de Treinamento Físico Militar, um Batalhão do Exército Brasileiro planeja construir uma pista de corrida. Sabe-se que a pista deverá ser limitada por duas elipses, conforme a figura. A largura da pista ainda será definida, mas já existe a determinação de que a distância de P1 a P2 seja de 120 metros. Planeja-se também instalar um mastro em cada foco da elipse interior, representados na figura pelos pontos R1 e R2, para que posteriormente o Batalhão possa hastear bandeiras. A ordem é que os mastros possuam a distância de 80 metros entre si. Considere a equação da elipse interior como x²/a² + y²/b² = 1. Assinale a alternativa que contém o valor, em metros, de a + b:',
  ['60 + 20√5', '60 + 40√5', '60 + 100√5', '40', '80'], 'A',
  'P1 e P2 são os vértices do eixo maior da elipse interior (2a) e R1, R2 são os focos (2c). Na elipse, a² = b² + c².',
  '2a = 120 → a = 60\n2c = 80 → c = 40\nb² = a² − c² = 3600 − 1600 = 2000 → b = √2000 = 20√5\na + b = 60 + 20√5',
  'Sem tempo: na elipse o “a” é a hipotenusa: a² = b² + c² (na hipérbole é c² = a² + b²).',
  fig='2023_18', figalt='Duas elipses concêntricas; na interior, o eixo maior P1P2 com os focos R1 e R2.')
q(2023, 19, 'Médio', 'Polinômios (pesquisa de raízes)',
  'Em relação ao polinômio p: ℂ → ℂ dado por p(x) = 2x⁴ − 3x³ + 3x² − 3x + 1, pode-se afirmar que:',
  ['possui 1 raiz inteira, 1 irracional e 2 complexas não reais.', 'possui 1 raiz inteira, 1 racional não inteira e 2 complexas não reais.', 'possui 2 raízes racionais e 2 irracionais.', 'possui somente raízes inteiras.', 'possui 1 raiz inteira e 3 racionais não inteiras.'], 'B',
  'Soma dos coeficientes = 0 → x = 1 é raiz. Divida e fatore o que sobrar por agrupamento.',
  'p(1) = 2 − 3 + 3 − 3 + 1 = 0 → x = 1 é raiz\np(x) = (x − 1)(2x³ − x² + 2x − 1)\n2x³ − x² + 2x − 1 = x²(2x − 1) + (2x − 1) = (2x − 1)(x² + 1)\nRaízes: 1 (inteira), 1/2 (racional não inteira), i e −i (complexas não reais)',
  'Sem tempo: soma dos coeficientes zero → 1 é raiz. Depois tente agrupar de dois em dois.')
q(2023, 20, 'Fácil', 'Propriedades dos logaritmos',
  'Sabendo que log(a) = A, log(b) = B e log(c) = C, temos que o valor de log(a² · b/√c) é igual a:',
  ['−2A + B + C/2', '−2A − B + C/2', '2A + B − C/2', '2A − B − C/2', '2A − B + C/2'], 'C',
  'Produto vira soma, quociente vira diferença e expoente desce multiplicando (√c = c^(1/2)).',
  'log(a² · b/√c) = log a² + log b − log c^(1/2)\n= 2 log a + log b − (1/2) log c\n= 2A + B − C/2',
  'Sem tempo: o que está em cima entra com +, o que está embaixo entra com −.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'espcex_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes')
