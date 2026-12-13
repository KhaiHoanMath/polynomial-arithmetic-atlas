// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Scope and ownership regressions for the supplied Galois-completions edition.
// Keep the full catalogue as text; only browser behavior uses a small DOM.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {JSDOM} from 'jsdom';

const root=new URL('../',import.meta.url);
const folder='content/named-updates/2026-12-13-galois-completions/';
const read=path=>readFile(new URL(path,root),'utf8');
const json=async path=>JSON.parse(await read(path));
const [registry,organization,edition]=await Promise.all([
  json('content/family-highlights.json'),
  json('content/family-organization-completions-20261213.json'),
  json(folder+'chapters.json')
]);
const highlights=Array.isArray(registry)?registry:registry.highlights;
const selectedEntries=new Set(highlights.flatMap(highlight=>highlight.entryIds));
const selectedIds=new Set(highlights.flatMap(highlight=>[highlight.id,...(highlight.aliases??[])]));
const manifests=new Map();
async function manifest(slug){
  if(!manifests.has(slug))manifests.set(slug,await json(folder+slug+'.json'));
  return manifests.get(slug);
}
const ids=html=>new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(match=>match[1]));
const decode=text=>text.replace(/&(?:amp|lt|gt|quot|#39);/g,entity=>({'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'"})[entity]);
const tex=html=>[...html.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)].map(match=>decode(match[1])).join('\n');
let catalogueRecords;
async function records(){
  if(!catalogueRecords){
    const html=await read('dist/named-polynomials.html');
    catalogueRecords=new Map([...html.matchAll(/<article\b[^>]*\bdata-named-entry\b[\s\S]*?<\/article>/g)].map(([body])=>{
      const id=body.match(/\bid="item-([^"]+)"/)?.[1];
      return [id,{body,irr:body.match(/\bdata-irr="([^"]+)"/)?.[1],gal:body.match(/\bdata-gal="([^"]+)"/)?.[1]}];
    }));
  }
  return catalogueRecords;
}

test('the completed selection excludes broad partial and small retired results',async()=>{
  const rows=await records();
  assert.ok(rows.size>700,'the final catalogue retains its scoped records');
  for(const highlight of highlights){
    for(const id of highlight.entryIds){
      const row=rows.get(id);
      assert.ok(row,highlight.id+' retains its record '+id);
      assert.equal(row.irr,'Proved',highlight.id+' has complete irreducibility or factorization');
      assert.equal(row.gal,'Proved',highlight.id+' has a determined Galois action');
    }
  }
  for(const id of ['integer-chebyshev-adjacent-complete','factorial-multisections-all-coefficients',
    'ihara-whole-polynomial-classification','one-moving-matrix-potential-complete',
    'monic-seeds-through-three','quartic-sextic-integral-levels']){
    assert.equal(selectedIds.has(id),false,id+' remains outside the selected results');
    assert.ok(organization.retiredHighlights.some(result=>result.id===id),id+' keeps its earlier route');
  }
  for(const retired of organization.retiredHighlights){
    assert.equal(selectedIds.has(retired.id),false,retired.id+' is not selected again');
    for(const id of retired.entryIds??[retired.entryId])assert.ok(rows.has(id),'retiring a highlight preserves '+id);
  }
});

