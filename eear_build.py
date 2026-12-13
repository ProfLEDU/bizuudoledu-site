# EEAR (Aeronáutica): Matemática do Exame de Escolaridade do CFS (questões 49 a 72, 4 alternativas).
# Provas "demais especialidades" CFS 1/2024 (código 02) e CFS 2/2024 (código 14), com o gabarito oficial no mesmo PDF,
# cópias publicadas pelo Eu Militar (o site da EEAR bloqueia acesso automático). Decisão do professor em 13/12/2026:
# pode usar, conferindo cada questão com a resolução. Anuladas ficam de fora.
# Gera eear_q.json. Figuras em work/q2024<a|b>r_<num>.png; IDs dos blobs em eear_ids.json.
import json, os, re, subprocess
R = os.path.dirname(os.path.abspath(__file__)) + '/'
ID = json.load(open(R + 'eear_ids.json')) if os.path.exists(R + 'eear_ids.json') else {}
FILES = {k: 'q2024%sr_%s' % ({'1': 'a', '2': 'b'}[k[0]], k.split('_')[1]) for k in ID}
PDF = {'CFS 1/2024': 'eear_cfs1_2024.pdf', 'CFS 2/2024': 'eear_cfs2_2024.pdf'}


def gab(y):
    t = subprocess.run(['pdftotext', '-layout', '/mnt/project-files/militares/' + PDF[y], '-'], capture_output=True, text=True).stdout
    t = t.split('GABARITO OFICIAL', 2)[2]
    out = {}
    for m in re.finditer(r'\b(49|5\d|6\d|7[0-2])\s+([A-D]|ANULADA)\b', t[:3000]):
        out.setdefault(int(m.group(1)), m.group(2))
    assert len(out) == 24, out
    return out


G = {}
Q = []


def q(year, num, level, topic, statement, alts, letter, why, steps, tip, fig='', figalt=''):
    if year not in G:
        G[year] = gab(year)
    assert G[year][num] == letter, (year, num, G[year].get(num), letter)
    assert len(alts) == 4
    Q.append(dict(exam='EEAR', year=year, num=num, level=level, topic=topic, statement=statement, alts=alts, correct='ABCD'.index(letter),
                  why=why, steps=steps, tip=tip, fig=('/_blob/' + ID[fig]) if fig in ID else ('PENDENTE:' + fig if fig else ''), figalt=figalt,
                  imgs=[], credit=''))


A, B = 'CFS 1/2024', 'CFS 2/2024'
# ===== CFS 1/2024 (código 02) - questão 68 anulada =====
q(A, 49, 'Fácil', 'Função do 1º grau',
  'Seja f(x) = ax + b uma função polinomial do 1º grau, decrescente, tal que f(3) = 5. Assim, é possível que ______.',
  ['b = 3', 'a = 2', 'f(1) = 4', 'f(6) = 1'], 'D',
  'Decrescente significa a < 0. Teste cada alternativa junto com f(3) = 5 e veja qual dá inclinação negativa.',
  'A: b = 3 → 3a + 3 = 5 → a = 2/3 > 0 ✗\nB: a = 2 > 0 ✗\nC: f(1) = 4 e f(3) = 5 → a = (5 − 4)/(3 − 1) = 1/2 > 0 ✗\nD: f(6) = 1 e f(3) = 5 → a = (1 − 5)/(6 − 3) = −4/3 < 0 ✓',
  'Sem tempo: decrescente → quando x aumenta, f diminui. De f(3) = 5 para f(6) = 1, diminuiu.')
q(A, 50, 'Médio', 'Cilindro (cunha cilíndrica)',
  'Seja um cilindro circular reto de raio da base medindo 3 cm e de 12 cm de altura. Ele é seccionado por dois planos que passam por um ponto P, pertencente a uma geratriz do cilindro, distando 3 cm de uma das bases, conforme a figura. Considerando as medidas apresentadas, todas em cm, o volume da parte sombreada é _____ π cm³.',
  ['9', '27', '54', '81'], 'B',
  'O plano inclinado vai da altura 3 (em P) até a altura 9 do lado oposto. Ele corta o pedaço de cilindro entre essas alturas em duas metades iguais.',
  'Trecho do cilindro entre as alturas 3 e 9: altura 6\nVolume desse trecho: π · 3² · 6 = 54π\nO plano inclinado passa pelo meio (simetria): a parte sombreada é metade\nV = 54π/2 = 27π cm³',
  'Sem tempo: plano inclinado que corta o cilindro de lado a lado divide o trecho em duas partes iguais.',
  fig='1_50', figalt='Cilindro com um plano horizontal a 3 cm da base e um plano inclinado partindo de P; a parte sombreada fica entre eles.')
q(A, 51, 'Fácil', 'Domínio de função',
  'Seja a função f(x) = ⁶√(5 + x)/(3x + 15) − ∛(5 − x)/√(x² + 25), definida nos reais. É correto afirmar que se x é um elemento do seu domínio, então x é um número real tal que _______.',
  ['x > −5', 'x < −5', 'x > 5', 'x < 5'], 'A',
  'Raiz de índice par exige radicando ≥ 0; denominador não pode ser zero. Raiz cúbica aceita qualquer real.',
  '⁶√(5 + x): 5 + x ≥ 0 → x ≥ −5\n3x + 15 ≠ 0 → x ≠ −5\n√(x² + 25): sempre positivo (nunca zera)\n∛(5 − x): sem restrição\nDomínio: x > −5',
  'Sem tempo: x = −5 zera o denominador. Por isso o sinal é estrito.')
