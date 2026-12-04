import json,re,subprocess
R='/home/claude/bizuudoledu-site/'
ID={'26_36':'f1512cea1ffefd1f2d60fbdc7566eb33','26_37':'02fe6a169a7eceb338e906ddb2f1ba9d','26_74':'c6ddec9f82b083d218f56fe24e9d7b7b','26_76':'f6010ae875c1fb334214216925b35b7f',
'25_16':'0fd8adb92a56b50256d8dd6b09bbfa63','25_17':'a3442bf822ff0e3c6c320a9c66620f6b','25_48':'6bc18cdd7d007247ac0d869e0cd5966a','25_75':'761675ab77f8b46985fdf018a2819936',
'25_69A':'39c05ddaa9e1adb9d27c4b546f785155','25_69B':'78d84dff2b40abad867663be6dbf1467','25_69C':'973de083e756eb1ef807f84878c0e158','25_69D':'7fcedecf5f6e368fdbec20bfd91283f3','25_69E':'2217bce6b4ef5f073879e6fc30070b52'}
FILES={'26_36':'q2026f_36','26_37':'q2026f_37','26_74':'q2026f_74','26_76':'q2026f_76','25_16':'q2025f_16','25_17':'q2025f_17','25_48':'q2025f_48','25_75':'q2025f_75'}
for k in 'ABCDE': FILES['25_69'+k]='q2025f_69'+k
def gab(y,f):
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout; rows={}
    for line in t.split('\n'):
        p=line.split()
        if len(p)>=4 and p[0].isdigit():
            rows[int(p[0])]=p[1]
            if p[2].isdigit(): rows[int(p[2])]=p[3]
    return rows
G={2026:gab(2026,'/mnt/user-data/uploads/Downloads/fuvest2026-fase1-gabarito.pdf'),2025:gab(2025,'/mnt/user-data/uploads/Downloads/fuvest2025_gabarito_primeira_fase.pdf')}
Q=[]
def q(year,num,level,topic,statement,alts,letter,why,steps,tip,fig='',figalt='',imgs=None):
    assert G[year][num]==letter,(year,num,G[year][num],letter)
    Q.append(dict(exam='Fuvest',year=year,num=num,level=level,topic=topic,statement=statement,alts=alts,correct='ABCDE'.index(letter),why=why,steps=steps,tip=tip,
      fig=('/_blob/'+ID[fig]) if fig else '',figalt=figalt,imgs=['/_blob/'+ID[i] for i in imgs] if imgs else [],credit=''))
# ===== 2026 =====
q(2026,6,'Médio','Geometria espacial (volume da pirâmide) e Pitágoras',
 'Para uma atividade de campo voltada à valorização do patrimônio histórico e cultural, professores de geografia levaram seus estudantes a um parque temático de monumentos geográficos. Eles visitaram a réplica de uma pirâmide regular de base quadrada com vértice a 18 metros de altura em relação ao centro da base. As faces da pirâmide estão voltadas para as direções norte, sul, leste e oeste. Para acessar o vértice da pirâmide, os estudantes precisaram percorrer uma trilha de pedestre e subir a rampa localizada na face norte. A trilha compreende os lados oeste, sul, leste e metade do lado norte do quadrado. Essa rampa está localizada exatamente no meio da face, ou seja, é o apótema da pirâmide.\nSabendo-se que o volume da pirâmide é de 864 m³, quantos metros, aproximadamente, os estudantes tiveram que percorrer para chegar até o topo da pirâmide?',
 ['36','41','48','54','61'],'E',
 'O volume revela a área da base e, daí, o lado do quadrado. O percurso tem três lados inteiros, meio lado e o apótema, que é a hipotenusa de um triângulo retângulo de catetos 18 m (altura) e metade do lado.',
 'Volume da pirâmide: V = (1/3) · A · h\n864 = (1/3) · A · 18, logo A = 144 m² e o lado mede 12 m\nTrilha: 12 + 12 + 12 + 6 = 42 m\nApótema: a² = 18² + 6² = 324 + 36 = 360, logo a = √360 ≈ 19 m\nTotal: 42 + 19 ≈ 61 m',
 'Sem tempo: A = 3 · 864 / 18 = 144, lado 12. Trilha 42 m. Apótema: √360 ≈ 19 (19² = 361). Soma: 61.')