test('retired result fragments retain every catalogue, index and family route',async()=>{
  const audit=await json('.build/family-organization-audit.json');
  const routes=new Map(audit.routes.map(route=>[route.source,route]));
  const pages=new Map();
  async function pageInfo(path){
    if(!pages.has(path)){
      const html=await read('dist/'+path),counts=new Map(),aliases=new Map();
      for(const match of html.matchAll(/\bid="([^"]+)"/g))counts.set(match[1],(counts.get(match[1])??0)+1);
      for(const match of html.matchAll(/<span\b[^>]*\bid="([^"]+)"[^>]*\bdata-moved-proof="([^"]+)"[^>]*>/g))aliases.set(match[1],decode(match[2]));
      pages.set(path,{counts,aliases});
    }
    return pages.get(path);
  }
  for(const retired of organization.retiredHighlights){
    const destination='named-polynomials/families/'+retired.family+'.html';
    const anchor='scope-'+(retired.entryId??retired.entryIds[0]);
    assert.equal((await pageInfo(destination)).counts.get(anchor),1,'the retained family scope exists once');
    for(const id of [retired.id,...(retired.aliases??[])]){
      if(selectedIds.has(id))continue;
      for(const source of ['named-polynomials.html','named-polynomials/contributions.html',destination]){
        const info=await pageInfo(source),old='result-'+id;
        assert.equal(info.counts.get(old),1,source+' keeps exactly one '+old);
        assert.ok(info.aliases.has(old),source+' has an actual redirect for '+old);
        const target=new URL(info.aliases.get(old),'https://atlas.test/'+source);
        assert.equal(target.pathname,'/'+destination);
        assert.equal(target.hash,'#'+anchor);
        assert.deepEqual(routes.get(source+'#'+old),{source:source+'#'+old,page:destination,anchor},'the migration audit records the published route');
      }
    }
  }
});

test('all nine completion proof notes are published with their stated theorem anchors',async()=>{
  const expected=['chebyshev-even-residuals-all-powers','chebyshev-odd-coefficients-all-powers',
    'adjacent-pencil-power-method','adjacent-hermite-power-groups','adjacent-laguerre-power-groups',
    'adjacent-jacobi-power-groups','adjacent-chebyshev-power-groups','meixner-2198-shapes-all-powers',
    'yamamura-fixed-prime-groups'];
  assert.deepEqual(edition.chapters.map(chapter=>chapter.slug).sort(),expected.sort());
  for(const slug of expected){
    const data=await manifest(slug),source=await read(folder+slug+'.html');
    assert.deepEqual(data.proofFiles,[slug+'.html'],slug+' owns one family proof source');
    const published=await read('dist/named-polynomials/notes/'+slug+'.html');
    assert.match(published,/class="[^"]*\bnamed-proof-body\b/);
    const sourceIds=ids(source),publishedIds=ids(published);
    for(const entry of data.entries)for(const section of entry.sections??[]){
      assert.ok(sourceIds.has(section.id),slug+' has source section '+section.id);
      assert.ok(publishedIds.has(section.id),slug+' publishes section '+section.id);
    }
  }
});

test('four adjacent applications have separate family ownership and one common power proof',async()=>{
  const families=['hermite','laguerre','jacobi','chebyshev'];
  const shared=organization.shared.find(family=>family.id==='adjacent-pencil-powers');
  assert.deepEqual(shared.primary,['adjacent-pencil-power-method']);
  assert.deepEqual((await manifest('adjacent-pencil-power-method')).entries,[],'the method does not masquerade as a fifth polynomial family');
  const general=await read(folder+'adjacent-pencil-power-method.html');
  assert.ok(ids(general).has('all-kummer-relations-before-parameter-powers'));
  for(const id of families){
    const family=organization.families.find(family=>family.id===id);
    const slug='adjacent-'+id+'-power-groups',entry='adjacent-'+id+'-all-shifts-powers';
    assert.ok(family.primary.includes(slug));
    assert.ok(family.currentProofs.includes(slug));
    assert.ok(family.entryIds.includes(entry));
    assert.ok(family.shared.includes('adjacent-pencil-powers'));
    const data=await manifest(slug),source=await read(folder+slug+'.html');
    assert.equal(data.entries.length,1);
    assert.equal(data.entries[0].id,entry);
    const sourceIds=ids(source);
    for(const anchor of ['complete-classification','seed-proof','arithmetic-action','degree-one']){
      assert.ok(sourceIds.has(anchor),id+' has its own '+anchor);
    }
    assert.match(source,/href="adjacent-pencil-power-method\.html#thm-general"/);
    assert.equal(sourceIds.has('all-kummer-relations-before-parameter-powers'),false,'the common proof is linked once, not copied');
    const definition=data.entries[0].definition;
    assert.ok(definition.includes('n\\ge2')&&definition.includes('r,s\\ge1'),id+' keeps degree and exponent hypotheses');
    if(id==='laguerre')assert.ok(definition.includes('\\alpha>-1'));
    if(id==='jacobi')assert.ok(definition.includes('\\alpha,\\beta>-1'));
    if(id==='hermite')assert.ok(definition.includes('\\operatorname{He}_j'));
    const guide=await read('dist/named-polynomials/families/'+id+'.html');
    assert.ok(ids(guide).has('scope-'+entry),id+' owns its full catalogue scope');
    assert.ok(guide.includes('../notes/'+slug+'.html'),id+' links its distinct proof note');
  }
});