q(A, 52, 'Médio', 'Polígonos regulares (mediatrizes)',
  'Em um pentágono regular ABCDE, as mediatrizes dos lados AB e BC formam um ângulo, oposto ao vértice B, cuja medida é _____.',
  ['36°', '54°', '72°', '108°'], 'C',
  'As mediatrizes se cruzam no centro O e formam com B um quadrilátero com dois ângulos retos (nos pontos médios dos lados).',
  'Ângulo interno do pentágono: 180° · 3/5 = 108°\nQuadrilátero B, M (meio de AB), O, N (meio de BC): ângulos 108° + 90° + 90° + x = 360°\nx = 72° (é o ângulo central 360°/5)',
  'Sem tempo: o ângulo entre mediatrizes de lados vizinhos é o ângulo central: 360°/n.')
q(A, 53, 'Fácil', 'Equação trigonométrica',
  'Se 2π rad ≤ x ≤ 4π rad e se sen x = √3/2, então os possíveis valores de x somam ______ π rad.',
  ['3', '5', '3/2', '5/2'], 'B',
  'Na 1ª volta, sen x = √3/2 em π/3 e 2π/3. Na 2ª volta, some 2π.',
  'x = 2π + π/3 = 7π/3\nx = 2π + 2π/3 = 8π/3\nSoma: 15π/3 = 5π',
  'Sem tempo: os dois arcos somam π (simétricos em relação a π/2) mais 2 · 2π.')
q(A, 54, 'Difícil', 'Geometria analítica e razão áurea',
  'Em um plano cartesiano, os pontos A, B e C estão sobre a reta de equação y = x, sendo que B está entre A e C. Se as abscissas de A e C são, respectivamente, 0 e 6, e se AC/AB = AB/BC, então a ordenada de B é _______.',
  ['4(√6 − 1)', '3(√5 − 1)', '4', '3'], 'B',
  'Na reta y = x, as distâncias são proporcionais às abscissas (todas multiplicadas por √2). Chame de t a abscissa de B.',
  'AB = t√2, BC = (6 − t)√2, AC = 6√2\nAC/AB = AB/BC → AB² = AC · BC\n2t² = 2 · 6(6 − t) → t² + 6t − 36 = 0\nt = −3 + √45 = 3√5 − 3 = 3(√5 − 1)\nComo y = x, a ordenada também é 3(√5 − 1)',
  'Sem tempo: é a divisão áurea do segmento: o pedaço maior é 6 · (√5 − 1)/2.')
q(A, 55, 'Fácil', 'Arco duplo',
  'Se cos x = −0,8, então o valor de (1 − cos 2x) é igual a _______.',
  ['0,36', '0,72', '0,84', '0,96'], 'B',
  'cos 2x = 1 − 2sen² x, então 1 − cos 2x = 2sen² x.',
  'sen² x = 1 − 0,64 = 0,36\n1 − cos 2x = 2 · 0,36 = 0,72',
  'Sem tempo: ou use cos 2x = 2cos² x − 1 = 0,28 → 1 − 0,28 = 0,72.')
q(A, 56, 'Fácil', 'Média ponderada',
  'Em uma turma de 40 alunos, a média das notas de uma avaliação de matemática foi 8,0 pontos. Se na turma tem 30 meninas, e se a média das notas só dos meninos foi 7,0 pontos, então a média das notas só das meninas foi, aproximadamente, ______ pontos.',
  ['8,2', '8,3', '8,8', '9,0'], 'B',
  'Média × quantidade = soma das notas. A soma total é a soma dos meninos mais a das meninas.',
  'Soma total: 40 · 8 = 320\nMeninos: 10 · 7 = 70\nMeninas: 320 − 70 = 250 → média 250/30 ≈ 8,3',
  'Sem tempo: trabalhe com as somas, nunca com média de médias.')
q(A, 57, 'Médio', 'Lei dos cossenos (relógio)',
  'Em um relógio, o ponteiro dos minutos mede 2 cm e o das horas mede 1 cm. Ao marcar pontualmente 10h nesse relógio, a distância entre as extremidades dos ponteiros é de _____ cm.',
  ['√3', '√2', '1,5', '2'], 'A',
  'Às 10h o ponteiro dos minutos está no 12 e o das horas no 10: são 2 “horas” de diferença, 2 · 30° = 60°.',
  'Ângulo entre os ponteiros: 60°\nd² = 2² + 1² − 2 · 2 · 1 · cos 60° = 5 − 2 = 3\nd = √3 cm',
  'Sem tempo: cada hora do mostrador vale 30°.')
