// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {readCompleteCatalogueRecords} from './test-support/catalogue-records.mjs';
const root=new URL('../',import.meta.url), folder='content/named-updates/2026-12-14-factorization/';
const source='literature/manuscripts/2026-12-14-factorization/';
const read=p=>readFile(new URL(p,root),'utf8'), json=async p=>JSON.parse(await read(p));
const littlewood='littlewood-polynomials-independent-fair-signs';
const necklace='necklace-at-twice-a-product-of-two-odd-primes';
const rudin='rudinshapiro-polynomials';
const [edition,baseline,highlights]=await Promise.all([json(folder+'chapters.json'),json(source+'research-factorization/catalogue/whole-scope-audit-56.json'),json('content/family-highlights.json')]);
const selected=new Set(highlights.flatMap(h=>h.entryIds));
let cached;const rows=()=>cached??=readCompleteCatalogueRecords(root);

test('only the completed Littlewood, entire 2pq necklace and Rudin–Shapiro scopes change the 56 original partial scopes',async()=>{
 assert.equal(baseline.rows.length,56);const current=await rows();let complete=0;
 for(const old of baseline.rows){const row=current.get(old.id);assert.ok(row,old.id);
  if(old.id===littlewood){assert.equal(row.irr,'Proved');assert.equal(row.gal,'Proved');assert.ok(selected.has(old.id));complete++;}
  else if(old.id===necklace){assert.equal(row.irr,'Proved');assert.equal(row.gal,old.original_galois_status);assert.equal(selected.has(old.id),false);complete++;}
  else if(old.id===rudin){assert.equal(row.irr,'Proved');assert.equal(row.gal,old.original_galois_status);assert.equal(selected.has(old.id),false);complete++;}
  else{assert.equal(row.irr,old.original_factorization_status,old.id);assert.equal(row.gal,old.original_galois_status,old.id);assert.equal(selected.has(old.id),false,old.id);}}
 assert.equal(complete,3);
});

test('six analytic deductions retain explicit hypotheses and preserve Galois columns',async()=>{
 let count=0;for(const chapter of edition.chapters){if(chapter.slug==='lt-all-pairs')continue;
  const manifest=await json(folder+chapter.manifest),body=await read(folder+chapter.slug+'.html');
  assert.match(body,/ZF/);assert.doesNotMatch(body,/No RH assumption remains/);
  for(const row of manifest.entries){count++;assert.equal(row.irreducibilityStatus,'Partial');assert.equal(Object.hasOwn(row,'galois'),false);assert.equal(Object.hasOwn(row,'galoisStatus'),false);assert.match(row.irreducibility,/ZF|zero-free/);}}
 assert.equal(count,6);assert.match(await read(folder+'littlewood-all-degrees.html'),/littlewood-full-symmetric-groups\.html/);
});

test('each random ensemble has a dedicated guide and LT retains its coprime classification boundary',async()=>{
 const current=await rows(),owners={'kac-polynomials-with-fixed-integer-coefficient-law':'kac-polynomials',[littlewood]:'littlewood','random-multiplicative-rademacher-polynomials':'multiplicative-rademacher','babaivuwood-random-matrix-characteristic-polynomials':'iid-random-matrices','one-dimensional-anderson-model-random-jacobi-characteristic-polynomial':'anderson-model','dyson-random-hopping-jacobi-characteristic-polynomials':'dyson-hopping'};
 for(const [id,family]of Object.entries(owners))assert.equal(current.get(id)?.guide,family,id);
 const lt=current.get('lanneauthiffeault-polynomials');assert.equal(lt.irr,'Partial');assert.equal(lt.gal,'Partial');assert.equal(selected.has(lt.id),false);
 const body=await read(folder+'lt-all-pairs.html');assert.match(body,/no coprimality assumption/);assert.match(body,/Phi_\{?18\}?/);assert.match(body,/No splitting of this exact sequence is asserted/);
 const card=highlights.find(h=>h.id==='littlewood-full-symmetric-groups');assert.ok(card);assert.equal(card.category,'whole-family');assert.deepEqual(card.entryIds,[littlewood]);
});

test('all 76 uploaded text files retain exact bytes and proof links have unique targets',async()=>{
 const retained=await json(source+'source-manifest.json');assert.equal(retained.files.length,76);
 for(const r of retained.files){const bytes=await readFile(new URL(source+r.path,root));assert.equal(bytes.length,r.bytes,r.path);assert.equal(createHash('sha256').update(bytes).digest('hex'),r.sha256,r.path);}
 for(const chapter of edition.chapters){const manifest=await json(folder+chapter.manifest),body=await read('dist/named-polynomials/notes/'+chapter.slug+'.html');
  assert.doesNotMatch(body,/[\x00-\x08\x0b\x0c\x0e-\x1f]/);
  for(const row of manifest.entries)for(const s of row.sections)assert.equal([...body.matchAll(/\bid="([^"]+)"/g)].filter(m=>m[1]===s.id).length,1,s.id);}
});

test('the fixed interval consequence preserves its law, endpoint conditioning and prior large-interval result',async()=>{
 const manifest=await json('content/named-updates/2026-12-14-littlewood/random-primitivity-and-symmetric-groups.json');
 const entry=manifest.entries.find(r=>r.id==='kac-fixed-interval-symmetric-groups');assert.ok(entry);
 assert.equal(entry.irreducibilityStatus,'Proved');assert.equal(entry.galoisStatus,'Proved');
 assert.match(entry.definition,/L\\ge35/);assert.match(entry.definition,/conditioned/);assert.match(entry.definition,/interval is fixed/);
 assert.match(entry.attribution,/Blachar–Breuillard–Kozma/);assert.match(entry.attribution,/Corollary 1\.2/);
 const current=await rows(),full=current.get(entry.id);assert.equal(full.guide,'kac-polynomials');
 assert.equal(full.attributes['data-outcome'],'Probability or sampled field');
 const card=highlights.find(r=>r.id===entry.id);assert.equal(card.category,'major-subfamily');assert.deepEqual(card.entryIds,[entry.id]);
 for(const h of highlights.filter(h=>[entry.id,'littlewood-full-symmetric-groups'].includes(h.id)))for(const p of h.proofs){
  const body=await read('dist/named-polynomials/notes/'+p.slug+'.html');
  assert.equal([...body.matchAll(/\bid="([^"]+)"/g)].filter(m=>m[1]===p.anchor).length,1,p.slug+'#'+p.anchor);
 }
});
