// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Run after the site build. These gates protect theorem scope, source fidelity,
// family ownership and the complete compatibility routes of the former note.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {elementRange, proofBody, proofFingerprint} from './family-organization.mjs';
import {
  readCompleteCatalogueRecords, completeRecordLinks, decodeAttribute, attribute,
} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-15-coefficient-fields/';
const manuscript = 'literature/manuscripts/2026-12-15-coefficient-fields/';
const oldFolder = 'content/named-updates/2026-12-14-rudin-shapiro-completion/';
const oldManuscript = 'literature/manuscripts/2026-12-14-rudin-shapiro-completion/';
const read = path => readFile(new URL(path, root), 'utf8');
const bytes = path => readFile(new URL(path, root));
const json = async path => JSON.parse(await read(path));
const sha = value => createHash('sha256').update(value).digest('hex');
const origin = 'https://atlas.test/';
const notePage = slug => 'named-polynomials/notes/' + slug + '.html';
const familyPage = id => 'named-polynomials/families/' + id + '.html';
const normalTex = value => decodeAttribute(value).replace(/\s+/gu, ' ').trim();
const sourceTex = text => [...text.matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)]
  .map(match => normalTex(match[1] ?? match[2]));
const annotations = html => [...html.matchAll(/<annotation\b[^>]*\bencoding="application\/x-tex"[^>]*>([\s\S]*?)<\/annotation>/g)]
  .map(match => match[1]);
const ids = html => [...html.matchAll(/\bid="([^"]+)"/g)].map(match => decodeAttribute(match[1]));
const countId = (html, id) => ids(html).filter(value => value === id).length;
const links = (html, page) => [...html.matchAll(/\bhref="([^"]*)"/g)]
  .map(match => new URL(decodeAttribute(match[1]), origin + page));
const pages = new Map();
const built = page => {
  if (!pages.has(page)) pages.set(page, read('dist/' + page));
  return pages.get(page);
};

const expectedOwners = new Map([
  ['rudinshapiro-totally-real-compositions', 'rudin-shapiro'],
  ['rudinshapiro-gaussian-compositions', 'rudin-shapiro'],
  ['littlewood-dyadic-totally-real-factors', 'littlewood'],
  ['newman-nonreciprocal-cm-factors', 'newman'],
  ['prime-power-phase-cm-factors', 'prime-power-phase'],
]);
const expectedSlugs = [
  'rudin-shapiro-fields', 'rudin-shapiro-gaussian', 'rudin-shapiro-arithmetic',
  'littlewood-totally-real-factors', 'newman-cm-factors',
  'prime-power-phase-cm', 'autocorrelation-descent',
];
// These pins preserve the supplied payload and the pre-edition selection,
// while permitting a different visual ordering of the highlight groups.
const originalManifestSha = 'd48d8bc676c29caadfa0114a1cf681133f8e49f67377fa731e1b86ce0d87fbcc';
const highlightSelectionSha = '376433d10a04fa042649de48aa2e5888d426f96570b1cfe6cd2e554443a94c1f';
let recordsPromise, editionPromise, sourceMapPromise, auditPromise;
const records = () => recordsPromise ??= readCompleteCatalogueRecords(root);
const sourceMap = () => sourceMapPromise ??= json(folder + 'source-map.json');
const audit = () => auditPromise ??= json('.build/family-organization-audit.json');
const edition = () => editionPromise ??= (async () => {
  const metadata = await json(folder + 'chapters.json');
  const chapters = await Promise.all(metadata.chapters.map(async chapter => ({
    ...chapter, manifestData: await json(folder + chapter.manifest),
  })));
  return {chapters, entries: chapters.flatMap(chapter => chapter.manifestData.entries)};
})();

