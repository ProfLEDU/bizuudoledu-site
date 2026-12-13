# Insere EsPCEx (espcex_q.json) no prototipo, ativa o simulado EsPCEx e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'espcex_build.py', encoding='utf-8').read()
ns = {'__file__': R + 'espcex_build.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
assert len(ID) == 8
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'espcex_q.json', encoding='utf-8'))
assert '"exam": "EsPCEx"' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


rep("(exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp') ?", "(exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp' || exam === 'EsPCEx') ?")
rep("['Unesp', 'Unesp'], ['Militares', 'Militares (em breve)']", "['Unesp', 'Unesp'], ['EsPCEx', 'EsPCEx'], ['Militares', 'Outros militares (em breve)']")
rep("Estamos montando os bancos de questões de EEAR, ESA, EsPCEx, ITA e IME,", "Estamos montando os bancos de questões de ESA, EEAR, AFA, EPCAR, ITA e IME,")
rep("year: (e[0] === 'Fuvest' || e[0] === 'Unesp' || e[0] === 'Unicamp') ? 2027 : 2026,", "year: ({ Fuvest: 2027, Unesp: 2027, Unicamp: 2027, EsPCEx: 2025 }[e[0]] || 2026),")
rep("exam !== 'Unesp' && exam !== 'Unicamp',", "exam !== 'Unesp' && exam !== 'Unicamp' && exam !== 'EsPCEx',")
rep("(exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp') : true,", "(exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp' || exam === 'EsPCEx') : true,")
rep("setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp'),", "setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp' || exam === 'EsPCEx'),")
rep("examTitle: exam === 'Unicamp' ?", "examTitle: exam === 'EsPCEx' ? 'EsPCEx ' + year + ': Prova de Matemática' : exam === 'Unicamp' ?")
rep("examSource: exam === 'Unicamp' ?",
    "examSource: exam === 'EsPCEx' ? 'Fonte: EsPCEx (Exército Brasileiro), Concurso de Admissão ' + year + ', 2º dia, Prova de Matemática, Modelo D. Gabarito oficial definitivo. Resoluções do Prof. LEDÚ.' : exam === 'Unicamp' ?")
rep("exam === 'Unicamp' ? [2027, 2026, 2025] :", "exam === 'Unicamp' ? [2027, 2026, 2025] : exam === 'EsPCEx' ? [2025, 2024, 2023] :")
rep("(q.exam === 'Fuvest' || q.exam === 'Unesp' || q.exam === 'Unicamp') ? undefined :", "(q.exam === 'Fuvest' || q.exam === 'Unesp' || q.exam === 'Unicamp' || q.exam === 'EsPCEx') ? undefined :")
rep("({ Fuvest: 'f', Unesp: 'u', Unicamp: 'c' }[q.exam] || 'q')", "({ Fuvest: 'f', Unesp: 'u', Unicamp: 'c', EsPCEx: 'e' }[q.exam] || 'q')")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
