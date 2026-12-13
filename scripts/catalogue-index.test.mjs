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