test('five coefficient-field records prove their exact factor scopes without promoting Galois groups', async () => {
  const [{chapters, entries}, rows] = await Promise.all([edition(), records()]);
  assert.equal(entries.length, 5);
  assert.deepEqual(entries.map(entry => entry.id).sort(), [...expectedOwners.keys()].sort());
  for (const chapter of chapters) for (const entry of chapter.manifestData.entries) {
    assert.equal(entry.irreducibilityStatus, 'Proved', entry.id);
    assert.equal(entry.galoisStatus, 'Not determined', entry.id);
    const record = rows.get(entry.id);
    assert.ok(record, 'Published complete record: ' + entry.id);
    assert.equal(record.irr, 'Proved', entry.id);
    assert.equal(record.gal, 'Not determined', entry.id);
    assert.equal(record.guide, expectedOwners.get(entry.id), entry.id);
    assert.equal(record.page, familyPage(expectedOwners.get(entry.id)), entry.id);
    const published = await built(notePage(chapter.slug));
    for (const section of entry.sections) {
      assert.equal(countId(published, section.id), 1, chapter.slug + '#' + section.id);
      assert.ok(completeRecordLinks(record).some(link =>
        link === '/' + notePage(chapter.slug) + '#' + section.id),
      entry.id + ' links directly to its complete theorem section');
    }
  }
  const original = rows.get('rudinshapiro-polynomials');
  assert.equal(original?.irr, 'Proved');
  assert.equal(original?.gal, 'Partial');
  assert.equal(original?.guide, 'rudin-shapiro');
});

test('the exact 53 original Partial records retain their full catalogue status', async () => {
  const [remaining, rows] = await Promise.all([
    json(oldManuscript + 'remaining-partial-scopes.json'), records(),
  ]);
  assert.equal(remaining.partial_after, 53);
  assert.equal(remaining.rows.length, 53);
  assert.deepEqual(
    [...rows.values()].filter(row => row.irr === 'Partial').map(row => row.id).sort(),
    remaining.rows.map(row => row.id).sort(),
    'Coefficient-field preservation cannot complete an unresolved original base scope',
  );
});

test('all 176 first-glance selections remain unchanged and prove both columns', async () => {
  const [highlights, rows, migration] = await Promise.all([
    json('content/family-highlights.json'), records(), audit(),
  ]);
  assert.equal(highlights.length, 176);
  assert.equal(migration.highlights, 176);
  const selection = highlights.map(item => [item.id, [...item.entryIds].sort()])
    .sort((a, b) => a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0);
  assert.equal(sha(JSON.stringify(selection)), highlightSelectionSha,
    'The established highlight IDs and their exact record selections are unchanged');
  for (const highlight of highlights) for (const id of highlight.entryIds) {
    assert.equal(expectedOwners.has(id), false, id + ' is not a complete-group headline');
    assert.equal(rows.get(id)?.irr, 'Proved', highlight.id + ': ' + id);
    assert.equal(rows.get(id)?.gal, 'Proved', highlight.id + ': ' + id);
  }
  for (const page of ['named-polynomials.html', 'named-polynomials/contributions.html']) {
    const html = await built(page);
    const published = [...html.matchAll(/\bdata-highlight-id="([^"]+)"/g)].map(match => match[1]);
    assert.deepEqual(published.sort(), highlights.map(item => item.id).sort(), page);
  }
});

