// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// The catalogue is an index; complete mathematical records belong to families.
// Compare every moved record against the build's original-source fingerprints
// without loading hundreds of thousands of KaTeX nodes into a browser DOM.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFile} from 'node:fs/promises';
import test from 'node:test';
import {proofFingerprint} from './family-organization.mjs';
import {readCompleteCatalogueRecords,recordArticles} from './test-support/catalogue-records.mjs';

const root=new URL('../',import.meta.url);
const [html,audit,records]=await Promise.all([
 readFile(new URL('dist/named-polynomials.html',root),'utf8'),
 readFile(new URL('.build/family-organization-audit.json',root),'utf8').then(JSON.parse),
 readCompleteCatalogueRecords(root)
]);
const hash=value=>createHash('sha256').update(value).digest('hex');
const math=body=>[...body.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)].map(match=>match[1]);
const inner=body=>body.slice(body.indexOf('>')+1,body.lastIndexOf('</article>'));

test('the catalogue stays within a usable page and DOM budget',()=>{
 const bytes=Buffer.byteLength(html,'utf8');
 const elements=[...html.matchAll(/<[a-z][a-z0-9:-]*(?:\s[^>]*?)?\s*\/?>/gi)].length;
 // The old 25 MB / 594,568-element page crashed the live browser. These
 // budgets allow moderate index growth while making an accidental return of
 // all rendered record bodies a release failure.
 assert.ok(bytes<8*1024*1024,`Catalogue is ${bytes} bytes; keep the index below 8 MiB`);
 assert.ok(elements<100000,`Catalogue has ${elements} elements; keep it below 100,000`);
 assert.equal(recordArticles(html).length,audit.scopedRecords);
});

test('every original scope has one compact index row and a complete family destination',()=>{
 assert.ok(Array.isArray(audit.catalogueRecords),'the source audit includes every original record before compaction');
 const expected=new Map(audit.catalogueRecords.map(record=>[record.id,record]));
 assert.equal(expected.size,audit.catalogueRecords.length,'source record IDs are unique');
 assert.equal(expected.size,audit.scopedRecords,'the audit covers the entire original inventory');
 assert.deepEqual([...records.keys()].sort(),[...expected.keys()].sort(),'no scope is omitted or duplicated in the index');
 for(const [id,record] of records){
  const source=expected.get(id);
  assert.equal(record.guide,source.family,id+' keeps its canonical family');
  assert.equal(record.page,source.page,id+' links to the complete family page');
  assert.equal(record.scope,source.anchor,id+' keeps its published scope anchor');
  assert.equal(record.attributes.id,'item-'+id,id+' keeps its old catalogue hash');
  assert.equal(record.fullAttributes.id,'item-'+id,id+' retains its full-record hash too');
  assert.equal(record.attributes['data-catalogue-record'],id);
  for(const [name,value] of Object.entries(record.fullAttributes)){
   if(name.startsWith('data-'))assert.equal(record.attributes[name],value,id+' preserves '+name);
  }
  assert.doesNotMatch(record.indexBody,/class="[^"]*\b(?:named-definition|named-result|named-entry-footer)\b/,
   id+' does not duplicate the complete mathematical body inside the index');
  assert.match(record.body,/class="[^"]*\bnamed-definition\b/,id+' retains its definition');
  assert.match(record.body,/class="[^"]*\bnamed-entry-footer\b/,id+' retains references and attribution');
 }
});

test('all complete record prose, formulas, examples and external references survive relocation',()=>{
 for(const source of audit.catalogueRecords){
  const record=records.get(source.id),body=inner(record.body),expressions=math(body);
  assert.match(source.fingerprint,/^[a-f0-9]{64}$/);
  assert.equal(proofFingerprint(body),source.fingerprint,source.id+' retains every original character except rebased links');
  assert.equal(expressions.length,source.mathCount,source.id+' retains its formula count');
  assert.equal(hash(JSON.stringify(expressions)),source.mathHash,source.id+' retains every ordered TeX expression');
  const references=[...body.matchAll(/\bhref="((?:[a-z]+:|\/\/)[^"]*)"/gi)].map(match=>match[1]);
  assert.deepEqual(references,source.externalLinks,source.id+' retains each exact external source/reference destination');
 }
});

test('search retains the original complete record text and original metadata',()=>{
 for(const source of audit.catalogueRecords){
  const record=records.get(source.id),search=record.attributes['data-search-text'];
  assert.equal(typeof search,'string',source.id+' exposes its former full text to catalogue search');
  assert.equal(hash(search),source.searchTextHash,source.id+' preserves the complete original search corpus, including references');
  assert.equal(record.attributes['data-search'],record.fullAttributes['data-search'],source.id+' preserves its authored search aliases');
 }
});