q(A, 58, 'Médio', 'Função exponencial e logaritmos',
  'Suponha que a função f(t) = (1/2)^(2t) × 100, para todo t real não negativo, indica o percentual de uma medicação presente no corpo de um indivíduo, após t horas de sua aplicação (t = 0 é o momento da aplicação). Assim, o tempo necessário para que reste apenas 1% do medicamento no organismo está entre _____ h e _____ h.',
  ['2 − 3', '3 − 4', '4 − 5', '5 − 6'], 'B',
  'Iguale f(t) a 1 e isole t com logaritmo. (1/2)^(2t) = (1/4)^t.',
  '100 · (1/4)^t = 1 → 4^t = 100\nt = log 100/log 4 = 2/0,602 ≈ 3,3 h\nEntre 3 h e 4 h',
  'Sem tempo: 4³ = 64 < 100 < 256 = 4⁴, então t está entre 3 e 4.')
q(A, 59, 'Médio', 'Áreas (hexágono e círculos inscritos)',
  'Seja um hexágono regular de 2 cm de lado. Ele foi dividido em 6 triângulos equiláteros e, em cada triângulo, foi inscrito um círculo, como na figura. Considerando π = 3 e √3 = 1,7, a parte do hexágono que é externa aos círculos tem ______ cm² de área.',
  ['3,2', '3,6', '4,2', '4,6'], 'C',
  'Área do hexágono menos 6 círculos. O raio do círculo inscrito no triângulo equilátero é 1/3 da altura.',
  'Hexágono: 6 · (2²√3/4) = 6√3 = 10,2 cm²\nAltura do triângulo: √3 → raio inscrito: √3/3 → r² = 1/3\nCada círculo: 3 · 1/3 = 1 cm² → 6 círculos: 6 cm²\nParte externa: 10,2 − 6 = 4,2 cm²',
  'Sem tempo: raio inscrito no equilátero = lado/(2√3).',
  fig='1_59', figalt='Hexágono regular dividido em seis triângulos equiláteros, com um círculo inscrito em cada um; a parte de fora dos círculos é cinza.')
q(A, 60, 'Médio', 'Semelhança e Pitágoras',
  'Seja o triângulo ABC, retângulo em B, tal que o ponto E está em sua hipotenusa e o ponto D, no cateto AB, conforme a figura (AE = EC = 2 cm, AD = c cm, BC = b cm, ED ⊥ AB). Assim, o valor de b² + 4c² é _____.',
  ['4', '8', '12', '16'], 'D',
  'ADE é semelhante a ABC (ambos retângulos com o ângulo A em comum). Como AE é metade de AC, AD é metade de AB.',
  'AC = 2 + 2 = 4\nSemelhança: AD/AB = AE/AC = 1/2 → AB = 2c\nPitágoras em ABC: (2c)² + b² = 4²\nb² + 4c² = 16',
  'Sem tempo: 4c² = (2c)² já sugere usar AB = 2c no Pitágoras.',
  fig='1_60', figalt='Triângulo ABC retângulo em B; E na hipotenusa com AE = EC = 2 cm; ED perpendicular a AB, com AD = c e BC = b.')
q(A, 61, 'Fácil', 'Números complexos (módulo e argumento)',
  'Sejam os números complexos z₁ = 6 + 8i e z₂ = 12 + 5i. Se ρ₁ e θ₁ são, respectivamente, o módulo e o argumento de z₁ e se ρ₂ e θ₂, módulo e argumento de z₂, é correto afirmar que _______.',
  ['ρ₁ < ρ₂ e θ₁ < θ₂', 'ρ₁ < ρ₂ e θ₁ > θ₂', 'ρ₁ > ρ₂ e θ₁ < θ₂', 'ρ₁ > ρ₂ e θ₁ > θ₂'], 'B',
  'Módulo = √(a² + b²). Os dois estão no 1º quadrante: compare os argumentos pela tangente b/a.',
  'ρ₁ = √(36 + 64) = 10; ρ₂ = √(144 + 25) = 13 → ρ₁ < ρ₂\ntg θ₁ = 8/6 ≈ 1,33; tg θ₂ = 5/12 ≈ 0,42 → θ₁ > θ₂',
  'Sem tempo: no 1º quadrante, tangente maior → ângulo maior.')
q(A, 62, 'Fácil', 'Interpolação aritmética',
  'Ao inserir x meios aritméticos entre 1 e x², obtém-se uma P.A. de razão r. Se x for igual a 7, então r é igual a _____.',
  ['x', 'x + 1', 'x + 2', 'x − 1'], 'D',
  'Com x meios, a PA tem x + 2 termos: a₁ = 1 e o último é x².',
  'x² = 1 + (x + 1) · r\nr = (x² − 1)/(x + 1) = x − 1\nPara x = 7: r = 6 = x − 1',
  'Sem tempo: n meios → n + 1 “saltos” de razão r.')
q(A, 63, 'Médio', 'Inequação quociente',
  'Dadas as funções f(x) = 2x + 1 e g(x) = x − 3, os valores reais de x para os quais f(x)/g(x) ≥ 1 são ____________.',
  ['3 ≤ x < 4', '−4 ≤ x ≤ 3', 'x ≤ −4 ou x > 3', 'x ≤ −1/2 ou x > 4'], 'C',
  'Nunca multiplique pelo denominador sem saber o sinal. Passe o 1 para a esquerda e estude o sinal da fração.',
  '(2x + 1)/(x − 3) − 1 ≥ 0 → (x + 4)/(x − 3) ≥ 0\nRaiz do numerador: −4 (entra); do denominador: 3 (não entra)\nQuadro de sinais: x ≤ −4 ou x > 3',
  'Sem tempo: teste x = 0: 1/(−3) ≥ 1? Não. Elimina B. Teste x = −5: −9/−8 ≥ 1 ✓.')
