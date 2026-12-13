# Insere ESA (esa_q.json) no prototipo, ativa o simulado ESA e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'esa_build.py', encoding='utf-8').read()
ns = {'__file__': R + 'esa_build.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
assert len(ID) == 13
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'esa_q.json', encoding='utf-8'))
assert '"exam": "ESA"' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


E = "exam === 'EsPCEx'"
rep("(exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp' || exam === 'EsPCEx') ?", "(exam === 'Fuvest' || exam === 'Unesp' || exam === 'Unicamp' || exam === 'EsPCEx' || exam === 'ESA') ?")
rep("['EsPCEx', 'EsPCEx'], ['Militares', 'Outros militares (em breve)']", "['EsPCEx', 'EsPCEx'], ['ESA', 'ESA'], ['Militares', 'Outros militares (em breve)']")
rep("Estamos montando os bancos de questões de ESA, EEAR, AFA, EPCAR, ITA e IME,", "Estamos montando os bancos de questões de EEAR, AFA, EPCAR, ITA e IME,")
rep("EsPCEx: 2025 }[e[0]] || 2026)", "EsPCEx: 2025, ESA: 2026 }[e[0]] || 2026)")
rep("exam !== 'Unicamp' && exam !== 'EsPCEx',", "exam !== 'Unicamp' && exam !== 'EsPCEx' && exam !== 'ESA',")
rep("exam === 'Unicamp' || exam === 'EsPCEx') : true,", "exam === 'Unicamp' || exam === 'EsPCEx' || exam === 'ESA') : true,")
rep("exam === 'Unicamp' || exam === 'EsPCEx'),", "exam === 'Unicamp' || exam === 'EsPCEx' || exam === 'ESA'),")
rep("examTitle: exam === 'EsPCEx' ?", "examTitle: exam === 'ESA' ? 'ESA ' + year + ': Matemática (Área Geral)' : exam === 'EsPCEx' ?")
rep("examSource: exam === 'EsPCEx' ?",
    "examSource: exam === 'ESA' ? 'Fonte: ESA (Exército Brasileiro), Concurso de Admissão ' + year + ' aos CFGS, Exame Intelectual, Área Geral, Prova Tipo A, Matemática. Gabarito definitivo.' + (year === 2025 ? ' As questões 1, 4 e 10 foram anuladas e ficaram de fora.' : '') + ' Resoluções do Prof. LEDÚ.' : exam === 'EsPCEx' ?")
rep("exam === 'EsPCEx' ? [2025, 2024, 2023] :", "exam === 'EsPCEx' ? [2025, 2024, 2023] : exam === 'ESA' ? [2026, 2025, 2024] :")
rep("q.exam === 'Unicamp' || q.exam === 'EsPCEx') ? undefined :", "q.exam === 'Unicamp' || q.exam === 'EsPCEx' || q.exam === 'ESA') ? undefined :")
rep("EsPCEx: 'e' }[q.exam] || 'q')", "EsPCEx: 'e', ESA: 's' }[q.exam] || 'q')")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
