// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Run after npm run build. These checks protect theorem domains, retained
// unresolved scopes, and family ownership without constructing a catalogue DOM.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {readCompleteCatalogueRecords, decodeAttribute} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-14-partial-completions/';
const read = path => readFile(new URL(path, root), 'utf8');
const json = async path => JSON.parse(await read(path));
const [edition, organization, scopeAudit, registry] = await Promise.all([
  json(folder + 'chapters.json'),
  json('content/family-organization-partial-completions-20261214.json'),
  json('literature/reviews/2026-12-14-partial-completions/partial-scope-audit-2026-12-14.json'),
  json('content/family-highlights.json')
]);
const manifests = new Map(await Promise.all(edition.chapters.map(async chapter =>
  [chapter.slug, await json(folder + chapter.manifest)])));
const highlights = Array.isArray(registry) ? registry : registry.highlights;
const selected = new Set(highlights.flatMap(result => result.entryIds));
const entry = (slug, id) => {
  const row = manifests.get(slug)?.entries.find(item => item.id === id);
  assert.ok(row, slug + ' retains ' + id);
  return row;
};
const compact = value => String(value).replace(/\s+/g, '');
const hasMath = (actual, expected, message = expected) =>
  assert.ok(compact(actual).includes(compact(expected)), message);
const tex = html => [...html.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)]
  .map(match => decodeAttribute(match[1])).join('\n');