q(A, 64, 'Médio', 'Tronco de cone (volume)',
  'De um cone circular reto de 9 cm de altura e de raio da base medindo R cm retira-se um cone, também circular reto, de 3 cm de altura e de raio da base medindo r cm, conforme a figura. Se R = 3r, o volume do sólido que restou é ______ πr² cm³.',
  ['16', '24', '26', '34'], 'C',
  'Volume que resta = cone grande − cone pequeno, com V = (1/3)πr²h.',
  'Cone grande: (1/3)π(3r)² · 9 = 27πr²\nCone pequeno: (1/3)πr² · 3 = πr²\nRestou: 27πr² − πr² = 26πr²',
  'Sem tempo: razão de semelhança 3 → razão de volumes 27. Restou 27 − 1 = 26.',
  fig='1_64', figalt='Cone de 9 cm de altura com o cone pequeno de 3 cm retirado do topo; a parte que resta (tronco, de 6 cm) é cinza.')
q(A, 65, 'Fácil', 'Congruência de triângulos',
  'Na figura, os triângulos ABC e EDC são congruentes (ângulos α em A e em E, ângulos β em C; AB = 2y + 15, BC = 2x − 2, ED = 4y − 5, DC = x + 10). Considerando os valores dados na figura, o valor de x − y é igual a _____.',
  ['22', '12', '1', '2'], 'D',
  'Os ângulos iguais dizem quem corresponde a quem: A ↔ E, C ↔ C e, por fim, B ↔ D.',
  'AB = ED: 2y + 15 = 4y − 5 → y = 10\nBC = DC: 2x − 2 = x + 10 → x = 12\nx − y = 12 − 10 = 2',
  'Sem tempo: lado oposto a α corresponde a lado oposto a α.',
  fig='1_65', figalt='Dois triângulos opostos pelo vértice C: ABC com AB = 2y + 15 e BC = 2x − 2; EDC com ED = 4y − 5 e DC = x + 10.')
q(A, 66, 'Fácil', 'Estatística (mediana)',
  'Um professor de Educação Física quer dividir os 20 alunos de uma turma em 2 times, de forma que em cada time tenha 5 alunos dentre os mais baixos e 5 alunos dentre os mais altos. A medida que servirá de parâmetro para o professor saber se um aluno está entre os maiores ou entre os menores, e assim fazer a divisão desejada, é _____________ das estaturas dos alunos.',
  ['a moda', 'a média', 'a mediana', 'o desvio padrão'], 'C',
  'Separar os dados em metade de baixo e metade de cima é exatamente o papel da mediana.',
  'Ordenando as 20 alturas, a mediana fica entre a 10ª e a 11ª\n10 alunos abaixo (os mais baixos) e 10 acima (os mais altos)',
  'Sem tempo: mediana = divide ao meio.')
q(A, 67, 'Médio', 'Ângulo entre tangentes',
  'Sejam os pontos A e B pertencentes a uma circunferência λ, pelos quais são traçadas duas retas tangentes à λ e não paralelas entre si. Se a corda AB é o lado de um eneágono regular inscrito em λ, o ângulo obtuso formado pelas referidas retas mede ______.',
  ['100°', '120°', '140°', '160°'], 'C',
  'O ângulo central do eneágono é 360°/9. As tangentes são perpendiculares aos raios e formam um quadrilátero com o centro.',
  'Ângulo central: 360°/9 = 40°\nQuadrilátero O, A, P, B: 90° + 90° + 40° + P = 360° → P = 140°',
  'Sem tempo: ângulo entre tangentes = 180° − ângulo central.')
q(A, 69, 'Fácil', 'Volume da esfera',
  'Uma esfera metálica de raio R = 6 cm será derretida e todo o seu material será utilizado para fazer esferas menores de 8π cm³ de volume. O número dessas esferas menores que serão feitas é _______.',
  ['24', '36', '48', '60'], 'B',
  'O volume se conserva: divida o volume da esfera grande pelo de cada esfera pequena.',
  'V = (4/3)π · 6³ = 288π cm³\n288π/8π = 36 esferas',
  'Sem tempo: (4/3) · 216 = 288.')
q(A, 70, 'Médio', 'Combinação',
  'Um professor de Matemática dispõe de 8 questões de Geometria e 6 de Trigonometria para montar uma prova de 5 questões. O número de provas diferentes que ele pode montar usando 3 questões de Geometria e 2 de Trigonometria ou que contenham apenas questões de Geometria, sendo que uma mudança de ordem das questões não é considerada uma prova diferente, está entre ___________.',
  ['600 e 700', '700 e 800', '800 e 900', '900 e 1000'], 'C',
  'A ordem não importa: combinação. Os dois casos são separados (“ou”), então se somam.',
  '3 de Geometria e 2 de Trigonometria: C(8, 3) · C(6, 2) = 56 · 15 = 840\nSó Geometria: C(8, 5) = 56\nTotal: 840 + 56 = 896',
  'Sem tempo: “ou” soma, “e” multiplica.')