q(2026,7,'Médio','Trigonometria (seno de 2x)',
 'Considere a equação trigonométrica sen(π/2) + sen x = sen(2x) − cos π, para x ∈ ℝ, 0 ≤ x < 2π.\nUm estudante resolveu essa equação da seguinte maneira:\nsen(π/2) + sen x = sen(2x) − cos π\n1 + sen x = sen(2x) + 1\nsen x = sen(2x)\nsen x = 2 sen x\n2 sen x − sen x = 0\nsen x = 0\nx = 0 ou x = π\nA resolução apresentada pelo estudante está errada, pois ele',
 ['considerou que cos π vale 1.','não considerou as infinitas voltas no ciclo trigonométrico para a resposta.','considerou que sen(π/2) vale 1.','não utilizou corretamente o seno da soma de dois arcos.','apresentou duas respostas e não apenas uma.'],'D',
 'O erro está na passagem sen(2x) = 2 sen x. O correto é sen(2x) = sen(x + x) = sen x cos x + cos x sen x = 2 sen x cos x.',
 'Valores: sen(π/2) = 1 e cos π = −1, então −cos π = +1. Essa parte do estudante está certa.\nCorreto: sen x = 2 sen x cos x\nsen x (1 − 2 cos x) = 0\nsen x = 0 → x = 0 ou x = π\ncos x = 1/2 → x = π/3 ou x = 5π/3\nSão 4 soluções; o estudante perdeu duas.',
 'Sem tempo: sen(2x) NÃO é 2·sen x. É 2·sen x·cos x (seno da soma sen(x + x)).')
q(2026,18,'Difícil','Função exponencial e logaritmo',
 'Uma startup de tecnologia está desenvolvendo um novo aplicativo e observa que o número de usuários está crescendo, em milhares, após t semanas do lançamento, de acordo com a função M(t) = 200 × (1,1)^t.\nCom isso, a equipe da startup quer saber: qual é o período, em semanas, em que o número de usuários ultrapassa 300 mil?\nNote e adote: log 3 ≅ 0,4771; log 5 ≅ 0,6990 e log 11 ≅ 1,0414',
 ['Entre 0 e 1 semana.','Entre 1 e 3 semanas.','Entre 2 e 4 semanas.','Entre 3 e 4 semanas.','Entre 4 e 6 semanas.'],'E',
 'Como M está em milhares, ultrapassar 300 mil é M(t) > 300. Isola-se a potência e aplica-se o logaritmo, que “desce” o expoente.',
 '200 · 1,1^t > 300\n1,1^t > 3/2\nt · log 1,1 > log 3 − log 2\nlog 1,1 = log 11 − log 10 = 1,0414 − 1 = 0,0414\nlog 2 = log (10/5) = 1 − 0,6990 = 0,3010\nt > (0,4771 − 0,3010) / 0,0414 = 0,1761 / 0,0414 ≈ 4,25\nOs usuários passam de 300 mil depois de cerca de 4,25 semanas: entre 4 e 6 semanas.',
 'Sem tempo: teste as potências. 1,1⁴ = 1,4641 (abaixo de 1,5) e 1,1⁵ = 1,6105 (acima). Passa de 1,5 entre t = 4 e t = 5.')
q(2026,30,'Fácil','Geometria espacial (volume do cilindro)',
 'O Brasil é o líder mundial em reciclagem de alumínio, atingindo números próximos a 99% de latas recicladas no ano de 2021. Essas latas, já utilizadas para refrigerantes, cervejas, energéticos, agora começam a trazer também água mineral em seu interior.\nConsidere que uma empresa deseja envasar 350 mL de água em uma lata de alumínio de formato cilíndrico e que, por razões práticas como manuseio e custo do material, o diâmetro da base dessa lata deve ter entre 5 cm e 8 cm.\nQual será, aproximadamente, em centímetros, a menor altura possível da lata?',
 ['5','7','13','18','28'],'B',
 'Para um volume fixo, quanto maior o diâmetro da base, menor a altura. A menor altura ocorre com o maior diâmetro permitido, 8 cm.',
 '350 mL = 350 cm³\nV = π r² h, com d = 8 cm, logo r = 4 cm\n350 = π · 16 · h\nh = 350 / (16π) ≈ 350 / 50,3 ≈ 6,96 cm\nh ≈ 7 cm',
 'Sem tempo: 1 mL = 1 cm³. Com r = 4: base ≈ 50 cm². 350 / 50 = 7.')
q(2026,36,'Médio','Trigonometria (tangente) e altitude',
 'Para realizar o cálculo da diferença de altitude (altura) entre dois pontos A e B, localizados no terreno, um técnico utilizou uma Estação Total (ET), equipamento usado para medir a diferença entre níveis de pontos distintos. Ele posicionou o equipamento, que tem 1,6 m de altura, em um ponto M, equidistante na horizontal dos pontos A e B, a 40 m de cada um, nos quais estão os prismas de leitura (miras), conforme a figura a seguir (imagem sem escala).\nAdmitindo-se que o ângulo de inclinação descendente, αA, é 7° e o ângulo de inclinação ascendente, αB, é 5° e que a leitura no prisma, hB, no ponto B foi de 3,60 m, determine a diferença de altitude (altura), em metros, entre os pontos A e B.\nNote e adote: tan(5°) ≅ 0,087 e tan(7°) ≅ 0,122',
 ['1,60','2,80','3,16','3,96','4,80'],'E',
 'Com o aparelho a 1,6 m do solo, a linha de visada sai dessa altura. Em cada lado, o desnível da visada é 40 · tan(ângulo). Compara-se a altura do solo de A e de B com a do solo de M.',
 'Altura da visada horizontal: 1,6 m acima do solo de M\nPonto A: a visada desce 40 · tan 7° = 40 · 0,122 = 4,88 m e chega ao solo de A\nSolo de A = 1,6 − 4,88 = −3,28 m (em relação a M)\nPonto B: a visada sobe 40 · tan 5° = 40 · 0,087 = 3,48 m\nAltura do ponto lido = 1,6 + 3,48 = 5,08 m. A leitura na mira é 3,60 m acima do solo de B.\nSolo de B = 5,08 − 3,60 = 1,48 m\nDiferença: 1,48 − (−3,28) = 4,76 m ≈ 4,80 m',
 'Sem tempo: tan = cateto oposto / adjacente, então desnível = 40 · tan. A: 4,88 abaixo. B: 3,48 acima, menos a mira. Some as duas alturas relativas (≈ 4,8).',
 fig='26_36',figalt='Esquema do terreno: a Estação Total no ponto M, ao centro, com a visada horizontal e duas visadas inclinadas, uma descendo até o ponto A, à esquerda, com ângulo alfa A, e outra subindo até a mira do ponto B, à direita, com ângulo alfa B e a leitura h B.')
