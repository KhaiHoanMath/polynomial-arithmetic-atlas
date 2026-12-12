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

test('every moved anchor has one destination and one working legacy alias', () => {
  const routes = new Map();
  for (const route of migration.audit.routes) {
    assert.ok(!routes.has(route.source), `Ambiguous old anchor ${route.source}`);
    routes.set(route.source, route);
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
  assert.equal(splitAliases.length + migration.audit.formerRoutes.length, routes.size, 'An untracked legacy alias was emitted for a split proof source');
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
  assert.equal(migration.audit.directoryItems,grouped.length+guides.length-members.size);
  assert.equal(migration.audit.collections,grouped.length);
  for(const id of members)assert.ok(guides.includes(id),id);
  const sitemap=await readFile(new URL('sitemap.xml',dist),'utf8');
  for(const c of grouped)assert.ok(sitemap.includes('/named-polynomials/collections/'+c.id+'.html</loc>'));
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
    assert.equal(expressions(html).length,count,chapter.slug+' formula count');
    assert.equal(new Set(anchors(html)).size,anchors(html).length,chapter.slug);
    for(const row of data.entries){
      assert.ok(!entries.has(row.id),row.id);
      entries.add(row.id);
      for(const target of row.sections)assert.equal(migration.pageAnchors.get(page)?.get(target.id),1,chapter.slug+'#'+target.id);
    }
  }
  assert.equal(entries.size,recordCount);
  assert.equal(slugs.size,chapterCount);
});
