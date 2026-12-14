// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Exercise the generated catalogue with the same script used in the browser.
import assert from 'node:assert/strict';
import {readFile,readdir} from 'node:fs/promises';
import {test} from 'node:test';
import {JSDOM} from 'jsdom';
import {elementRange} from './family-organization.mjs';
import {readCompleteCatalogueRecords,completeRecordLinks} from './test-support/catalogue-records.mjs';

const base=new URL('../',import.meta.url);
const [html,script,highlightSource,completeRecords]=await Promise.all([
 readFile(new URL('dist/named-polynomials.html',base),'utf8'),
 readFile(new URL('dist/assets/named-polynomials.js',base),'utf8'),
 readFile(new URL('content/family-highlights.json',base),'utf8'),
 readCompleteCatalogueRecords(base)
]);
const highlightData=JSON.parse(highlightSource);
const highlights=Array.isArray(highlightData)?highlightData:highlightData.highlights;
const dom=new JSDOM(html,{url:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html?irr=Proved&gal=Open',runScripts:'outside-only',pretendToBeVisual:true});
const w=dom.window,d=w.document;
test.after(()=>dom.window.close());
// Snapshot the pristine document before the browser script applies any filters.
const rows=[...d.querySelectorAll('[data-named-entry]')].map(entry=>({
 id:entry.id.slice(5),irStatus:entry.dataset.irr,gStatus:entry.dataset.gal,
 contributions:JSON.parse(entry.dataset.contribution)
}));
w.HTMLElement.prototype.scrollIntoView=function(){};
w.eval(script);
const form=d.getElementById('named-filters');
const visible=()=>[...d.querySelectorAll('[data-named-entry]')].filter(e=>!e.hidden).map(e=>e.id.slice(5)).sort();
const set=(name,value)=>{form.elements.namedItem(name).value=value;form.dispatchEvent(new w.Event('change',{bubbles:true}));};
const tick=()=>new Promise(resolve=>w.setTimeout(resolve,5));

// Full proofs and references live on family pages. Parse only the individual
// record needed by a mathematical assertion; the interactive DOM stays small.
function fullRecord(id){
 const record=completeRecords.get(id);
 assert.ok(record,id+' has an authoritative complete record');
 const template=d.createElement('template');
 template.innerHTML=record.body;
 const entry=template.content.querySelector('article[data-named-entry]');
 assert.ok(entry,id+' retains its full original article');
 const page=new URL(record.page,new URL('./',w.location.href));
 for(const link of entry.querySelectorAll('a[href]'))link.setAttribute('href',new URL(link.getAttribute('href'),page).href);
 return entry;
}

// textContent contains both the accessibility tree and painted glyphs. Read
// each original TeX annotation once, reconstruct its exact delimiters, and
// require every remaining character (especially < and >) to survive parsing.
function sourceText(cell){
 const copy=cell.cloneNode(true);
 for(const span of copy.querySelectorAll('.katex')){
  assert.equal(span.querySelectorAll('math annotation[encoding="application/x-tex"]').length,1);
  assert.ok(span.querySelector('.katex-html[aria-hidden="true"]'));
  assert.equal(span.querySelector('.katex'),null,'formulas are never rendered twice');
  const tex=span.querySelector('annotation').textContent;
  const display=span.parentElement.classList.contains('katex-display');
  (display?span.parentElement:span).replaceWith(display?`\\[${tex}\\]`:`\\(${tex}\\)`);
 }
 assert.equal(copy.querySelector('*'),null,'no text outside mathematics was parsed as a tag');
 return copy.textContent;
}

test('shared status-filter URLs expose their controls while ordinary family searches stay compact',()=>{
 const advanced=form.querySelector('.named-more-filters');
 for(const name of ['irr','gal'])assert.equal(form.elements.namedItem(name).closest('.named-more-filters'),advanced);
 assert.equal(advanced.open,true,'initial irreducibility and Galois filters from the URL are visible');
 const previous=w.location.href;
 advanced.open=false;
 w.history.replaceState(null,'','named-polynomials.html?q=Hahn&family=hahn');
 w.dispatchEvent(new w.PopStateEvent('popstate'));
 assert.equal(form.elements.namedItem('q').value,'Hahn');
 assert.equal(form.elements.namedItem('family').value,'hahn');
 assert.equal(advanced.open,false,'a family/name search needs no hidden status controls');
 w.history.replaceState(null,'',previous);
 w.dispatchEvent(new w.PopStateEvent('popstate'));
 assert.equal(form.elements.namedItem('irr').value,'Proved');
 assert.equal(form.elements.namedItem('gal').value,'Open');
 assert.equal(advanced.open,true,'returning to a shared status query reveals both selectors');
});

test('both result indexes filter by family and retain independent catalogue filters',async()=>{
 const page=new JSDOM(await readFile(new URL('dist/named-polynomials/contributions.html',base),'utf8'),{runScripts:'outside-only'});
 try{
  page.window.eval(script);
  for(const doc of [page.window.document,d]){
   const index=doc.getElementById('new-results');
   const input=index.querySelector('[data-highlight-search] input');
   const find=value=>{input.value=value;input.dispatchEvent(new doc.defaultView.Event('input',{bubbles:true}));};
   const ids=()=>[...index.querySelectorAll('[data-highlight-id]:not([hidden])')].map(a=>a.dataset.highlightId);
   find('Daubechies');
   assert.ok(ids().includes('omitted-daubechies-prime-degrees-20261213'));
   assert.ok(ids().length<highlights.length);
   find('empty lookup 12345');
   assert.equal(ids().length,0);
   assert.equal(index.querySelectorAll('.named-result-group:not([hidden])').length,0);
   assert.equal(index.querySelectorAll('.named-group-nav a:not([hidden])').length,0);
   assert.match(index.querySelector('[data-result-count]').textContent,/No matching results/);
   find('');
   assert.equal(ids().length,highlights.length);
  }
  assert.equal(form.elements.namedItem('gal').value,'Open');
 }finally{page.window.close();}
});

test('a retired first-glance result keeps a direct route to its retained family scope',()=>{
 const retired=d.getElementById('result-iliev-xu-hahn-all-triples');
 assert.ok(retired,'the old public result anchor survives curation');
 assert.equal(retired.hasAttribute('data-highlight-id'),false,'the unresolved broader claim is not a selected result');
 const target=new URL(retired.dataset.movedProof,w.location.href);
 assert.ok(target.pathname.endsWith('/named-polynomials/families/hahn.html'));
 assert.equal(target.hash,'#scope-iliev-xu-hahn-all-parameters');
});

test('Borisov quotient is a display fraction and the indices are mathematical subscripts',()=>{
 const scope=d.querySelector('[data-highlight-id="borisov-complete"] .family-highlight-scope');
 const display=scope.querySelector('.katex-display annotation');
 assert.ok(display);
 assert.match(display.textContent,/B_\{b,c\}\(X\)=\\frac\{bX\^a-aX\^b\+c\}\{\(X-1\)\^2\}/);
 assert.ok(display.closest('math').querySelector('mfrac'));
 assert.ok(display.closest('math').querySelector('msub'));
});

test('new results group the curated registry by mathematics and then by family',()=>{
 const index=d.getElementById('new-results');
 assert.ok(index);
 const categories=['whole-family','finite-exceptions','uniform-classification','major-subfamily'];
 const groups=[...index.querySelectorAll('.named-result-group')];
 assert.ok(groups.length>4,'mathematical groups replace the four scope buckets');
 assert.ok(groups.some(group=>group.id==='results-orthogonal'));
 assert.ok(groups.some(group=>group.id==='results-arithmetic'));
 for(const category of categories){
  const alias=index.querySelector('#results-'+category);
  assert.equal(alias?.dataset.resultCategoryLink,category,'legacy scope links remain available');
 }
 assert.equal(index.querySelector('#partial-results'),null,'partial records belong on family pages, not in the curated highlights');
 const declared=new Map(highlights.map(h=>[h.id,h]));
 assert.equal(declared.size,highlights.length,'highlight IDs are unique');
 const rendered=new Set();
 for(const group of groups){
  const cards=[...group.querySelectorAll('.family-highlight')];
  assert.equal(group.tagName,'DETAILS','each subject is a native disclosure');
  const familyPanels=[...group.querySelectorAll('[data-result-family]')];
  assert.equal(new Set(familyPanels.map(panel=>panel.dataset.resultFamily)).size,familyPanels.length);
  for(const panel of familyPanels){
   assert.equal(panel.tagName,'DETAILS');
   const expected=highlights.filter(h=>h.family===panel.dataset.resultFamily);
   assert.deepEqual([...panel.querySelectorAll('[data-highlight-id]')].map(card=>card.dataset.highlightId),expected.map(h=>h.id));
  }
  assert.ok(cards.length>0);
  assert.equal(Number(group.querySelector('.named-group-count').textContent),cards.length);
  assert.ok(index.querySelector(`.named-group-nav a[href="#${group.id}"]`));
  for(const card of cards){
   const h=declared.get(card.dataset.highlightId);
   assert.ok(h,card.dataset.highlightId);
   assert.ok(!rendered.has(h.id),`Duplicate highlight: ${h.id}`);
   rendered.add(h.id);
   assert.equal(card.dataset.highlightCategory,h.category);
   assert.ok(categories.includes(h.category));
   assert.equal(card.dataset.familyId,h.family);
   assert.equal(card.closest('[data-result-family]').dataset.resultFamily,h.family);
   assert.equal(card.querySelector('h3').textContent,h.title);
   assert.ok(new URL(card.querySelector('h3 a').href).pathname.endsWith(`/named-polynomials/families/${h.family}.html`));
   assert.equal(sourceText(card.querySelector('.family-highlight-scope')),h.scope,h.id+' preserves the complete scope text');
   assert.equal(card.querySelectorAll('.family-highlight-links a').length,h.proofs.length,h.id+' exposes every selected proof');
   for(const field of ['reason','scope','irreducibility','galois'])assert.ok(h[field]?.trim(),h.id+' states '+field);
   for(const id of h.entryIds){
    const entry=d.getElementById('item-'+id);
    assert.ok(entry?.matches('[data-named-entry]'),h.id+' links a real scoped record: '+id);
    assert.equal(entry.dataset.irr,'Proved',h.id+' has a proved factorization or irreducibility result for '+id);
   }
  }
 }
 assert.equal(rendered.size,highlights.length);
});

test('highlight eligibility requires complete factorization and group determinations in the selected scope',()=>{
 const selected=new Map(highlights.map(h=>[h.id,h]));
 for(const [highlight,entry] of [
  ['factorial-multisections-all-coefficients','factorial-multisections-all-residues'],
  ['ihara-whole-polynomial-classification','ihara-zeta-reciprocal-and-hashimoto-polynomial']
 ]){
  assert.ok(!selected.has(highlight),highlight+' is retained on its family page, outside the complete selection');
  assert.equal(d.getElementById('item-'+entry).dataset.irr,'Proved');
  assert.equal(d.getElementById('item-'+entry).dataset.gal,'Partial',entry+' keeps the independently partial group determination');
 }
 const entryIds=new Set(highlights.flatMap(h=>h.entryIds));
 for(const id of ['factorial-multisections-all-residues','ihara-zeta-reciprocal-and-hashimoto-polynomial']){
  assert.ok(!entryIds.has(id),'an undetermined general Galois action stays outside the first-glance selection: '+id);
  assert.equal(d.getElementById('item-'+id).dataset.irr,'Proved',id+' retains its proved irreducibility/factorization');
  assert.equal(d.getElementById('item-'+id).dataset.gal,'Partial',id+' retains its independently partial group determination');
 }
 for(const id of ['prime-degree-misiurewicz-uniform','gould-hopper-expanded-regions','gould-hopper-folded-three-four','factorial-trinomials-prime-index','truncated-binomial-sextic-arithmetic']){
  assert.ok(!entryIds.has(id),'provisional or superseded narrow record is not a separate highlight: '+id);
 }
 for(const h of highlights)for(const id of h.entryIds){
  const entry=d.getElementById('item-'+id);
  assert.equal(entry.dataset.irr,'Proved',h.id+' has a complete factorization conclusion');
  assert.equal(entry.dataset.gal,'Proved',h.id+' has a determined group throughout its selected scope');
  assert.ok(!(entry.dataset.review==='Source checked'&&entry.dataset.irr==='Claimed'),h.id+' must not promote an unchecked manuscript claim');
 }
});

test('the contributions page uses the same curated scopes and separate mathematical conclusions',async t=>{
 const contributions=new JSDOM(await readFile(new URL('dist/named-polynomials/contributions.html',base),'utf8'),{url:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/contributions.html'});
 t.after(()=>contributions.window.close());
 const page=contributions.window.document;
 const cards=[...page.querySelectorAll('#new-results .family-highlight')];
 assert.deepEqual(cards.map(card=>card.dataset.highlightId),[...d.querySelectorAll('#new-results .family-highlight')].map(card=>card.dataset.highlightId));
 for(const card of cards){
  assert.deepEqual([...card.querySelectorAll('.family-result-status dt')].map(dt=>dt.textContent),['Irreducibility / factorization','Galois group']);
  assert.ok([...card.querySelectorAll('.family-result-status dd')].every(dd=>dd.textContent.trim()));
 }
 assert.ok(page.querySelector('.named-section-nav a[href="proofs.html"]'),'the family directory is the proof navigation entry point');
 assert.ok(page.querySelector('.named-section-nav a[href="scopes.html"]'),'the scope index remains available');
 assert.match(page.getElementById('selection-policy').textContent,/finite|isolated/i,'the curated selection policy is visible');
});

test('catalogue and review status tables agree with every final scoped entry',async t=>{
 const audit=JSON.parse(await readFile(new URL('.build/family-organization-audit.json',base),'utf8'));
 const routes=new Map(audit.routes.map(route=>[route.source,route]));
 const proofAnchors=new Map();
 const assertProof=async(entry,chapter,section,selector,message)=>{
  const source='named-polynomials/notes/'+chapter.slug+'.html';
  const destination=routes.get(source+'#'+section.id)??{page:source,anchor:section.id};
  const expected='/'+destination.page+'#'+destination.anchor;
  const complete=completeRecords.get(entry.id.slice(5));
  assert.ok(completeRecordLinks(complete,selector==='.named-proof-links a').includes(expected),message+' at its canonical destination');
  if(!proofAnchors.has(destination.page)){
   const page=await readFile(new URL('dist/'+destination.page,base),'utf8');
   const counts=new Map();
   for(const [,id] of page.matchAll(/\bid="([^"]+)"/g))counts.set(id,(counts.get(id)??0)+1);
   proofAnchors.set(destination.page,counts);
  }
  assert.equal(proofAnchors.get(destination.page).get(destination.anchor),1,message+' reaches one existing proof anchor');
 };
 // Read the whole original edition, then accumulate the authored update IDs.
 // Repeated insertBefore fallbacks update an existing scope rather than add it.
 const publication=new URL('publication/named-polynomials/',base);
 const fragments=(await readdir(publication)).filter(name=>/^\d{3}\.html$/.test(name)).sort();
 assert.ok(fragments.length,'the original catalogue has ordered publication fragments');
 const originalCatalogue=(await Promise.all(fragments.map(name=>readFile(new URL(name,publication),'utf8')))).join('');
 const originalRows=[...originalCatalogue.matchAll(/<article\b[^>]*\bdata-named-entry\b[^>]*>/g)];
 const originalIds=new Set(originalRows.map(([opening])=>opening.match(/\bid="item-([^"]+)"/)?.[1]));
 assert.equal(originalIds.has(undefined),false,'every original record has a stable ID');
 assert.equal(originalIds.size,originalRows.length,'the original fragments contain no duplicate records');
 const expectedIds=new Set(originalIds);
 async function includeUpdateIds(directory){
  for(const entry of await readdir(directory,{withFileTypes:true})){
   const file=new URL(entry.name+(entry.isDirectory()?'/':''),directory);
   if(entry.isDirectory()){await includeUpdateIds(file);continue;}
   if(!entry.isFile()||!entry.name.endsWith('.json'))continue;
   const update=JSON.parse(await readFile(file,'utf8'));
   if(!Array.isArray(update?.entries)||!Array.isArray(update?.proofFiles))continue;
   for(const row of update.entries){
    assert.equal(typeof row.id,'string',file.pathname+' declares a record ID');
    expectedIds.add(row.id);
   }
  }
 }
 await includeUpdateIds(new URL('content/named-updates/',base));
 const latest=new Map();
 for(const path of ['scripts/classification-chapters.json','scripts/galois-action-chapters.json','scripts/galois-ii-chapters.json','scripts/galois_iii/chapters.json','content/named-updates/2026-12-13-complete-families/chapters.json','content/named-updates/2026-12-13-galois-completion/chapters.json','content/named-updates/2026-12-13-omitted-families/chapters.json','content/named-updates/2026-12-13-galois-continuation/chapters.json','content/named-updates/2026-12-13-classical-omissions/chapters.json','content/named-updates/2026-12-13-galois-completions/chapters.json','content/named-updates/2026-12-13-algebra-norms/chapters.json','content/named-updates/2026-12-13-galois-further-completions/chapters.json','content/named-updates/2026-12-13-rounds34/chapters.json']){
  const manifest=JSON.parse(await readFile(new URL(path,base),'utf8'));
  for(const chapter of manifest.chapters){
   const data=JSON.parse(await readFile(new URL(`content/named-updates/${chapter.folder}/${chapter.manifest}`,base),'utf8'));
   for(const row of data.entries){
    const entry=d.getElementById('item-'+row.id);
    assert.ok(entry,row.id+' is present');
    for(const section of row.sections)await assertProof(entry,chapter,section,'a',row.id+' retains the proof in '+chapter.slug);
    latest.set(row.id,{chapter,row});
   }
  }
 }
 for(const {row,chapter} of latest.values()){
  const entry=d.getElementById('item-'+row.id);
  if(row.galoisStatus)assert.equal(entry.dataset.gal,row.galoisStatus,row.id);
  if(row.irreducibilityStatus)assert.equal(entry.dataset.irr,row.irreducibilityStatus,row.id);
  for(const section of row.sections)await assertProof(entry,chapter,section,'.named-proof-links a',row.id+' links its current proof');
 }
 assert.equal(new Set(rows.map(row=>row.id)).size,rows.length);
 assert.deepEqual(rows.map(row=>row.id).sort(),[...expectedIds].sort(),'the edition keeps every original and authored scope exactly once');
 const review=new JSDOM(await readFile(new URL('dist/named-polynomials/review.html',base),'utf8'));
 t.after(()=>review.window.close());
 const statuses=['Proved','Claimed','Partial','Open','Not determined','Not applicable','Total'];
 for(const [label,document] of [['catalogue',d],['review',review.window.document]]){
  const captions=[...document.querySelectorAll('caption')].filter(e=>e.textContent==='Determinations in the stated scope');
  assert.equal(captions.length,1,`${label} includes one determination table`);
  const displayed=[...captions[0].closest('table').querySelectorAll('tbody tr')];
  assert.deepEqual(displayed.map(row=>row.children[0].textContent.trim()),statuses,`${label}: every status appears once`);
  for(const row of displayed){
   const [status,ir,g]=[...row.children].map(e=>e.textContent.trim());
   assert.equal(Number(ir),status==='Total'?rows.length:rows.filter(r=>r.irStatus===status).length,`${label}, ${status}: irreducibility`);
   assert.equal(Number(g),status==='Total'?rows.length:rows.filter(r=>r.gStatus===status).length,`${label}, ${status}: Galois group`);
  }
 }
});

test('orthogonal proof rendering preserves certificate filenames and the unlabelled source number',async t=>{
 const [source,guide,norm]=await Promise.all([
  readFile(new URL('literature/manuscripts/2026-12-11/complete_irreducibility.tex',base),'utf8'),
  readFile(new URL('dist/named-polynomials/notes/orthogonal-certificate-guide.html',base),'utf8'),
  readFile(new URL('dist/named-polynomials/notes/norm-and-specialization-transfers.html',base),'utf8')
 ]);
 const paths=[...source.matchAll(/\\path\{([^}]+)\}/g)].map(match=>match[1]);
 assert.ok(paths.length>0,'the source includes explicit certificate paths');
 const guideDOM=new JSDOM(guide);
 t.after(()=>guideDOM.window.close());
 const code=[...guideDOM.window.document.querySelectorAll('code')].map(element=>element.textContent);
 for(const path of paths)assert.ok(code.includes(path),`Missing literal certificate filename: ${path}`);
 assert.match(norm,/<strong>Remark 2\.4<\/strong>/);
 assert.doesNotMatch(norm,/<strong>Remark 4<\/strong>/);
});

test('every final catalogue subject is available in the subject filter',()=>{
 const offered=[...form.elements.namedItem('topic').options].map(option=>option.value).filter(Boolean).sort();
 const present=[...new Set([...d.querySelectorAll('[data-named-entry]')].map(row=>row.dataset.topic))].sort();
 assert.deepEqual(offered,present,'scoped additions must remain discoverable by subject');
});

test('further composition records keep expanded root actions separate from base groups',()=>{
 for(const id of ['jacobi-independent-parameters','q-hahn','continuous-big-q-hermite']){
  const entry=d.getElementById('item-'+id);
  assert.equal(entry.dataset.gal,'Proved',id+' retains its established base group');
  assert.match(fullRecord(id).querySelector('.named-note').textContent,/original|earlier/i);
 }
 for(const id of ['krawtchouk-fixed-cutoff-polynomial-compositions']){
  const entry=d.getElementById('item-'+id);
  assert.equal(entry.dataset.irr,'Proved');
  assert.equal(entry.dataset.gal,'Not determined');
 }
 assert.equal(d.getElementById('item-ihara-paley-complete-factors-and-groups').dataset.gal,'Proved');
 assert.equal(d.getElementById('item-multiaffine-polynomials-dominant-monomial-pullbacks').dataset.gal,'Not applicable');
});

test('uniform families retain scoped groups and unpublished portrait labels',()=>{
 for(const id of ['laguerre-integral-complete-band','laguerre-negative-integral-band','rook-integral-offset-complete-band','matching-integral-offset-complete-band','necklace-prime-power-level-uniform','stern-period-four-factorization']){
  const entry=d.getElementById('item-'+id);
  assert.ok(entry,id+' exists');
  assert.equal(entry.dataset.irr,'Proved',id);
  assert.equal(entry.dataset.gal,id==='necklace-prime-power-level-uniform'?'Partial':'Proved',id+' retains the exact group scope');
 }
 const eventual=fullRecord('generalized-laguerre-fixed-parameter');
 assert.equal(eventual.dataset.irr,'Proved','the published eventual theorem retains its stated scope');
 assert.match(eventual.textContent,/sufficiently large/);
 assert.match(eventual.textContent,/do not provide a complete initial-degree classification for every rational parameter/);
 assert.equal(d.getElementById('item-hajir-laguerre').dataset.irr,'Open','the unrestricted negative family remains open');
 const portrait=fullRecord('prime-degree-misiurewicz-uniform');
 assert.equal(portrait.dataset.irr,'Claimed');
 assert.equal(portrait.dataset.review,'Source checked');
 assert.deepEqual(JSON.parse(portrait.dataset.contribution),['Proposed theorem']);
 assert.doesNotMatch(portrait.querySelector('.named-attribution').textContent,/Proof in these notes/);
 const ihara=d.getElementById('item-ihara-zeta-reciprocal-and-hashimoto-polynomial');
 assert.equal(ihara.dataset.irr,'Proved');
 assert.equal(ihara.dataset.gal,'Partial');
 assert.equal(ihara.dataset.outcome,'Factorization criterion');
});

test('native-coordinate completions do not promote broader substitutions or numerical specializations',()=>{
 for(const id of ['carlitz-native-coordinate-power-groups','charlier-native-coordinate-power-groups','rook-independent-activity-power-groups','charlier-coordinate-powers','laguerre-affine-coordinate-powers']){
  const entry=d.getElementById('item-'+id);
  assert.ok(entry,id+' has a distinct scoped record');
  assert.equal(entry.dataset.irr,'Proved');
  assert.equal(entry.dataset.gal,'Proved');
  assert.equal(entry.dataset.review,'Proof audited');
 }
 for(const id of ['carlitz-simultaneous-coordinate-powers','charlier-polynomial-compositions','laguerre-polynomial-compositions','charlier-rational-compositions-and-parameter-powers','laguerre-rational-compositions-and-parameter-powers']){
  const entry=d.getElementById('item-'+id);
  assert.equal(entry.dataset.irr,'Proved');
  assert.equal(entry.dataset.gal,'Partial','the larger pullback scope is not completed by its native-coordinate subfamily');
 }
 assert.equal(d.getElementById('item-rectangular-rook-polynomial').dataset.gal,'Partial');
 assert.equal(d.getElementById('item-rook-integral-offset-complete-band').dataset.gal,'Proved');
 for(const id of ['hahn-centered-fixed-shapes-all-powers','hahn-fixed-cutoff-rational-compositions','q-hahn-fixed-cutoff-rational-compositions']){
  assert.equal(d.getElementById('item-'+id).dataset.gal,'Proved',id);
 }
 for(const id of ['iliev-xu-hahn-all-parameters','hahn-fixed-unequal-real-shapes']){
  const item=d.getElementById('item-'+id);
  assert.equal(item.dataset.irr,'Proved',id);
  assert.equal(item.dataset.gal,'Proved',id+' has a family-specific group test at all parameters');
 }
 assert.match(fullRecord('rook-independent-activity-power-groups').querySelector('.named-note').textContent,/unsigned norm|sign/);
});

test('Gegenbauer and Laguerre parameter ranges keep their own group determinations',()=>{
 const unrestricted=d.getElementById('item-gegenbauer-symmetric');
 assert.equal(unrestricted.dataset.irr,'Partial');
 assert.equal(unrestricted.dataset.gal,'Partial');
 assert.equal(d.getElementById('item-gegenbauer-positive-band-all-coordinates').dataset.gal,'Proved');
 assert.equal(d.getElementById('item-laguerre-rational-compositions-and-parameter-powers').dataset.gal,'Partial');
});

test('complete power records retain the unit boundaries and full group scopes',()=>{
 for(const id of ['rogers-szego-residual-all-input-powers','stieltjes-wigert-residual-all-input-powers']){
  const entry=fullRecord(id);
  assert.equal(entry.dataset.gal,'Proved');
  const result=[...entry.querySelectorAll('.named-result')].find(e=>e.querySelector('h3')?.textContent==='Galois group');
  assert.match(result.textContent,/unit[s]? and have trivial groups/,'a unit residual is not assigned a nontrivial power group');
  const tex=[...result.querySelectorAll('annotation[encoding="application/x-tex"]')].map(e=>e.textContent);
  assert.ok(tex.some(t=>/n=2m\+\\delta\\ge2/.test(t)),'the nonconstant residual formula retains n≥2');
 }
 const carlitz=fullRecord('carlitz-native-coordinate-power-groups');
 assert.match(carlitz.querySelector('.named-definition').textContent,/R0|R_0/);
 assert.match(carlitz.textContent,/unit residuals.*trivial groups/);
 const hahn=fullRecord('hahn-fixed-edge-shapes-all-powers');
 assert.equal(hahn.dataset.gal,'Proved');
 assert.match(hahn.querySelector('.named-note').textContent,/eighteen ordered shapes/);
});

test('finite seed and fixed-level classifications remain on their family pages',async()=>{
 const selected=new Set(highlights.flatMap(h=>h.entryIds));
 for(const id of ['dilcher-stolarsky-stern-at-most-five-terms','necklace-level-three-two-three-indices']){
  assert.equal(d.getElementById('item-'+id).dataset.gal,'Proved');
  assert.ok(!selected.has(id),'a complete finite-seed scope is not promoted to a major family highlight');
 }
 for(const [family,slug] of [['binary-stern','stern-at-most-five-terms-groups'],['necklace','necklace-level-three-groups'],['rook','rook-independent-power-groups']]){
  const guide=new JSDOM(await readFile(new URL(`dist/named-polynomials/families/${family}.html`,base),'utf8'));
  try{
   const links=guide.window.document.querySelectorAll('#family-proofs > ol a');
   assert.ok([...links].some(a=>a.getAttribute('href')===`../notes/${slug}.html`),family+' exposes its current complete proof without opening earlier arguments');
  }finally{guide.window.close();}
 }
});

test('every final review category is available in the review filter',()=>{
 const offered=[...form.elements.namedItem('review').options].map(option=>option.value).filter(Boolean).sort();
 const present=[...new Set([...d.querySelectorAll('[data-named-entry]')].map(row=>row.dataset.review))].sort();
 assert.deepEqual(offered,present);
 assert.ok(offered.includes('Source checked'));
});

test('catalogue filters, provenance and deep links work on generated records',async()=>{
 assert.equal(d.querySelectorAll('[data-named-entry]').length,rows.length);
 assert.deepEqual(visible(),rows.filter(r=>r.irStatus==='Proved'&&r.gStatus==='Open').map(r=>r.id).sort());
 assert.ok(d.getElementById('named-count').textContent.endsWith(`of ${rows.length} scoped entries`));
 set('irr','Open');set('gal','Partial');
 assert.deepEqual(visible(),rows.filter(r=>r.irStatus==='Open'&&r.gStatus==='Partial').map(r=>r.id).sort());
 assert.equal(new URL(w.location.href).searchParams.get('irr'),'Open');
 form.reset();await tick();
 assert.equal(visible().length,rows.length);
 assert.equal(new URL(w.location.href).search,'');
 set('review','Source checked');
 assert.ok(visible().includes('prime-degree-misiurewicz-uniform'));
 assert.ok(!visible().includes('laguerre-integral-complete-band'));
 form.reset();await tick();
 set('q','Delannoy');
 assert.ok(visible().includes('legendre-parity'),'the Legendre normalization is discoverable by its Delannoy alias');
 set('q','');set('contribution','Proposed theorem');
 assert.deepEqual(visible(),rows.filter(r=>r.contributions.includes('Proposed theorem')).map(r=>r.id).sort());
 set('q','no-such-family-9fbc04');
 assert.equal(visible().length,0);assert.equal(d.getElementById('named-empty').hidden,false);
 w.location.hash='item-yamamura-logarithmic-taylor';
 await tick();
 assert.ok(visible().includes('yamamura-logarithmic-taylor'),'a deep link reveals an entry hidden by filters');
 assert.equal(form.elements.namedItem('q').value,'');
 form.reset();await tick();
 assert.equal(w.location.hash,'');assert.equal(visible().length,rows.length);
 w.history.replaceState(null,'','?irr=invalid-status&gal=Claimed');
 w.dispatchEvent(new w.PopStateEvent('popstate'));
 assert.equal(form.elements.namedItem('irr').value,'');
 assert.deepEqual(visible(),rows.filter(r=>r.gStatus==='Claimed').map(r=>r.id).sort());
});

test('compact catalogue search still finds full statements, notes, references and aliases',async()=>{
 form.reset();await tick();
 const normalize=value=>String(value).normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[–—−]/g,'-');
 const legacy=[...completeRecords.values()].map(record=>({id:record.id,
  text:normalize(record.fullAttributes['data-search']+' '+record.attributes['data-search-text'])}));
 let bodyOnlyMatches=0;
 for(const query of ['unsigned norm','eighteen ordered shapes','complete initial-degree classification','Delannoy','Meixner','Schur','sufficiently large','→']){
  const words=normalize(query).trim().split(/\s+/).filter(Boolean);
  const expected=legacy.filter(record=>words.every(word=>record.text.includes(word))).map(record=>record.id).sort();
  if(query!=='→')assert.ok(expected.length,'the legacy full records contain '+query);
  bodyOnlyMatches+=expected.filter(id=>{
   const compact=d.getElementById('item-'+id);
   const text=normalize(compact.dataset.search+' '+compact.textContent);
   return !words.every(word=>text.includes(word));
  }).length;
  set('q',query);
  assert.deepEqual(visible(),expected,query+' searches the original full corpus, without adding new row labels');
 }
 assert.ok(bodyOnlyMatches>0,'these queries exercise information absent from the compact rows');
 form.reset();await tick();
});

test('Borisov links distinguish the complete classification from the earlier offset proofs',()=>{
 const entry=fullRecord('borisov-abc-polynomials');
 assert.ok(entry.querySelector('.named-definition .katex-display math mfrac'));
 assert.equal(entry.dataset.irr,'Proved');
 assert.equal(entry.dataset.gal,'Proved');
 assert.doesNotMatch(entry.dataset.search,/unresolved|remain open/i);
 const current=[...entry.querySelectorAll('.named-proof-links a')].map(a=>a.getAttribute('href'));
 for(const key of ['irreducibility.html#bor-irr-thm-main','galois-groups.html#bor-gal-thm-main','galois-groups.html#bor-gal-thm-joint']){
   const expected=new URL('named-polynomials/notes/borisov-complete-'+key,new URL('./',w.location.href)).href;
   assert.ok(current.includes(expected),key);
 }
 assert.ok(entry.querySelector('details a[href*="borisov-powerful-offsets.html"]'));
 assert.ok(current.every(h=>h.includes('/borisov-complete-')));
});

test('every highlighted scope and conclusion survives browser HTML parsing', async()=>{
 const pages=new Map();
 const add=(path,highlight,selector)=>{const items=pages.get(path)??[];items.push({highlight,selector});pages.set(path,items);};
 for(const h of highlights){
  add('named-polynomials/contributions.html',h,`[data-highlight-id="${h.id}"]`);
  add(`named-polynomials/families/${h.family}.html`,h,'.family-current article');
  add('named-polynomials/scopes.html',h,'tbody tr');
  add('named-polynomials/notes/uniform-families-scope-index.html',h,'tbody tr');
 }
 for(const [path,items] of pages){
  let content=await readFile(new URL('dist/'+path,base),'utf8');
  if(path.startsWith('named-polynomials/families/')){
   // This assertion concerns the selected-result cards. The complete records
   // below them have a separate all-record content and mathematics audit.
   const opening=/<section\b[^>]*\bclass="[^"]*\bfamily-current\b[^"]*"[^>]*>/.exec(content);
   assert.ok(opening,path+' has its current result section');
   const range=elementRange(content,opening.index);
   content=content.slice(range.start,range.end);
  }
  const page=new JSDOM(content);
  try{
   for(const {highlight:h,selector} of items){
    const card=[...page.window.document.querySelectorAll(selector)].find(el=>el.querySelector('h3, th a')?.textContent===h.title);
    assert.ok(card,`${path}: ${h.id} is rendered`);
    const cells=card.tagName==='TR'?[card.querySelector('th p'),...card.querySelectorAll('td')]:[card.querySelector('p'),...card.querySelectorAll('dd')];
    assert.equal(cells.length,3,`${path}: ${h.id} has separate scope and conclusion fields`);
    for(const [i,field] of ['scope','irreducibility','galois'].entries()){
     assert.equal(sourceText(cells[i]),h[field],`${path}: ${h.id} preserves all ${field} text, including inequalities`);
    }
   }
  }finally{page.window.close();}
 }
});

test('power and signed-action theorems leave the unrestricted ranges distinct',()=>{
 for(const id of ['diagonal-hermite-wronskians-sixteen-squareclasses','wronskian-hermite-second-rows-one-to-six','multiple-hermite-rational-compositions','trinomial-odd-prime-integral-powers','necklace-odd-prime-power-groups','jacobi-endpoint-all-powers','legendre-full-shifted-powers','zernike-orders-zero-through-nine-powers','monomial-symmetric-all-shapes','hall-littlewood-independent-powers','jack-independent-powers','macdonald-independent-powers','quadratic-trace-lucas-factorization','stern-alternating-octal-groups']){
  const entry=d.getElementById('item-'+id);
  assert.equal(entry.dataset.irr,'Proved',id);
  assert.equal(entry.dataset.gal,'Proved',id);
  assert.ok(completeRecordLinks(completeRecords.get(id),true).length,id+' retains its current proof on its family page');
 }
 for(const id of ['wronskian-hermite-two-row-partitions','generalized-hermite-polynomials-painleve-iv-rectangles','jacobi-integral','zernike-radial-polynomials-at-integral-azimuthal-order','matching-polynomial-of-a-complete-bipartite-graph','rectangular-rook-polynomial','trinomial-odd-degree-level-exponent-criterion','necklace-integral-levels']){
  assert.equal(d.getElementById('item-'+id).dataset.gal,'Partial',id);
 }
 assert.equal(highlights.some(h=>h.id==='odd-degree-trinomial-powers'),false,'a partial generic trinomial group result is retained only in the family catalogue');
 assert.ok(!highlights.some(h=>h.entryIds.includes('trinomial-odd-degree-level-exponent-criterion')),'the broad composite-degree group bound is not highlighted as a complete action');
 assert.equal(highlights.filter(h=>h.id==='ternary-necklace-smooth-classification').length,0);
 assert.equal(d.getElementById('result-ternary-necklace-smooth-classification').dataset.movedProof,'#result-necklace-odd-prime-power-groups');
});

test('family search matches a member and preserves the link to its overview',async()=>{
 const directory=await readFile(new URL('dist/named-polynomials/proofs.html',base),'utf8');
 const testDom=new JSDOM(directory,{url:'https://atlas.test/named-polynomials/proofs.html',runScripts:'outside-only'});
 try{
  const win=testDom.window,doc=win.document;
  win.eval(script);
  const search=doc.querySelector('#family-query');
  for(const [name,overview] of [['Wronskians','hermite'],['Zernike','jacobi'],['Stern','lucas-stern'],['Hall-Littlewood','symmetric-functions']]){
   search.value=name;
   search.dispatchEvent(new win.Event('input',{bubbles:true}));
   const link=doc.querySelector('a[href="collections/'+overview+'.html"]');
   assert.equal(link.closest('[data-family-card]').hidden,false,name);
   for(const jump of doc.querySelectorAll('.family-directory-jumps a'))assert.equal(jump.hidden,doc.querySelector(jump.hash).hidden);
  }
 }finally{testDom.window.close()}
});

test('the catalogue selector and overview headings use the same membership',async()=>{
 const option=form.elements.namedItem('family');
 assert.ok(option);
 const groups=[...d.querySelectorAll('[data-catalogue-group]')];
 const ids=groups.map(g=>g.dataset.catalogueGroup);
 assert.deepEqual([...option.options].slice(1).map(o=>o.value),ids);
 assert.equal(new Set(ids).size,groups.length);
 for(const group of groups){
  const members=group.querySelectorAll('[data-named-entry]');
  assert.ok(members.length);
  for(const entry of members)assert.equal(entry.dataset.family,group.dataset.catalogueGroup);
 }
 form.reset();await tick();
 set('family','hermite');
 assert.equal(new URL(w.location.href).searchParams.get('family'),'hermite');
 assert.ok(visible().includes('diagonal-hermite-wronskians-sixteen-squareclasses'));
 assert.ok(visible().includes('multiple-hermite-rational-compositions'));
 assert.ok(!visible().includes('jacobi-endpoint-all-powers'));
 set('gal','Proved');
 assert.ok(!visible().includes('wronskian-hermite-two-row-partitions'));
 assert.equal(groups.filter(g=>!g.hidden).length,1);
 assert.equal(Number(groups.find(g=>!g.hidden).querySelector('.named-group-count').textContent),visible().length);
 form.reset();await tick();
 assert.equal(visible().length,rows.length);
 assert.ok(groups.every(group=>!group.hidden));
});

test('catalogue subjects and families disclose compact links to every complete scope',async()=>{
 const css=await readFile(new URL('dist/assets/named-polynomials.css',base),'utf8');
 const stylesheet=new JSDOM('<style>'+css+'</style>');
 try{
  const rules=[...stylesheet.window.document.styleSheets[0].cssRules];
  assert.ok(rules.some(rule=>rule.selectorText==='.catalogue-member'),'individual-family styling applies outside mobile media queries');
  assert.ok(rules.some(rule=>rule.conditionText?.replaceAll(' ','')==='(max-width:550px)'&&[...rule.cssRules].some(child=>child.selectorText==='.catalogue-members')),'small-screen member styles have their own media query');
 }finally{stylesheet.window.close();}
 const topics=[...d.querySelectorAll('[data-catalogue-topic]')];
 assert.ok(topics.length>=8&&topics.length<=12,'the initial catalogue is a short subject outline');
 assert.doesNotMatch(html,/<details\b[^>]*\bopen(?:\s|>)[^>]*data-catalogue-(?:topic|group|record)/);
 for(const topic of topics){
  assert.equal(topic.tagName,'DETAILS');
  assert.ok(topic.querySelector(':scope > summary .browse-topic-heading').textContent.trim());
 }
 for(const entry of d.querySelectorAll('[data-named-entry]')){
  const record=entry.closest('[data-catalogue-record]');
  assert.ok(record,entry.id+' has one compact scope row');
  assert.equal(record,entry,'the index does not embed the complete family article');
  assert.equal(record.tagName,'ARTICLE');
  assert.equal(record.dataset.catalogueRecord,entry.id.slice(5));
  assert.equal(record.querySelectorAll('[data-named-entry]').length,0);
  assert.equal(record.closest('[data-catalogue-group]').tagName,'DETAILS');
  assert.ok(record.closest('[data-catalogue-topic]'));
  const status=[...record.querySelectorAll('.named-status')].map(el=>el.textContent);
  assert.deepEqual(status,['Factors: '+entry.dataset.irr,'Galois: '+entry.dataset.gal],entry.id+' states the two independent statuses in its compact row');
  const links=record.querySelectorAll('a[data-complete-record]');
  assert.equal(links.length,1,entry.id+' has one complete statement destination');
  assert.equal(links[0].getAttribute('href'),`named-polynomials/families/${entry.dataset.guide}.html#scope-${entry.id.slice(5)}`);
 }
});

test('catalogue expansion, filtered counts and deep links work through every disclosure level',async()=>{
 form.reset();await tick();
 const topics=[...d.querySelectorAll('[data-catalogue-topic]')],groups=[...d.querySelectorAll('[data-catalogue-group]')];
 d.querySelector('[data-catalogue-action="collapse"]').click();
 assert.ok([...topics,...groups].every(panel=>!panel.open));
 d.querySelector('[data-catalogue-action="expand"]').click();
 assert.ok(topics.every(panel=>panel.open));
 assert.ok(groups.every(panel=>!panel.open),'show headings does not expand hundreds of scope records');
 set('family','hermite');
 const matchingGroups=groups.filter(panel=>!panel.hidden);
 assert.equal(matchingGroups.length,1);
 assert.equal(matchingGroups[0].open,true);
 assert.equal(matchingGroups[0].closest('[data-catalogue-topic]').open,true);
 for(const topic of topics){
  assert.equal(Number(topic.querySelector('[data-catalogue-topic-count]').textContent),topic.querySelectorAll('[data-named-entry]:not([hidden])').length);
  assert.doesNotMatch(topic.querySelector(':scope > summary .browse-counts').textContent,/\b1 (?:family headings|records)\b/,'subject totals use singular labels after filtering');
 }
 set('q','no-such-family-a9f01');
 assert.ok(topics.every(panel=>panel.hidden));
 assert.equal(d.querySelectorAll('[data-catalogue-record]:not([hidden])').length,0);
 assert.equal(d.querySelectorAll('[data-catalogue-jump]:not([hidden])').length,0);
 w.location.hash='item-yamamura-logarithmic-taylor';await tick();
 const target=d.getElementById('item-yamamura-logarithmic-taylor');
 assert.equal(target.hidden,false);
 for(let parent=target.parentElement;parent;parent=parent.parentElement){
  assert.equal(parent.hidden,false,target.id+' has no hidden ancestor');
  if(parent.tagName==='DETAILS')assert.equal(parent.open,true,target.id+' opens '+parent.className);
 }
 form.reset();await tick();
 d.querySelector('[data-catalogue-action="collapse"]').click();
 const jump=d.querySelector('[data-catalogue-jump="orthogonal"]');
 jump.click();await tick();
 const topic=d.querySelector('[data-catalogue-topic="orthogonal"]');
 assert.equal(topic.open,true);
 topic.open=false;jump.click();await tick();
 assert.equal(topic.open,true,'clicking the same hash opens a topic again');
 form.reset();await tick();
});

test('related result families share one visible collection and empty groups disappear from search',async()=>{
 const data=JSON.parse(await readFile(new URL('content/family-collections.json',base),'utf8'));
 const membership=new Map(data.flatMap(collection=>collection.members.map(id=>[id,collection.id])));
 const area=d.getElementById('new-results');
 assert.ok(area.querySelector('.family-subject-grid'));
 for(const family of area.querySelectorAll('[data-result-family]')){
  const collection=family.closest('[data-result-collection]');
  assert.ok(collection,family.dataset.resultFamily+' is discoverable in a related-family group');
  assert.equal(collection.dataset.resultCollection,membership.get(family.dataset.resultFamily)??family.dataset.resultFamily);
  assert.ok(family.querySelector(':scope > summary .result-family-preview').textContent.trim());
 }
 const input=area.querySelector('[data-highlight-search] input');
 input.value='Hahn';input.dispatchEvent(new w.Event('input',{bubbles:true}));
 for(const collection of area.querySelectorAll('[data-result-collection]')){
  const visible=collection.querySelectorAll('[data-result-family]:not([hidden])').length;
  assert.equal(collection.hidden,visible===0);
  const counter=collection.querySelector('[data-result-collection-count]');
  if(counter)assert.equal(Number(counter.textContent),visible);
 }
 input.value='';input.dispatchEvent(new w.Event('input',{bubbles:true}));
 assert.ok([...area.querySelectorAll('[data-result-collection]')].every(collection=>!collection.hidden));
});

test('collections expose each actual family before its exact scope records',async()=>{
 form.reset();await tick();
 const members=[...d.querySelectorAll('[data-catalogue-member]')];
 assert.ok(members.length>100,'large editorial collections retain their individual polynomial families');
 assert.equal(new Set(members.map(member=>member.id)).size,members.length,'member deep-link IDs are unique');
 for(const member of members){
  assert.equal(member.tagName,'DETAILS');
  const id=member.dataset.catalogueMember,records=[...member.querySelectorAll('[data-named-entry]')];
  assert.ok(records.length,id+' has actual owned records');
  assert.equal(Number(member.querySelector('[data-catalogue-member-count]').textContent),records.length);
  assert.ok(member.querySelector(`.browse-family-link a[href="named-polynomials/families/${id}.html"]`),id+' links directly to its guide');
  for(const record of records){
   assert.equal(record.dataset.guide,id,record.id+' retains its guide ownership');
   assert.ok(record.querySelector(`a[data-complete-record][href="named-polynomials/families/${id}.html#scope-${record.id.slice(5)}"]`));
  }
 }
 d.querySelector('[data-catalogue-action="collapse"]').click();
 set('family','jacobi');set('q','Chebyshev');
 for(const member of members){
  const visibleRecords=[...member.querySelectorAll('[data-named-entry]')].filter(entry=>!entry.hidden);
  assert.equal(member.hidden,visibleRecords.length===0);
  assert.equal(Number(member.querySelector('[data-catalogue-member-count]').textContent),visibleRecords.length);
  assert.equal(member.querySelector(':scope > summary .browse-counts').textContent,`${visibleRecords.length} ${visibleRecords.length===1?'record':'records'}`);
  if(visibleRecords.length)assert.equal(member.open,true,'search opens a matching family within its collection');
 }
 assert.ok(visible().length>0);
 form.reset();await tick();
 assert.ok(members.every(member=>!member.open),'reset restores the compact state of member disclosures');
});

test('new results keep related families together and reset their search cleanly',async()=>{
 const area=d.getElementById('new-results'),search=area.querySelector('[data-highlight-search]');
 const collections=[...area.querySelectorAll('[data-result-collection]')];
 assert.ok(collections.length>15,'the result index presents related families in named collection blocks');
 const jacobi=area.querySelector('[data-result-collection="jacobi"]');
 assert.ok(jacobi?.querySelector('[data-result-family="jacobi"]'));
 assert.ok(jacobi?.querySelector('[data-result-family="legendre"]'));
 for(const collection of collections){
  assert.equal(collection.tagName,'DETAILS','related-family groups have native disclosure controls');
  assert.ok(collection.querySelector('[data-result-collection-guide]')?.getAttribute('href').endsWith('collections/'+collection.dataset.resultCollection+'.html'));
  assert.equal(Number(collection.querySelector('[data-result-collection-count]').textContent),collection.querySelectorAll('[data-result-family]').length);
  assert.equal(Number(collection.querySelector('[data-result-collection-total]').textContent),collection.querySelectorAll('[data-highlight-id]').length);
 }
 const input=search.querySelector('input'),category=search.elements.namedItem('category');
 input.value='Daubechies';input.dispatchEvent(new w.Event('input',{bubbles:true}));
 const selected=area.querySelector('[data-result-family="daubechies"]');
 const familyResults=highlights.filter(result=>result.family==='daubechies').length;
 const resultLabel=`${familyResults} ${familyResults===1?'result':'results'}`;
 assert.equal(selected.querySelector(':scope > summary .browse-counts').textContent,resultLabel);
 assert.equal(selected.closest('[data-result-collection]').querySelector('.result-collection-heading .browse-counts').textContent,'1 family · '+resultLabel);
 assert.equal(selected.closest('[data-result-topic]').querySelector(':scope > summary .browse-counts').textContent,'1 family · '+resultLabel);
 for(const collection of collections){
  const visibleFamilies=[...collection.querySelectorAll('[data-result-family]')].filter(panel=>!panel.hidden);
  assert.equal(collection.hidden,visibleFamilies.length===0);
  assert.equal(Number(collection.querySelector('[data-result-collection-count]').textContent),visibleFamilies.length);
 }
 category.value='major-subfamily';category.dispatchEvent(new w.Event('change',{bubbles:true}));
 assert.equal(selected.querySelector(':scope > summary .browse-counts').textContent,'1 result','the complete dyadic scope exercises singular result grammar');
 assert.equal(selected.closest('[data-result-topic]').querySelector(':scope > summary .browse-counts').textContent,'1 family · 1 result');
 search.querySelector('button[type="reset"]').click();await tick();
 assert.equal(input.value,'');assert.equal(category.value,'');
 assert.equal(area.querySelectorAll('[data-highlight-id]:not([hidden])').length,highlights.length);
 assert.ok(collections.every(collection=>!collection.hidden));
 for(const counts of area.querySelectorAll('.browse-counts'))assert.doesNotMatch(counts.textContent,/\b1 (?:families|results)\b/,'reset restores grammatically correct full counts');
});

test('rendered mathematics survives preview initialization, search and reset',async()=>{
 const page=new JSDOM(html,{url:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html',runScripts:'outside-only',pretendToBeVisual:true});
 const win=page.window,doc=win.document;
 win.HTMLElement.prototype.scrollIntoView=function(){};
 try{
  const family=doc.querySelector('[data-result-family="q-bateman-22"]');
  const collection=family.closest('[data-result-collection]');
  const catalogue=doc.querySelector('[data-catalogue-group="q-bateman"]');
  const familyTitle=family.querySelector('.result-family-name');
  const resultTitle=family.querySelector('.family-highlight h3 > a');
  assert.ok(familyTitle.querySelector('.katex'),'the real basic Bateman family title contains rendered mathematics');
  assert.ok(collection.querySelector('.result-collection-preview .katex'),'the server renders collection previews correctly');
  assert.ok(catalogue.querySelector('.catalogue-family-preview .katex'),'the server renders catalogue member previews correctly');
  // Current theorem titles are plain text. Exercise a formula-bearing theorem
  // title in this isolated document using the same already-rendered formula.
  resultTitle.append(doc.createTextNode(' '),familyTitle.querySelector('.katex').cloneNode(true));
  const originalTitles=[familyTitle,resultTitle,catalogue.querySelector('.catalogue-member-title')].map(node=>[node,node.innerHTML]);
  function assertPreview(preview,titles,limit){
   const shown=titles.slice(0,limit);
   const expected=shown.map(sourceText).join(' · ')+(titles.length>limit?' · '+(titles.length-limit)+' more':'');
   assert.equal(sourceText(preview),expected,'each formula is represented once, with its original TeX');
   assert.deepEqual([...preview.querySelectorAll('.katex')].map(node=>node.outerHTML),shown.flatMap(title=>[...title.querySelectorAll('.katex')].map(node=>node.outerHTML)),'painted mathematics and its accessible MathML both survive');
   assert.equal(preview.querySelector('a'),null,'a preview does not add a link inside its disclosure summary');
  }
  function checkPreviews(){
   assertPreview(collection.querySelector('.result-collection-preview'),[...collection.querySelectorAll('[data-result-family]:not([hidden]) .result-family-name')],5);
   assertPreview(family.querySelector('.result-family-preview'),[...family.querySelectorAll('[data-highlight-id]:not([hidden]) h3 > a')],2);
   assertPreview(catalogue.querySelector('.catalogue-family-preview'),[...catalogue.querySelectorAll('[data-catalogue-member]:not([hidden]) .catalogue-member-title')],5);
  }
  win.eval(script);
  checkPreviews();
  const resultSearch=doc.querySelector('[data-highlight-search]'),catalogueSearch=doc.getElementById('named-filters');
  function search(value){
   resultSearch.querySelector('input').value=value;
   resultSearch.querySelector('input').dispatchEvent(new win.Event('input',{bubbles:true}));
   catalogueSearch.elements.namedItem('q').value=value;
   catalogueSearch.dispatchEvent(new win.Event('change',{bubbles:true}));
  }
  search('q-Bateman');checkPreviews();
  assert.ok(collection.querySelector('.result-collection-preview .katex'));
  assert.ok(family.querySelector('.result-family-preview .katex'));
  assert.ok(catalogue.querySelector('.catalogue-family-preview .katex'));
  search('no matching preview regression 987654321');checkPreviews();
  assert.equal(collection.hidden,true);assert.equal(catalogue.hidden,true);
  resultSearch.reset();catalogueSearch.reset();
  await new Promise(resolve=>win.setTimeout(resolve,5));
  checkPreviews();
  assert.ok(collection.querySelector('.result-collection-preview .katex'));
  assert.ok(family.querySelector('.result-family-preview .katex'));
  assert.ok(catalogue.querySelector('.catalogue-family-preview .katex'));
  for(const [title,markup] of originalTitles)assert.equal(title.innerHTML,markup,'preview updates clone rather than move or rewrite the source title');
 }finally{win.close();}
});

test('withdrawn highlights keep their old links without returning to the selected results',async()=>{
 const config=JSON.parse(await readFile(new URL('content/family-organization-completions-20261213.json',base),'utf8'));
 const current=new Set(highlights.flatMap(result=>[result.id,...(result.aliases??[])]));
 const retiredByFamily=new Map((config.retiredHighlights??[]).map(result=>[result.family+':'+result.id,result]));
 for(const file of (await readdir(new URL('content/',base))).filter(file=>/^family-organization(?:-[^.]+)?\.json$/.test(file))){
  const source=JSON.parse(await readFile(new URL('content/'+file,base),'utf8'));
  for(const family of [...(source.families??[]),...(source.shared??[])])for(const result of family.formerHighlights??[]){
   const key=family.id+':'+result.id;
   if(!retiredByFamily.has(key))retiredByFamily.set(key,{...result,family:family.id});
  }
 }
 const audit=JSON.parse(await readFile(new URL('.build/family-organization-audit.json',base),'utf8'));
 assert.equal(new Set(audit.formerRoutes).size,audit.formerRoutes.length,'overlapping retirement formats emit each compatibility route once');
 for(const retired of retiredByFamily.values()){
  const scope=retired.entryId??retired.entryIds[0];
  for(const id of [retired.id,...(retired.aliases??[])]){
   if(current.has(id))continue;
   assert.equal(d.querySelectorAll(`[id="result-${id}"]`).length,1,id+' has one public compatibility anchor');
   const alias=d.getElementById('result-'+id);
   assert.ok(alias?.dataset.movedProof,id+' retains a working public alias');
   const target=new URL(alias.dataset.movedProof,w.location.href);
   assert.ok(target.pathname.endsWith('/named-polynomials/families/'+retired.family+'.html'));
   assert.equal(target.hash,'#scope-'+scope);
   assert.equal(d.querySelector(`[data-highlight-id="${id}"]`),null,id+' is not displayed as a selected result');
  }
 }
});

test('highlight scope filters expand matching families and preserve mathematical grouping',()=>{
 const area=d.getElementById('new-results'),search=area.querySelector('[data-highlight-search]');
 const category=search.elements.namedItem('category'),input=search.querySelector('input');
 area.querySelector('[data-result-action="collapse"]').click();
 category.value='major-subfamily';category.dispatchEvent(new w.Event('change',{bubbles:true}));
 const actual=[...area.querySelectorAll('[data-highlight-id]:not([hidden])')].map(card=>card.dataset.highlightId).sort();
 assert.deepEqual(actual,highlights.filter(h=>h.category==='major-subfamily').map(h=>h.id).sort());
 for(const card of area.querySelectorAll('[data-highlight-id]:not([hidden])')){
  assert.equal(card.closest('[data-result-family]').open,true);
  assert.equal(card.closest('[data-result-collection]').open,true);
  assert.equal(card.closest('[data-result-topic]').open,true);
 }
 category.value='';category.dispatchEvent(new w.Event('change',{bubbles:true}));
 assert.ok([...area.querySelectorAll('[data-result-topic],[data-result-collection],[data-result-family]')].every(panel=>!panel.open),'clearing a filter restores the compact reading state at every level');
 input.value='Hahn';input.dispatchEvent(new w.Event('input',{bubbles:true}));
 assert.ok(area.querySelectorAll('[data-highlight-id]:not([hidden])').length>0);
 input.value='';input.dispatchEvent(new w.Event('input',{bubbles:true}));
});

test('subject browsing opens groups without exposing every theorem, and result hashes open all ancestors',async()=>{
 const area=d.getElementById('new-results');
 const topics=[...area.querySelectorAll('[data-result-topic]')];
 const collections=[...area.querySelectorAll('[data-result-collection]')];
 area.querySelector('[data-result-action="collapse"]').click();
 area.querySelector('[data-result-action="expand"]').click();
 assert.ok(topics.every(topic=>topic.open),'the overview exposes the related-family groups');
 assert.ok(collections.every(collection=>!collection.open),'the overview does not unfold every family and theorem');
 const target=area.querySelector('[data-highlight-id]');
 w.location.hash=target.id;await tick();
 for(let parent=target.parentElement;parent;parent=parent.parentElement){
  if(parent.tagName==='DETAILS')assert.equal(parent.open,true,target.id+' opens its containing '+parent.className);
 }
 const subject=target.closest('[data-result-topic]');
 const close=subject.querySelector('[data-browse-close]');
 assert.equal(close.hidden,false);
 close.click();
 assert.equal(subject.open,false,'returning to the subject overview closes only that subject');
 area.querySelector('[data-result-action="collapse"]').click();
 form.reset();await tick();
});

test('family selection is organized by subject and member shortcuts respect active filters',async()=>{
 form.reset();await tick();
 const selector=form.elements.namedItem('family');
 const options=[...selector.querySelectorAll('option[value]:not([value=""])')];
 assert.ok(selector.querySelectorAll('optgroup').length>=8);
 assert.ok(options.every(option=>option.parentElement.tagName==='OPTGROUP'),'every family group appears under its mathematical subject');
 const links=[...d.querySelectorAll('[data-catalogue-member-jump]')];
 assert.ok(links.length>50,'large collections offer direct family choices');
 for(const link of links){
  const member=d.getElementById('catalogue-member-'+link.dataset.catalogueMemberJump);
  assert.equal(link.hash,'#'+member.id);
  assert.equal(link.closest('[data-catalogue-group]'),member.closest('[data-catalogue-group]'));
 }
 const jacobi=links.find(link=>link.dataset.catalogueMemberJump==='jacobi');
 d.querySelector('[data-catalogue-action="collapse"]').click();
 jacobi.click();await tick();
 const member=d.getElementById('catalogue-member-jacobi');
 for(let parent=member;parent;parent=parent.parentElement){
  if(parent.tagName==='DETAILS')assert.equal(parent.open,true,'a family shortcut opens all containing sections');
 }
 set('q','Chebyshev');
 for(const link of links)assert.equal(link.hidden,d.getElementById(link.hash.slice(1)).hidden);
 form.reset();await tick();
 d.querySelector('[data-catalogue-action="collapse"]').click();
});

async function secondVolumePage(path) {
 const text=await readFile(new URL('dist/named-polynomials/'+path+'.html',base),'utf8');
 const page=new JSDOM(text,{url:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/'+path+'.html',runScripts:'outside-only'});
 page.window.eval(script);
 return page.window;
}

test('the historical inventory stays distinct from present group determinations',async t=>{
 const win=await secondVolumePage('group-audit');
 t.after(()=>win.close());
 const doc=win.document,form=doc.querySelector('[data-group-audit]');
 const cases=[...doc.querySelectorAll('[data-audit-row]')];
 const visible=()=>cases.filter(row=>!row.hidden);
 const update=()=>form.dispatchEvent(new win.Event('input',{bubbles:true}));
 assert.equal(visible().length,110);
 assert.equal(new Set(cases.map(r=>r.dataset.auditRow)).size,110);
 const snapshot=JSON.parse(await readFile(new URL('content/galois-ii-audit.json',base),'utf8'));
 for(const [i,row] of cases.entries()){
  const {id,original,outcome}=snapshot.records[i];
  assert.equal(row.dataset.auditRow,id);
  assert.equal(row.dataset.assessment,outcome);
  assert.equal(row.cells[2].textContent,original);
  assert.equal(row.dataset.status,d.getElementById('item-'+id).dataset.gal,id);
 }
 for(const [kind,count] of Object.entries({'General procedure':48,'Group formula':11,'Exact tests':10,'Selected ranges':18,'Earlier volume':10,'Open here':6,'Factorization entry':7})){
  form.elements.assessment.value=kind;
  update();
  assert.equal(visible().length,count);
 }
 form.elements.assessment.value='';
 form.elements.status.value='Proved';
 update();
 assert.equal(visible().length,cases.filter(r=>r.dataset.status==='Proved').length);
 form.elements.query.value='gould hopper';
 update();
 assert.ok(visible().length>0);
 form.elements.query.value='impossiblequery';
 update();
 assert.equal(visible().length,0);
 assert.equal(doc.querySelector('[data-audit-empty]').hidden,false);
 form.reset();
 await new Promise(resolve=>win.setTimeout(resolve,10));
 assert.equal(visible().length,110);
});

test('the two discriminant tests agree with integer resultants, including even-index residuals',async()=>{
 for(const [page,tests] of [
  ['jones-winding-five',[[3,3,'-23','even'],[4,4,'-331','full'],[10,10,'10677494857','full'],[21,21,'5483572803450411918206804641','even']]],
  ['stern-offset-seven-actions',[[5,3,'-23','odd'],[6,3,'-23','even'],[8,5,'4757','even'],[22,19,'-792083992277930893487034247','even']]]
 ]){
  const win=await secondVolumePage('notes/'+page);
  try{
   const form=win.document.querySelector('[data-sign-test]');
   assert.ok(form&&!form.hidden);
   const enter=index=>{
    form.querySelector('input').value=String(index);
    form.dispatchEvent(new win.Event('input',{bubbles:true}));
   };
   for(const [index,degree,delta,kernel] of tests){
    enter(index);
    assert.equal(form.querySelector('[data-integer]').textContent,delta);
    assert.equal(form.querySelector('[data-group-degree]').textContent,String(degree));
    assert.equal(form.querySelector('[data-sign-name]').textContent,'symmetric');
    assert.deepEqual([...form.querySelectorAll('[data-kernel]:not([hidden])')].map(el=>el.dataset.kernel),[kernel]);
   }
   for(const bad of ['',2,7.5,5001]){
    enter(bad);
    assert.ok(form.querySelector('[data-sign-output]').hidden);
   }
  }finally{win.close();}
 }
 assert.equal(d.getElementById('item-necklace-derivative-residual').dataset.gal,'Proved');
 for(const id of ['jones-polynomials-of-torus-knots','perron-s-dominant-coefficient-trinomials','mignotte-root-separation-polynomials-at-integral-parameters','elliptic-division-polynomials-at-a-prime'])
  assert.equal(d.getElementById('item-'+id).dataset.gal,'Partial',id);
});
