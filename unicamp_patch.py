# Insere Unicamp 2027, 2026 e 2025 (unicamp_q.json) no prototipo, ativa o simulado Unicamp e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'unicamp_build.py', encoding='utf-8').read()
ns = {'__file__': R + 'unicamp_build.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
assert len(ID) == 22
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'unicamp_q.json', encoding='utf-8'))
assert '"exam": "Unicamp"' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


rep("const BLOCKS = (exam === 'Fuvest' || exam === 'Unesp') ?", "const BLOCKS = (exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp') ?")
rep("['Unicamp', 'Unicamp (em breve)']", "['Unicamp', 'Unicamp']")
rep(" Unicamp: ['Simulado Unicamp', 'Estamos montando o banco de questões de Matemática da Unicamp, com a resolução e a demonstração do Prof. LEDÚ em cada uma.'],", "")
rep("year: (e[0] === 'Fuvest' || e[0] === 'Unesp') ? 2027 : 2026,", "year: (e[0] === 'Fuvest' || e[0] === 'Unesp' || e[0] === 'Unicamp') ? 2027 : 2026,")
rep("exam !== 'Fuvest' && exam !== 'Unesp',", "exam !== 'Fuvest' && exam !== 'Unesp' && exam !== 'Unicamp',")
rep("(exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp') : true,", "(exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp') : true,")
rep("setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp'),", "setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp'),")
rep("examTitle: exam === 'Unesp' ?", "examTitle: exam === 'Unicamp' ? 'Unicamp ' + year + ': Matemática (1ª fase)' : exam === 'Unesp' ?")
rep("examSource: exam === 'Unesp' ?",
    "examSource: exam === 'Unicamp' ? 'Fonte: Comvest, Vestibular Unicamp ' + year + ', 1ª fase, Conhecimentos Gerais' + (year === 2027 ? ', provas Q e Y' : ' (prova comentada oficial)') + '. Gabarito oficial' + (year === 2025 ? ' (a questão 53 foi anulada e ficou de fora)' : '') + '. Questões de Matemática, com 4 alternativas como na prova. Resoluções do Prof. LEDÚ.' : exam === 'Unesp' ?")
rep("exam === 'Unesp' ? [2027, 2026, 2025] :", "exam === 'Unesp' ? [2027, 2026, 2025] : exam === 'Unicamp' ? [2027, 2026, 2025] :")
rep("videoData((q.exam === 'Fuvest' || q.exam === 'Unesp') ? undefined :", "videoData((q.exam === 'Fuvest' || q.exam === 'Unesp' || q.exam === 'Unicamp') ? undefined :")
rep("({ Fuvest: 'f', Unesp: 'u' }[q.exam] || 'q')", "({ Fuvest: 'f', Unesp: 'u', Unicamp: 'c' }[q.exam] || 'q')")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