test('the method index covers exactly the selections and rejects an unrelated proof',async()=>{
  const {methodIndex}=await import('./methods.mjs');
  const read=name=>readFile(new URL('content/'+name+'.json',root),'utf8').then(JSON.parse);
  const [groups,applications,highlights,collections,navigation]=await Promise.all(
    ['method-guides','method-applications','family-highlights','family-collections','navigation'].map(read)
  );
  const data={groups,applications,highlights,collections,navigation};
  const {rows}=methodIndex(data);
  assert.equal(rows.length,highlights.length);
  assert.throws(()=>methodIndex({...data,applications:applications.slice(1)}),/missing application/);
  assert.throws(()=>methodIndex({...data,applications:applications.concat(applications[0])}),/duplicate application/);
  assert.throws(()=>methodIndex({...data,applications:applications.map((a,i)=>i?a:{...a,proof:'outside'})}),/proof outside selection/);
  const [methods,results]=await Promise.all(['methods.html','named-polynomials/contributions.html'].map(file=>readFile(new URL('dist/'+file,root),'utf8')));
  for(const g of groups){
    assert.ok(methods.includes('id="example-'+g.id+'"'));
    for(const m of g.guides)assert.ok(methods.includes('id="method-'+m.id+'"'));
  }
  const applicationsOnPage=[...methods.matchAll(/id="application-([^"]+)"/g)].map(m=>m[1]);
  const links=[...results.matchAll(/href="\.\.\/methods\.html#application-([^"]+)"/g)].map(m=>m[1]);
  const ids=highlights.map(h=>h.id).sort();
  assert.deepEqual(applicationsOnPage.sort(),ids);
  assert.deepEqual(links.sort(),ids);
  assert.deepEqual([...methods.matchAll(/href="named-polynomials\/contributions\.html#result-([^"]+)"/g)].map(m=>m[1]).sort(),ids.concat(ids).sort());
  for(const m of navigation.methodContributions)assert.ok(methods.includes('id="method-'+m.id+'"'));
  const panel=results.split('id="uniform-methods-panel"')[1].split('</section>')[0];
  const bodies=[...panel.matchAll(/<tr>(<td>.*?)<\/tr>/gs)];
  assert.ok(bodies.length>0);
  for(const [,row] of bodies)assert.equal((row.match(/<td>/g)??[]).length,3);
});

test('method search, subject filters, article controls and permalinks remain independent',async()=>{
  const {JSDOM}=await import('jsdom');
  const [markup,site,client]=await Promise.all(['methods.html','assets/site.js','assets/methods.js'].map(p=>readFile(new URL('dist/'+p,root),'utf8')));
  const dom=new JSDOM(markup,{url:'https://example.org/methods.html?find=Kac&sort=title#method-newton-genus',runScripts:'outside-only',pretendToBeVisual:true});
  try{
    const win=dom.window,doc=win.document;
    win.HTMLElement.prototype.scrollIntoView=()=>{};
    const input=doc.querySelector('.method-finder [name=find]');
    const change=(name,value)=>{
      const node=doc.querySelector('.method-finder [name='+name+']');
      node.value=value;
      node.dispatchEvent(new win.Event(node===input?'input':'change'));
    };
    const visible=()=>[...doc.querySelectorAll('[data-words]:not([hidden])')];
    assert.ok(input.form.hidden);
    win.eval(site);
    win.eval(client);
    assert.ok(!input.form.hidden);
    assert.ok(doc.querySelector('#method-newton-genus').closest('details').open);
    assert.ok(doc.getElementById('method-articles').open);
    assert.ok(visible().some(n=>n.id.includes('kac-fixed-interval')));
    change('find','Rogers Szego');
    assert.ok(visible().some(n=>n.id.includes('rogers-szego')));
    change('area','random');
    assert.equal(visible().length,0);
    assert.match(doc.querySelector('[data-method-count]').textContent,/No matching/);
    change('find','');
    assert.ok(visible().every(row=>row.closest('details').open));
    assert.ok(visible().some(n=>n.id.includes('littlewood')));
    change('technique','radicals');
    assert.equal(visible().length,0);
    win.location.hash='application-adler-moser-all-indices';
    win.dispatchEvent(new win.HashChangeEvent('hashchange'));
    const adler=doc.getElementById('application-adler-moser-all-indices');
    assert.ok(!adler.hidden&&adler.closest('details').open);
    assert.equal(win.location.search,'?sort=title');
    doc.querySelector('[data-examples="covers"]').click();
    assert.ok(visible().length>0&&visible().every(n=>n.dataset.technique==='covers'));
    input.form.reset();
    assert.equal(visible().length,doc.querySelectorAll('[data-words]').length);
    assert.equal(win.location.search,'?sort=title');
    assert.equal(doc.querySelector('[name=sort]').value,'title');
  }finally{dom.window.close();}
});