test('seven complete notes preserve source hashes, every ordered TeX expression and every anchor', async () => {
  const [map, {chapters}] = await Promise.all([sourceMap(), edition()]);
  assert.equal(map.chapters.length, 7);
  assert.deepEqual(map.chapters.map(chapter => chapter.slug).sort(), [...expectedSlugs].sort());
  assert.deepEqual(chapters.map(chapter => chapter.slug).sort(), [...expectedSlugs].sort());
  assert.ok(map.mathematical_expressions > 1000);
  assert.equal(map.mathematical_expressions,
    map.chapters.reduce((sum, chapter) => sum + chapter.mathematical_expressions, 0));
  const allAnchors = [];
  for (const chapter of map.chapters) {
    assert.equal(chapter.source, manuscript + 'edited/' + chapter.slug + '.md');
    assert.equal(chapter.html, folder + chapter.slug + '.html');
    const [source, html, published] = await Promise.all([
      read(chapter.source), read(chapter.html), built(notePage(chapter.slug)),
    ]);
    assert.equal(sha(source), chapter.source_sha256, chapter.source);
    assert.equal(sha(html), chapter.html_sha256, chapter.html);
    const expected = sourceTex(source);
    assert.equal(expected.length, chapter.mathematical_expressions, chapter.slug);
    assert.deepEqual(sourceTex(html), expected, chapter.slug + ': source-to-HTML TeX order');
    // Match Python json.dumps(list, ensure_ascii=False) used in the source map.
    const serialized = '[' + expected.map(value => JSON.stringify(value)).join(', ') + ']';
    assert.equal(sha(serialized), chapter.ordered_math_sha256, chapter.slug + ': ordered TeX hash');
    const body = proofBody(published).html;
    assert.deepEqual(annotations(body).map(normalTex), expected,
      chapter.slug + ': source-to-published KaTeX annotation order');
    assert.equal([...published.matchAll(/<h1\b/g)].length, 1, chapter.slug + ': one page title');
    assert.doesNotMatch(published, /katex-error|[\x00-\x08\x0b\x0c\x0e-\x1f]/, chapter.slug);
    assert.equal(new Set(chapter.anchors).size, chapter.anchors.length, chapter.slug);
    assert.deepEqual(ids(html), chapter.anchors, chapter.slug + ': source-map anchor order');
    for (const anchor of chapter.anchors) {
      assert.equal(countId(body, anchor), 1, chapter.slug + ': proof anchor ' + anchor);
      assert.equal(countId(published, anchor), 1, chapter.slug + ': page anchor ' + anchor);
    }
    allAnchors.push(...chapter.anchors);
  }
  assert.equal(new Set(allAnchors).size, allAnchors.length, 'The seven notes have distinct anchors');
  assert.equal(map.anchor_count, allAnchors.length);
});

test('the immutable source manifest still identifies all 24 unchanged supplied payloads', async () => {
  const map = await sourceMap();
  const original = map.original_source_manifest;
  assert.equal(original.files, 24);
  assert.equal(original.verified, true);
  assert.equal(original.path, manuscript + 'original/manifest.json');
  assert.equal(original.sha256, originalManifestSha);
  const raw = await bytes(original.path);
  assert.equal(sha(raw), originalManifestSha);
  const manifest = JSON.parse(raw.toString('utf8'));
  assert.equal(Object.keys(manifest).length, 24);
  let total = 0;
  for (const [path, record] of Object.entries(manifest)) {
    const content = await bytes(manuscript + 'original/' + path);
    assert.equal(content.length, record.bytes, path);
    assert.equal(sha(content), record.sha256, path);
    total += content.length;
  }
  assert.equal(total, original.payload_bytes);
});

