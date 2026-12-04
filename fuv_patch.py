import json,hashlib,re
R='/home/claude/bizuudoledu-site/'
exec(open(R+'fuv_build.py').read().split("G={")[0])  # ID, FILES
a=json.load(open(R+'assets.json'))
for k,i in ID.items():
    a[i]=hashlib.sha256(open(R+'work/'+FILES[k]+'.png','rb').read()).hexdigest()[:6]
json.dump(a,open(R+'assets.json','w'))
p=R+'project/Main.dc.html'; s=open(p,encoding='utf-8').read()
Q=json.load(open(R+'fuv_q.json'))
# append questions
m=re.search(r'^const QS = \[.*\];$',s,re.M); line=m.group(0)
add=','.join(json.dumps(x,ensure_ascii=False) for x in Q)
s=s.replace(line,line[:-2]+','+add+'];',1)
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:60],s.count(o)); s=s.replace(o,n)
rep("const inYear = QS.filter((x) => (x.year || 2025) === year);","const exam = this.state.exam;\nconst inYear = QS.filter((x) => (x.exam || 'ENEM') === exam && (x.year || 2025) === year);")
rep("const BLOCKS = [{ id: 'todos', label: 'Todas as questões', min: 136, max: 180 },","const BLOCKS = exam === 'Fuvest' ? [{ id: 'todos', label: 'Todas as questões', min: 1, max: 90 }] : [{ id: 'todos', label: 'Todas as questões', min: 136, max: 180 },")
rep("return QS.map((x, k) => k).filter((k) => (QS[k].year || 2025) === year &&","return QS.map((x, k) => k).filter((k) => (QS[k].exam || 'ENEM') === exam && (QS[k].year || 2025) === year &&")
rep("\nconst exam = this.state.exam;\nconst GCH","\nconst GCH")
rep("['Fuvest', 'Fuvest (em breve)']","['Fuvest', 'Fuvest']")
s=re.sub(r"const SOON = \{ Fuvest: \[.*?\], Unicamp:","const SOON = { Unicamp:",s,count=1,flags=re.S)
rep("exams: EXAMS.map((e) => opt(e[1], exam === e[0], { exam: e[0] })),","exams: EXAMS.map((e) => opt(e[1], exam === e[0], { exam: e[0], year: e[0] === 'Fuvest' ? 2026 : 2026, block: 'todos', level: 'Todos' })),")
rep("soon: ids === null && exam !== 'ENEM',","soon: ids === null && exam !== 'ENEM' && exam !== 'Fuvest',")
rep("showEnem: ids === null ? exam === 'ENEM' : true,","showEnem: ids === null ? (exam === 'ENEM' || exam === 'Fuvest') : true,\nexamTitle: exam === 'Fuvest' ? 'Fuvest ' + year + ': Matemática (1ª fase)' : 'ENEM ' + year + ': Matemática',\nexamSource: exam === 'Fuvest' ? 'Fonte: Fuvest, Vestibular ' + year + ', 1ª fase, Prova V1. Gabarito oficial. Questões de Matemática selecionadas da prova de Conhecimentos Gerais. Resoluções do Prof. LEDÚ.' : 'Fonte: Inep, ENEM ' + year + ', 2º dia, Caderno 5 Amarelo. Gabarito oficial (' + ({ 2026: 'a questão 153 foi anulada', 2025: 'a questão 178 foi anulada', 2024: 'nenhuma questão de Matemática foi anulada', 2023: 'a questão 177 foi anulada', 2022: 'a questão 175 foi anulada', 2021: 'a questão 178 foi anulada' }[year]) + '). Resoluções do Prof. LEDÚ.',\nqexam: q.exam || 'ENEM',")
rep("setup: ids === null && exam === 'ENEM',","setup: ids === null && (exam === 'ENEM' || exam === 'Fuvest'),")
rep("years: [2026, 2025, 2024, 2023, 2022, 2021].map(","years: (exam === 'Fuvest' ? [2026, 2025] : [2026, 2025, 2024, 2023, 2022, 2021]).map(")
rep("this.xpAward('q' + (q.year || 2025) + '-' + q.num,","this.xpAward((q.exam === 'Fuvest' ? 'f' : 'q') + (q.year || 2025) + '-' + q.num,")
rep("...videoData(QVIDEO[(q.year || 2025) + '-' + q.num]),","...videoData(q.exam === 'Fuvest' ? undefined : QVIDEO[(q.year || 2025) + '-' + q.num]),")
rep("<h1 style=\"margin: 0; font-size: 32px; font-weight: 900\">ENEM {{ examYear }}: Matemática</h1>","<h1 style=\"margin: 0; font-size: 32px; font-weight: 900\">{{ examTitle }}</h1>")
rep("Fonte: Inep, ENEM {{ examYear }}, 2º dia, Caderno 5 Amarelo. Gabarito oficial ({{ annulledNote }}). Resoluções do Prof. LEDÚ.","{{ examSource }}")
rep("{{ number }} de {{ total }} · ENEM {{ qyear }}, Q{{ code }}","{{ number }} de {{ total }} · {{ qexam }} {{ qyear }}, Q{{ code }}")
open(p,'w',encoding='utf-8').write(s)