q(A, 71, 'Fácil', 'Composição de funções',
  'São dadas as funções definidas por f(x) = x − 3 e g(x) = 2x² − 1. Se x = 2, então f(x + 1) + g(f(x)) é igual a ____.',
  ['−2', '0', '1', '2'], 'C',
  'Calcule de dentro para fora.',
  'f(x + 1) = f(3) = 0\nf(2) = −1 → g(−1) = 2 · 1 − 1 = 1\nSoma: 0 + 1 = 1',
  'Sem tempo: substitua números, não monte a lei da composta.')
q(A, 72, 'Fácil', 'Arranjo',
  'Utilizando os algarismos de 1 a 9, o número de senhas de 6 algarismos diferentes que podem ser criadas é ______. (Cₙ,ₚ = combinação e Pₙ = permutação.)',
  ['C₉,₆ × P₆', 'C₉,₆ × P₃', 'C₉,₆ ÷ P₆', 'C₉,₆ ÷ P₃'], 'A',
  'Em senha a ordem importa: é arranjo. E arranjo = escolher (combinação) e depois ordenar (permutação).',
  'A₉,₆ = 9!/3!\nC₉,₆ = 9!/(6! · 3!) → C₉,₆ × 6! = 9!/3! = A₉,₆\nResposta: C₉,₆ × P₆',
  'Sem tempo: Arranjo = Combinação × Permutação dos escolhidos.')

# ===== CFS 2/2024 (código 14) - questão 50 anulada =====
q(B, 49, 'Fácil', 'Teorema de Tales (semelhança)',
  'Num triângulo ABC, BC = 20 cm. Os pontos P, Q e R dividem o lado AB em quatro partes iguais, sendo P o ponto mais próximo de B. Seja S um ponto de AC, de forma que PS // BC. Então, PS = ___ cm.',
  ['15', '10', '9', '5'], 'A',
  'PS paralelo a BC forma o triângulo APS semelhante a ABC. P está a 3/4 do caminho de A até B.',
  'AP = 3/4 de AB (P é o mais próximo de B)\nAPS ~ ABC: PS/BC = AP/AB = 3/4\nPS = 3/4 · 20 = 15 cm',
  'Sem tempo: 5 é a armadilha de quem pegou o ponto mais perto de A.')
q(B, 51, 'Fácil', 'Gráficos estatísticos',
  'Um gráfico estatístico que utiliza em sua construção as frequências acumuladas é',
  ['a ogiva.', 'o histograma.', 'o pictograma.', 'o gráfico em setores.'], 'A',
  'A ogiva (polígono de frequências acumuladas) liga os pontos das frequências acumuladas.',
  'Histograma: frequências simples em barras\nPictograma: figuras\nSetores: partes de um todo\nOgiva: frequências acumuladas ✓',
  'Sem tempo: ogiva = acumulada.')
q(B, 52, 'Médio', 'Combinação (pelo menos)',
  'Lucas possui 8 camisetas e 5 bermudas. Ele irá viajar e levará em sua mala 6 dessas 13 peças de roupas. O número de possibilidades que Lucas tem para arrumar a sua mala, contendo pelo menos 3 de suas bermudas, é ______.',
  ['420', '537', '650', '708'], 'D',
  'Separe em casos: 3, 4 ou 5 bermudas, completando com camisetas até 6 peças.',
  '3 bermudas e 3 camisetas: C(5, 3) · C(8, 3) = 10 · 56 = 560\n4 bermudas e 2 camisetas: C(5, 4) · C(8, 2) = 5 · 28 = 140\n5 bermudas e 1 camiseta: 1 · 8 = 8\nTotal: 708',
  'Sem tempo: “pelo menos” → some os casos possíveis.')
q(B, 53, 'Fácil', 'Funções trigonométricas (crescimento)',
  'Os gráficos das funções reais f(x) = sen x e g(x) = cos x, para x variando de 3π/2 a 2π, são, respectivamente,',
  ['crescente e crescente.', 'crescente e decrescente.', 'decrescente e crescente.', 'decrescente e decrescente.'], 'A',
  'De 3π/2 a 2π é o 4º quadrante. Veja o que acontece com seno e cosseno no ciclo.',
  'sen: vai de −1 (em 3π/2) a 0 (em 2π) → crescente\ncos: vai de 0 a 1 → crescente',
  'Sem tempo: no 4º quadrante os dois sobem.')
q(B, 54, 'Fácil', 'Distribuição de frequências',
  'A tabela apresenta as notas dos alunos de uma turma em uma avaliação (dados fictícios):\nClasse 1: 0 ⊢ 2 → 1\nClasse 2: 2 ⊢ 4 → 1\nClasse 3: 4 ⊢ 6 → 12\nClasse 4: 6 ⊢ 8 → 21\nClasse 5: 8 ⊢ 10 → 7\nEntão, a quantidade de alunos que tiraram nota inferior a 8 é _____ e corresponde ao valor da frequência ___________ da 4ª classe da distribuição.',
  ['21 − acumulada', '35 − acumulada', '21 − simples', '35 − simples'], 'B',
  'Nota menor que 8 = todas as classes até a 4ª. Somar até uma classe é a frequência acumulada.',
  'Notas < 8: 1 + 1 + 12 + 21 = 35\n35 é a frequência acumulada da 4ª classe',
  'Sem tempo: 21 é só a frequência simples da 4ª classe.')