test('the former compound Rudin–Shapiro proof is partitioned losslessly among three families', async () => {
  const migration = await audit();
  assert.deepEqual(migration.unassignedRecords, []);
  assert.deepEqual(migration.unassignedNotes, []);
  assert.equal(migration.mappedRecords, migration.scopedRecords);
  const sources = migration.sources.filter(source => source.source === 'rudin-shapiro-complete');
  assert.equal(sources.length, 1);
  const source = sources[0];
  assert.equal(source.expressions, 1012);
  assert.deepEqual([...new Set(source.parts.map(part => part.family).filter(Boolean))].sort(),
    ['littlewood', 'prime-power-phase', 'rudin-shapiro']);
  assert.equal(source.parts.reduce((sum, part) => sum + part.expressions, 0), 1012);
  const destinations = new Set(source.parts.map(part => part.page));
  const actual = new Map();
  for (const page of destinations) {
    const html = await built(page);
    for (const match of html.matchAll(/<div\b[^>]*\bdata-proof-source="rudin-shapiro-complete"[^>]*>/g)) {
      const offset = attribute(match[0], 'data-proof-start');
      assert.match(offset ?? '', /^(?:0|[1-9]\d*)$/, page);
      const range = elementRange(html, match.index);
      const wrapper = html.slice(range.openEnd, range.endStart);
      const begins = [...wrapper.matchAll(/<!--family-proof-begin-->/g)];
      const ends = [...wrapper.matchAll(/<!--family-proof-end-->/g)];
      assert.equal(begins.length, 1, page + ':' + offset);
      assert.equal(ends.length, 1, page + ':' + offset);
      const start = begins[0].index + begins[0][0].length;
      assert.ok(ends[0].index >= start);
      const content = wrapper.slice(start, ends[0].index);
      const tex = annotations(content);
      assert.deepEqual(annotations(wrapper), tex, 'Copied context introduces no additional mathematics');
      assert.deepEqual(ids(wrapper), ids(content), 'Copied context introduces no duplicate source IDs');
      const values = actual.get(Number(offset)) ?? [];
      values.push({page, fingerprint: proofFingerprint(content), tex, anchors: ids(content)});
      actual.set(Number(offset), values);
    }
  }
  assert.equal(actual.size, source.parts.length, 'Every audited interval has one published occurrence');
  let cursor = 0;
  const reconstructed = [];
  for (const part of source.parts) {
    assert.equal(part.start, cursor, 'No gap or overlap in the retained source');
    assert.ok(Number.isSafeInteger(part.end) && part.end > part.start);
    cursor = part.end;
    const occurrences = actual.get(part.start);
    assert.equal(occurrences?.length, 1, 'Exactly one interval at ' + part.start);
    const published = occurrences[0];
    assert.equal(published.page, part.page);
    assert.equal(published.fingerprint, part.fingerprint, 'Source prose and coefficients are preserved');
    assert.equal(published.tex.length, part.expressions);
    assert.equal(sha(published.tex.join('\n')), part.mathSha256, 'TeX order at ' + part.start);
    assert.deepEqual(published.anchors, part.anchors, 'Anchor order at ' + part.start);
    reconstructed.push(...published.tex.map(normalTex));
  }
  const originalTex = sourceTex(await read(oldFolder + 'rudin-shapiro-complete.html'));
  assert.equal(originalTex.length, 1012);
  assert.deepEqual(reconstructed, originalTex, 'All 1012 original mathematical expressions retain source order');
});

test('old theorem anchors resolve once to their correct new family proof', async () => {
  const migration = await audit();
  const source = migration.sources.find(item => item.source === 'rudin-shapiro-complete');
  assert.ok(source);
  const former = notePage(source.source);
  const legacy = await built(former);
  const routeBySource = new Map();
  for (const route of migration.routes.filter(route => route.source.startsWith(former + '#'))) {
    assert.equal(routeBySource.has(route.source), false, route.source);
    routeBySource.set(route.source, route);
  }
  const aliases = new Map();
  for (const match of legacy.matchAll(/<[^>]+\bdata-moved-proof="[^"]*"[^>]*>/g)) {
    const id = attribute(match[0], 'id');
    const values = aliases.get(id) ?? [];
    values.push(attribute(match[0], 'data-moved-proof'));
    aliases.set(id, values);
  }
  for (const part of source.parts) {
    const page = await built(part.page);
    for (const anchor of part.anchors) {
      assert.equal(countId(page, anchor), 1, part.page + '#' + anchor);
      if (part.family === null) {
        assert.equal(part.page, former);
        continue;
      }
      const route = routeBySource.get(former + '#' + anchor);
      assert.ok(route, anchor + ' has a compatibility route');
      assert.equal(route.page, part.page, anchor);
      assert.equal(route.anchor, anchor);
      assert.equal(countId(legacy, anchor), 1, 'One former anchor: ' + anchor);
      assert.equal(aliases.get(anchor)?.length, 1, 'One legacy alias: ' + anchor);
      const target = new URL(aliases.get(anchor)[0], origin + former);
      assert.equal(target.origin, new URL(origin).origin);
      assert.equal(target.pathname.slice(1), part.page);
      assert.equal(decodeURIComponent(target.hash.slice(1)), anchor);
      assert.equal(target.search, '');
    }
  }
  const expectedRoutes = {
    'rudin-shapiro-theorem': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-rigidity': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-local': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-reciprocal': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-completion': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-dyadic': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-full-dilations': 'rudin-shapiro-rational-proof',
    'rudin-shapiro-input-powers': 'littlewood-rational-power-preservation',
    'rudin-shapiro-strong-factors': 'littlewood-rational-power-preservation',
    'rudin-shapiro-littlewood-probability': 'littlewood-rational-power-preservation',
    'littlewood-length-boundary': 'littlewood-rational-power-preservation',
    'totally-real-strong-factors': 'littlewood-rational-power-preservation',
    'prime-power-phase-alphabets': 'prime-power-phase-cyclotomic',
    'prime-characteristic-weight': 'prime-power-phase-cyclotomic',
    'cyclotomic-phase-descent': 'prime-power-phase-cyclotomic',
    'cyclotomic-phase-strong-factors': 'prime-power-phase-cyclotomic',
  };
  for (const [anchor, slug] of Object.entries(expectedRoutes))
    assert.equal(routeBySource.get(former + '#' + anchor)?.page, notePage(slug), anchor);
});