test('the 2198 Meixner shapes are precisely the stated reduced rational range',async()=>{
  const csv=await read('literature/manuscripts/2026-12-13-galois-completions/complete_meixner_shapes.csv');
  const [header,...lines]=csv.trim().split(/\r?\n/);
  assert.equal(header,'numerator,denominator,shape,bound_value');
  const actual=new Set();
  const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
  for(const line of lines){
    const [numerator,denominator,shape,bound]=line.split(',');
    const a=Number(numerator),b=Number(denominator);
    assert.ok(a>0&&b>0&&Number.isSafeInteger(a)&&Number.isSafeInteger(b));
    assert.equal(gcd(a,b),1,shape+' is reduced');
    assert.equal(Number(bound),b*(a+21*b),shape+' has its exact bound value');
    assert.ok(Number(bound)<=1331,shape+' meets the complete-range inequality');
    assert.equal(shape,b===1?String(a):a+'/'+b);
    assert.equal(actual.has(a+'/'+b),false,'no duplicate shape '+shape);
    actual.add(a+'/'+b);
  }
  const expected=new Set();
  for(let b=1;b*(1+21*b)<=1331;b++)for(let a=1;b*(a+21*b)<=1331;a++){
    if(gcd(a,b)===1)expected.add(a+'/'+b);
  }
  assert.equal(actual.size,2198);
  assert.deepEqual(actual,expected,'the saved certificate has every and only qualifying shape');
  for(let a=1;a<=1310;a++)assert.ok(actual.has(a+'/1'));
  assert.equal(actual.has('1311/1'),false);
  const data=await manifest('meixner-2198-shapes-all-powers'),row=data.entries[0];
  assert.ok(row.definition.includes('B_0(A_0+21B_0)\\le1331'));
  assert.ok(row.definition.includes('p=Dt^b/(Dt^b-1)')&&row.definition.includes('p=Dt^b'));
  assert.ok(row.galois.includes('J=\\gcd(d,bn)'),'direct zero shift has its separate index');
  assert.ok(row.irreducibility.includes('Z^g+aD/A'),'the direct linear case retains arithmetic factorization');
  assert.ok(data.entries[1].definition.includes('n\\le21')&&data.entries[1].definition.includes('\\gcd(n,d,2)=1'),'the all-positive-shape extension remains within its proved range');
});