q(2026,37,'Médio','Geometria analítica (equação da circunferência)',
 'Engenheiros estavam mapeando um terreno para construção de um empreendimento com quatro prédios em formato cilíndrico distribuídos em torno de uma praça com o formato quadrado. Para a construção dos prédios, os engenheiros demarcaram os vértices da praça nos pontos A = (0, 0), B = (8, 0), C e D, em sistema de coordenadas cartesianas onde cada unidade corresponde a um metro.\nSabendo-se que a borda da seção circular de cada prédio tangencia cada lado do quadrado no seu ponto médio, qual deve ser a equação da circunferência do prédio que tem uma distância de 10 m do seu centro até o centro do quadrado e que passa pelo ponto de tangência P, conforme a figura? (imagem sem escala)',
 ['(x − 14)² + (y − 4)² = 36','(x − 18)² + (y − 4)² = 100','(x − 8)² + (y − 24)² = 36','x² + y² = 36','(x − 4)² + (y − 24)² = 100'],'A',
 'O prédio da direita toca o lado BC no ponto médio P = (8, 4). Seu centro fica sobre a reta y = 4, e a distância ao centro do quadrado (4, 4) é o lado de apoio mais o raio.',
 'Quadrado de lado 8: centro em (4, 4); P = (8, 4)\nCentro do prédio: (8 + r, 4), pois a circunferência tangencia o lado em P\nDistância ao centro do quadrado: (8 + r) − 4 = 4 + r = 10, logo r = 6\nCentro = (14, 4)\nEquação: (x − 14)² + (y − 4)² = 6² = 36',
 'Sem tempo: da borda do quadrado ao centro dele são 4 m. Como a distância total é 10, o raio é 10 − 4 = 6, e o centro está em (4 + 10, 4) = (14, 4).',
 fig='26_37',figalt='Quatro circunferências ao redor de um quadrado de lado 8, cada uma tangente ao meio de um lado. O quadrado tem os vértices A(0,0), B(8,0), C e D, e o ponto P marca o ponto médio do lado BC, que é o ponto de tangência da circunferência da direita.')
q(2026,55,'Médio','Números perfeitos, progressões e primos',
 'Existem números curiosos na matemática. Os números perfeitos são alguns deles. Um número n (para n ∈ ℕ*) é perfeito se, e somente se, for igual à soma de seus divisores positivos (excluindo o próprio). Relacionando números perfeitos e números primos, Euclides escreveu uma proposição em seu famoso livro “Elementos”: se 2ⁿ − 1 é um número primo, então 2^(n−1) · (2ⁿ − 1) é um número perfeito.\nConsiderando o que foi exposto, é correto afirmar:',
 ['Com exceção de n = 1, os 5 primeiros termos da sequência (aₙ) = (2ⁿ − 1) são números primos.','Os termos da progressão geométrica, cujo primeiro termo é o primeiro número perfeito e cuja razão é 3, são pares.','Os números 28 e 31 são números perfeitos.','Na proposição de Euclides, para n = 4, obtemos que 2ⁿ − 1 não é primo, mas que 2^(n−1) · (2ⁿ − 1) é perfeito.','A sequência formada pela diferença dos termos consecutivos de (aₙ) = (2ⁿ − 1) é uma progressão aritmética de razão 2.'],'B',
 'Cada alternativa pode ser testada com poucos números. Só uma sobrevive: o primeiro número perfeito é 6, e multiplicar 6 por 3 repetidas vezes mantém o fator 2.',
 'O primeiro perfeito é 6 (1 + 2 + 3 = 6). PG: 6, 18, 54, 162… Todos têm o fator 6, logo são pares. (B) é verdadeira.\n(A) 2² − 1 = 3, 2³ − 1 = 7, 2⁴ − 1 = 15 = 3 · 5. Não são todos primos.\n(C) 28 é perfeito (1 + 2 + 4 + 7 + 14 = 28), mas 31 é primo, e a soma dos seus divisores próprios é 1.\n(D) n = 4: 2⁴ − 1 = 15 não é primo, então a proposição não garante nada. 8 · 15 = 120 não é perfeito.\n(E) As diferenças são 2^(n+1) − 2ⁿ = 2ⁿ: 2, 4, 8, 16… É uma PG de razão 2, não uma PA.',
 'Sem tempo: teste valores pequenos. 2⁴ − 1 = 15 derruba (A); 31 é primo e derruba (C); 120 não é perfeito (D); 2, 4, 8 é PG (E).')
