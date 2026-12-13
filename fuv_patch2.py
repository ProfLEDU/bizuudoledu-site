# Insere Fuvest 2027, 2024 e 2023 (fuv_q2.json) no prototipo e registra as figuras em assets.json.
import json, hashlib, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(R + 'fuv_build2.py', encoding='utf-8').read()
ns = {'__file__': R + 'fuv_build2.py'}
exec(src.split('\ndef gab(')[0], ns)  # ID, FILES
ID, FILES = ns['ID'], ns['FILES']
a = json.load(open(R + 'assets.json'))
for k, i in ID.items():
    a[i] = hashlib.sha256(open(R + 'work/' + FILES[k] + '.png', 'rb').read()).hexdigest()[:6]
json.dump(a, open(R + 'assets.json', 'w'))
p = R + 'project/Main.dc.html'; s = open(p, encoding='utf-8').read()
Q = json.load(open(R + 'fuv_q2.json', encoding='utf-8'))
assert '"exam": "Fuvest", "year": 2027' not in s, 'ja aplicado'
m = re.search(r'^const QS = \[.*\];$', s, re.M); line = m.group(0)
add = ','.join(json.dumps(x, ensure_ascii=False) for x in Q)
s = s.replace(line, line[:-2] + ',' + add + '];', 1)


def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (o[:70], s.count(o)); s = s.replace(o, n)


rep("years: (exam === 'Fuvest' ? [2026, 2025] :", "years: (exam === 'Fuvest' ? [2027, 2026, 2025, 2024, 2023] :")
rep("{ exam: e[0], year: e[0] === 'Fuvest' ? 2026 : 2026,", "{ exam: e[0], year: e[0] === 'Fuvest' ? 2027 : 2026,")
rep("'Fonte: Fuvest, Vestibular ' + year + ', 1ª fase, Prova V1. Gabarito oficial. Questões de Matemática selecionadas da prova de Conhecimentos Gerais. Resoluções do Prof. LEDÚ.'",
    "'Fonte: Fuvest, Vestibular ' + year + ', 1ª fase, Prova ' + (year >= 2025 ? 'V1' : 'V') + '. Gabarito oficial' + ({ 2027: ' retificado (a questão 23, de Matemática, foi anulada e ficou de fora)', 2024: ' (a questão 48 teve duas respostas aceitas, D e E, e ficou de fora)' }[year] || '') + '. Questões de Matemática selecionadas da prova de Conhecimentos Gerais. Resoluções do Prof. LEDÚ.'")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(Q))
