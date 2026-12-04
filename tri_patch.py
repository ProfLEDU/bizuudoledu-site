p='project/Main.dc.html'; s=open(p,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(o[:50],s.count(o)); s=s.replace(o,n)
# lógica
rep("const GCH = 'https://www.youtube.com/@bizuudoledu';","""const GCH = 'https://www.youtube.com/@bizuudoledu';
const TRIT = [[0, 400], [5, 430], [10, 495], [15, 550], [20, 620], [25, 700], [30, 780], [35, 840], [40, 890], [45, 940]];
const triAt = (h) => { for (let a = 1; a < TRIT.length; a++) { if (h <= TRIT[a][0]) { const p0 = TRIT[a - 1], p1 = TRIT[a]; return p0[1] + (p1[1] - p0[1]) * (h - p0[0]) / (p1[0] - p0[0]); } } return 940; };
const triOn = exam === 'ENEM' && this.state.end && ids !== null && inYear.length >= 44 && ids.length === inYear.length;
let triText = '', triRange = '';
if (triOn) {
const LW = { 'Fácil': 1, 'Médio': 1.5, 'Difícil': 2.2 };
const lg = this.state.log || [];
let wOk = 0, wAll = 0, hits = 0, inv = 0;
lg.forEach((e) => { const w = LW[QS[e.id].level] || 1.5; wAll += w; if (e.ok) { wOk += w; hits++; } });
lg.forEach((a) => { if (!a.ok && QS[a.id].level === 'Fácil') lg.forEach((b) => { if (b.ok && QS[b.id].level === 'Difícil') inv++; }); });
const eff = Math.max(0, Math.min(45, 45 * wOk / wAll));
const centro = triAt(eff);
const meia = Math.min(110, 45 + Math.round(inv / 3));
const r10 = (v) => Math.round(v / 10) * 10;
const lo = Math.max(300, r10(centro - meia)), hi = Math.min(1000, r10(centro + meia));
triRange = 'entre ' + lo + ' e ' + hi + ' pontos';
triText = inv >= 6 ? 'Você errou questões fáceis e acertou difíceis. No TRI real isso pode ser lido como chute e baixar a nota; por isso a faixa ficou mais larga.' : 'Suas respostas foram coerentes com o nível das questões, o que ajuda no TRI real.';
}""")
rep("smallSample: (this.state.log || []).length < 10,","smallSample: (this.state.log || []).length < 10,\ntriOn, triRange, triText,")
# template
rep("""<p style="margin: 0; font-size: 16px; font-weight: 700; color: #F2B705">Neste simulado: +{{ runXp }} XP. {{ bonusMsg }}</p>""","""<p style="margin: 0; font-size: 16px; font-weight: 700; color: #F2B705">Neste simulado: +{{ runXp }} XP. {{ bonusMsg }}</p>
<sc-if value="{{ triOn }}" hint-placeholder-val="{{ false }}">
<div style="width: 100%; max-width: 640px; background: #FFFFFF; color: #0B1F3A; border: 3px solid #F2B705; border-radius: 12px; padding: 20px; display: flex; flex-direction: column; gap: 10px; text-align: left">
<span style="align-self: flex-start; background: #F2B705; border-radius: 6px; padding: 4px 10px; font-size: 12px; font-weight: 800">ESTIMATIVA, NÃO É A NOTA OFICIAL</span>
<h3 style="margin: 0; font-size: 18px; font-weight: 900">Faixa estimada de TRI em Matemática</h3>
<p style="margin: 0; font-size: 26px; font-weight: 900">{{ triRange }}</p>
<p style="margin: 0; font-size: 14px; line-height: 1.6; font-weight: 600">{{ triText }}</p>
<p style="margin: 0; font-size: 13px; line-height: 1.6; background: #FFF4CC; border-radius: 8px; padding: 10px 12px">Importante: esta é uma simulação do Bizuu do LEDÚ, feita com faixas aproximadas de edições anteriores e o peso de cada questão pelo nível. O Inep não divulga os parâmetros das questões, então a nota oficial pode ser diferente, para mais ou para menos. A nota real também depende das outras áreas e de cada edição do exame.</p>
</div>
</sc-if>""")
open(p,'w',encoding='utf-8').write(s)