q(2026,74,'Difícil','Funções (transformações de gráficos)',
 'Observe a imagem a seguir.\nCom base nos gráficos das funções apresentados na imagem, é correto afirmar que:',
 ['w(x) = 2h(x)  e  n(x) = −f(x − 4)','h(x) = f(x) − 2  e  m(x) = f(x − 3)','w(x) = 2f(x)  e  g(x) = f(x/2)','n(x) = −m(x + 1)  e  g(x) = f(2x)','m(x) = f(x + 3)  e  h(x) = f(x) + 2'],'D',
 'Todas as curvas são parábolas obtidas de f por transformações: soma ou subtração (deslocamento vertical), multiplicação da função (esticar na vertical), troca de x por x ± a (deslocamento horizontal) e por kx (esticar ou comprimir na horizontal).',
 'f (verde): vértice (1, 2), passa por (0, 1) e (3, −2).\nw (bege): vértice (1, 4) e w(0) = 2. Cada valor de f dobrou: w = 2f.\nh (azul): vértice (1, 0), 2 abaixo do de f: h = f − 2.\nm (roxa): vértice (−2, 2), 3 unidades à esquerda: m(x) = f(x + 3).\ng (vermelha): vértice (0,5; 2) e g(1) = 1. Metade da largura de f: g(x) = f(2x).\nn (preta): vértice (−3, −2). É o espelho de f (−f tem vértice (1, −2)) deslocado 4 à esquerda: n(x) = −f(x + 4). Como m(x + 1) = f(x + 4), n(x) = −m(x + 1).\nSó a alternativa D traz duas afirmações verdadeiras.',
 'Sem tempo: olhe o vértice. De (1, 2) para (0,5; 2), x foi “comprimido”: f(2x). Para (−3, −2): espelho e deslocamento horizontal, −m(x + 1).',
 fig='26_74',figalt='Plano cartesiano com seis parábolas: f (verde) com vértice em (1, 2); w (bege) com vértice em (1, 4); g (vermelha) com vértice em (0,5; 2); h (azul) com vértice em (1, 0); m (roxa) com vértice em (−2, 2); e n (preta) com vértice em (−3, −2).')
q(2026,76,'Médio','Função logarítmica (decibel) e leitura de gráfico',
 'O gráfico a seguir mostra o resultado do exame de audiometria tonal de um paciente. O eixo vertical refere-se ao nível de intensidade sonora α (medido em dB e aumentando de cima para baixo) necessário para que a pessoa possa ouvir o som emitido pelo audiômetro numa dada frequência f (medida em Hz), representada no eixo horizontal. Quanto menor o valor de α(f), melhor é a resposta auditiva do paciente naquela frequência f.\nConsiderando os valores de α registrados em 8000 Hz e 500 Hz para esse paciente, qual a razão entre as intensidades das ondas sonoras emitidas pelo audiômetro nessas duas frequências?\nNote e adote: a relação entre o nível de intensidade sonora α(f), em dB, e a intensidade I(f) da onda sonora a uma frequência f é dada por α(f) = 10 · log₁₀(I(f)/I₀), onde I₀ é a intensidade do limiar da audição. Observe que, para I(f) = I₀, tem-se α = 10 · log₁₀(1) = 0 dB.',
 ['10²','10³','10⁴','10⁵','10⁶'],'B',
 'Lê-se α no gráfico nas duas frequências e subtrai-se: a diferença de dois logaritmos é o logaritmo da razão.',
 'No gráfico: α(500 Hz) = 20 dB e α(8000 Hz) = 50 dB\nα(8000) − α(500) = 10 · log(I₈₀₀₀ / I₀) − 10 · log(I₅₀₀ / I₀)\n30 = 10 · log(I₈₀₀₀ / I₅₀₀)\nlog(I₈₀₀₀ / I₅₀₀) = 3\nI₈₀₀₀ / I₅₀₀ = 10³',
 'Sem tempo: a cada 10 dB a intensidade multiplica por 10. De 20 a 50 dB são 30 dB, isto é, três saltos: 10 · 10 · 10 = 10³.',
 fig='26_76',figalt='Audiograma: eixo horizontal com as frequências de 125 a 8000 Hz e eixo vertical com α em dB, de −10 a 120, aumentando para baixo. Os pontos são 20 dB em 250 Hz, 20 dB em 500 Hz, cerca de 15 dB em 1000 Hz, 25 dB em 2000 Hz, 35 dB em 3000 Hz, 45 dB em 4000 e 6000 Hz e 50 dB em 8000 Hz.')