test('Chebyshev and Yamamura completions preserve exact hypotheses and broad partial records',async()=>{
  const rows=await records();
  for(const id of ['even-degree-monic-chebyshev-residual-powers','yamamura-logarithmic-taylor']){
    assert.equal(rows.get(id)?.irr,'Proved',id+' retains established irreducibility');
    assert.equal(rows.get(id)?.gal,'Partial',id+' keeps its unresolved general group status');
    assert.equal(selectedEntries.has(id),false,id+' is not promoted to a complete selected result');
  }
  const even=(await manifest('chebyshev-even-residuals-all-powers')).entries[0];
  assert.ok(even.definition.includes('be even')&&even.definition.includes('(Y-\\varepsilon)^\\delta'));
  assert.ok(even.galois.includes('D\\mid m')&&even.galois.includes('8\\mid m'));
  const odd=(await manifest('chebyshev-odd-coefficients-all-powers')).entries[0];
  assert.ok(odd.note.includes('X^m-6\\varepsilon'),'the D_0=2 linear boundary is preserved');
  assert.ok(odd.galois.includes('\\sqrt{c\\Delta}')&&odd.galois.includes('|B|\\mid m'),'the mixed conductor survives in odd degree');
  const yamamura=(await manifest('yamamura-fixed-prime-groups')).entries[0];
  for(const hypothesis of ['v_p(n)','p=3,5,7','p=13,17','3\\nmid n','p=23','11\\nmid n','p=41','5\\nmid n']){
    assert.ok(yamamura.definition.includes(hypothesis),'Yamamura retains '+hypothesis);
  }
  assert.match(yamamura.note,/all-degree symmetric-group conjecture remains open/);
  for(const row of [even,odd,yamamura]){
    assert.ok(selectedEntries.has(row.id),row.id+' is one of the complete substantial scopes');
    assert.equal(rows.get(row.id)?.irr,'Proved');
    assert.equal(rows.get(row.id)?.gal,'Proved');
  }
  const stronger=highlights.find(result=>result.id==='meixner-positive-shapes-all-shifts-powers');
  assert.ok(stronger?.aliases.includes('meixner-2198-rational-shapes-all-shifts'),
    'the stronger all-positive-shape theorem preserves the former selected-result link');
  assert.ok(selectedEntries.has('meixner-positive-shapes-all-shifts-powers'));
  assert.equal(selectedEntries.has('meixner-2198-rational-shapes-all-shifts'),false,
    'the former bounded range does not compete with its complete replacement');
  assert.equal(rows.get('meixner-2198-rational-shapes-all-shifts')?.irr,'Proved');
  assert.equal(rows.get('meixner-2198-rational-shapes-all-shifts')?.gal,'Proved');
  const meixner=tex(rows.get('meixner-2198-rational-shapes-all-shifts').body);
  for(const formula of ['B_0(A_0+21B_0)\\le1331','p=Dt^b/(Dt^b-1)','J=\\gcd(d,bn)','Z^g+aD/A']){
    assert.ok(meixner.includes(formula),'the displayed Meixner record preserves '+formula);
  }
});

test('result fragment navigation opens nested disclosures before scrolling',async()=>{
  const page=new JSDOM(`<!doctype html><details id="new-results"><summary>New results</summary>
    <form data-highlight-search><input name="q"><select name="category"><option value="">All scopes</option></select><output data-result-count></output></form>
    <div data-result-controls hidden></div>
    <nav class="named-group-nav"><a href="#results-orthogonal">Orthogonal <span>1</span></a></nav>
    <details class="named-result-group" data-result-topic="orthogonal" id="results-orthogonal"><summary>Orthogonal <span class="named-group-count">1</span><span data-result-family-count>1</span></summary>
      <details data-result-family="hermite"><summary>Hermite <span data-result-family-total>1</span><span class="result-family-preview"></span></summary>
        <article id="result-test" data-highlight-id="test" data-family-id="hermite" data-highlight-category="whole-family"><h3>Every shift and power</h3></article>
      </details>
    </details>
  </details>`,{url:'https://atlas.test/named-polynomials.html#result-test',runScripts:'outside-only'});
  try{
    const win=page.window,doc=win.document,frames=[],scrolled=[];
    win.requestAnimationFrame=callback=>{frames.push(callback);return frames.length;};
    win.HTMLElement.prototype.scrollIntoView=function(){
      for(let panel=this;panel;panel=panel.parentElement)if(panel.tagName==='DETAILS')assert.equal(panel.open,true);
      scrolled.push(this.id);
    };
    win.eval(await read('static/assets/named-polynomials.js'));
    assert.equal(scrolled.length,0,'scroll waits for opened disclosure layout');
    while(frames.length)frames.shift()();
    assert.deepEqual(scrolled,['result-test']);
    const input=doc.querySelector('input'),target=doc.getElementById('result-test');
    input.value='no matching result';input.dispatchEvent(new win.Event('input',{bubbles:true}));
    assert.equal(target.hidden,true);
    win.dispatchEvent(new win.HashChangeEvent('hashchange'));
    assert.equal(input.value,'','an explicit deep link clears a conflicting search');
    assert.equal(target.hidden,false);
    while(frames.length)frames.shift()();
    assert.deepEqual(scrolled,['result-test','result-test']);
  }finally{page.window.close();}
});