q(B, 55, 'Médio', 'Posição de ponto e circunferência',
  'Para que o ponto A(3, 1) seja externo à circunferência λ de equação x² + y² + 6x − 8y + m = 0, m deve ser um número real pertencente ao intervalo ___________.',
  [']−20, 25[', ']−25, 20[', ']16, 30[', ']12, 29['], 'A',
  'Duas condições: a equação precisa ser de circunferência (raio² > 0) e A precisa deixar o 1º membro positivo.',
  'Completando quadrados: (x + 3)² + (y − 4)² = 25 − m → 25 − m > 0 → m < 25\nA externo: 9 + 1 + 18 − 8 + m > 0 → m > −20\n−20 < m < 25',
  'Sem tempo: ponto externo → substitui e dá positivo.')
q(B, 56, 'Médio', 'Inequação trigonométrica',
  'Tem-se sen x ≤ −1/2 para todo valor real de x no intervalo _____________.',
  ['[π/6, 5π/6]', '[π/6, 7π/6]', '[5π/6, 11π/6]', '[7π/6, 11π/6]'], 'D',
  'sen x = −1/2 em 7π/6 e 11π/6. Entre eles, o seno fica ainda mais negativo.',
  'sen(7π/6) = sen(11π/6) = −1/2\nEntre 7π/6 e 11π/6 (passando por 3π/2, onde sen = −1): sen x ≤ −1/2',
  'Sem tempo: seno negativo → 3º e 4º quadrantes. Só a D fica toda lá.')
q(B, 57, 'Fácil', 'Função quadrática (sinal)',
  'Considere a função f: ℝ → ℝ tal que f(x) = x² − 6x + c. Então, o menor valor inteiro de c para que a função f assuma valores positivos para todo x real é c = ______.',
  ['−20', '−10', '10', '5'], 'C',
  'Parábola com a > 0 fica toda acima do eixo quando não tem raízes reais: Δ < 0.',
  'Δ = 36 − 4c < 0 → c > 9\nMenor inteiro: c = 10',
  'Sem tempo: c = 9 dá Δ = 0 (toca o eixo, f = 0 em x = 3). Não serve.')
q(B, 58, 'Médio', 'Equação da reta (inclinação)',
  'Se a reta da figura passa pelo ponto (2, 0) e forma o ângulo θ com o eixo x, então é correto escrever a equação da reta pela fórmula __________________.',
  ['y − cotg θ + 2 · cotg θ = 0', 'y · sen θ + x · cos θ + 2 · sen θ = 0', 'y · cos θ − x · sen θ + 2 · sen θ = 0', 'y · sen θ − x · cos θ + 2 · sen θ = 0'], 'C',
  'O coeficiente angular é tg θ = sen θ/cos θ. Use y − y₀ = m(x − x₀) e tire o denominador.',
  'y − 0 = (sen θ/cos θ)(x − 2)\ny · cos θ = x · sen θ − 2 sen θ\ny · cos θ − x · sen θ + 2 sen θ = 0',
  'Sem tempo: confira com o ponto (2, 0): só a C zera.',
  fig='2_58', figalt='Reta crescente passando por (2, 0) e formando o ângulo θ com o eixo x.')
q(B, 59, 'Médio', 'Altura de triângulo (Heron)',
  'A medida da altura h do triângulo da figura (lados 5 cm, 7 cm e base 8 cm) é h = _____ cm.',
  ['6', '2√5', '(2/3)√5', '(5/2)√3'], 'D',
  'Ache a área pela fórmula de Heron e depois use Área = base · h/2.',
  'p = (5 + 7 + 8)/2 = 10\nÁrea = √(10 · 5 · 3 · 2) = √300 = 10√3\nh = 2 · 10√3/8 = (5/2)√3 cm',
  'Sem tempo: o ângulo oposto ao 7 é 60° (lei dos cossenos: 49 = 25 + 64 − 80cos) → h = 5 · sen 60°.',
  fig='2_59', figalt='Triângulo com lados 5 cm e 7 cm, base 8 cm e a altura h relativa à base.')
q(B, 60, 'Fácil', 'Triângulo retângulo (30°)',
  'Seja ABC um triângulo retângulo em A, conforme a figura. Se AH é altura do triângulo, o ângulo C mede 30° e AC = 12√3 cm, então o perímetro do triângulo ABC é __________ cm.',
  ['18(3 + √3)', '18(2 + √3)', '12(3 + √3)', '12(2 + √3)'], 'C',
  'Use as razões de 30° no triângulo ABC, retângulo em A.',
  'tg 30° = AB/AC → AB = 12√3 · √3/3 = 12\ncos 30° = AC/BC → BC = 12√3/(√3/2) = 24\nPerímetro: 12 + 12√3 + 24 = 36 + 12√3 = 12(3 + √3)',
  'Sem tempo: no 30-60-90, a hipotenusa é o dobro do cateto menor.',
  fig='2_60', figalt='Triângulo ABC retângulo em A, com a altura AH, AC = 12√3 e ângulo de 30° em C.')