# ===== 2025 =====
q(2025,16,'Médio','Porcentagem (inclinação de rampa)',
 'A construção de uma rampa que seja acessível a usuários de cadeira de rodas deve seguir a norma ABNT NBR 9050. Esse documento regulamenta a inclinação que a rampa deve ter a depender do desnível máximo de cada segmento de rampa, conforme o quadro:\nDesnível h (em m) → inclinação i admissível (em %)\n1 < h ≤ 1,5 → i = 5\n0,8 < h ≤ 1 → 5 < i ≤ 6,25\n0 < h ≤ 0,8 → 6,25 < i ≤ 8,33\nA inclinação i da rampa em porcentagem (%) é calculada dividindo a altura h do desnível do segmento da rampa, em metros, pelo comprimento da projeção horizontal c, em metros, e multiplicando o resultado por 100. A figura mostra uma rampa de dois segmentos.\nDeterminada rampa de dois segmentos foi construída da seguinte maneira:\n- o primeiro segmento possui projeção horizontal de 10 m e inclinação de 6%;\n- o segundo segmento possui projeção horizontal de 7 m e desnível de 0,5 m.\nCom base no que foi apresentado sobre a normativa, o que é correto afirmar sobre a adequação dessa rampa à norma de acessibilidade?',
 ['A rampa não está adequada, pois os dois segmentos não estão de acordo com a norma.','A rampa está adequada, pois os dois segmentos estão de acordo com a norma.','A rampa não está adequada, pois o primeiro segmento não está de acordo com a norma.','A rampa não está adequada, pois o segundo segmento não está de acordo com a norma.','A rampa está adequada, pois, apesar de o segundo segmento não estar de acordo com a norma, o primeiro está.'],'C',
 'Para cada segmento, descobre-se o desnível h, escolhe-se a linha do quadro e verifica-se se a inclinação i cabe na faixa permitida.',
 'Segmento 1: i = 6% e c = 10 m → h = 0,06 · 10 = 0,6 m. Como 0 < h ≤ 0,8, a norma pede 6,25 < i ≤ 8,33. Mas 6% < 6,25%: fora da norma.\nSegmento 2: c = 7 m e h = 0,5 m → i = 0,5 / 7 · 100 ≈ 7,14%. Como 0 < h ≤ 0,8, a faixa é 6,25 < i ≤ 8,33. Está dentro da norma.\nSó o primeiro segmento não atende.',
 'Sem tempo: calcule o h do primeiro (0,6) e veja a faixa de 6,25 a 8,33. 6% não cabe. O segundo dá 7,14%, que cabe.',
 fig='25_16',figalt='Desenho de uma rampa de dois segmentos em zigue-zague, com corrimãos, com a indicação do desnível h e do comprimento c da projeção horizontal.')
q(2025,17,'Médio','Geometria analítica (distância entre pontos)',
 'A imagem mostra um cruzamento da Rua da Consolação, na região central da cidade de São Paulo, em que há faixas de pedestre em diferentes direções. Essas faixas agilizam a travessia das ruas. Uma pessoa parte do ponto O e deseja chegar ao ponto C. Para tanto, percorre o trajeto pela faixa que liga O a B e, em seguida, utiliza a faixa que liga B a C. Considere que as coordenadas dos pontos indicados na figura, em metros, são O(0, 0), B(13, −15) e C(29, −8).\nSeja d a distância, em metros, que essa pessoa deixaria de percorrer se tivesse optado por fazer a travessia pela faixa de pedestre que liga O a C. Nesse contexto, é correto afirmar:',
 ['d < 2','2 ≤ d < 5','5 ≤ d ≤ 8','8 < d ≤ 11','11 < d'],'C',
 'A distância entre dois pontos vem de Pitágoras com as diferenças das coordenadas. A diferença d é o caminho O→B→C menos o caminho direto O→C.',
 'OB = √(13² + 15²) = √(169 + 225) = √394 ≈ 19,85\nBC = √((29 − 13)² + (−8 + 15)²) = √(256 + 49) = √305 ≈ 17,46\nOC = √(29² + 8²) = √(841 + 64) = √905 ≈ 30,08\nd = OB + BC − OC ≈ 19,85 + 17,46 − 30,08 ≈ 7,2\nComo 5 ≤ 7,2 ≤ 8, vale a alternativa C.',
 'Sem tempo: arredonde: √394 ≈ 20, √305 ≈ 17,5 e √905 ≈ 30. Então d ≈ 20 + 17,5 − 30 = 7,5, que está entre 5 e 8.',
 fig='25_17',figalt='Foto aérea de um cruzamento com os pontos O, B e C marcados. Linhas rosas ligam O a B e B a C, formando o trajeto, e há também a linha direta de O a C.')
