// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Run after the site build: these checks compare the published proof fragments
// with the migration manifest made from the original, unsplit rendered sources.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile, readdir } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { elementRange, proofBody, proofFingerprint } from './family-organization.mjs';

const root = new URL('../', import.meta.url);
const dist = new URL('dist/', root);
const hash = value => createHash('sha256').update(value).digest('hex');
const expressions = html => [...html.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)].map(match => match[1]);
const anchors = html => [...html.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
const decodeAttribute = value => value.replace(/&(?:amp|quot|#39|lt|gt);/g, entity => ({ '&amp;': '&', '&quot;': '"', '&#39;': "'", '&lt;': '<', '&gt;': '>' })[entity]);
const attribute = (opening, name) => opening.match(new RegExp(`\\b${name}="([^"]*)"`))?.[1];
const partKey = (source, start) => `${source}:${start}`;
const sourcePage = source => `named-polynomials/notes/${source}.html`;
const origin = 'https://migration.test/';

async function htmlFiles(directory, prefix = '') {
  const entries = await readdir(directory, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    const path = prefix + entry.name;
    if (entry.isDirectory()) files.push(...await htmlFiles(new URL(entry.name + '/', directory), path + '/'));
    else if (entry.isFile() && entry.name.endsWith('.html')) files.push(path);
  }
  return files;
}

async function readMigration() {
  let audit;
  try {
    audit = JSON.parse(await readFile(new URL('.build/family-organization-audit.json', root), 'utf8'));
  } catch (error) {
    throw new Error('Build the site before running the family migration tests (missing or unreadable .build/family-organization-audit.json).', { cause: error });
  }
  const expected = new Map();
  for (const source of audit.sources) for (const part of source.parts) {
    const key = partKey(source.source, part.start);
    assert.ok(!expected.has(key), `Duplicate audit part ${key}`);
    expected.set(key, { ...part, source: source.source });
  }
  const chunks = new Map(), pageAnchors = new Map(), aliases = new Map(), staleLinks = [];
  const routeMap = new Map(audit.routes.map(route => [route.source, route]));
  for (const page of await htmlFiles(dist)) {
    const html = await readFile(new URL(page, dist), 'utf8');
    const counts = new Map();
    for (const id of anchors(html)) counts.set(id, (counts.get(id) ?? 0) + 1);
    pageAnchors.set(page, counts);
    for (const match of html.matchAll(/<div\b[^>]*\bdata-proof-source="[^"]+"[^>]*>/g)) {
      const source = attribute(match[0], 'data-proof-source');
      const rawStart = attribute(match[0], 'data-proof-start');
      assert.match(rawStart ?? '', /^(?:0|[1-9]\d*)$/, `Invalid proof offset on ${page}`);
      const key = partKey(source, Number(rawStart));
      const range = elementRange(html, match.index);
      const wrapper = html.slice(range.openEnd, range.endStart);
      const begins = [...wrapper.matchAll(/<!--family-proof-begin-->/g)];
      const ends = [...wrapper.matchAll(/<!--family-proof-end-->/g)];
      assert.equal(begins.length, 1, `Expected one original-content begin marker in ${key} (${page})`);
      assert.equal(ends.length, 1, `Expected one original-content end marker in ${key} (${page})`);
      const contentStart = begins[0].index + begins[0][0].length;
      assert.ok(ends[0].index >= contentStart, `Reversed original-content markers in ${key} (${page})`);
      const content = wrapper.slice(contentStart, ends[0].index);
      const tex = expressions(content);
      const wrapperTex = expressions(wrapper);
      const item = {
        page, fingerprint: proofFingerprint(content), expressions: tex.length,
        mathSha256: hash(tex.join('\n')), anchors: anchors(content),
        wrapperExpressions: wrapperTex.length, wrapperMathSha256: hash(wrapperTex.join('\n')),
        wrapperAnchors: anchors(wrapper)
      };
      const locations = chunks.get(key) ?? [];
      locations.push(item);
      chunks.set(key, locations);
    }
    for (const match of html.matchAll(/<[^>]+\bdata-moved-proof="[^"]*"[^>]*>/g)) {
      const id = attribute(match[0], 'id');
      const target = decodeAttribute(attribute(match[0], 'data-moved-proof'));
      const key = `${page}#${id}`;
      const locations = aliases.get(key) ?? [];
      locations.push(target);
      aliases.set(key, locations);
    }
    for (const match of html.matchAll(/\bhref="([^"]*)"/g)) {
      const href = decodeAttribute(match[1]);
      if (!href.includes('#') || /^(?:[a-z]+:|\/\/|\/)/i.test(href)) continue;
      const target = new URL(href, origin + page);
      const old = target.pathname.slice(1) + '#' + decodeURIComponent(target.hash.slice(1));
      if (routeMap.has(old)) staleLinks.push({ page, href, destination: routeMap.get(old).page });
    }
  }
  return { audit, expected, chunks, pageAnchors, aliases, staleLinks };
}

// Read each generated page once, and retain only integrity metadata rather than
// hundreds of megabytes of rendered KaTeX markup.
const migration = await readMigration();

test('every original proof body is partitioned without gaps or overlaps', () => {
  assert.ok(migration.audit.sources.length > 0, 'The migration must exercise actual split sources');
  const sources = new Set();
  for (const source of migration.audit.sources) {
    assert.ok(!sources.has(source.source), `Repeated source ${source.source}`);
    sources.add(source.source);
    assert.ok(source.parts.length > 0, `No retained parts for ${source.source}`);
    let end = 0, count = 0;
    for (const part of source.parts) {
      assert.equal(part.start, end, `Gap or overlap in ${source.source} at ${end}`);
      assert.ok(Number.isSafeInteger(part.end) && part.end > part.start, `Empty or invalid interval in ${source.source}`);
      assert.match(part.sha256, /^[a-f0-9]{64}$/);
      assert.match(part.fingerprint, /^[a-f0-9]{64}$/);
      assert.equal(part.family === null, part.page === sourcePage(source.source), `Incorrect compatibility owner for ${partKey(source.source, part.start)}`);
      end = part.end;
      count += part.expressions;
    }
    assert.equal(count, source.expressions, `Lost or duplicated source mathematics in ${source.source}`);
  }
});

test('each preserved source interval occurs exactly once across split and compatibility pages', () => {
  assert.equal(migration.chunks.size, migration.expected.size, 'The published proof interval inventory differs from the original source partition');
  for (const [key, locations] of migration.chunks) {
    assert.ok(migration.expected.has(key), `Untracked preserved proof interval ${key}`);
    assert.equal(locations.length, 1, `Proof interval ${key} appears ${locations.length} times: ${locations.map(item => item.page).join(', ')}`);
  }
  for (const [key, expected] of migration.expected) {
    const locations = migration.chunks.get(key);
    assert.ok(locations, `Missing preserved proof interval ${key}`);
    assert.equal(locations[0].page, expected.page, `Proof interval ${key} was published under the wrong owner`);
  }
});

test('all proof prose, coefficients and normalization data survive the migration', () => {
  for (const [key, expected] of migration.expected) {
    const actual = migration.chunks.get(key)?.[0];
    assert.ok(actual, `Missing ${key}`);
    assert.equal(actual.fingerprint, expected.fingerprint, `Changed source content in ${key} (${expected.page}); only link rebasing and presentation of source headings are permitted`);
  }
});

test('every ordered TeX expression and original anchor survives in its owning interval', () => {
  for (const [key, expected] of migration.expected) {
    const actual = migration.chunks.get(key)?.[0];
    assert.ok(actual, `Missing ${key}`);
    assert.equal(actual.expressions, expected.expressions, `Changed mathematics count in ${key}`);
    assert.equal(actual.mathSha256, expected.mathSha256, `Changed mathematics or expression order in ${key}`);
    assert.deepEqual(actual.anchors, expected.anchors, `Changed or reordered source anchors in ${key}`);
    assert.equal(actual.wrapperExpressions, expected.expressions, `Copied structural context added mathematics in ${key}`);
    assert.equal(actual.wrapperMathSha256, expected.mathSha256, `Copied structural context changed mathematics in ${key}`);
    assert.deepEqual(actual.wrapperAnchors, expected.anchors, `Copied structural context duplicated or added source anchors in ${key}`);
  }
});

test('every moved anchor has one destination and one working legacy alias', async () => {
  const collections=JSON.parse(await readFile(new URL('content/family-collections.json',root),'utf8'));
  const collectionRoutes=new Set(),collectionRoots=new Map();
  for(const collection of collections)for(const alias of collection.aliases??[]){
    const former='named-polynomials/collections/'+alias+'.html';
    const target='named-polynomials/collections/'+collection.id+'.html';
    collectionRoots.set(former+'#',{page:target,href:collection.id+'.html'});
    collectionRoutes.add(former+'#');
    for(const id of collection.members)collectionRoutes.add(former+'#guide-'+id);
  }
  const routes = new Map();
  for (const route of migration.audit.routes) {
    assert.ok(!routes.has(route.source), `Ambiguous old anchor ${route.source}`);
    routes.set(route.source, route);
    if(route.anchor===''){
      const rootRoute=collectionRoots.get(route.source);
      assert.ok(rootRoute,'an empty fragment is a declared overview-page alias: '+route.source);
      assert.equal(route.page,rootRoute.page);
      assert.ok(migration.pageAnchors.has(route.page),'the canonical overview exists');
      const former=await readFile(new URL(route.source.slice(0,-1),dist),'utf8');
      assert.ok(former.includes('href="'+rootRoute.href+'"'),'the compatibility overview has a direct canonical link');
      continue;
    }
    assert.equal(migration.pageAnchors.get(route.page)?.get(route.anchor), 1, `Destination anchor is missing or duplicated: ${route.page}#${route.anchor}`);
    assert.equal(migration.aliases.get(route.source)?.length, 1, `Legacy alias is missing or duplicated: ${route.source}`);
    const target = new URL(migration.aliases.get(route.source)[0], origin + route.source.split('#')[0]);
    assert.equal(target.origin, new URL(origin).origin, `Legacy alias leaves the site: ${route.source}`);
    assert.equal(target.pathname.slice(1), route.page, `Legacy alias points to the wrong page: ${route.source}`);
    assert.equal(decodeURIComponent(target.hash.slice(1)), route.anchor, `Legacy alias points to the wrong anchor: ${route.source}`);
    assert.equal(target.search, '', `Unexpected query on legacy alias ${route.source}`);
  }
  for (const [key, part] of migration.expected) if (part.family !== null) {
    for (const anchor of part.anchors) {
      const old = `${sourcePage(part.source)}#${anchor}`;
      const route = routes.get(old);
      assert.ok(route, `No route for moved anchor ${old} in ${key}`);
      assert.equal(route.page, part.page, `Route disagrees with proof ownership for ${old}`);
      assert.equal(route.anchor, anchor);
    }
  }
  const splitSources = new Set(migration.audit.sources.map(source => sourcePage(source.source)));
  const splitAliases = [...migration.aliases.keys()].filter(key => splitSources.has(key.split('#')[0]));
  assert.deepEqual(new Set(routes.keys()),new Set([...splitAliases,...migration.audit.formerRoutes,...collectionRoutes]),'every route belongs to a preserved proof, an explicitly retired result or a declared overview alias');
});

test('generated internal links go directly to moved proof sections', () => {
  assert.deepEqual(migration.staleLinks, [], 'Internal links should use the new proof destinations rather than a legacy alias');
});

test('fingerprints ignore permitted presentation changes but detect mathematical and scope changes', () => {
  const original = '<h3 id="scope">Scope</h3><p>Fix q≠0. <a href="old.html#proof">Proof</a><math><annotation encoding="application/x-tex">q^2+1</annotation></math></p>';
  const presented = original.replaceAll('h3', 'h2').replace('<h2', '<h2 data-original-proof-heading hidden aria-hidden="true"').replace('old.html#proof', '../notes/new.html#proof');
  assert.equal(proofFingerprint(presented), proofFingerprint(original));
  for (const changed of [original.replace('q≠0', 'q∈C'), original.replace('q^2+1', 'q^2-1'), original.replace('id="scope"', 'id="other"')]) {
    assert.notEqual(proofFingerprint(changed), proofFingerprint(original));
  }
});

test('proof extraction keeps nested elements and excludes adjacent content', () => {
  const body = '<h2 id="a">A</h2><div><div>Nested</div><p>Tail</p></div>';
  const html = `<header>Outside</header><div class="prose-page named-proof-body" id="proof">${body}</div><div id="after">After</div>`;
  const extracted = proofBody(html);
  assert.equal(extracted.html, body);
  assert.equal(html.slice(extracted.end), '<div id="after">After</div>');
  const nested = elementRange(body, body.indexOf('<div>'));
  assert.equal(body.slice(nested.start, nested.end), '<div><div>Nested</div><p>Tail</p></div>');
  assert.throws(() => elementRange('<div>Unclosed', 0), /Unclosed div/);
});

test('secondary splits preserve previously shared family URLs and all current ownership',async()=>{
  const {audit}=migration;
  assert.deepEqual(audit.unassignedNotes,[]);
  assert.deepEqual(audit.unassignedRecords,[]);
  assert.equal(audit.mappedRecords,audit.scopedRecords);
  assert.equal(new Set(audit.formerRoutes).size,audit.formerRoutes.length);
  for(const source of audit.formerRoutes)assert.equal(migration.aliases.get(source)?.length,1,source);
  const sitemap=await readFile(new URL('sitemap.xml',dist),'utf8');
  for(const archive of audit.archives){
    const html=await readFile(new URL(archive,dist),'utf8');
    assert.ok(html.includes('content="noindex,follow"'),archive);
    assert.ok(!sitemap.includes('/'+archive+'</loc>'),archive);
  }
  assert.ok(sitemap.includes('/named-polynomials/families/hahn.html</loc>'));
});

test('every family guide has one directory home and a return link to its overview',async()=>{
  const directory=await readFile(new URL('named-polynomials/proofs.html',dist),'utf8');
  const grouped=JSON.parse(await readFile(new URL('content/family-collections.json',root),'utf8'));
  const members=new Set();
  for(const c of grouped){
    assert.ok(directory.includes('href="collections/'+c.id+'.html"'),c.id);
    const path='named-polynomials/collections/'+c.id+'.html';
    const overview=await readFile(new URL(path,dist),'utf8');
    assert.ok(overview.includes('data-collection="'+c.id+'"'));
    for(const id of c.members){
      assert.ok(!members.has(id),id+' has only one overview');
      members.add(id);
      assert.ok(overview.includes('id="guide-'+id+'"'),id);
      const guide=await readFile(new URL('named-polynomials/families/'+id+'.html',dist),'utf8');
      assert.ok(guide.includes('href="../collections/'+c.id+'.html#guide-'+id+'"'),id);
    }
    const scopes=[...overview.matchAll(/#scope-([^"]+)"/g)].map(m=>m[1]);
    assert.equal(new Set(scopes).size,scopes.length,c.id+' has no duplicate records');
  }
  const guides=[...directory.matchAll(/<li data-family-card\b[\s\S]*?<\/li>/g)]
    .flatMap(m=>[...m[0].matchAll(/href="families\/([^"]+)\.html"/g)].map(a=>a[1]));
  assert.equal(new Set(guides).size,guides.length);
  assert.equal(guides.length,migration.audit.families);
  assert.equal(members.size,migration.audit.families,'every actual polynomial family belongs to one related-family collection');
  assert.equal(migration.audit.directoryItems,grouped.length,'the directory contains related-family collections without loose family headings');
  assert.equal(migration.audit.collections,grouped.length);
  for(const id of members)assert.ok(guides.includes(id),id);
  const sitemap=await readFile(new URL('sitemap.xml',dist),'utf8');
  for(const c of grouped)assert.ok(sitemap.includes('/named-polynomials/collections/'+c.id+'.html</loc>'));
});

test('merged overview and retired highlight URLs still reach their canonical family scopes',async()=>{
  const routeMap=new Map(migration.audit.routes.map(route=>[route.source,route]));
  const collections=JSON.parse(await readFile(new URL('content/family-collections.json',root),'utf8'));
  for(const collection of collections)for(const alias of collection.aliases??[]){
    const former='named-polynomials/collections/'+alias+'.html';
    const page=await readFile(new URL(former,dist),'utf8');
    assert.ok(migration.audit.archives.includes(former));
    for(const id of collection.members){
      const anchor='guide-'+id;
      assert.equal(routeMap.get(former+'#'+anchor)?.page,'named-polynomials/collections/'+collection.id+'.html');
      assert.ok(page.includes('id="'+anchor+'" data-moved-proof="'+collection.id+'.html#'+anchor+'"'));
    }
  }
  const catalogue=await readFile(new URL('named-polynomials.html',dist),'utf8');
  const contribution=await readFile(new URL('named-polynomials/contributions.html',dist),'utf8');
  for(const file of (await readdir(new URL('content/',root))).filter(name=>/^family-organization.*\.json$/.test(name))){
    const configuration=JSON.parse(await readFile(new URL('content/'+file,root),'utf8'));
    for(const family of configuration.families??[])for(const former of family.formerHighlights??[]){
      const target='named-polynomials/families/'+family.id+'.html';
      for(const id of [former.id,...(former.aliases??[])])for(const from of [target,'named-polynomials.html','named-polynomials/contributions.html']){
        const route=routeMap.get(from+'#result-'+id);
        assert.equal(route?.page,target,'older result link keeps its owning family: '+id);
        assert.ok(former.entryIds.includes(route?.anchor.replace(/^scope-/,'')),'older result link reaches its exact scope: '+id);
      }
      for(const page of [catalogue,contribution])assert.ok(!page.includes('data-highlight-id="'+former.id+'"'),'removed result is not advertised as a selected classification');
    }
  }
});

for(const [manifestFile,recordCount,chapterCount] of [
 ['galois-action-chapters',39,27],
 ['galois-ii-chapters',70,36]
])test(manifestFile+' has precise destinations and one published copy of each argument',async()=>{
  const manifest=JSON.parse(await readFile(new URL('scripts/'+manifestFile+'.json',root),'utf8'));
  const entries=new Set(),slugs=new Set();
  for(const chapter of manifest.chapters){
    assert.ok(!slugs.has(chapter.slug));
    slugs.add(chapter.slug);
    const folder='content/named-updates/'+manifest.folder+'/';
    const data=JSON.parse(await readFile(new URL(folder+chapter.manifest,root),'utf8'));
    const page=sourcePage(chapter.slug);
    const body=await readFile(new URL(page,dist),'utf8');
    const html=proofBody(body).html;
    const original=await readFile(new URL(folder+data.proofFiles[0],root),'utf8');
    assert.doesNotMatch(html,/katex-error|⟦\d+⟧|href="[^"]*[\s–][^"]*"/);
    const count=[...original.matchAll(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g)].length;
    assert.ok(count>0,chapter.slug);
    const partition=migration.audit.sources.find(source=>source.source===chapter.slug);
    const preserved=partition?.parts.map(part=>migration.chunks.get(partKey(chapter.slug,part.start))?.[0]);
    if(preserved)assert.ok(preserved.every(Boolean),chapter.slug+' retains every published source interval');
    const actualCount=preserved?preserved.reduce((total,part)=>total+part.expressions,0):expressions(html).length;
    const actualAnchors=preserved?preserved.flatMap(part=>part.anchors):anchors(html);
    assert.equal(actualCount,count,chapter.slug+' formula count across its canonical source intervals');
    assert.equal(new Set(actualAnchors).size,actualAnchors.length,chapter.slug+' has no repeated original source anchor');
    for(const row of data.entries){
      assert.ok(!entries.has(row.id),row.id);
      entries.add(row.id);
      for(const target of row.sections){
        const moved=migration.audit.routes.find(route=>route.source===page+'#'+target.id);
        assert.equal(migration.pageAnchors.get(moved?.page??page)?.get(moved?.anchor??target.id),1,chapter.slug+'#'+target.id+' reaches its owning proof');
        assert.equal(migration.pageAnchors.get(page)?.get(target.id),1,chapter.slug+'#'+target.id+' preserves its original URL');
      }
    }
  }
  assert.equal(entries.size,recordCount);
  assert.equal(slugs.size,chapterCount);
});

test('proof introductions, section lists and return links agree with the family and method indices',async()=>{
  const load=async name=>JSON.parse(await readFile(new URL('content/'+name+'.json',root),'utf8'));
  const [edition,results,topics]=await Promise.all(['note-edition','family-highlights','method-guides'].map(load));
  const notes=new Map(),applications=new Set(),methods=new Set();
  const recordLinks=(page,links,targets)=>{
    for(const [,id] of page.matchAll(links))targets.add(id);
  };
  for(const page of migration.pageAnchors.keys()){
    if(!page.startsWith('named-polynomials/notes/'))continue;
    const html=await readFile(new URL(page,dist),'utf8');
    if(!html.includes('<body class="inner proof-note">'))continue;
    const prefix=html.slice(0,html.indexOf('named-proof-body'));
    const slug=page.split('/').pop().slice(0,-5);
    notes.set(slug,prefix);
    assert.doesNotMatch(prefix,/Complete statements and proofs, with precise parameter ranges|Statements, exceptions and proofs for |Exact family statement and deduction from the shared proof/,slug);
    assert.match(prefix,/href="\.\.\/proofs\.html"/,slug);
    const toc=prefix.match(/<nav class="named-note-toc"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
    if(toc){
      const links=[...toc.matchAll(/<li><a href="#([^"]+)"/g)].map(m=>m[1]);
      assert.ok(links.length>=2,slug+' needs no one-item outline');
      assert.equal(new Set(links).size,links.length,slug);
      assert.equal(links.length>6,toc.includes('<details>'),slug);
      for(const id of links)assert.equal(migration.pageAnchors.get(page).get(id),1,slug+'#'+id);
    }
    const backlinks=prefix.match(/<nav class="note-links"[^>]*>([\s\S]*?)<\/nav>/)?.[1]??'';
    const jump=prefix.match(/class="note-skip" href="#([^"]+)"/)?.[1];
    if(jump){
      assert.equal(migration.pageAnchors.get(page).get(jump),1,slug);
      assert.ok(proofBody(html).opening.includes('id="'+jump+'"'),slug);
    }
    const cards=new Set();
    recordLinks(backlinks,/href="\.\.\/contributions\.html#result-([^"]+)"/g,cards);
    const methodsHere=new Set();
    recordLinks(backlinks,/href="\.\.\/\.\.\/methods\.html#application-([^"]+)"/g,methodsHere);
    assert.deepEqual(cards,methodsHere,slug);
    for(const id of cards)applications.add(id);
    recordLinks(backlinks,/href="\.\.\/\.\.\/methods\.html#method-([^"]+)"/g,methods);
  }
  assert.equal(notes.size,migration.audit.proofNotes);
  assert.deepEqual(applications,new Set(results.map(r=>r.id)));
  assert.deepEqual(methods,new Set(topics.flatMap(g=>g.guides.map(m=>m.id))));
  for(const [slug,edit] of Object.entries(edition)){
    const html=notes.get(slug);
    assert.ok(html,slug);
    if(edit.lead)assert.ok(html.includes('class="page-summary note-lead"'),slug);
    if(edit.title){
      const title=decodeAttribute(html.match(/<title>(.*?)<\/title>/)?.[1]??'');
      assert.equal(title,edit.title+' · Polynomial Arithmetic Atlas',slug);
    }
    for(const target of edit.see??[])assert.ok(html.includes('href="'+target.slug+'.html"'),slug);
  }
});

test('documented corrections have exact sources, stable anchors and visible mathematical conclusions',async()=>{
  const {correctedProof}=await import('./named-polynomial-updates.mjs');
  const changes=JSON.parse(await readFile(new URL('content/note-corrections.json',root),'utf8'));
  for(const [path,rows] of Object.entries(changes)){
    const source=await readFile(new URL('content/named-updates/'+path,root),'utf8');
    const corrected=correctedProof(path,source);
    assert.deepEqual(anchors(source),anchors(corrected),path);
    for(const row of rows){
      assert.ok(corrected.includes(row.revision),path);
      assert.throws(()=>correctedProof(path,source.replace(row.source,'')),/unique source passage/);
    }
    assert.throws(()=>correctedProof(path,source+source),/unique source passage/);
  }
  const published=slug=>readFile(new URL(sourcePage(slug),dist),'utf8');
  const taylor=await published('taylor-local-and-radical-tests');
  assert.match(taylor,/total sign can be trivial/);
  assert.match(taylor,/Moree, Lemmas 1 and 2/);
  assert.doesNotMatch(taylor,/For quadratic and .*? fields the only possible nontrivial intersection/);
  const descent=await published('denominator-reversal-hypergeometric-rational-compositions');
  assert.match(descent,/Why the specialization condition matters/);
  assert.match(descent,/their generic degrees|the generic degrees/);
  assert.match(descent,/Reversing again gives irreducibility/);
  const octic=await published('integer-reciprocal-octics-quartic-octic-complete-factorization');
  assert.doesNotMatch(octic,/Complete factorization of every integer octic/);
  assert.match(octic,/The octics obtained by substituting a square/);
  assert.match(await published('littlewood-full-symmetric-groups'),/assumes a fixed nonconstant law/);
  assert.doesNotMatch(await published('necklace-2pq-complete'),/at every index 2pq/);
});