q(B, 61, 'Médio', 'Pirâmide (volume)',
  'Uma pirâmide quadrangular regular tem 260 cm² de área lateral e 13 cm de apótema. Assim, o volume dessa pirâmide é ______ cm³.',
  ['100', '200', '300', '400'], 'D',
  'Área lateral = 4 triângulos de base l e altura 13. Depois ache a altura da pirâmide pelo triângulo apótema-altura-metade do lado.',
  '4 · (l · 13/2) = 260 → l = 10\nAltura: √(13² − 5²) = 12\nV = (1/3) · 10² · 12 = 400 cm³',
  'Sem tempo: 5, 12, 13 é terno pitagórico.')
q(B, 62, 'Médio', 'Equação do 1º grau (aplicação)',
  'Considere que a fórmula P = (a − 100) − (a − 150)/k calcula o “peso” ideal, em kg, do corpo humano adulto, em função da altura a, em cm, e de uma constante k, sendo k = 4 para homens e k = 2 para mulheres. Se João e Maria possuem “pesos” ideais, têm a mesma altura e Maria pesa 3 kg a menos que João, então, nessas condições, a soma dos pesos deles é ____ kg.',
  ['110', '115', '124', '126'], 'B',
  'Mesma altura a. A diferença entre os pesos só vem do termo com k.',
  'P(João) − P(Maria) = (a − 150)/2 − (a − 150)/4 = (a − 150)/4 = 3 → a = 162\nP(João) = 62 − 12/4 = 59\nP(Maria) = 62 − 12/2 = 56\nSoma: 115 kg',
  'Sem tempo: escreva a diferença primeiro; o (a − 100) se cancela.')
q(B, 63, 'Fácil', 'Distância e triângulo equilátero',
  'Os pontos A(3, 2) e B(7, 5) são vértices de um triângulo equilátero. Assim, a altura desse triângulo mede ______ unidades de comprimento.',
  ['5', '√3', '10√2', '5√3/2'], 'D',
  'O lado é a distância AB; a altura do equilátero é l√3/2.',
  'AB = √(4² + 3²) = 5\nh = 5√3/2',
  'Sem tempo: 3, 4, 5 de novo.')
q(B, 64, 'Médio', 'Divisão de polinômios',
  'Se o polinômio A(x) = x³ + mx + n é divisível pelo polinômio B(x) = x² + x + 1, com m e n números reais, então o produto de m por n é _____.',
  ['0', '1', '−1', '−2'], 'A',
  'O quociente é do 1º grau: x + q. Multiplique e compare coeficientes.',
  '(x + q)(x² + x + 1) = x³ + (q + 1)x² + (q + 1)x + q\nSem x² em A: q + 1 = 0 → q = −1\nm = q + 1 = 0 e n = q = −1\nm · n = 0',
  'Sem tempo: (x − 1)(x² + x + 1) = x³ − 1. Então m = 0.')
q(B, 65, 'Médio', 'Cilindro e esfera (área total)',
  'Um objeto metálico maciço é formado por um cilindro circular reto, de raio da base medindo R cm e H cm de altura, justaposto a 2 semiesferas de raio R cm, conforme a figura. Se o objeto tem 13 cm de comprimento e 78π cm² de área total, então o valor de H é _____ cm.',
  ['4', '5', '6', '7'], 'D',
  'As duas semiesferas formam uma esfera inteira (área 4πR²). O cilindro entra só com a área lateral.',
  'Comprimento: H + 2R = 13\nÁrea: 4πR² + 2πRH = 78π → 2R² + RH = 39\nCom H = 13 − 2R: 2R² + 13R − 2R² = 39 → R = 3\nH = 13 − 6 = 7 cm',
  'Sem tempo: os R² se cancelam. Fica 13R = 39.',
  fig='2_65', figalt='Cápsula: cilindro de altura H com uma semiesfera de raio R em cada ponta; comprimento total 13 cm.')
q(B, 66, 'Médio', 'Probabilidade sem reposição',
  'Os 99 vagões de carga de um trem, numerados de 1 a 99, foram cheios da seguinte forma: do número 1 ao número 30, com trigo; do 31 ao 46, com soja; do 47 ao 70, com milho; e os outros, com café. Ao escolher, ao acaso, 2 números naturais distintos no intervalo [1, 99], a probabilidade de que o 1º número seja o número de um vagão cheio de milho e o 2º número seja o número de um vagão cheio de soja é, aproximadamente, _______%.',
  ['2', '4', '20', '40'], 'B',
  'Conte os vagões de cada tipo e multiplique as probabilidades (sem repetir o número).',
  'Milho: 47 a 70 → 24 vagões; soja: 31 a 46 → 16 vagões\nP = (24/99) · (16/98) = 384/9702 ≈ 0,04 = 4%',
  'Sem tempo: contagem de 47 a 70 é 70 − 47 + 1 = 24.')