test('Newman and phase families have collection homes and four family guides reach the shared method', async () => {
  const [collections, organization] = await Promise.all([
    json('content/family-collections.json'),
    json('content/family-organization-coefficient-fields-20261215.json'),
  ]);
  for (const id of ['newman', 'prime-power-phase']) {
    const owners = collections.filter(collection => collection.members.includes(id));
    assert.equal(owners.length, 1, id + ' has one collection home');
    const page = 'named-polynomials/collections/' + owners[0].id + '.html';
    const html = await built(page);
    assert.equal(countId(html, 'guide-' + id), 1, id);
    assert.ok(links(html, page).some(link => link.pathname === '/' + familyPage(id)), id);
  }
  const method = familyPage('autocorrelation-descent');
  const methodHtml = await built(method);
  assert.ok(links(methodHtml, method).some(link =>
    link.pathname === '/' + notePage('autocorrelation-descent')));
  for (const id of ['rudin-shapiro', 'littlewood', 'newman', 'prime-power-phase']) {
    const family = organization.families.find(item => item.id === id);
    assert.ok(family?.shared.includes('autocorrelation-descent'), id);
    const page = familyPage(id);
    assert.ok(links(await built(page), page).some(link => link.pathname === '/' + method),
      id + ' links to the common method guide');
  }
});

test('validation and deployment require the coefficient-field replay, source check and regression', async () => {
  const job = (workflow, name) => {
    assert.match(name, /^[a-z0-9-]+$/);
    const match = workflow.match(new RegExp('^  ' + name +
      ':\\s*\\n([\\s\\S]*?)(?=^  [A-Za-z0-9_-]+:\\s*(?:\\n|$)|(?![\\s\\S]))', 'm'));
    assert.ok(match, 'Required workflow job: ' + name);
    return match[1];
  };
  for (const file of ['validate.yml', 'pages.yml']) {
    const workflow = await read('.github/workflows/' + file);
    assert.match(job(workflow, 'coefficient-fields-20261215'),
      /\brun:\s*python -B scripts\/coefficient_fields_20261215\/verify_all\.py(?:\s|$)/);
    const build = job(workflow, file === 'pages.yml' ? 'build' : 'validate');
    assert.match(build, /\bpython -B scripts\/coefficient_fields_20261215\/render_sources\.py --check(?:\s|$)/);
    assert.match(build, /\bnode\b[^\n]*--test\b[^\n]*\bscripts\/coefficient-fields-edition\.test\.mjs\b/);
    if (file === 'pages.yml') {
      const deploy = job(workflow, 'deploy');
      const dependencies = deploy.match(/^\s+needs:\s*\[([\s\S]*?)\]/m);
      assert.ok(dependencies, 'Deployment has explicit required jobs');
      const names = dependencies[1].split(',').map(name => name.trim());
      assert.ok(names.includes('coefficient-fields-20261215'), 'Deployment requires the new exact replay');
      assert.ok(names.includes('build'), 'Deployment requires rendered-source and regression checks');
    }
  }
});