q(2025,25,'Fácil','Escala',
 'Historiadores encontraram um mapa antigo onde não era possível identificar a escala do mapa. Com algum esforço e apoio de geógrafos, foi possível avaliar a distância no mapa entre duas localidades como sendo de 20 centímetros. Buscando elementos na paisagem, foi possível quantificar a distância entre elas como equivalente a 40 quilômetros.\nCom base nessas medidas, a escala numérica do mapa corresponde a',
 ['1:20.000','1:200.000','1:2.000.000','1:2.200.000','1:20.000.000'],'B',
 'Escala é a razão entre a distância no mapa e a distância real, as duas na mesma unidade.',
 '40 km = 40 · 1 000 m = 40 000 m = 4 000 000 cm\nEscala = 20 / 4 000 000 = 1 / 200 000\nEscala 1 : 200 000',
 'Sem tempo: 1 km = 100 000 cm, então 40 km = 4 000 000 cm. Divida por 20: 200 000.')
q(2025,45,'Médio','Média aritmética',
 'Considere que a expectativa de vida no Brasil à idade de 19 anos pode ser calculada, de forma aproximada, como a média aritmética simples entre a expectativa de vida estimada à mesma idade dos homens e das mulheres. O mesmo pode ser feito à idade de 20 anos.\nSegundo dados do IBGE, em 2022, a expectativa de vida estimada no Brasil à idade de 19 anos era 58, e a expectativa de vida estimada dos homens à mesma idade era 54,7.\nSabe-se que a diferença entre a expectativa de vida estimada dos homens e a das mulheres se manteve à idade de 20 anos e que a expectativa de vida estimada dos homens a essa idade (EVH20) era 53,8.\nCom base nos dados apresentados, assinale a alternativa que apresenta a expectativa de vida estimada das mulheres à idade de 19 anos (EVM19) e a expectativa de vida estimada à idade de 20 anos no Brasil (EVB20), em 2022.',
 ['EVM19 = 54,7 e EVB20 = 54,7','EVM19 = 54,7 e EVB20 = 58','EVM19 = 60 e EVB20 = 54','EVM19 = 61,3 e EVB20 = 56','EVM19 = 61,3 e EVB20 = 57,1'],'E',
 'A média de dois valores é a metade da soma. Conhecendo a média e um dos valores, descobre-se o outro. A diferença entre homens e mulheres é a mesma aos 20 anos.',
 'Aos 19 anos: (EVH19 + EVM19) / 2 = 58\nEVM19 = 2 · 58 − 54,7 = 116 − 54,7 = 61,3\nDiferença mulheres − homens = 61,3 − 54,7 = 6,6\nAos 20 anos: EVM20 = 53,8 + 6,6 = 60,4\nEVB20 = (53,8 + 60,4) / 2 = 57,1',
 'Sem tempo: se a média é 58 e o homem está 3,3 abaixo (54,7), a mulher está 3,3 acima: 61,3. Aos 20: média = 53,8 + 3,3 = 57,1.')
q(2025,48,'Médio','Leitura de gráficos e porcentagem',
 'Os gráficos a seguir apresentam a evolução do abate de bovinos e da participação de machos e fêmeas, por trimestre (indicado por algarismo romano), segundo informações obtidas pelo IBGE.\nA partir dos dados observados nos gráficos, é correto afirmar:',
 ['No primeiro trimestre de 2023, a diferença entre as quantidades de machos e fêmeas abatidos foi menor que a do primeiro trimestre de 2019.','No primeiro trimestre de 2023, a quantidade de fêmeas abatidas foi de, aproximadamente, 2 milhões.','No primeiro trimestre de 2021 e de 2022, a diferença entre as quantidades de machos e fêmeas abatidos foi igual.','No primeiro trimestre de 2024, a quantidade de fêmeas abatidas foi de, aproximadamente, 4,3 milhões.','No primeiro trimestre de 2024, a quantidade de fêmeas abatidas foi igual à do primeiro trimestre de 2019.'],'D',
 'O primeiro gráfico dá o total (em milhões de cabeças) e o segundo, a porcentagem de fêmeas e de machos. A quantidade de fêmeas é a porcentagem do total.',
 '1º tri/2024: total 9,30 milhões; fêmeas 46,2%\nFêmeas = 0,462 · 9,30 ≈ 4,30 milhões. (D) é verdadeira.\n(A) 2023: total 7,44; fêmeas 44,8% e machos 55,2%. Diferença = 0,104 · 7,44 ≈ 0,77 milhão. 2019: total 7,93; 46,6% e 53,4%. Diferença = 0,068 · 7,93 ≈ 0,54. Em 2023 a diferença é maior. Falsa.\n(B) 0,448 · 7,44 ≈ 3,3 milhões, não 2. Falsa.\n(C) 2021: 6,60 · (0,632 − 0,368) ≈ 1,74. 2022: 7,01 · (0,605 − 0,395) ≈ 1,47. Diferentes. Falsa.\n(E) 2019: 0,466 · 7,93 ≈ 3,7 milhões, contra 4,3 em 2024. Falsa.',
 'Sem tempo: só (D) precisa de uma conta: 46% de 9,3 é um pouco menos de metade, 4,3 milhões. As outras comparam porcentagens e totais diferentes.',
 fig='25_48',figalt='Dois gráficos de linhas de 2019 a 2024, por trimestre. O de cima mostra o abate de bovinos em milhões de cabeças: 7,93 no 1º trimestre de 2019, 7,34 em 2020, 6,60 em 2021, 7,01 em 2022, 7,44 em 2023 e 9,30 em 2024. O de baixo mostra a participação de machos e fêmeas em porcentagem: no 1º trimestre de cada ano, fêmeas 46,6, 42,7, 36,8, 39,5, 44,8 e 46,2; machos 53,4, 57,3, 63,2, 60,5, 55,2 e 53,8.')
