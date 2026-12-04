p='project/Main.dc.html'; s=open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:50],s.count(o)); s=s.replace(o,n)
# 1) página na navegação
rep("{ id: 'jogo', label: 'Jogo da Vida Adulta', text: 'Simulador de educação financeira.' },","{ id: 'jogo', label: 'Jogo da Vida Adulta', text: 'Simulador de educação financeira.' },\n{ id: 'velha', label: 'Jogo da Velha', text: 'Jogue contra o Bizuu e treine o cálculo mental.' },")
# 2) estado
rep("tab: 'inicio', choice: null,","tab: 'inicio', vSide: 'X', vMode: 'math', vLvl: 'facil', vOn: false, vB: [null, null, null, null, null, null, null, null, null], vOver: null, vLine: [], vQ: null, vCell: null, vMsg: '', vXp: '', choice: null,")
# 3) métodos
rep("xpAward(key, pts) {","""vLoad() { try { const d = JSON.parse(localStorage.getItem('bizuu_velha_v1') || '{}'); return { w: d.w | 0, d: d.d | 0, l: d.l | 0 }; } catch (e) { return { w: 0, d: 0, l: 0 }; } }
vSave(sc) { try { localStorage.setItem('bizuu_velha_v1', JSON.stringify(sc)); } catch (e) {} }
vEnd(b) { const L = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]; for (const l of L) { if (b[l[0]] && b[l[0]] === b[l[1]] && b[l[0]] === b[l[2]]) return { w: b[l[0]], line: l }; } return b.every((c) => c) ? { w: 'D', line: [] } : null; }
vMini(b, turn, me, you) { const e = this.vEnd(b); if (e) return e.w === me ? 1 : e.w === you ? -1 : 0; let best = turn === me ? -2 : 2; for (let i = 0; i < 9; i++) { if (!b[i]) { b[i] = turn; const v = this.vMini(b, turn === me ? you : me, me, you); b[i] = null; best = turn === me ? Math.max(best, v) : Math.min(best, v); } } return best; }
vAi(b, me, you, lvl) {
const free = []; b.forEach((c, i) => { if (!c) free.push(i); });
const rnd = () => free[Math.floor(Math.random() * free.length)];
const tryWin = (m) => { for (const i of free) { b[i] = m; const e = this.vEnd(b); b[i] = null; if (e && e.w === m) return i; } return -1; };
if (lvl === 'facil') return rnd();
if (lvl === 'medio') { let k = tryWin(me); if (k < 0) k = tryWin(you); if (k < 0) k = b[4] ? rnd() : 4; return k; }
let best = -3, pick = free[0]; const ties = [];
for (const i of free) { b[i] = me; const v = this.vMini(b, you, me, you); b[i] = null; if (v > best) { best = v; ties.length = 0; } if (v >= best) ties.push(i); }
return ties[Math.floor(Math.random() * ties.length)];
}
vQuestion(lvl) {
const R = (a, c) => a + Math.floor(Math.random() * (c - a + 1));
let text, ans;
const t = R(0, 2);
if (lvl === 'facil') { if (t === 0) { const a = R(2, 9), c = R(2, 9); text = a + ' × ' + c + ' = ?'; ans = a * c; } else if (t === 1) { const a = R(10, 60), c = R(5, 30); text = a + ' + ' + c + ' = ?'; ans = a + c; } else { const a = R(6, 40); text = 'Qual é o dobro de ' + a + '?'; ans = 2 * a; } }
else if (lvl === 'medio') { if (t === 0) { const a = R(6, 12), c = R(6, 12); text = a + ' × ' + c + ' = ?'; ans = a * c; } else if (t === 1) { const f = [[1, 2], [1, 4], [3, 4], [1, 3], [2, 3]][R(0, 4)]; const n = f[1] * R(2, 9); text = 'Quanto é ' + f[0] + '/' + f[1] + ' de ' + n + '?'; ans = n / f[1] * f[0]; } else { const pc = [10, 50, 25][R(0, 2)]; const n = (pc === 25 ? 20 : 10) * R(2, 12); text = pc + '% de ' + n + ' = ?'; ans = n * pc / 100; } }
else { if (t === 0) { const a = R(11, 15); text = a + '² = ?'; ans = a * a; } else if (t === 1) { const f = [[3, 5], [2, 5], [3, 8], [5, 6], [7, 10]][R(0, 4)]; const n = f[1] * R(2, 8); text = 'Quanto é ' + f[0] + '/' + f[1] + ' de ' + n + '?'; ans = n / f[1] * f[0]; } else { const a = R(6, 9), c = R(11, 15); text = a + ' × ' + c + ' = ?'; ans = a * c; } }
const set = new Set([ans]); const cand = [ans + 1, ans - 1, ans + 2, ans - 2, ans + 10, ans - 10, ans + 5, ans - 5, ans * 2, Math.round(ans / 2)];
while (set.size < 4) { const c = cand[R(0, cand.length - 1)] + (set.size > 6 ? R(1, 9) : 0); if (c > 0) set.add(c); else set.add(ans + R(3, 9)); }
const opts = Array.from(set); for (let a = opts.length - 1; a > 0; a--) { const r = Math.floor(Math.random() * (a + 1)); const x = opts[a]; opts[a] = opts[r]; opts[r] = x; }
return { text, opts, ans: opts.indexOf(ans), val: ans };
}
xpAward(key, pts) {""")
# 4) dados
rep("const simData = {","""const VP = this.state.vSide, VA = VP === 'X' ? 'O' : 'X';
const VSC = this.vLoad();
const vFinish = (b, who, line, extra) => {
const sc = this.vLoad(); let xp = '';
if (who === VP) { sc.w++; if (this.state.vMode === 'math') { const g = this.xpAward('velha-' + dayNum + '-' + this.state.vLvl, { facil: 10, medio: 15, dificil: 20 }[this.state.vLvl]); xp = g > 0 ? '+' + g + ' XP pela primeira vitória de hoje neste nível.' : 'Sem XP novo: você já pontuou hoje neste nível.'; } }
else if (who === VA) sc.l++; else sc.d++;
this.vSave(sc);
this.setState({ vB: b, vOver: who === VP ? 'win' : who === VA ? 'lose' : 'draw', vLine: line, vQ: null, vCell: null, vXp: xp, ...extra });
};
const vPlace = (i, extra) => {
const b = this.state.vB.slice(); b[i] = VP;
let e = this.vEnd(b); if (e) return vFinish(b, e.w, e.line, extra);
const k = this.vAi(b, VA, VP, this.state.vLvl); b[k] = VA;
e = this.vEnd(b); if (e) return vFinish(b, e.w, e.line, extra);
this.setState({ vB: b, vQ: null, vCell: null, ...extra });
};
const vAiOnly = (extra) => {
const b = this.state.vB.slice(); const k = this.vAi(b, VA, VP, this.state.vLvl); b[k] = VA;
const e = this.vEnd(b); if (e) return vFinish(b, e.w, e.line, extra);
this.setState({ vB: b, vQ: null, vCell: null, ...extra });
};
const vStart = () => {
const blank = [null, null, null, null, null, null, null, null, null];
this.setState({ vOn: true, vB: blank, vOver: null, vLine: [], vQ: null, vCell: null, vMsg: '', vXp: '' });
if (VP === 'O') { const b = blank.slice(); b[this.vAi(b, 'X', 'O', this.state.vLvl)] = 'X'; this.setState({ vB: b }); }
};
const vq = this.state.vQ;
const velhaData = {
isVelha: cur.id === 'velha',
vSetup: !this.state.vOn,
vPlaying: this.state.vOn,
vModes: [['math', 'Matemático (com cálculo mental)'], ['classic', 'Clássico']].map(([id, label]) => opt(label, this.state.vMode === id, { vMode: id })),
vSides: [['X', 'Jogar com X'], ['O', 'Jogar com O']].map(([id, label]) => opt(label, this.state.vSide === id, { vSide: id })),
vLevels: [['facil', 'Fácil'], ['medio', 'Médio'], ['dificil', 'Difícil']].map(([id, label]) => opt(label, this.state.vLvl === id, { vLvl: id })),
vModeHelp: this.state.vMode === 'math' ? 'Para marcar uma casa, responda uma conta de cabeça. Se errar, perde a vez. A primeira vitória do dia em cada nível dá XP.' : 'Jogo da velha comum, sem perguntas.',
vLevelHelp: { facil: 'Bizuu joga ao acaso. Contas de tabuada e soma.', medio: 'Bizuu bloqueia e aproveita seus erros. Tabuada até 12, frações e porcentagem.', dificil: 'Bizuu é imbatível: o melhor que você consegue é empatar. Contas mais puxadas.' }[this.state.vLvl],
vStart,
vScoreW: VSC.w, vScoreD: VSC.d, vScoreL: VSC.l,
vResetScore: () => { this.vSave({ w: 0, d: 0, l: 0 }); this.setState({ vMsg: this.state.vMsg }); },
vCells: this.state.vB.map((c, i) => { const win = this.state.vLine.indexOf(i) >= 0; const canTap = !c && !this.state.vOver && !vq; return { label: c || '', aria: 'Casa ' + (i + 1) + ': ' + (c ? c : 'vazia'), pick: () => { if (!canTap) return; if (this.state.vMode === 'math') this.setState({ vQ: this.vQuestion(this.state.vLvl), vCell: i, vMsg: '' }); else vPlace(i, { vMsg: '' }); }, bg: win ? '#F2B705' : vq && this.state.vCell === i ? '#FFF4CC' : '#FFFFFF', fg: c === VP ? '#0B1F3A' : '#A4262C' }; }),
vAsk: !!vq && !this.state.vOver,
vQText: vq ? vq.text : '',
vOpts: vq ? vq.opts.map((o, k) => ({ label: String(o), pick: () => { if (k === vq.ans) vPlace(this.state.vCell, { vMsg: 'Acertou! Casa marcada.' }); else vAiOnly({ vMsg: 'Errou: ' + vq.text.replace('?', '').replace(' = ', '') + ' = ' + vq.val + '. Você perdeu a vez.' }); } })) : [],
vCancel: () => this.setState({ vQ: null, vCell: null }),
vStatus: this.state.vOver ? (this.state.vOver === 'win' ? 'Você venceu!' : this.state.vOver === 'lose' ? 'O Bizuu venceu desta vez.' : 'Deu empate.') : vq ? 'Responda para marcar a casa ' + (this.state.vCell + 1) + '.' : 'Sua vez. Você joga com ' + VP + '.',
vMsgShow: this.state.vMsg,
vHasMsg: this.state.vMsg !== '',
vOverOn: !!this.state.vOver,
vXpMsg: this.state.vXp,
vHasXp: this.state.vXp !== '',
vAgain: vStart,
vChange: () => this.setState({ vOn: false, vOver: null, vQ: null, vCell: null, vLine: [], vMsg: '', vXp: '' }),
vShare: () => { const sc = this.vLoad(); const txt = 'Placar no Jogo da Velha do Bizuu do LEDÚ: ' + sc.w + ' vitórias, ' + sc.d + ' empates, ' + sc.l + ' derrotas. Consegue me vencer?'; try { if (navigator.share) navigator.share({ text: txt, url: 'https://bizuudoledu.com' }); else if (navigator.clipboard) { navigator.clipboard.writeText(txt + ' https://bizuudoledu.com'); this.setState({ vMsg: 'Placar copiado. Cole onde quiser compartilhar.' }); } } catch (e) {} }
};
const simData = {""")
rep("...simData,","...simData,\n...velhaData,")
# 5) template
rep("""<sc-if value="{{ isOther }}" hint-placeholder-val="{{ false }}">""","""<sc-if value="{{ isVelha }}" hint-placeholder-val="{{ false }}">
<main style="max-width: 640px; margin: 0 auto; padding: 40px 20px 56px; display: flex; flex-direction: column; gap: 20px">
<h1 style="margin: 0; font-size: 32px; font-weight: 900">Jogo da Velha</h1>
<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #3B4A66">Jogue contra o Bizuu e treine o cálculo mental. Toque na casa para jogar.</p>
<div style="display: flex; gap: 8px; text-align: center">
<div style="flex: 1; background: #0B1F3A; color: #FFFFFF; border-radius: 10px; padding: 10px 6px"><div style="font-size: 12px; font-weight: 700">Você</div><div style="font-size: 26px; font-weight: 900; color: #F2B705">{{ vScoreW }}</div></div>
<div style="flex: 1; background: #0B1F3A; color: #FFFFFF; border-radius: 10px; padding: 10px 6px"><div style="font-size: 12px; font-weight: 700">Empates</div><div style="font-size: 26px; font-weight: 900; color: #F2B705">{{ vScoreD }}</div></div>
<div style="flex: 1; background: #0B1F3A; color: #FFFFFF; border-radius: 10px; padding: 10px 6px"><div style="font-size: 12px; font-weight: 700">Bizuu</div><div style="font-size: 26px; font-weight: 900; color: #F2B705">{{ vScoreL }}</div></div>
</div>
<sc-if value="{{ vSetup }}" hint-placeholder-val="{{ true }}">
<div style="background: #FFFFFF; border: 1px solid #D5DCE8; border-radius: 14px; padding: 20px; display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-size: 16px; font-weight: 800">1. Modo</h2>
<div style="display: flex; flex-wrap: wrap; gap: 8px">
<sc-for list="{{ vModes }}" as="o" hint-placeholder-count="2">
<button type="button" onClick="{{ o.pick }}" aria-pressed="{{ o.on }}" style="min-height: 44px; padding: 0 16px; border-radius: 8px; border: 2px solid #0B1F3A; font-size: 14px; font-weight: 700; background: {{ o.bg }}; color: {{ o.fg }}">{{ o.label }}</button>
</sc-for>
</div>
<p style="margin: 0; font-size: 13px; line-height: 1.6; color: #3B4A66">{{ vModeHelp }}</p>
</div>
<div style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-size: 16px; font-weight: 800">2. Escolha X ou O (X começa)</h2>
<div style="display: flex; flex-wrap: wrap; gap: 8px">
<sc-for list="{{ vSides }}" as="o" hint-placeholder-count="2">
<button type="button" onClick="{{ o.pick }}" aria-pressed="{{ o.on }}" style="min-height: 44px; padding: 0 16px; border-radius: 8px; border: 2px solid #0B1F3A; font-size: 14px; font-weight: 700; background: {{ o.bg }}; color: {{ o.fg }}">{{ o.label }}</button>
</sc-for>
</div>
</div>
<div style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-size: 16px; font-weight: 800">3. Nível</h2>
<div style="display: flex; flex-wrap: wrap; gap: 8px">
<sc-for list="{{ vLevels }}" as="o" hint-placeholder-count="3">
<button type="button" onClick="{{ o.pick }}" aria-pressed="{{ o.on }}" style="min-height: 44px; padding: 0 16px; border-radius: 8px; border: 2px solid #0B1F3A; font-size: 14px; font-weight: 700; background: {{ o.bg }}; color: {{ o.fg }}">{{ o.label }}</button>
</sc-for>
</div>
<p style="margin: 0; font-size: 13px; line-height: 1.6; color: #3B4A66">{{ vLevelHelp }}</p>
</div>
<button type="button" onClick="{{ vStart }}" style="min-height: 52px; border: none; border-radius: 10px; background: #F2B705; color: #0B1F3A; font-size: 16px; font-weight: 800">Começar partida</button>
</div>
</sc-if>
<sc-if value="{{ vPlaying }}" hint-placeholder-val="{{ false }}">
<div style="background: #FFFFFF; border: 1px solid #D5DCE8; border-radius: 14px; padding: 20px; display: flex; flex-direction: column; gap: 14px">
<strong role="status" style="font-size: 17px">{{ vStatus }}</strong>
<sc-if value="{{ vHasMsg }}" hint-placeholder-val="{{ false }}">
<span style="font-size: 14px; font-weight: 600; color: #3B4A66">{{ vMsgShow }}</span>
</sc-if>
<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; max-width: 360px; width: 100%; align-self: center">
<sc-for list="{{ vCells }}" as="c" hint-placeholder-count="9">
<button type="button" onClick="{{ c.pick }}" aria-label="{{ c.aria }}" style="aspect-ratio: 1 / 1; min-height: 72px; border-radius: 10px; border: 2px solid #0B1F3A; background: {{ c.bg }}; color: {{ c.fg }}; font-size: 44px; font-weight: 900">{{ c.label }}</button>
</sc-for>
</div>
<sc-if value="{{ vAsk }}" hint-placeholder-val="{{ false }}">
<div style="background: #0B1F3A; color: #FFFFFF; border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 12px">
<strong style="font-size: 22px; color: #F2B705">{{ vQText }}</strong>
<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px">
<sc-for list="{{ vOpts }}" as="o" hint-placeholder-count="4">
<button type="button" onClick="{{ o.pick }}" style="min-height: 56px; border: none; border-radius: 8px; background: #FFFFFF; color: #0B1F3A; font-size: 20px; font-weight: 800">{{ o.label }}</button>
</sc-for>
</div>
<button type="button" onClick="{{ vCancel }}" style="min-height: 44px; border: 2px solid #FFFFFF; border-radius: 8px; background: transparent; color: #FFFFFF; font-size: 14px; font-weight: 700">Escolher outra casa</button>
</div>
</sc-if>
<sc-if value="{{ vOverOn }}" hint-placeholder-val="{{ false }}">
<div style="display: flex; flex-direction: column; gap: 10px">
<sc-if value="{{ vHasXp }}" hint-placeholder-val="{{ false }}">
<span style="font-size: 14px; font-weight: 700; color: #176B3A">{{ vXpMsg }}</span>
</sc-if>
<button type="button" onClick="{{ vAgain }}" style="min-height: 52px; border: none; border-radius: 10px; background: #F2B705; color: #0B1F3A; font-size: 16px; font-weight: 800">Jogar de novo</button>
<button type="button" onClick="{{ vShare }}" style="min-height: 48px; border: 2px solid #0B1F3A; border-radius: 10px; background: #FFFFFF; color: #0B1F3A; font-size: 15px; font-weight: 800">Compartilhar meu placar</button>
</div>
</sc-if>
<button type="button" onClick="{{ vChange }}" style="min-height: 44px; border: 2px solid #0B1F3A; border-radius: 8px; background: #FFFFFF; color: #0B1F3A; font-size: 14px; font-weight: 700">Trocar opções</button>
</div>
</sc-if>
<button type="button" onClick="{{ vResetScore }}" style="align-self: flex-start; min-height: 40px; border: none; background: transparent; color: #3B4A66; font-size: 13px; font-weight: 700; text-decoration: underline">Zerar placar</button>
</main>
</sc-if>

<sc-if value="{{ isOther }}" hint-placeholder-val="{{ false }}">""")
open(p,'w',encoding='utf-8').write(s)
b=open('build.py',encoding='utf-8').read()
b=b.replace("'jogo', 'cursos'","'jogo', 'velha', 'cursos'"); open('build.py','w',encoding='utf-8').write(b)