const prose = html => decodeAttribute(html.replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
const anchorCount = (html, id) => [...html.matchAll(/\bid="([^"]+)"/g)]
  .filter(match => decodeAttribute(match[1]) === id).length;
const notePage = slug => 'named-polynomials/notes/' + slug + '.html';
const familyPage = family => 'named-polynomials/families/' + family + '.html';
let recordsPromise;
const records = () => recordsPromise ??= readCompleteCatalogueRecords(root);
const pages = new Map();
async function page(path) {
  if (!pages.has(path)) pages.set(path, read('dist/' + path));
  return pages.get(path);
}

const owners = new Map([
  ['laguerre-all-rational-shapes', ['laguerre', 'laguerre-all-rational-shapes']],
  ['jacobi-all-rational-shapes', ['jacobi', 'jacobi-all-rational-shapes']],
  ['jacobi-singular-endpoints-all-rational-shapes', ['jacobi', 'jacobi-all-rational-shapes']],
  ['generalized-bessel-all-rational-shapes', ['bessel', 'bessel-all-rational-shapes']],
  ['daubechies-dyadic-degrees', ['daubechies', 'daubechies-dyadic-degrees']],
  ['daubechies-dyadic-reciprocal-filters', ['daubechies', 'daubechies-dyadic-degrees']],
  ['ihara-complete-bipartite-all-uniform-subdivisions', ['ihara-hashimoto', 'ihara-subdivision-groups']],
  ['ihara-equal-length-theta-all-factors-and-groups', ['ihara-hashimoto', 'ihara-subdivision-groups']],
  ['ihara-equal-length-cycle-bouquets-all-factors-and-groups', ['ihara-hashimoto', 'ihara-subdivision-groups']],
  ['krawtchouk-saturated-all-shifts-powers', ['krawtchouk', 'saturated-krawtchouk-all-shifts']]
]);

test('the ten new scopes have explicit complete statuses and substantive published statements', async () => {
  const rows = await records();
  assert.deepEqual(new Set(scopeAudit.new_proved_records.map(row => row.id)), new Set(owners.keys()));
  assert.equal(scopeAudit.new_proved_records.length, owners.size, 'No duplicate new-scope audit row');
  for (const [id, [, slug]] of owners) {
    const data = entry(slug, id), published = rows.get(id);
    assert.equal(data.irreducibilityStatus, 'Proved', id + ' has an explicit factorization status');
    assert.equal(data.galoisStatus, 'Proved', id + ' has an explicit group status');
    for (const field of ['definition', 'field', 'irreducibility', 'galois']) {
      assert.ok(data[field]?.trim(), id + ' states its ' + field);
    }
    assert.ok(published, id + ' is published');
    assert.equal(published.irr, 'Proved');
    assert.equal(published.gal, 'Proved');
    assert.ok(selected.has(id), id + ' belongs to a complete substantial result group');
  }
});

test('the 114 original Partial records retain their scope, with only independently completed original scopes promoted', async () => {
  const rows = await records(), baseline = scopeAudit.rows;
  assert.equal(baseline.length, 114);
  assert.equal(new Set(baseline.map(row => row.id)).size, baseline.length);
  for (const old of baseline) {
    assert.equal(old.original_galois_status, 'Partial');
    const current = rows.get(old.id);
    assert.ok(current, 'Original scope is retained: ' + old.id);
    if (old.id === 'littlewood-polynomials-independent-fair-signs') {
      // The subsequent all-degree factor-reversal and Galois proof treats
      // this exact probability ensemble. It is independent of the earlier
      // conditional factorization deductions and the partial-completion bundle.
      assert.equal(current.irr, 'Proved');
      assert.equal(current.gal, 'Proved');
      assert.equal(selected.has(old.id), true);
      continue;
    }
    if (old.id === 'necklace-at-twice-a-product-of-two-odd-primes') {
      // The complete 2pq theorem covers the original prime and substitution scope.
      // Its Galois statement remains Partial and is not a full-group highlight.
      assert.equal(current.irr, 'Proved');
      assert.equal(current.gal, old.original_galois_status);
      assert.equal(selected.has(old.id), false);
      continue;
    }
    if (old.id === 'rudinshapiro-polynomials') {
      // The uniform rigidity and reciprocal-gcd proofs cover every original level.
      // The all-level Galois question remains separate from factorization.
      assert.equal(current.irr, 'Proved');
      assert.equal(current.gal, old.original_galois_status);
      assert.equal(selected.has(old.id), false);
      continue;
    }
    assert.equal(current.irr, old.original_irreducibility_status, old.id + ' preserves its irreducibility status');
    assert.equal(current.gal, old.original_galois_status, old.id + ' preserves its Galois status');
    assert.equal(selected.has(old.id), false, old.id + ' is not promoted by a smaller completed scope');
  }
  assert.equal(baseline.some(row => row.id === 'krawtchouk-fixed-cutoff-coordinate-powers'), false,
    'The fully upgraded fixed-cutoff row was outside the Partial baseline');
});

test('the fixed-cutoff completion preserves the reducible degree-one boundary and common cyclic action', async () => {
  const id = 'krawtchouk-fixed-cutoff-coordinate-powers';
  const data = entry('saturated-krawtchouk-all-shifts', id), row = (await records()).get(id);
  assert.equal(data.irreducibilityStatus, 'Proved');
  assert.equal(data.galoisStatus, 'Proved');
  assert.equal(data.outcome, 'Factored as specified');
  assert.equal(row.irr, 'Proved');
  assert.equal(row.gal, 'Proved');
  for (const value of [data.definition, tex(row.body)]) hasMath(value, 'N\\ge n\\ge1');
  for (const value of [data.irreducibility, tex(row.body)]) {
    for (const formula of ['n=1,B=0', 'g=\\gcd(d,b)', 'X^{d/g}-\\omega\\rho', 't^{b/g}']) hasMath(value, formula);
  }
  for (const value of [data.galois, tex(row.body)]) {
    for (const formula of ['J=\\gcd(d,bn)', 'J=\\gcd(d,n)', 'J=\\gcd(d,j,b(n-j))', 'C_{d/g}']) hasMath(value, formula);
  }
  assert.match(data.galois, /simultaneously on its/);
  const proof = await page(notePage('saturated-krawtchouk-all-shifts'));
  assert.match(prose(proof), /whole polynomial is the single cyclic group/);
  for (const formula of ["t^{b'\\deg f}", "X^{d'}/t^{b'}"]) hasMath(tex(proof), formula,
    'Arithmetic binomial factorization remains available in the complete proof');
  const current = highlights.find(result => result.id === 'krawtchouk-fixed-cutoff-complete-ranges');
  assert.ok(current);
  assert.deepEqual(new Set(current.entryIds), new Set([id, 'krawtchouk-saturated-all-shifts-powers']));
  hasMath(current.scope, 'N\\ge n\\ge1');
  assert.match(current.irreducibility, /degree-one binomial factorization/);
});

test('the saturated table preserves the distinct direct and transformed norm indices', async () => {
  const data = entry('saturated-krawtchouk-all-shifts', 'krawtchouk-saturated-all-shifts-powers');
  for (const formula of ['n\\ge2', 'p(t)=Dt^b', 'Dt^b/(Dt^b-1)']) hasMath(data.definition, formula);
  for (const formula of ['G_{\\gcd(d,j,b(n-j))}', 'G_{\\gcd(d,n,b(n-j))}']) hasMath(data.galois, formula);
  const published = await page(notePage('saturated-krawtchouk-all-shifts'));
  const math = tex(published);
  for (const formula of ['n!(-1)^jD^{n-j}/A^n', 'n!D^{n-j}/A^n', 'k(\\zeta_d,\\eta)', '\\eta^J=\\kappa']) hasMath(math, formula);
  assert.match(prose(published), /square and cube radical/);
  assert.match(prose(published), /N>n|strict.cutoff/);
});

test('rational-shape results retain their degree thresholds, parameter exclusions, and exact constants', async () => {
  const rows = await records();
  const cases = [
    ['laguerre-all-rational-shapes', 'laguerre-all-rational-shapes', 'n\\ge6', 'B\\in\\mathbb R_{\\ge0}'],
    ['jacobi-all-rational-shapes', 'jacobi-all-rational-shapes', 'n\\ge4', '\\alpha\\in\\mathbb C\\setminus\\{-1,-2,\\ldots,2-2n\\}'],
    ['bessel-all-rational-shapes', 'generalized-bessel-all-rational-shapes', 'n\\ge6', 'b,c\\ne0']
  ];
  for (const [slug, id, degree, restriction] of cases) {
    const data = entry(slug, id);
    assert.match(data.definition, /nonconstant/);
    hasMath(data.definition, 'R\\in\\mathbb C(t)');
    for (const value of [data.definition, tex(rows.get(id).body)]) {
      hasMath(value, degree, id + ' keeps its degree threshold');
      hasMath(value, restriction, id + ' keeps its fixed-parameter restriction');
    }
    hasMath(data.galois, 'k(\\zeta_d)');
    hasMath(data.galois, '(i,h)\\mapsto(\\sigma(i),uh+v_i)');
  }
  const laguerre = tex(await page(notePage('laguerre-all-rational-shapes')));
  hasMath(laguerre, 'R(t)=-2+\\frac{30}{t^2-15}', 'The degree-five obstruction remains visible');
  const jacobi = tex(await page(notePage('jacobi-all-rational-shapes')));
  hasMath(jacobi, 'R(t)=-2+9/(2t^2-3)', 'The degree-three obstruction remains visible');
});

test('singular Jacobi endpoints expose exactly the proved residual degrees and zero multiplicity', async () => {
  const id = 'jacobi-singular-endpoints-all-rational-shapes';
  const data = entry('jacobi-all-rational-shapes', id), row = (await records()).get(id);
  for (const value of [data.definition, tex(row.body)]) {
    hasMath(value, 'm=n-s');
    hasMath(value, 'm=0');
    hasMath(value, 'm\\ge4');
  }
  for (const formula of ['X^{ds}', '(-c)^s(m!/n!)', '(R(t)+m+1)_s', 'X^{nd}']) hasMath(data.irreducibility, formula);
  assert.match(data.irreducibility, /exact multiplicity/);
  assert.match(data.galois, /m=0[^.]*trivial[^.]*constant field is/);
  const proof = await page(notePage('jacobi-all-rational-shapes'));
  hasMath(tex(proof), '1\\le m\\le3');
  assert.match(prose(proof), /outside this statement/);
});

test('all dyadic Daubechies exponents are selected without upgrading the unresolved all-index family', async () => {
  const rows = await records();
  for (const id of ['daubechies-dyadic-degrees', 'daubechies-dyadic-reciprocal-filters']) {
    const data = entry('daubechies-dyadic-degrees', id);
    for (const value of [data.definition, tex(rows.get(id).body)]) {
      hasMath(value, 'n=2^a');
      hasMath(value, 'a\\ge0');
    }
    assert.equal(rows.get(id).gal, 'Proved');
  }
  hasMath(entry('daubechies-dyadic-degrees', 'daubechies-dyadic-degrees').galois, 'S_{2^a}');
  hasMath(entry('daubechies-dyadic-degrees', 'daubechies-dyadic-reciprocal-filters').galois, 'C_2\\wr S_{2^a}');
  const broad = rows.get('daubechies-spectral-polynomials');
  assert.equal(broad.irr, 'Proved');
  assert.equal(broad.gal, 'Partial');
  assert.equal(selected.has(broad.id), false);
  const headline = highlights.find(result => result.id === 'daubechies-dyadic-complete');
  assert.ok(headline);
  hasMath(headline.scope, 'n=2^a');
  assert.deepEqual(new Set(headline.entryIds), new Set(['daubechies-dyadic-degrees', 'daubechies-dyadic-reciprocal-filters']));
});

test('the new first-glance summaries stay concise and distinguish singular factorization from irreducibility', () => {
  for (const id of ['laguerre-rational-shapes', 'jacobi-rational-shapes', 'bessel-rational-shapes',
    'daubechies-dyadic-complete', 'ihara-uniform-subdivisions-complete']) {
    const headline = highlights.find(result => result.id === id);
    assert.ok(headline);
    const wordCount = ['title', 'scope', 'irreducibility', 'galois', 'reason']
      .reduce((count, field) => count + headline[field].trim().split(/\s+/).length, 0);
    assert.ok(wordCount <= 180, id + ' stays within a readable first-glance summary');
  }
  const jacobi = highlights.find(result => result.id === 'jacobi-rational-shapes');
  assert.match(jacobi.irreducibility, /nonsingular polynomial is irreducible/);
  assert.doesNotMatch(jacobi.irreducibility, /Every member is irreducible/);
  assert.match(jacobi.irreducibility, /exact factorization/);
  hasMath(jacobi.irreducibility, 'X^{ds}');
  hasMath(jacobi.scope, 'n\\ge1');
});

test('every new theorem has one family owner and working source and published anchors', async () => {
  const rows = await records();
  for (const [id, [familyId, slug]] of owners) {
    const family = organization.families.find(item => item.id === familyId), data = entry(slug, id);
    assert.ok(family.entryIds.includes(id));
    assert.ok(family.primary.includes(slug));
    assert.equal(rows.get(id).page, familyPage(familyId));
    const guide = await page(familyPage(familyId));
    assert.equal(anchorCount(guide, 'scope-' + id), 1, familyId + ' owns exactly one complete ' + id);
    assert.ok(guide.includes('../notes/' + slug + '.html'), familyId + ' links its own family proof');
    const source = await read(folder + slug + '.html'), published = await page(notePage(slug));
    for (const section of data.sections) {
      assert.equal(anchorCount(source, section.id), 1, slug + ' defines ' + section.id);
      assert.equal(anchorCount(published, section.id), 1, slug + ' publishes ' + section.id);
    }
  }
  const method = organization.shared.find(item => item.id === 'rational-shape-genus');
  assert.ok(method);
  assert.deepEqual(manifests.get('rational-shape-genus').entries, [], 'The common method is not counted as a polynomial family');
  assert.equal(anchorCount(await page(notePage('rational-shape-genus')), 'colored-cycle-genus'), 1);
  for (const familyId of ['laguerre', 'jacobi', 'bessel']) {
    assert.ok(organization.families.find(item => item.id === familyId).shared.includes(method.id));
  }
});
