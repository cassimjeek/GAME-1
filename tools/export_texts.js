/* Lists every Portuguese text the game can speak, most useful first.  Run:  node tools/export_texts.js
   Writes tools/texts.json  (an array of strings).  The same key (lower-case, trimmed) is what the app looks up. */
const fs=require('fs'),vm=require('vm');
const ctx={console,Math,Object,Date,JSON,localStorage:{getItem(){return null},setItem(){},removeItem(){}}};vm.createContext(ctx);
vm.runInContext(fs.readFileSync('src/data.js','utf8')+';'+fs.readFileSync('src/learn.js','utf8')+';this.L=Learn;this.D=PGDATA;',ctx);
const L=ctx.L,D=ctx.D;
const key=t=>String(t).toLowerCase().replace(/\s+/g,' ').trim();
const seen=new Map();           // key -> original text
const add=(t,w)=>{if(!t||typeof t!=='string')return;const k=key(t);if(k.length<1||k.length>400)return;if(!seen.has(k))seen.set(k,{t:t.trim(),w});};
const items=D.items.slice().sort((a,b)=>(a.level||0)-(b.level||0));
items.forEach(x=>{if(x.pos!=='sent'&&x.pos!=='pattern')add(x.pt,0);});
items.forEach(x=>{add(x.phrase,1);add(x.sent,1);if(x.pos==='sent')add(x.pt,1);if(typeof x.ex==='string')add(x.ex,2);});
/* what the narrator actually says during play: run the real engine for a while and collect every Portuguese piece */
for(const seed of [1,2,3,4,5]){
  const p=L.newProfile(0);let s=seed*7919;const rng=()=>{s=(s*1664525+1013904223)%4294967296;return s/4294967296};
  for(let i=0;i<3500;i++){
    if(L.shouldIntroduce(p)){const t=L.takeIntro(p,rng);if(t&&t.say)t.say.forEach(g=>g.pt&&add(g.pt,1));}
    const ch=L.nextChallenge(p,{rng,nopt:3,layoutShape:'LRC',speech:true});if(!ch)continue;
    [].concat(ch.prompt&&ch.prompt.say||[],ch.prompt&&ch.prompt.replay||[]).forEach(g=>g.pt&&add(g.pt,1));
    ch.options.forEach(o=>{if(o.lang==='pt')add(o.text,1);});
    if(ch.explain)add(ch.explain,3);
    L.answer(p,ch,ch.options.findIndex(o=>o.correct),2);
  }
}
['Muito bem!','Excelente!','Perfeito!','Isso mesmo!','Boa!','Fantástico!','Certo!','Espetacular!','É isso!','Que bom!','Maravilhoso!','Arrasou!','Ai! Cuidado!','Não! Errado!','Oh não! Agarra-te!','Errado!','Ui! Quase!','Ai ai ai!','Hmm, não é bem isso!','Depressa!','Cuidado!','Corre!','Salta!'].forEach(t=>add(t,0));
(D.stories||[]).forEach(st=>add(st.text,4));
const out=[...seen.values()].filter(o=>o.w<3).sort((a,b)=>a.w-b.w).map(o=>o.t);
fs.writeFileSync('tools/texts.json',JSON.stringify(out,null,0));
const chars=out.reduce((n,t)=>n+t.length,0);
console.log('texts',out.length,'characters',chars,'(readings and explanations skipped)');
