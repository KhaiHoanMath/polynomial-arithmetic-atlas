// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {readCompleteCatalogueRecords, completeRecordLinks} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-14-rudin-shapiro-completion/';
const manuscript = 'literature/manuscripts/2026-12-14-rudin-shapiro-completion/';
const read = path => readFile(new URL(path, root), 'utf8');
const json = async path => JSON.parse(await read(path));
const sha = value => createHash('sha256').update(value).digest('hex');
let cached;
const records = () => cached ??= readCompleteCatalogueRecords(root);

test('the full Rudin–Shapiro factorization row is completed with its Galois scope preserved', async () => {
  const rows = await records(), row = rows.get('rudinshapiro-polynomials');
  assert.ok(row);
  assert.equal(row.irr, 'Proved');
  assert.equal(row.gal, 'Partial');
  assert.equal(row.guide, 'rudin-shapiro');
  const update = await json(folder + 'rudin-shapiro-complete.json');
  assert.equal(update.entries.length, 1);
  const entry = update.entries[0];
  for (const key of ['definition', 'catalogueDefinition', 'galois', 'galoisStatus'])
    assert.equal(Object.hasOwn(entry, key), false, key + ' remains unchanged');
  assert.match(entry.irreducibility, /every even/);
  assert.match(entry.irreducibility, /every odd/);
  assert.match(entry.irreducibility, /every substitution/);
  assert.ok(completeRecordLinks(row).some(link =>
    link.includes('rudin-shapiro-rational-proof.html#rudin-shapiro-theorem')));
  const remaining = await json(manuscript + 'remaining-partial-scopes.json');
  assert.equal(remaining.partial_before, 54);
  assert.equal(remaining.partial_after, 53);
  assert.deepEqual(remaining.completed_original_rows, ['rudinshapiro-polynomials']);
  assert.deepEqual(
    [...rows.values()].filter(r => r.irr === 'Partial').map(r => r.id).sort(),
    remaining.rows.map(r => r.id).sort(),
  );
});

test('the full proof and both source editions retain every checked section', async () => {
  const map = await json(folder + 'source-map.json');
  assert.equal(map.parts.length, 9);
  assert.ok(map.mathematical_expressions > 500);
  for (const part of map.parts)
    assert.equal(sha(await read(manuscript + part.path)), part.sha256, part.path);
  assert.equal(sha(await read(manuscript + 'rudin-shapiro-completion.md')), map.source_sha256);
  assert.equal(sha(await read(manuscript + 'rudin-shapiro-completion.tex')), map.latex_sha256);
  assert.equal(sha(await read(folder + 'rudin-shapiro-complete.html')), map.html_sha256);
  const rendered = await read('dist/named-polynomials/notes/rudin-shapiro-complete.html');
  assert.equal([...rendered.matchAll(/<h1\b/g)].length, 1);
  for (const anchor of ['rudin-shapiro-theorem', 'rudin-shapiro-rigidity',
                         'rudin-shapiro-local', 'rudin-shapiro-reciprocal',
                         'rudin-shapiro-completion', 'rudin-shapiro-dyadic',
                         'rudin-shapiro-input-powers', 'rudin-shapiro-strong-factors',
                         'rudin-shapiro-full-dilations', 'littlewood-length-boundary',
                         'prime-power-phase-alphabets', 'cyclotomic-phase-descent',
                         'cyclotomic-phase-strong-factors',
                         'totally-real-strong-factors',
                         'rudin-shapiro-verification', 'rudin-shapiro-references'])
    assert.equal([...rendered.matchAll(/\bid="([^"]+)"/g)].filter(m => m[1] === anchor).length, 1, anchor);
});

test('both workflows replay the diagnostics and verify source rendering', async () => {
  for (const file of ['validate.yml', 'pages.yml']) {
    const workflow = await read('.github/workflows/' + file);
    assert.match(workflow, /rudin-shapiro-completion-20261214:/);
    assert.match(workflow, /rudin_shapiro_completion_20261214\/verify_all\.py/);
    assert.match(workflow, /rudin_shapiro_completion_20261214\/render_sources\.py --check/);
    assert.match(workflow, /rudin-shapiro-completion-edition\.test\.mjs/);
    if (file === 'pages.yml')
      assert.match(workflow, /needs: \[[^\n]*rudin-shapiro-completion-20261214/);
  }
  const phase = await json('scripts/rudin_shapiro_completion_20261214/phase_rigidity_checks.json');
  assert.equal(phase.local_blocks_checked, 511);
  assert.equal(phase.half_length_expansions_checked, 278);
  const newton = await json('scripts/rudin_shapiro_completion_20261214/rudin_newton_checks.json');
  assert.equal(newton.max_level, 12);
  assert.equal(newton.cases.at(-1).degree, 4095);
  const binary = await json('scripts/rudin_shapiro_completion_20261214/binary_rigidity_checks.json');
  assert.equal(binary.binary_case_count, 54);
  assert.equal(binary.allocation_count, 232510);
  assert.equal(binary.cases_with_nonstandard_solutions, 36);
  assert.equal(binary.rational_case_count, 88);
  assert.equal(binary.binary_cases.length, 54);
  assert.equal(binary.rational_cases.length, 88);
  const verifier = await read('scripts/rudin_shapiro_completion_20261214/verify_all.py');
  assert.match(verifier, /verify_binary_rigidity\.py/);
  assert.match(verifier, /binary_rigidity_checks\.json/);
});
