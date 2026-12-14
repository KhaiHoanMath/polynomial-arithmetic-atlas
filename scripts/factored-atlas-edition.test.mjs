// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// These regressions guard domains, joint-field statements and family ownership.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {readCompleteCatalogueRecords, decodeAttribute} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-14-factored-atlas/';
const read = path => readFile(new URL(path, root), 'utf8');
const json = async path => JSON.parse(await read(path));
const [edition, organization, sourceMap, scopeAudit, highlights] = await Promise.all([
  json(folder+'chapters.json'), json('content/family-organization-factored-20261214.json'),
  json(folder+'source-map.json'),
  json('literature/manuscripts/2026-12-14-factored-atlas/report/Factored_Atlas_scope_manifest_2026-12-14.json'),
  json('content/family-highlights.json')
]);
const manifests = new Map(await Promise.all(edition.chapters.map(async chapter =>
  [chapter.slug, await json(folder+chapter.manifest)])));
const entries = [...manifests.values()].flatMap(manifest => manifest.entries);
const selected = new Set(highlights.flatMap(result => result.entryIds));
let recordsPromise;
const records = () => recordsPromise ??= readCompleteCatalogueRecords(root);
const compact = text => text.replace(/\s+/g, '');
const entry = id => {
  const row = entries.find(row => row.id === id);
  assert.ok(row, 'Complete record: '+id);
  return row;
};
const hasMath = (text, expected) => assert.ok(compact(text).includes(compact(expected)), expected);

test('ten new records determine both columns in explicit scopes', async () => {
  assert.equal(entries.length, 10);
  assert.equal(new Set(entries.map(row => row.id)).size, 10);
  const rows = await records();
  for (const row of entries) {
    for (const key of ['definition','field','irreducibility','galois','attribution','review']) {
      assert.ok(row[key]?.trim(), row.id+' states '+key);
    }
    assert.equal(row.irreducibilityStatus, 'Proved');
    assert.equal(row.galoisStatus, 'Proved');
    assert.equal(rows.get(row.id)?.irr, 'Proved');
    assert.equal(rows.get(row.id)?.gal, 'Proved');
  }
});

test('the original broad records retain their scope, except the separately completed Krawtchouk row', async () => {
  const rows = await records();
  assert.equal(scopeAudit.catalogue_records_reviewed.length, 16);
  for (const old of scopeAudit.catalogue_records_reviewed) {
    const current = rows.get(old.id);
    assert.ok(current, 'Retained broad record '+old.id);
    if (old.id === 'krawtchouk-fixed-cutoff-coordinate-powers') {
      assert.equal(current.irr, 'Proved');
      assert.equal(current.gal, 'Proved');
      continue;
    }
    assert.equal(current.irr, old.irreducibility_status, old.id);
    assert.equal(current.gal, old.galois_status, old.id);
    assert.equal(selected.has(old.id), false, 'An unresolved broad row is not a headline');
  }
});

test('every new family record has one explicit family owner and a live theorem anchor', async () => {
  const rows = await records();
  const owners = new Map(organization.families.flatMap(family => family.entryIds.map(id => [id, family.id])));
  for (const chapter of edition.chapters) {
    const manifest = manifests.get(chapter.slug);
    const html = await read('dist/named-polynomials/notes/'+chapter.slug+'.html');
    assert.equal(/[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(html), false, chapter.slug+' has no converter controls');
    for (const row of manifest.entries) {
      assert.ok(owners.has(row.id));
      assert.equal(rows.get(row.id).guide, owners.get(row.id));
      for (const section of row.sections) {
        assert.equal([...html.matchAll(/\bid="([^"]+)"/g)].filter(m => decodeAttribute(m[1]) === section.id).length, 1,
          chapter.slug+' has one '+section.id);
      }
    }
  }
});

test('Carlitz types have separate definitions and distinguish full-block from joint groups', async () => {
  const common = organization.shared.find(item => item.id === 'al-salam-carlitz-joint-block-method');
  assert.deepEqual(common.primary, ['carlitz-root-blocks-all-shifts']);
  for (const kind of ['i','ii']) {
    const slug = 'al-salam-carlitz-'+kind+'-all-shifts-joint';
    assert.deepEqual(manifests.get(slug).entries, []);
    const family = organization.families.find(item => item.id === 'al-salam-carlitz-'+kind);
    assert.ok(family.primary.includes(slug));
    assert.ok(family.shared.includes(common.id));
    const body = await read(folder+slug+'.html');
    hasMath(body, String.raw`\ell\ge2`);
    hasMath(body, String.raw`P^mR`);
    assert.match(body, /P\^m.*m\\ge1/);
    assert.match(body, /carlitz-root-blocks-all-shifts\.html#thm-arith/);
    assert.match(body, /q=1/);
    assert.match(body, /Index zero|index zero/);
  }
  const rows = await records();
  for (const kind of ['i','ii']) {
    const id = 'al-salam-carlitz-'+kind+'-low-residual-joint-root-unity-groups';
    assert.equal(rows.get(id)?.gal, 'Proved', 'Preserve the earlier residual-two/three theorem');
  }
});

test('quadratic Newton has the common splitting field and stays in its family guide', () => {
  const row = entry('newton-quadratic-boundary-joint-groups');
  hasMath(row.definition, String.raw`A,B,C\in\mathbb Q^\times`);
  hasMath(row.definition, String.raw`d,m\ge1`);
  hasMath(row.galois, String.raw`2d^2/h`);
  hasMath(row.galois, String.raw`\mathbb Q(\zeta_{2d},c,\eta)`);
  assert.match(row.irreducibility, /same splitting field/);
  assert.match(row.irreducibility, /rational square/);
  assert.equal(selected.has(row.id), false, 'A narrower boundary belongs in its guide, not first-glance highlights');
});

test('the eleven original articles retain compiled numbers and all mathematical expression fingerprints', () => {
  assert.equal(sourceMap.length, 11);
  assert.equal(sourceMap.reduce((sum, item) => sum+item.expressions, 0), 4468);
  for (const record of sourceMap) {
    assert.match(record.source_sha256, /^[a-f0-9]{64}$/);
    assert.match(record.expression_sha256, /^[a-f0-9]{64}$/);
    assert.ok(record.theorem_captions > 0);
    assert.ok(record.compiled_labels > 0);
  }
});
