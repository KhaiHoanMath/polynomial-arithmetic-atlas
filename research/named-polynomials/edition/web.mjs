import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const scriptBase=path.dirname(fileURLToPath(import.meta.url));
const base=process.env.POLYNOMIAL_ATLAS_BUILD_DIR??scriptBase;
const root=path.dirname(base);
const require=createRequire(import.meta.url);
const katex=require(require.resolve('katex',{paths:[scriptBase,process.env.POLYNOMIAL_ATLAS_NODE_MODULES || '',process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES || '',path.join(scriptBase,'..','atlas')]}));
const read=f=>fs.readFileSync(path.join(base,f),'utf8');
const entries=JSON.parse(read('named-polynomial-data.json'));
const {chapters,extra}=JSON.parse(read('typeset/web-parts.json'));
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dec=s=>s.replace(/&(#(?:x[\da-f]+|\d+)|lt|gt|amp|quot|apos|nbsp);/gi,(a,c)=> c[0]==='#'?String.fromCodePoint(c[1]==='x'?parseInt(c.slice(2),16):Number(c.slice(1))):({lt:'<',gt:'>',amp:'&',quot:'"',apos:"'",nbsp:' '}[c]??a));
const macros=Object.fromEntries('Gal disc PGL PSL GL SL ord Tr lcm Res Aut Spl Spec rad sign sgn Frob GalQ ker Sym Disc supp ind'.split(' ').map(s=>['\\'+s,'\\operatorname{'+s+'}']));
Object.assign(macros,{'\\Q':'\\mathbb{Q}','\\Z':'\\mathbb{Z}','\\C':'\\mathbb{C}','\\F':'\\mathbb{F}','\\A':'\\mathbb{A}','\\R':'\\mathbb{R}'});
const errors=new Map(),cache=new Map();
const unicodeBlack={A:'𝔸',B:'𝔹',C:'ℂ',D:'𝔻',E:'𝔼',F:'𝔽',G:'𝔾',H:'ℍ',I:'𝕀',J:'𝕁',K:'𝕂',L:'𝕃',M:'𝕄',N:'ℕ',O:'𝕆',P:'ℙ',Q:'ℚ',R:'ℝ',S:'𝕊',T:'𝕋',U:'𝕌',V:'𝕍',W:'𝕎',X:'𝕏',Y:'𝕐',Z:'ℤ'};
function math(raw,display=false){
  const key=(display?'D':'I')+raw;
  if(cache.has(key))return cache.get(key);
  let v;
  try{
    v=katex.renderToString(raw,{macros:{...macros},displayMode:display,output:'mathml',strict:'ignore',throwOnError:true,trust:false})
      .replace(/<mi mathvariant="double-struck">([A-Z])<\/mi>/g,(_,s)=>'<mi mathvariant="normal">'+unicodeBlack[s]+'</mi>');
  }catch(e){
    errors.set(raw,String(e.message));v='<code class="unrendered">'+esc(raw)+'</code>';
  }
  if(display)v='<span class="display-math">'+v+'</span>';
  cache.set(key,v);return v;
}
function inline(s=''){
  let out='',last=0;
  for(const m of s.matchAll(/\$\$([\s\S]*?)\$\$|\$([^$]+?)\$|\\\(([\s\S]*?)\\\)/g)){
    out+=esc(s.slice(last,m.index))+math(m[1]??m[2]??m[3],Boolean(m[1]));last=m.index+m[0].length;
  }
  return out+esc(s.slice(last));
}
function fragment(s){
  return s.replace(/<span class="math (inline|display)">([\s\S]*?)<\/span>/g,(_,type,body)=>math(dec(body).slice(2,-2),type==='display'));
}
const navigation=JSON.parse(read('typeset/proof-navigation.json'));
const refs=new Map(JSON.parse(read('typeset/source-directory.json')).map(s=>[s.url,{...s,n:s.number}]));
const options=(list,first)=>'<option value="">'+first+'</option>'+[...new Set(list)].sort().map(x=>'<option>'+esc(x)+'</option>').join('');
const topics=entries.map(r=>r.topic);
function status(s){return '<span class="status '+esc(s.toLowerCase().replaceAll(' ','-'))+'">'+esc(s)+'</span>';}
function entry(r){
 const sourceList=r.sources.map(s=>{const n=refs.get(s.url).n; const loc=s.locator && !s.label.includes(s.locator)?' · '+s.locator:'';return '<li><a href="'+esc(s.url)+'">'+inline(s.label)+'</a>'+inline(loc)+' <a href="#source-'+n+'" aria-label="Bibliography entry '+n+'">['+n+']</a></li>';}).join('');
 const rowCitations='<details class="source-list"><summary>References ('+r.sources.length+')</summary><ul>'+sourceList+'</ul></details>';
 const proofLinks=(navigation[r.id]??[]).map(q=>'<a href="#'+esc(q.anchor)+'">'+inline(q.title)+'</a>').join(' · ');
 const search=[r.name,r.field,r.topic,...(Array.isArray(r.aliases)?r.aliases:[r.aliases]),r.object,r.irr,r.group,r.note,r.reviewStatus,r.reviewNote].join(' ');
 return '<article class="entry" id="item-'+esc(r.id)+'" data-search="'+esc(search)+'" data-topic="'+esc(r.topic)+'" data-outcome="'+esc(r.outcome)+'" data-ir="'+r.irStatus+'" data-gal="'+r.gStatus+'" data-review="'+esc(r.reviewStatus||'Carried forward')+'"><div><h3><a href="#item-'+esc(r.id)+'">'+inline(r.name)+'</a></h3><div class="scope">'+esc(r.topic)+'</div><div class="object">'+inline(r.object)+'</div><div class="field"><b>Field</b> '+inline(r.field)+'</div></div><div class="cell"><span class="small-label">Irreducibility</span>'+status(r.irStatus)+'<p>'+inline(r.irr)+'</p></div><div class="cell"><span class="small-label">Galois group</span>'+status(r.gStatus)+'<p>'+inline(r.group)+'</p></div><div class="row-foot">'+(r.note?'<p class="note">'+inline(r.note)+'</p>':'')+rowCitations+((r.reviewStatus&&r.reviewStatus!=='Carried forward')?'<span class="review-coverage"><b>This revision:</b> '+esc(r.reviewStatus)+'. '+inline(r.reviewNote||'')+'</span>':'')+(proofLinks?'<span class="proof-locator"><b>Proof notes</b> '+proofLinks+'</span>':'')+(r.article?'<a href="'+esc(r.article)+'">Atlas article ↗</a>':'')+'</div></article>';
}
const vendor=fs.existsSync(path.join(scriptBase,'fonts'))?path.join(scriptBase,'fonts'):path.join(scriptBase,'..','atlas','dist','assets','vendor');
const font=(family,file,weight)=>"@font-face{font-family:'"+family+"';font-style:normal;font-weight:"+weight+";font-display:swap;src:url(data:font/woff2;base64,"+fs.readFileSync(path.join(vendor,file)).toString('base64')+") format('woff2')}";
const fonts=font('Instrument Serif','instrument-serif-latin-400-normal.woff2',400)+[400,500,600,700].map(w=>font('DM Sans','dm-sans-latin-'+w+'-normal.woff2',w)).join('');
const rows=entries.map(entry).join('\n');
function chapterContents(c) {
  const sections=Object.values(c.sections||{}).filter(s=>s.kind!=='passage');
  if(sections.length<3)return '';
  return '<details class="proof-contents"><summary>Chapter contents</summary><ul>'+sections.map(s=>'<li><a href="#'+esc(s.anchor)+'">'+inline(s.title)+'</a></li>').join('')+'</ul></details>';
}
const chapterHTML=Object.entries(chapters).map(([id,c])=>'<details class="chapter" id="proof-'+esc(id)+'"><summary>'+esc(c.title)+'</summary><div class="chapter-body">'+chapterContents(c)+'<noscript class="chapter-markup">'+fragment(c.body)+'</noscript></div></details>').join('\n');
const biblio=[...refs.values()].map(s=>'<li id="source-'+s.n+'"><a href="'+esc(s.url)+'">'+inline(s.label)+'</a>'+(s.provenance?' <small>· '+esc(s.provenance)+'</small>':'')+'</li>').join('\n');
const alphabet = [...new Set(entries.map(r=>r.name[0].toUpperCase()))].sort();
const directory = '<details class="directory"><summary>Complete alphabetical directory ('+entries.length+' entries)</summary>'+alphabet.map(letter=>'<h3>'+esc(letter)+'</h3><p>'+entries.filter(r=>r.name[0].toUpperCase()===letter).map(r=>'<a href="#item-'+esc(r.id)+'">'+inline(r.name)+'</a>').join(' · ')+'</p>').join('')+'</details>';
const content='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="Khai-Hoan Nguyen-Dang"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="A source-linked index of irreducibility results and Galois groups for named polynomial families."><title>Named polynomial families · Polynomial Arithmetic Atlas</title><style>'+fonts+read('atlas-index.css')+'</style><noscript><style>.tools,.result-line{display:none}</style></noscript></head><body><header><div class="inner"><strong>Polynomial Arithmetic Atlas</strong><nav aria-label="Page sections"><a href="#index">Family index</a><a href="#proofs">Proof notes</a><a href="#sources">Sources</a></nav></div></header><main><section class="hero"><p class="edition">Public research edition · 6 December 2026 · Khai-Hoan Nguyen-Dang</p><h1>Named polynomial families</h1><p class="dek">Which polynomials are irreducible, and how does Galois act on their roots?</p><p class="metrics">'+entries.length+' entries &nbsp; · &nbsp; '+new Set(topics).size+' subject areas &nbsp; · &nbsp; '+refs.size+' source links</p><details class="reader"><summary>Scope, status and notation</summary>'+fragment(extra.intro)+fragment(extra['status-summary'])+'</details>'+directory+'</section><section id="index" aria-label="Family index"><div class="tools"><label>Find a family<input type="search" id="search" placeholder="Name, theorem or parameter" autocomplete="off"></label><label>Subject<select id="topic">'+options(topics,'All subjects')+'</select></label><label>Factorization<select id="outcome">'+options(entries.map(r=>r.outcome),'All outcomes')+'</select></label><label>Irreducibility status<select id="irr">'+options(entries.map(r=>r.irStatus),'All statuses')+'</select></label><label>Group status<select id="gal">'+options(entries.map(r=>r.gStatus),'All statuses')+'</select></label><label>Review coverage<select id="review">'+options(entries.map(r=>r.reviewStatus||'Carried forward'),'All entries')+'</select></label><button type="button" id="show-filters" aria-expanded="false">Filters</button><button type="button" id="reset">Reset</button></div><p class="result-line" id="count" aria-live="polite">'+entries.length+' entries</p><div class="rows"><div aria-hidden="true" class="table-head"><span>Family and field</span><span>Irreducibility</span><span>Galois group</span></div>'+rows+'<p id="empty" class="empty" hidden>No entries match these filters.</p></div></section><section class="appendix" id="proofs"><h2>Proof notes</h2><details class="chapter" id="manuscripts"><summary>The ten manuscripts consulted</summary><div class="chapter-body">'+fragment(extra.attachments)+'</div></details>'+chapterHTML+'</section><section class="appendix" id="sources"><h2>Sources</h2><ol class="bibliography">'+biblio+'</ol></section></main><footer><div class="inner"><span>Polynomial Arithmetic Atlas · Khai-Hoan Nguyen-Dang</span><a href="#index">Back to family index ↑</a></div></footer><script>'+read('atlas-index.js')+'</script></body></html>';
fs.writeFileSync(path.join(root,'named-polynomial-index.html'),content);
fs.writeFileSync(path.join(base,'typeset','web-math-errors.json'),JSON.stringify([...errors],null,2));
const stats={entries:entries.length,sources:refs.size,chapters:Object.keys(chapters).length,distinct_math_expressions:cache.size,math_errors:errors.size,bytes:Buffer.byteLength(content)};
fs.writeFileSync(path.join(base,'typeset','web-stats.json'),JSON.stringify(stats,null,2));
console.log(stats);
