// node tools/make_single_meta.js -> www/reading/data/single-meta.js  (window.SINGLE_META={n:{p,types}})
const fs=require('fs'),path=require('path'),root=path.join(__dirname,'..');
const LBL={true_false_not_given:'True/False/Not Given',yes_no_not_given:'Yes/No/Not Given',multiple_choice:'Multiple Choice',choose_two:'Choose TWO',choose_three:'Choose THREE',choose_four:'Choose FOUR',matching_information:'Matching Information',matching_features:'Matching Features',matching_headings:'List of Headings',matching_sentence_endings:'Matching Sentence Endings',summary_completion:'Summary Completion',note_completion:'Note Completion',flow_chart_completion:'Flow-chart Completion',table_completion:'Table Completion',short_answer:'Short Answer',diagram_label_completion:'Diagram Labelling',sentence_completion:'Sentence Completion',completion:'Summary Completion',mcq:'Multiple Choice',tfng:'True/False/Not Given',yesno:'Yes/No/Not Given',matching_options:'Matching Features'};
const single=fs.readFileSync(path.join(root,'www/reading/data/single.js'),'utf8');
const ns=[...single.matchAll(/\{ n: (\d+),/g)].map(m=>+m[1]);
const out={},unk=new Set();
for(const n of ns){
 const f=path.join(root,'www/reading/test-'+String(n).padStart(2,'0')+'.html');
 if(!fs.existsSync(f)){console.error('missing',n);continue}
 const s=fs.readFileSync(f,'utf8');
 const i=s.search(/const TESTS = \[\s*\{/),j=s.indexOf('let current',i);
 let T;try{T=eval('('+s.slice(i+'const TESTS = '.length,j).trim().replace(/;$/,'')+')')[0]}catch(e){console.error('parse fail',n,e.message);continue}
 const qs=T.questions||[],min=Math.min(...qs.map(q=>q.number));
 const p=min>=27?3:min>=14?2:1;
 const set=new Set();
 const add=(t,ins)=>{let l=LBL[t];if(!l){unk.add(t);return}
   if(t==='multiple_choice'&&/choose two|choose three|choose four/i.test(ins||''))l=/two/i.test(ins)?'Choose TWO':'Multiple Choice';set.add(l)};
 for(const g of (T.groups||[]))add(g.questionType,g.instruction);
 if(!set.size)for(const q of qs){add(({tfng:'true_false_not_given',ynng:'yes_no_not_given',mcq:'multiple_choice'})[q.type]||q.type,'')}
 out[n]={p,types:[...set]};
}
fs.writeFileSync(path.join(root,'www/reading/data/single-meta.js'),'window.SINGLE_META='+JSON.stringify(out)+';\n');
console.log(Object.keys(out).length,'tests; unknown types:',[...unk]);
const empty=Object.entries(out).filter(([k,v])=>!v.types.length).map(x=>x[0]);console.log('empty types:',empty.join(','));
const c={1:0,2:0,3:0};Object.values(out).forEach(v=>c[v.p]++);console.log(c);
