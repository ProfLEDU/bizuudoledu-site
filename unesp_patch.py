# Insere Unesp 2027, 2026 e 2025 (unesp_q.json) no prototipo, ativa o simulado Unesp e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'unesp_build.py', encoding='utf-8').read()
ns = {'__file__': R + 'unesp_build.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'unesp_q.json', encoding='utf-8'))
assert '"exam": "Unesp"' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


rep("const BLOCKS = exam === 'Fuvest' ?", "const BLOCKS = (exam === 'Fuvest' || exam === 'Unesp') ?")
rep("['Unesp', 'Unesp (em breve)']", "['Unesp', 'Unesp']")
rep(" Unesp: ['Simulado Unesp', 'Estamos montando o banco de questões de Matemática da Unesp, com a resolução e a demonstração do Prof. LEDÚ em cada uma.'],", "")
rep("year: e[0] === 'Fuvest' ? 2027 : 2026,", "year: (e[0] === 'Fuvest' || e[0] === 'Unesp') ? 2027 : 2026,")
rep("soon: ids === null && exam !== 'ENEM' && exam !== 'Fuvest',", "soon: ids === null && exam !== 'ENEM' && exam !== 'Fuvest' && exam !== 'Unesp',")
rep("showEnem: ids === null ? (exam === 'ENEM' || exam === 'Fuvest') : true,", "showEnem: ids === null ? (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp') : true,")
rep("setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest'),", "setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp'),")
rep("examTitle: exam === 'Fuvest' ?", "examTitle: exam === 'Unesp' ? 'Unesp ' + year + ': Matemática (1ª fase)' : exam === 'Fuvest' ?")
rep("examSource: exam === 'Fuvest' ?",
    "examSource: exam === 'Unesp' ? 'Fonte: Vunesp, Vestibular Unesp ' + year + ', 1ª fase, Prova de Conhecimentos Gerais, Versão 1. Gabarito oficial. Questões de Matemática selecionadas' + ({ 2027: ' (a questão 89 ficou de fora: depende de Biologia)', 2026: ' (a questão 89 ficou de fora: é de Geografia)' }[year] || '') + '. Resoluções do Prof. LEDÚ.' : exam === 'Fuvest' ?")
rep("years: (exam === 'Fuvest' ? [2027, 2026, 2025, 2024, 2023] :", "years: (exam === 'Fuvest' ? [2027, 2026, 2025, 2024, 2023] : exam === 'Unesp' ? [2027, 2026, 2025] :")
rep("videoData(q.exam === 'Fuvest' ? undefined :", "videoData((q.exam === 'Fuvest' || q.exam === 'Unesp') ? undefined :")
rep("(q.exam === 'Fuvest' ? 'f' : 'q')", "({ Fuvest: 'f', Unesp: 'u' }[q.exam] || 'q')")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