q(B, 67, 'Fácil', 'Definição de função',
  'Seja uma função f: A → B, com A = {0, 1, 2, 3, 4} e B = {0, 2, 4, 6, 8, 10, 12}. Marque a alternativa na qual todos os pontos podem, simultaneamente, fazer parte do gráfico de f.',
  ['(0, 0); (1, 2); (1, 4); (3, 4)', '(0, 0); (1, 1); (2, 2); (3, 3)', '(4, 0); (3, 4); (2, 3); (1, 10)', '(0, 10); (1, 12); (2, 0); (4, 8)'], 'D',
  'Cada x de A só pode ter uma imagem, e toda imagem precisa estar em B.',
  'A: x = 1 com duas imagens ✗\nB: 1 e 3 não estão em B ✗\nC: 3 não está em B ✗\nD: x distintos e imagens em B ✓',
  'Sem tempo: B só tem pares. Elimine quem tem imagem ímpar.')
q(B, 68, 'Médio', 'Prismas (volume)',
  'Uma porção de chocolate que estava na forma de um prisma triangular regular, de h₃ cm de altura e de aresta da base medindo 2x cm, foi derretida e remodelada para a forma de um prisma hexagonal regular, de h₆ cm de altura e de aresta da base medindo x cm. O valor de h₃/h₆ é _______.',
  ['2', '3', '1,5', '2,5'], 'C',
  'Volume se conserva: área da base × altura igual nos dois prismas.',
  'Base triangular: (2x)²√3/4 = √3x²\nBase hexagonal: 6 · x²√3/4 = (3√3/2)x²\n√3x² · h₃ = (3√3/2)x² · h₆ → h₃/h₆ = 3/2 = 1,5',
  'Sem tempo: hexágono = 6 triângulos de lado x; triângulo de lado 2x = 4 triângulos de lado x. Razão 6/4.')
q(B, 69, 'Médio', 'Logaritmos (mudança de base)',
  'Seja x um número real positivo tal que log₂ x + log₄ x − log₈ x = 1. Logo, x = ____.',
  ['2^(6/7)', '2^(7/6)', '2⁶', '2⁷'], 'A',
  'Passe tudo para a base 2: log₄ x = (log₂ x)/2 e log₈ x = (log₂ x)/3.',
  'L = log₂ x: L + L/2 − L/3 = 1\n(6L + 3L − 2L)/6 = 1 → 7L/6 = 1 → L = 6/7\nx = 2^(6/7)',
  'Sem tempo: base 2ⁿ → divida por n.')
q(B, 70, 'Fácil', 'Números complexos (conjugado e produto)',
  'Sejam z₁ = 2 + 3i e z₂ = 4 − i números complexos. Assim, o produto do conjugado de z₁ por z₂ é igual a _________.',
  ['11 − 14i', '11 − 10i', '5 − 14i', '5 − 10i'], 'C',
  'Conjugado de 2 + 3i é 2 − 3i. Multiplique com distributiva e use i² = −1.',
  '(2 − 3i)(4 − i) = 8 − 2i − 12i + 3i²\n= 8 − 14i − 3 = 5 − 14i',
  'Sem tempo: 11 − 14i é a armadilha de quem esqueceu que i² = −1.')
q(B, 71, 'Fácil', 'Baricentro',
  'Os pontos A(0, 0), B(2, 4) e C(7, 2) são os vértices de um triângulo, no plano cartesiano. Assim, a distância do baricentro do triângulo até o eixo y é ________ unidades de comprimento.',
  ['2', '3', '4', '5'], 'B',
  'O baricentro é a média das coordenadas. A distância até o eixo y é o valor de x.',
  'x_G = (0 + 2 + 7)/3 = 3\nDistância ao eixo y: 3',
  'Sem tempo: distância ao eixo y = |x|.')
q(B, 72, 'Difícil', 'Circunferências tangentes no quadrado',
  'A figura é composta de um quadrado de 8 cm de lado e de três circunferências de raio r cm. Se os centros das três circunferências estão alinhados e, ainda, as circunferências I e III são, cada uma, tangentes a dois lados do quadrado e à circunferência II, então o valor de r é _____ cm.',
  ['5√2', '√2 + 1', '2 + √2', '4(√2 − 1)'], 'D',
  'Os centros estão na diagonal. O centro de I fica a r de cada um dos dois lados, então está a r√2 do canto.',
  'Distância entre os centros de I e III: 4r (r + 2r + r)\nNa diagonal: 8√2 = r√2 + 4r + r√2\nr(4 + 2√2) = 8√2 → r = 8√2/(4 + 2√2) = 4√2/(2 + √2)\nRacionalizando: r = 4√2(2 − √2)/2 = 4√2 − 4 = 4(√2 − 1)',
  'Sem tempo: confira: 4(1,41 − 1) ≈ 1,66. Três círculos de diâmetro 3,3 cabem na diagonal de 11,3.',
  fig='2_72', figalt='Quadrado de lado 8 com três circunferências iguais em diagonal; I e III encostadas em dois lados cada e as três tangentes em sequência.')

if __name__ == '__main__':
    json.dump(Q, open(R + 'eear_q.json', 'w'), ensure_ascii=False, indent=0)
    print(len(Q), 'questoes')
