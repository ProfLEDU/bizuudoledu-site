const fs=require('fs');const s=fs.readFileSync('project/Main.dc.html','utf8');
const code=s.split(/<script type="text\/x-dc"[^>]*>/)[1].split('</script>')[0];
for(const fake of ['2026-11-30','2026-12-07','2027-01-26','2027-03-01']){
const R=Date;global.Date=class extends R{constructor(...a){if(a.length)super(...a);else super(fake+'T12:00:00')}static UTC(...a){return R.UTC(...a)}};
class DCLogic{setState(p){Object.assign(this.state,p)}}
const C=eval('(function(DCLogic){'+code+';return Component})')(DCLogic);const c=new C();c.state.tab='agenda';
let v=c.renderVals();console.log(fake,v.nextBig,'|',v.nextTitle,'|',v.events.length,v.homeEvents.map(h=>h.status).join(', '));
for(const f of v.filters){f.pick();let w=c.renderVals();process.stdout.write(f.label+':'+w.events.length+' ');w.events[0]&&(w.events[0].toggle(),c.renderVals())}
v=c.renderVals();v.togglePast();v.mils.forEach(m=>m.pick());v=c.renderVals();v.tipsList[0].pick();c.renderVals();
for(const t of ['inicio','sim','bizus','jogo','cursos']){c.state.tab=t;c.renderVals()}console.log();
// template holes
const names=[...s.split('<x-dc>')[1].split('</x-dc>')[0].matchAll(/\{\{ (\w+) \}\}/g)].map(m=>m[1]);
c.state.tab='agenda';const o=c.renderVals();const miss=[...new Set(names)].filter(n=>!(n in o)&&!['true','false'].includes(n));console.log('faltando',miss);
global.Date=R}
