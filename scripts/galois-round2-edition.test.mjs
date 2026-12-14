// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Scope guards: a complete subfamily must never silently upgrade its parent.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {readCompleteCatalogueRecords} from './test-support/catalogue-records.mjs';
const root=new URL('../',import.meta.url);
const read=p=>readFile(new URL(p,root),'utf8');
const json=async p=>JSON.parse(await read(p));
const folder='content/named-updates/2026-12-15-galois-round2/';
const [edition,organization,highlights,sourceMap,ledger]=await Promise.all([
 json(folder+'chapters.json'),json('content/family-organization-galois-round2-20261215.json'),
 json('content/family-highlights.json'),json(folder+'source-map.json'),
 json('literature/manuscripts/2026-12-15-galois-round2/report/Completed_Galois_scopes_2026-12-14.json')
]);
const manifests=await Promise.all(edition.chapters.map(c=>json(folder+c.manifest)));
const entries=manifests.flatMap(m=>m.entries);
let recordsPromise;
const records=()=>recordsPromise??=readCompleteCatalogueRecords(root);

test('round-two exact subscopes preserve every unresolved encompassing parent',async()=>{
 const rows=await records();
 assert.equal(ledger.parents.length,15);
 for(const parent of ledger.parents){
  assert.ok(rows.has(parent.id),parent.id);
  assert.equal(rows.get(parent.id).gal,'Not determined',parent.id+' retains the broad boundary');
  assert.equal(highlights.some(h=>h.entryIds.includes(parent.id)),false);
 }
 for(const row of entries){
  assert.equal(rows.get(row.id)?.irr,'Proved',row.id);
  assert.equal(rows.get(row.id)?.gal,'Proved',row.id);
 }
});

test('every new named record has a single family owner and a reachable complete statement',async()=>{
 const owners=new Map();
 for(const family of organization.families)for(const id of family.entryIds){
  assert.ok(!owners.has(id),'one owner for '+id);owners.set(id,family.id);
 }
 const rows=await records();
 for(const [i,chapter] of edition.chapters.entries()){
  const body=await read('dist/named-polynomials/notes/'+chapter.slug+'.html');
  assert.doesNotMatch(body,/katex-error|[\x00-\x08\x0b\x0c\x0e-\x1f]/,chapter.slug);
  for(const entry of manifests[i].entries){
   assert.equal(rows.get(entry.id)?.guide,owners.get(entry.id));
   for(const section of entry.sections)assert.ok(body.includes('id="'+section.id+'"'),entry.id);
  }
 }
 assert.equal(new Set(entries.map(e=>e.id)).size,entries.length);
});

test('first-glance upgrades select all-index root families and broad cover classes',()=>{
 const selected=new Set(highlights.flatMap(h=>h.entryIds));
 for(const entry of entries){
  if(/quadratic-conic|reciprocal-conic|cubic-quartic|klein-four/.test(entry.id))assert.equal(selected.has(entry.id),false,entry.id+' stays in the family guide');
 }
 for(const family of ['al-salam-carlitz-i','al-salam-carlitz-ii','alternative-q-charlier']){
  assert.ok(selected.has(family+'-orders-three-four-all-indices'));
  const row=entries.find(e=>e.id===family+'-orders-three-four-all-indices');
  assert.match(JSON.stringify(row),/3,4|3, 4|three and four|three or four/);
 }
 assert.ok(selected.has('big-q-laguerre-symmetric-alternating-covers'));
 assert.ok(selected.has('big-q-laguerre-cyclic-rational-covers'));
});

test('the complete written proofs preserve compiled numbering and mathematical expressions',async()=>{
 assert.equal(sourceMap.length,10);
 assert.ok(sourceMap.reduce((n,s)=>n+s.expressions,0)>4000);
 const body=await read(folder+'newton-conic-coalesced-poles.html');
 assert.match(body,/nonsplit/);
 assert.match(body,/geometrically irreducible/);
 assert.match(await read(folder+'krawtchouk-unit-shift-arithmetic.html'),/terminat|factorization/i);
 for(const source of sourceMap){
  assert.match(source.source_sha256,/^[a-f0-9]{64}$/);
  assert.ok(source.compiled_labels>0);
 }
});

test('publication requires the new source replay and rendering checks',async()=>{
 for(const workflow of ['pages','validate']){
  const text=await read('.github/workflows/'+workflow+'.yml');
  assert.match(text,/python -B scripts\/galois_round2_20261215\/run_checks\.py/);
  assert.match(text,/python -B scripts\/galois_round2_20261215\/render_sources\.py --check/);
 }
 const pages=await read('.github/workflows/pages.yml');
 assert.match(pages,/needs:\s*\[[^\]]*\bgalois-round2-20261215\b[^\]]*\]/);
});
