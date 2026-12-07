// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// The named-family catalogue and its authored, source-linked proof companion.
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import katex from 'katex';

const owner='Khai-Hoan Nguyen-Dang';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dec=s=>s.replace(/&(#(?:x[\da-f]+|\d+)|lt|gt|amp|quot|apos|nbsp);/gi,(a,c)=>c[0]==='#'?String.fromCodePoint(c[1]==='x'?parseInt(c.slice(2),16):Number(c.slice(1))):({lt:'<',gt:'>',amp:'&',quot:'"',apos:"'",nbsp:' '}[c]??a));
const macros=Object.fromEntries('Gal disc PGL PSL GL SL ord Tr lcm Res Aut Spl Spec rad sign sgn Frob GalQ ker Sym Disc supp ind'.split(' ').map(s=>['\\'+s,'\\operatorname{'+s+'}']));
Object.assign(macros,{'\\Q':'\\mathbb{Q}','\\Z':'\\mathbb{Z}','\\C':'\\mathbb{C}','\\F':'\\mathbb{F}','\\A':'\\mathbb{A}','\\R':'\\mathbb{R}'});
const cache=new Map();
function math(raw,display=false){
  const key=(display?'D':'I')+raw;
  if(!cache.has(key))cache.set(key,katex.renderToString(raw,{macros:{...macros},displayMode:display,throwOnError:true,strict:'ignore',trust:false}));
  return cache.get(key);
}
const withoutPriorityNotices=s=>String(s??'')
  .replace(/No (?:claim of (?:historical )?priority is made|priority is asserted|historical-priority claim is made(?: for these statements)?|new-priority claim is made|priority claim(?: is made)?)\.\s*/gi,'')
  .replace(/;\s*no priority claim(?: is made)?/gi,'')
  .replace(/priority search/gi,'literature search')
  .replace(/Its priority has not been established\.\s*/g,'')
  .replace(/Historical priority for these additions is not certified\.\s*/g,'')
  .replace(/A historical priority claim(?: for the group determinations)? has not been established\.\s*/g,'')
  .replace(/No earlier proof of these exact (?:scoped assertions|additions) was located in the cited review as of 6 December 2026; historical priority is not certified\.\s*/g,'')
  .replace(/, but their historical priority is not certified/g,'')
  .replace(/ and makes no priority claim/g,'')
  .replace(/; a historical priority claim has not been established/g,'')
  .replace(/; no novelty priority is claimed/g,'')
  .replace(/, so no priority is claimed/g,'')
  .replace(/proofs do not claim priority; a 2026 research project also reports them/g,'proofs are included here; a 2026 research project also reports them')
  .replace(/Where historical priority has not been established, this is stated explicitly\.\s*/g,'')
  .replace(/;\s*no priority claim(?: is made)?/gi,'')
  .replace(/priority search/gi,'literature search')
  .replace(/Its priority record states the earlier work actually compared\.\s*/g,'')
  .replace(/A targeted literature search cannot establish that no earlier proof exists, so these records do not make an unconditional historical-priority claim\.\s*/g,'')
  .replace(/, with priority left unresolved pending a full comparison with the older papers/g,'')
  .replace(/Historical priority is stated only to the extent supported by the recorded comparisons\.\s*/g,'')
  .replace(/Priority comparisons/g,'Source comparisons')
  .replace(/priority description of the integer Brioschi theorem/g,'attribution of the integer Brioschi theorem');

function inline(s=''){
  s=withoutPriorityNotices(s);
  let out='',last=0;
  for(const m of s.matchAll(/\$\$([\s\S]*?)\$\$|\$([^$]+?)\$|\\\(([\s\S]*?)\\\)/g)){
    out+=esc(s.slice(last,m.index))+math(m[1]??m[2]??m[3],Boolean(m[1]));last=m.index+m[0].length;
  }
  return out+esc(s.slice(last));
}
const fragment=s=>withoutPriorityNotices(s).replace(/<span class="math (inline|display)">([\s\S]*?)<\/span>/g,(_,type,body)=>math(dec(body).slice(2,-2),type==='display'));
const plain=s=>String(s??'').replace(/\\[a-zA-Z]+/g,' ').replace(/[${}\\]/g,' ');
const slug=s=>String(s).toLowerCase().replace(/[^a-z0-9]+/g,'-');
const badge=s=>`<span class="named-status status-${slug(s)}">${esc(s)}</span>`;
const options=(list,first)=>`<option value="">${esc(first)}</option>`+[...new Set(list)].sort().map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');
const noteScope='<p class="named-scope">Results from the literature retain their original attribution. A proof supplied in these notes is an authored argument, not a statement of journal acceptance. New results, proposed results, independent proofs and finite certificates are identified separately.</p>';

export async function loadNamedPolynomials({root,layout,banner}){
  const base=new URL('research/named-polynomials/',root);
  const read=async name=>JSON.parse(await readFile(new URL(name,base),'utf8'));
  const [rows,navigation,sources,rendered,provenance,release]=await Promise.all([
    read('catalogue/families.json'),read('catalogue/proof-navigation.json'),read('catalogue/sources.json'),
    read('catalogue/rendered-notes.json'),read('catalogue/contributions.json'),read('catalogue/public-release.json')]);
  const {chapters,extra}=rendered;
  const byURL=new Map(sources.map(s=>[s.url,s]));
  const byId=new Map(rows.map(r=>[r.id,r]));
  if(byId.size!==rows.length)throw Error('Duplicate named-family IDs');
  for(const [key,c]of Object.entries(chapters)){
    const bytes=await readFile(new URL('proofs/'+c.file,base));
    if(createHash('sha256').update(bytes).digest('hex')!==c.sha256)throw Error('Stale rendered proof: '+key+'; run scripts/prepare-named-polynomials.py');
  }
  for(const [name,c]of Object.entries(extra)){
    const bytes=await readFile(new URL('proofs/'+name+'.md',base));
    if(createHash('sha256').update(bytes).digest('hex')!==c.sha256)throw Error('Stale rendered introduction: '+name);
  }
  const records=provenance.entries??provenance;
  const proofAnchors=new Set(Object.entries(chapters).flatMap(([key,c])=>[
    `proof-${key}`,...[...c.body.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1])
  ]));
  for(const r of rows){
    if(!records[r.id])throw Error('Missing contribution/source classification: '+r.id);
    if(!navigation[r.id]?.length)throw Error('Missing proof navigation: '+r.id);
    for(const q of navigation[r.id]){
      if(!chapters[q.chapter])throw Error('Unknown proof chapter: '+q.chapter);
      if(!proofAnchors.has(q.anchor))throw Error('Missing proof anchor: '+q.anchor);
    }
    for(const anchor of records[r.id].proofIds??[])if(!proofAnchors.has(anchor))throw Error('Missing contribution proof anchor: '+anchor);
    for(const s of r.sources)if(!byURL.has(s.url))throw Error('Unindexed source: '+s.url);
  }
  // Keep proof categories separate from historical-priority metadata.
  const types=p=>(Array.isArray(p.contributionType)?p.contributionType:[p.contributionType??'Literature']).filter(type=>type!=='Priority unresolved');
  const proofLinks=(id,prefix='named-polynomials/')=>navigation[id].map(q=>`<a href="${prefix}notes/${esc(q.chapter)}.html#${esc(q.anchor)}">${inline(q.title)}</a>`).join(' · ');
  const controls=`<form class="named-filters" id="named-filters" role="search" aria-label="Filter polynomial families">
    <label class="named-search">Find a family<input id="named-search" type="search" name="q" placeholder="Name, alias, field or theorem" autocomplete="off"></label>
    <label>Irreducibility status<select name="irr">${options(rows.map(r=>r.irStatus),'All statuses')}</select></label>
    <label>Galois-group status<select name="gal">${options(rows.map(r=>r.gStatus),'All statuses')}</select></label>
    <details class="named-more-filters"><summary>More filters</summary><div class="named-extra-filters">
    <label>Subject<select name="topic">${options(rows.map(r=>r.topic),'All subjects')}</select></label>
    <label>Factorization outcome<select name="outcome">${options(rows.map(r=>r.outcome),'All outcomes')}</select></label>
    <label>Source or contribution<select name="contribution">${options(rows.flatMap(r=>types(records[r.id])),'All contributions')}</select></label>
    <label>Review coverage<select name="review">${options(rows.map(r=>r.reviewStatus??'Carried forward'),'All review records')}</select></label>
    </div></details><button type="reset" class="reset-button">Reset</button>
    <p id="named-count" role="status" aria-live="polite">${rows.length} scoped entries</p>
  </form>`;
  function attribution(p){
    const hasText=p.contribution||p.sourceLocators?.length;
    return `<div class="named-attribution">${types(p).map(badge).join(' ')}${p.author?`<span class="named-author">${esc(p.author)}</span>`:''}${hasText?`<details><summary>Contribution and attribution</summary>${p.contribution?`<p>${inline(p.contribution)}</p>`:''}${p.sourceLocators?.length?`<ul>${p.sourceLocators.map(s=>`<li><a href="${esc(s.url)}">${inline(s.label??s.title??s.url)}</a>${s.locator?' · '+inline(s.locator):''}</li>`).join('')}</ul>`:''}</details>`:''}</div>`;
  }
  function row(r){
    const p=records[r.id];
    const search=withoutPriorityNotices([r.name,...(r.aliases??[]),r.field,r.object,r.irr,r.group,r.note,r.topic,p.author,p.contribution,...types(p),r.sources.map(s=>s.label).join(' ')].join(' '));
    return `<article class="named-entry" id="item-${esc(r.id)}" data-named-entry data-search="${esc(plain(search))}" data-topic="${esc(r.topic)}" data-outcome="${esc(r.outcome)}" data-irr="${esc(r.irStatus)}" data-gal="${esc(r.gStatus)}" data-review="${esc(r.reviewStatus??'Carried forward')}" data-contribution="${esc(JSON.stringify(types(p)))}">
      <div class="named-definition"><p class="named-topic">${esc(r.topic)}</p><h2><a href="#item-${esc(r.id)}">${inline(r.name)}</a></h2><p>${inline(r.object)}</p><p class="named-field"><strong>Base field</strong> ${inline(r.field)}</p>${r.aliases?.length?`<p class="named-aliases">Also indexed as ${r.aliases.map(inline).join(', ')}</p>`:''}</div>
      <div class="named-result"><h3>Irreducibility / factorization</h3>${badge(r.irStatus)}<p>${inline(r.irr)}</p></div>
      <div class="named-result"><h3>Galois group</h3>${badge(r.gStatus)}<p>${inline(r.group)}</p></div>
      <div class="named-entry-footer">${r.note?`<p class="named-note">${inline(r.note)}</p>`:''}${attribution(p)}<p class="named-proof-links"><strong>Proof notes:</strong> ${proofLinks(r.id)}</p>
      <details class="named-references"><summary>References and review scope</summary><ul>${r.sources.map(s=>`<li><a href="${esc(s.url)}">${inline(s.label)}</a>${s.locator?' · '+inline(s.locator):''} <a href="named-polynomials/sources.html#source-${byURL.get(s.url).number}" aria-label="Source ${byURL.get(s.url).number}">[${byURL.get(s.url).number}]</a></li>`).join('')}</ul><p><strong>Review record:</strong> ${esc(r.reviewStatus??'Carried forward')}. ${inline(r.reviewNote??'The previous statement is retained; this publication does not claim a fresh independent verification of every cited proof.')}</p>${r.article?`<p><a href="${esc(r.article)}">Related atlas article</a></p>`:''}</details></div></article>`;
  }
  const statuses=['Proved','Claimed','Partial','Open','Not determined'];
  const statusTable=`<div class="named-table-wrap"><table><caption>Determinations in the stated scope</caption><thead><tr><th>Status</th><th>Irreducibility / factorization</th><th>Galois group</th></tr></thead><tbody>${statuses.map(s=>`<tr><th scope="row">${esc(s)}</th><td>${rows.filter(r=>r.irStatus===s).length}</td><td>${rows.filter(r=>r.gStatus===s).length}</td></tr>`).join('')}<tr><th scope="row">Total</th><td>${rows.length}</td><td>${rows.length}</td></tr></tbody></table></div>`;
  const sectionNav=(prefix='named-polynomials/')=>`<nav class="named-section-nav" aria-label="Named-polynomial section"><a href="${prefix==='named-polynomials/'?'named-polynomials.html':'../named-polynomials.html'}">Catalogue</a><a href="${prefix}contributions.html">Contributions</a><a href="${prefix}proofs.html">Proof notes</a><a href="${prefix}sources.html">Sources</a><a href="${prefix}review.html">Review record</a></nav>`;
  function cataloguePage(){
    return layout({title:'Polynomial Families',description:`${rows.length} scoped entries on irreducibility, factorization and Galois groups, with precise fields, sources and proof notes by ${owner}.`,active:'named',content:banner('Polynomial Families','Irreducibility, factorization and Galois groups.',`${rows.length} scoped entries · ${Object.keys(chapters).length} proof chapters`)+`<div class="container named-page"><details class="named-reader"><summary>Scope, status and notation</summary><div class="named-prose">${fragment(extra['reading-the-index'].body)}${statusTable}</div></details>${controls}<div class="named-entries">${rows.map(row).join('\n')}</div><p class="named-empty" id="named-empty" hidden>No entries match these filters.</p><noscript><p>All entries are displayed. Use your browser’s find command to search this page.</p></noscript></div>`});
  }
  const chapterList=Object.entries(chapters).map(([key,c],i)=>`<li><span>${String(i+1).padStart(2,'0')}</span><a href="notes/${esc(key)}.html">${inline(c.title)}</a></li>`).join('');
  function proofsPage(){
    return layout({title:'Proof notes',description:`Proofs, computations and literature attributions by ${owner}, organized in ${Object.keys(chapters).length} chapters.`,base:'../',active:'named',content:banner('Proof notes','Arguments, hypotheses and exact source references.',`${Object.keys(chapters).length} chapters`)+`<div class="container named-page">${sectionNav('')}${noteScope}<ol class="named-chapter-directory">${chapterList}</ol></div>`});
  }
  function contributionPage(){
    const selection=provenance.highlights??[];
    for(const h of selection)for(const id of h.entryIds??[])if(!byId.has(id))throw Error('Unknown highlighted contribution: '+id);
    const directory=`<nav class="named-contribution-directory" aria-label="Contribution directory"><ul>${selection.map(h=>`<li><a href="#${esc(h.id)}">${inline(h.title)}</a></li>`).join('')}</ul></nav>`;
    return layout({title:'Contributions by Khai-Hoan Nguyen-Dang',description:'Exact scopes, proof status and source dependencies for the contributions in the named-polynomial notes.',base:'../',active:'named',content:banner('Contributions in these notes','Theorems, proposed proofs, independent arguments and exact certificates.')+`<div class="container named-page named-prose">${sectionNav('')}${extra.contributions?fragment(extra.contributions.body):noteScope}${directory}${selection.map(h=>{
      const ids=h.entryIds??[];return `<section class="named-contribution" id="${esc(h.id)}"><h2>${inline(h.title)}</h2>${h.type?badge(h.type.replace(/;\s*priority unresolved\.?/i,'')):''}<p class="named-author">${owner}</p><p>${inline(h.statement??'')}</p>${h.status?`<p><strong>Proof status:</strong> ${inline(h.status)}</p>`:''}${h.sources?.length?`<ul>${h.sources.map(s=>`<li><a href="${esc(s.url)}">${inline(s.label??s.url)}</a>${s.locator?' · '+inline(s.locator):''}</li>`).join('')}</ul>`:''}${ids.map(id=>`<p><a href="../named-polynomials.html#item-${esc(id)}">${inline(byId.get(id)?.name??id)}</a> · ${proofLinks(id,'')}</p>`).join('')}</section>`;}).join('')}</div>`});
  }
  function sourcesPage(){
    return layout({title:'Sources for named polynomials',description:`${sources.length} distinct source URLs with preserved theorem locators in the catalogue and proof notes.`,base:'../',active:'named',content:banner('Sources for named polynomials',`${sources.length} distinct source URLs. Several links may refer to versions of the same work.`)+`<div class="container named-page named-prose">${sectionNav('')}<p>The catalogue and notes provide the relevant theorem, section or page beside each use. A source’s identity or publication status does not by itself verify every mathematical claim attributed to it.</p><ol class="named-source-directory">${sources.map(s=>`<li id="source-${s.number}" value="${s.number}"><a href="${esc(s.url)}">${inline(s.label)}</a>${s.provenance?`<p>${esc(s.provenance)}</p>`:''}<p class="named-source-url">${esc(s.url)}</p></li>`).join('')}</ol></div>`});
  }
  function reviewPage(){
    return layout({title:'Public edition review',description:'Publication scope, mathematical checks, source corrections and remaining uncertainties for the named-polynomial edition.',base:'../',active:'named',content:banner('Public edition review','What was checked, what changed, and what remains unresolved.')+`<div class="container named-page named-prose">${sectionNav('')}${extra['publication-review']?fragment(extra['publication-review'].body):''}${statusTable}</div>`});
  }
  const pages={'named-polynomials.html':cataloguePage,'named-polynomials/contributions.html':contributionPage,'named-polynomials/proofs.html':proofsPage,'named-polynomials/sources.html':sourcesPage,'named-polynomials/review.html':reviewPage};
  const titles={'named-polynomials.html':'Polynomial Families','named-polynomials/contributions.html':'Contributions in the notes','named-polynomials/proofs.html':'Proof notes','named-polynomials/sources.html':'Named-polynomial sources','named-polynomials/review.html':'Public edition review'};
  const chapterKeys=Object.keys(chapters);
  for(const [key,c]of Object.entries(chapters)){
    const file=`named-polynomials/notes/${key}.html`;
    titles[file]=c.title;
    pages[file]=()=>{
      const ix=chapterKeys.indexOf(key),related=rows.filter(r=>navigation[r.id].some(q=>q.chapter===key));
      const headings=Object.values(c.sections??{}).filter(s=>s.kind!=='passage');
      const toc=headings.length?`<details class="named-note-toc"><summary>In this chapter</summary><ul>${headings.map(s=>`<li><a href="#${esc(s.anchor)}">${inline(s.title)}</a></li>`).join('')}</ul></details>`:'';
      return layout({title:c.title,description:`${c.title}: proof notes by ${owner}, with precise hypotheses, source attribution and computations.`,base:'../../',active:'named',content:banner(c.title,'',`Proof notes · Chapter ${ix+1}`)+`<div class="container named-page named-prose named-note-page"><nav class="named-section-nav" aria-label="Proof navigation"><a href="../proofs.html">All chapters</a><a href="../../named-polynomials.html">Family catalogue</a><a href="../contributions.html">Contributions</a><a href="../sources.html">Sources</a></nav>${toc}<div class="named-proof-body" id="proof-${esc(key)}">${fragment(c.body)}</div><section class="named-related"><h2>Entries using this chapter</h2><ul>${related.map(r=>`<li><a href="../../named-polynomials.html#item-${esc(r.id)}">${inline(r.name)}</a></li>`).join('')}</ul></section><nav class="named-note-paging" aria-label="Previous and next chapter">${ix?`<a href="${chapterKeys[ix-1]}.html">← ${inline(chapters[chapterKeys[ix-1]].title)}</a>`:'<span></span>'}${ix+1<chapterKeys.length?`<a href="${chapterKeys[ix+1]}.html">${inline(chapters[chapterKeys[ix+1]].title)} →</a>`:''}</nav></div>`});
    };
  }
  return {pages,titles,rows,release,counts:{entries:rows.length,chapters:Object.keys(chapters).length,sourceURLs:sources.length},proofLinks};
}