q(2025,52,'Médio','Função trigonométrica (período do cosseno)',
 'Uma onda AM é modelada matematicamente por equações que envolvem a função cosseno, cuja variável independente é o tempo t, que aparece multiplicado pela frequência f da onda. Como exemplo, pode-se considerar a equação referente ao processo de modulação de uma onda AM: s(t) = A [1 + k m(t)] cos(2π f t), em que A é a amplitude, f a frequência, k a constante de sensibilidade à amplitude e m(t) o sinal que contém a informação.\nQuando a frequência f é multiplicada por 3, o comprimento da onda sofre alteração. Por causa dessa multiplicação, qual transformação ocorre no gráfico da função cosseno original?',
 ['Expansão vertical.','Translação horizontal.','Expansão horizontal.','Contração horizontal.','Contração vertical.'],'D',
 'Multiplicar f por 3 multiplica por 3 o argumento do cosseno. Mexer no que está dentro do cosseno altera o gráfico na horizontal, e multiplicar por um número maior que 1 comprime.',
 'Original: cos(2π f t) = cos(u), com u = 2π f t. Período em u: 2π\nNova: cos(2π · 3f · t) = cos(3u)\nPeríodo de cos(3u): 2π / 3. Cada ciclo ocorre em um terço do tempo.\nO gráfico fica mais “apertado” no eixo horizontal: contração horizontal.',
 'Sem tempo: o que multiplica x (ou t) dentro da função mexe na horizontal. Se k > 1, contrai; se 0 < k < 1, expande. A amplitude (vertical) não muda.')
q(2025,69,'Difícil','Função modular e gráfico',
 'No plano cartesiano Oxy, o gráfico que melhor representa a função f(x) = |x² + 5x − 6| − 5x + 6 é dado por',
 ['Gráfico A','Gráfico B','Gráfico C','Gráfico D','Gráfico E'],'B',
 'O módulo se resolve por casos: onde x² + 5x − 6 é positivo, mantém o sinal; onde é negativo, troca o sinal. Isso dá duas expressões e um gráfico “colado” em dois pedaços.',
 'x² + 5x − 6 = (x + 6)(x − 1): é ≥ 0 para x ≤ −6 ou x ≥ 1, e é < 0 para −6 < x < 1.\nSe x ≤ −6 ou x ≥ 1: f(x) = x² + 5x − 6 − 5x + 6 = x²\nSe −6 < x < 1: f(x) = −x² − 5x + 6 − 5x + 6 = −x² − 10x + 12\nPontos: f(−6) = 36; vértice da parte de baixo da parábola em x = −5, onde f = 37; f(0) = 12; f(1) = 1.\nO gráfico é x² nas pontas e, no meio, um arco para baixo que sobe de 36 a 37 e desce até 1. Só o gráfico B tem esse pequeno “ombro” perto de x = −5 e o mínimo em 1.',
 'Sem tempo: teste f(0) = |−6| + 6 = 12 e f(1) = |0| − 5 + 6 = 1. Quem passa por (0, 12) e (1, 1) é o B.',
 imgs=['25_69A','25_69B','25_69C','25_69D','25_69E'])
q(2025,70,'Difícil','Progressão aritmética',
 'Seja (aₙ) uma progressão aritmética cujo primeiro termo é a₁ e a razão r, ambos números reais. É possível construir uma outra sequência (bₙ), em que o primeiro termo é um número real b₁ e com a seguinte lei de formação: bₙ₊₁ = bₙ + aₙ, sendo n > 0 um número natural.\nPor exemplo, se b₁ = 0 e (aₙ) = (1, 3, 5, 7, 9, 11, …), tem-se (bₙ) = (0, 1, 4, 9, 16, 25, …).\nCom base em tais informações, os valores de a₁ e r foram escolhidos de forma que (bₙ) também seja uma progressão aritmética de razão r′. Nessas condições, é correto afirmar:',
 ['r′ = a₁','r′ = 2a₁','r′ = r','r′ = 2r','r′ = b₁ − a₁'],'A',
 'Uma sequência é PA quando a diferença entre termos consecutivos é constante. Aqui essa diferença é bₙ₊₁ − bₙ = aₙ.',
 'bₙ₊₁ − bₙ = aₙ\nPara (bₙ) ser PA, essa diferença deve ser a mesma para todo n: aₙ constante.\nComo aₙ = a₁ + (n − 1)r, isso só ocorre com r = 0.\nEntão aₙ = a₁ para todo n, e a razão de (bₙ) é r′ = a₁.\nExemplo: b₁ = 0 e aₙ = 3 → (0, 3, 6, 9, …): r′ = 3 = a₁.',
 'Sem tempo: o que somamos a cada passo é aₙ. Para somar sempre o mesmo valor, aₙ precisa ser constante, e esse valor é a₁.')
