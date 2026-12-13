# Insere ESA (eear_q.json) no prototipo, ativa o simulado EEAR e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'eear_build.py', encoding='utf-8').read()
ns = {'__file__': R + 'eear_build.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
assert len(ID) == 10
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'eear_q.json', encoding='utf-8'))
assert '"exam": "EEAR"' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


rep("exam === 'EsPCEx' || exam === 'ESA') ?", "exam === 'EsPCEx' || exam === 'ESA' || exam === 'EEAR') ?")
rep("['ESA', 'ESA'], ['Militares', 'Outros militares (em breve)']", "['ESA', 'ESA'], ['EEAR', 'EEAR'], ['Militares', 'Outros militares (em breve)']")
rep("Estamos montando os bancos de questões de EEAR, AFA, EPCAR, ITA e IME,", "Estamos montando os bancos de questões de AFA, EPCAR, ITA e IME,")
rep("ESA: 2026 }[e[0]] || 2026)", "ESA: 2026, EEAR: 'CFS 2/2024' }[e[0]] || 2026)")
rep("exam !== 'EsPCEx' && exam !== 'ESA',", "exam !== 'EsPCEx' && exam !== 'ESA' && exam !== 'EEAR',")
rep("exam === 'EsPCEx' || exam === 'ESA') : true,", "exam === 'EsPCEx' || exam === 'ESA' || exam === 'EEAR') : true,")
rep("exam === 'EsPCEx' || exam === 'ESA'),", "exam === 'EsPCEx' || exam === 'ESA' || exam === 'EEAR'),")
rep("examTitle: exam === 'ESA' ?", "examTitle: exam === 'EEAR' ? 'EEAR ' + year + ': Matemática' : exam === 'ESA' ?")
rep("examSource: exam === 'ESA' ?",
    "examSource: exam === 'EEAR' ? 'Fonte: EEAR (Força Aérea Brasileira), Exame de Admissão ao ' + year + ', demais especialidades (código ' + ({ 'CFS 1/2024': '02', 'CFS 2/2024': '14' }[year] || '') + '), questões 49 a 72 de Matemática. Gabarito oficial.' + ({ 'CFS 1/2024': ' A questão 68 foi anulada e ficou de fora.', 'CFS 2/2024': ' A questão 50 foi anulada e ficou de fora.' }[year] || '') + ' Resoluções do Prof. LEDÚ.' : exam === 'ESA' ?")
rep("exam === 'ESA' ? [2026, 2025, 2024] :", "exam === 'ESA' ? [2026, 2025, 2024] : exam === 'EEAR' ? ['CFS 2/2024', 'CFS 1/2024'] :")
rep("q.exam === 'EsPCEx' || q.exam === 'ESA') ? undefined :", "q.exam === 'EsPCEx' || q.exam === 'ESA' || q.exam === 'EEAR') ? undefined :")
rep("ESA: 's' }[q.exam] || 'q')", "ESA: 's', EEAR: 'r' }[q.exam] || 'q')")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
