// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {readCompleteCatalogueRecords, completeRecordLinks} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-14-necklace-completion/';
const manuscript = 'literature/manuscripts/2026-12-14-necklace-completion/';
const id = 'necklace-at-twice-a-product-of-two-odd-primes';
const read = path => readFile(new URL(path, root), 'utf8');
const json = async path => JSON.parse(await read(path));
const sha = value => createHash('sha256').update(value).digest('hex');
let cached;
const records = () => cached ??= readCompleteCatalogueRecords(root);

test('the entire existing 2pq row is completed without changing its group scope', async () => {
  const rows = await records(), row = rows.get(id);
  assert.ok(row);
  assert.equal(row.irr, 'Proved');
  assert.equal(row.gal, 'Partial');
  assert.equal(row.guide, 'necklace');
  const update = await json(folder + 'necklace-2pq-complete.json');
  assert.equal(update.entries.length, 1);
  const entry = update.entries[0];
  for (const key of ['definition', 'catalogueDefinition', 'galois', 'galoisStatus'])
    assert.equal(Object.hasOwn(entry, key), false, key + ' remains unchanged');
  assert.match(entry.irreducibility, /p>q\\ge5/);
  assert.match(entry.irreducibility, /s\\ge1/);
  assert.match(entry.irreducibility, /operatorname\{lcm\}/);
  assert.ok(completeRecordLinks(row).some(link => link.includes('necklace-2pq-complete.html#necklace-2pq-theorem')));
  assert.equal(rows.get('necklace-noncyclotomic-residual')?.irr, 'Partial');
  const highlights = await json('content/family-highlights.json');
  assert.equal(highlights.some(h => h.entryIds.includes(id)), false);
});

test('all complete source sections and mathematics retain their checked web edition', async () => {
  const map = await json(folder + 'source-map.json');
  assert.equal(map.parts.length, 9);
  assert.ok(map.mathematical_expressions > 1000);
  for (const part of map.parts)
    assert.equal(sha(await read(manuscript + part.path)), part.sha256, part.path);
  const source = await read(manuscript + 'necklace-completion.md');
  const body = await read(folder + 'necklace-2pq-complete.html');
  assert.equal(sha(source), map.source_sha256);
  assert.equal(sha(body), map.html_sha256);
  const rendered = await read('dist/named-polynomials/notes/necklace-2pq-complete.html');
  for (const key of ['necklace-2pq-theorem', 'necklace-2pq-cyclotomic',
                     'necklace-2pq-seeds', 'necklace-2pq-capelli', 'necklace-2pq-certificates'])
    assert.equal([...rendered.matchAll(/\bid="([^"]+)"/g)].filter(m => m[1] === key).length, 1, key);
  assert.doesNotMatch(source, /(?:F_s|Q|h|R)\([LRK]0\)|P'\(K1\)|K1971|K15/);
});

test('the exact finite scopes are present and both workflows require their full replay', async () => {
  const base = 'scripts/necklace_completion_20261214/';
  const reciprocal = await json(base + 'certificates/reciprocal.json');
  const cubes = await json(base + 'certificates/cubes.json');
  const seeds = await json(base + 'seed-report.json');
  assert.equal(reciprocal.rows.length, 4554);
  assert.equal(cubes.certificates.length, 53);
  assert.equal(seeds.records.length, 35);
  assert.equal(seeds.records.reduce((n, r) => n + r.prime_certificates.length, 0), 64);
  assert.equal(seeds.records.reduce((n, r) => n + r.factors_checked, 0), 447);
  for (const file of ['validate.yml', 'pages.yml']) {
    const workflow = await read('.github/workflows/' + file);
    assert.match(workflow, /necklace-completion-20261214:/);
    assert.match(workflow, /necklace_completion_20261214\/verify_all\.py --workers 2/);
    assert.match(workflow, /necklace_completion_20261214\/render_sources\.py --check/);
    assert.match(workflow, /necklace-completion-edition\.test\.mjs/);
    if (file === 'pages.yml')
      assert.match(workflow, /needs: \[necklace-completion-20261214, factorization-20261214,/);
  }
});