q(2025,75,'Médio','Geometria espacial (volume do tronco de cone)',
 'Um designer de produtos deseja fabricar um vaso para flores conforme a figura. Sabe-se que a base e o topo do vaso são uma circunferência de raio R que mede 10 cm, a parte central é uma circunferência de raio r de 5 cm e a medida h mede 12 cm.\nQual é a capacidade volumétrica desse vaso em cm³?',
 ['1400π','2100π','2400π','2600π','2800π'],'A',
 'O vaso é formado por dois troncos de cone iguais, um sobre o outro, cada um com raios 10 cm e 5 cm e altura 12 cm. Calcula-se o volume de um e dobra-se.',
 'Tronco de cone = cone grande − cone pequeno retirado.\nComo r = R / 2, o cone completo tem o dobro da altura do tronco: 24 cm. O cone pequeno tem altura 12 cm.\nCone grande: (1/3) · π · 10² · 24 = 800π\nCone pequeno: (1/3) · π · 5² · 12 = 100π\nTronco: 800π − 100π = 700π cm³\nVaso (2 troncos): 2 · 700π = 1400π cm³',
 'Sem tempo: V do tronco = (π h / 3) · (R² + R·r + r²) = (12π / 3) · (100 + 50 + 25) = 4π · 175 = 700π. Dobre: 1400π.',
 fig='25_75',figalt='Vaso formado por dois troncos de cone unidos pela circunferência menor, de raio r, no meio. O topo e a base têm raio R. A altura h de cada tronco está indicada nos dois lados.')
q(2025,76,'Médio','Geometria espacial (cilindro: volume e área lateral)',
 'Considere um cilindro C de altura h > 0 e cujo raio das circunferências, do topo e da base, é r > 0; um cilindro C₁ cujo raio é igual ao de C e altura igual a h/2; e um cilindro C₂ com altura h e raio igual a r/2.\nSendo V, V₁ e V₂ os volumes e A, A₁ e A₂ as áreas laterais dos cilindros C, C₁ e C₂, respectivamente, é correto afirmar:',
 ['V = V₁ + V₂  e  A = A₁ + A₂','V = V₁ + V₂  e  A = A₁ + 2A₂','V = V₁ + 2V₂  e  A = A₁ + 2A₂','V = V₁ + 2V₂  e  A = A₁ + A₂','V = 2V₁ + 2V₂  e  A = 2A₁ + 2A₂'],'D',
 'Calculam-se V e A de cada cilindro com V = π r² h e A = 2π r h e comparam-se. O raio entra ao quadrado no volume, mas só uma vez na área lateral.',
 'C: V = π r² h e A = 2π r h\nC₁ (r, h/2): V₁ = π r² h / 2 = V/2 e A₁ = 2π r (h/2) = π r h = A/2\nC₂ (r/2, h): V₂ = π (r/2)² h = π r² h / 4 = V/4 e A₂ = 2π (r/2) h = π r h = A/2\nV₁ + 2V₂ = V/2 + V/2 = V ✓\nA₁ + A₂ = A/2 + A/2 = A ✓\nA alternativa (D) é a única que confere.',
 'Sem tempo: reduzir o raio à metade divide o volume por 4, mas a área lateral só por 2. Reduzir a altura à metade divide ambos por 2.')
q(2025,77,'Médio','Geometria analítica (circunferências)',
 'Em relação ao plano cartesiano Oxy, é correto afirmar que as equações x² + y² − 4x = −3 e x² + y² − 4y = −3 representam',
 ['duas circunferências com raios de mesma medida e que se interceptam em dois pontos.','duas circunferências com raios de medidas diferentes e que se interceptam em dois pontos.','duas circunferências que se interceptam em um único ponto.','duas circunferências concêntricas e que não se interceptam.','duas circunferências com centros distintos e que não se interceptam.'],'E',
 'Completam-se os quadrados para achar o centro e o raio de cada circunferência. Depois compara-se a distância entre os centros com a soma dos raios.',
 'x² + y² − 4x + 3 = 0 → (x − 2)² + y² = 4 − 3 = 1: centro (2, 0) e raio 1\nx² + y² − 4y + 3 = 0 → x² + (y − 2)² = 1: centro (0, 2) e raio 1\nDistância entre os centros: √(2² + 2²) = √8 ≈ 2,83\nSoma dos raios = 2. Como 2,83 > 2, as circunferências estão separadas e não se interceptam.',
 'Sem tempo: raios iguais a 1 e centros (2, 0) e (0, 2). A distância √8 ≈ 2,8 é maior que 1 + 1 = 2. Não se tocam.')
json.dump(Q,open(R+'fuv_q.json','w'),ensure_ascii=False)
print(len(Q),[ (x['year'],x['num']) for x in Q])
