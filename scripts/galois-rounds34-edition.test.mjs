// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Run after npm run build. These regressions protect mathematical scope and
// family ownership; the large catalogue is parsed as text, never as a DOM.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {elementRange} from './family-organization.mjs';
import {readCompleteCatalogueRecords} from './test-support/catalogue-records.mjs';

const root = new URL('../', import.meta.url);
const folder = 'content/named-updates/2026-12-13-rounds34/';
const read = path => readFile(new URL(path, root), 'utf8');
const json = async path => JSON.parse(await read(path));
const [edition, organization, registry] = await Promise.all([
  json(folder + 'chapters.json'),
  json('content/family-organization-rounds34-20261213.json'),
  json('content/family-highlights.json')
]);
const manifests = new Map(await Promise.all(edition.chapters.map(async chapter =>
  [chapter.slug, await json(folder + chapter.manifest)])));
const highlights = Array.isArray(registry) ? registry : registry.highlights;
const selectedEntries = new Set(highlights.flatMap(item => item.entryIds));
const highlight = id => {
  const matches = highlights.filter(item => item.id === id);
  assert.equal(matches.length, 1, 'Exactly one current headline: ' + id);
  return matches[0];
};
const entry = (slug, id) => {
  const result = manifests.get(slug)?.entries.find(item => item.id === id);
  assert.ok(result, slug + ' contains ' + id);
  return result;
};
const family = id => {
  const result = organization.families.find(item => item.id === id);
  assert.ok(result, 'Edition family owner: ' + id);
  return result;
};
const notePage = slug => 'named-polynomials/notes/' + slug + '.html';
const familyPage = id => 'named-polynomials/families/' + id + '.html';
const decode = value => value.replace(/&(?:amp|lt|gt|quot|apos|#39);/g,
  entity => ({'&amp;':'&', '&lt;':'<', '&gt;':'>', '&quot;':'"', '&apos;':"'", '&#39;':"'"})[entity]);
const attribute = (opening, name) => opening.match(new RegExp('\\b' + name + '="([^"]*)"'))?.[1];
const allIds = html => [...html.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
const rawTex = html => [...html.matchAll(/<annotation encoding="application\/x-tex">([\s\S]*?)<\/annotation>/g)].map(match => match[1]);
const tex = html => rawTex(html).map(decode).join('\n');
const compact = value => value.replace(/\s+/g, '');
const hasMath = (value, expected, message) => assert.ok(compact(value).includes(compact(expected)), message ?? expected);
const prose = html => decode(html.replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
const hash = value => createHash('sha256').update(value).digest('hex');
const tableRows = html => [...html.matchAll(/<tr\b[^>]*>([\s\S]*?)<\/tr>/g)]
  .map(row => [...row[1].matchAll(/<td\b[^>]*>([\s\S]*?)<\/td>/g)]
    .map(cell => compact(tex(cell[1]) || prose(cell[1]).replace(/\\\(|\\\)/g, ''))))
  .filter(row => row.length);

// Retain only small integrity metadata, formula text and prose for the handful
// of pages this edition uses, rather than keeping rendered KaTeX trees alive.
const pageCache = new Map();
async function pageInfo(path) {
  if (!pageCache.has(path)) pageCache.set(path, (async () => {
    const html = await read('dist/' + path), counts = new Map(), aliases = new Map(), parts = new Map(), resultOwners = new Map();
    for (const id of allIds(html)) counts.set(id, (counts.get(id) ?? 0) + 1);
    for (const match of html.matchAll(/<[^>]+\bdata-moved-proof="[^"]*"[^>]*>/g)) {
      aliases.set(attribute(match[0], 'id'), decode(attribute(match[0], 'data-moved-proof')));
    }
    for (const match of html.matchAll(/<article\b[^>]*\bid="result-([^"]+)"[^>]*>[\s\S]*?<\/article>/g)) {
      for (const id of allIds(match[0])) if (id.startsWith('result-')) resultOwners.set(id, match[1]);
    }
    for (const match of html.matchAll(/<div\b[^>]*\bdata-proof-source="[^"]+"[^>]*>/g)) {
      const range = elementRange(html, match.index);
      const wrapper = html.slice(range.openEnd, range.endStart);
      const begin = '<!--family-proof-begin-->', end = '<!--family-proof-end-->';
      assert.equal(wrapper.split(begin).length, 2, path + ' has one original-content start marker');
      assert.equal(wrapper.split(end).length, 2, path + ' has one original-content end marker');
      const content = wrapper.slice(wrapper.indexOf(begin) + begin.length, wrapper.indexOf(end));
      const key = attribute(match[0], 'data-proof-source') + ':' + attribute(match[0], 'data-proof-start');
      assert.equal(parts.has(key), false, path + ' does not duplicate ' + key);
      parts.set(key, {anchors:allIds(content), mathSha256:hash(rawTex(content).join('\n'))});
    }
    const introMatch = html.match(/<div\b[^>]*class="[^"]*\bfamily-intro\b[^"]*"[^>]*>/);
    let intro = '';
    if (introMatch) {
      const range = elementRange(html, introMatch.index);
      intro = prose(html.slice(range.openEnd, range.endStart));
    }
    const breadcrumbs = [...html.matchAll(/<(?:nav|p)\b[^>]*class="[^"]*\bfamily-breadcrumb\b[^"]*"[^>]*>([\s\S]*?)<\/(?:nav|p)>/g)]
      .flatMap(match => [...match[1].matchAll(/href="([^"]+)"/g)].map(link => decode(link[1])));
    const setupFragments = [...html.matchAll(/<aside\b[^>]*class="[^"]*\bfamily-note-setup\b[^"]*"[^>]*>/g)].map(match => {
      const range = elementRange(html, match.index);
      return html.slice(range.openEnd, range.endStart);
    });
    const setup = setupFragments.join('\n');
    return {counts, aliases, parts, resultOwners, intro, breadcrumbs,
      setupTex:tex(setup), setupText:prose(setup), setupRows:tableRows(setup), tex:tex(html), text:prose(html),
      links:[...html.matchAll(/\bhref="([^"]+)"/g)].map(match => decode(match[1]))};
  })());
  return pageCache.get(path);
}

let recordsPromise;
function records() {
  if (!recordsPromise) recordsPromise = (async () => {
    const complete = await readCompleteCatalogueRecords(root), rows = new Map();
    for (const [id, record] of complete) {
      rows.set(id, {irr:record.irr, gal:record.gal, tex:tex(record.body), text:prose(record.body)});
    }
    return rows;
  })();
  return recordsPromise;
}
let auditPromise;
const audit = () => auditPromise ??= json('.build/family-organization-audit.json');

test('the positive Meixner completion replaces older headline scopes and preserves their aliases', async () => {
  const current = highlight('meixner-positive-shapes-all-shifts-powers');
  assert.deepEqual(current.entryIds, ['meixner-positive-shapes-all-shifts-powers']);
  for (const old of ['meixner-2198-rational-shapes-all-shifts', 'meixner-positive-shapes-nonexceptional-shifts']) {
    assert.ok(current.aliases.includes(old), 'The complete result inherits ' + old);
    assert.equal(highlights.some(item => item.id === old), false, 'The earlier scope is not a second headline');
    for (const path of ['named-polynomials.html', 'named-polynomials/contributions.html', familyPage('meixner')]) {
      const published = await pageInfo(path);
      assert.equal(published.counts.get('result-' + old), 1, path + ' preserves the former result fragment');
      assert.equal(published.resultOwners.get('result-' + old), current.id, path + ' places the old fragment on the completed headline');
    }
  }
  hasMath(current.scope, 'a>0');
  hasMath(current.scope, 'B\\in\\mathbb C');
  assert.doesNotMatch(current.scope, /1331|2198|n\\le21|gcd\(n,d,2\)/, 'The headline no longer has the earlier finite/parity restriction');
  assert.ok(family('meixner').currentIntro, 'A current introduction replaces the earlier frontier');
  const intro = (await pageInfo(familyPage('meixner'))).intro;
  assert.match(intro, /positive/i);
  assert.doesNotMatch(intro, /even[ /-]+even[^.]*open|n[^.]{0,15}21[^.]*remain/i);
});

test('positive Meixner and Pollaczek retain the direct linear boundary and their coefficient fields', async () => {
  const meixner = entry('meixner-all-positive-shapes', 'meixner-positive-shapes-all-shifts-powers');
  hasMath(meixner.definition, '\\(p=Dt^b\\)', 'The direct convention is a separate complete expression');
  hasMath(meixner.definition, '\\(p=Dt^b/(Dt^b-1)\\)', 'The transformed convention is separately stated');
  hasMath(meixner.galois, 'J=\\gcd(d,bn)');
  assert.match(meixner.irreducibility, /n=1\s*,\s*B=0/);
  hasMath(meixner.irreducibility, 'Z^g+aD/A');
  const pollaczek = entry('meixner-all-positive-shapes', 'meixner-pollaczek-positive-shapes-all-complex-shifts');
  hasMath(pollaczek.field, 'i,\\lambda,A,B,E\\in k');
  hasMath(pollaczek.galois, 'B=\\pm i\\lambda');
  assert.match(pollaczek.note, /imaginary.axis/i, 'The rational imaginary-axis normalization remains separately available');
  const current = highlight(pollaczek.id), old = 'meixner-pollaczek-positive-shapes-coordinate-powers';
  assert.ok(current.aliases.includes(old), 'The earlier positive Pollaczek headline is retained as an alias');
  assert.equal(highlights.some(item => item.id === old), false);
  for (const path of ['named-polynomials.html', 'named-polynomials/contributions.html', familyPage('meixner-pollaczek')]) {
    assert.equal((await pageInfo(path)).resultOwners.get('result-' + old), current.id, path + ' directs the old Pollaczek headline to the completion');
  }
  const rows = await records();
  for (const data of [meixner, pollaczek]) {
    assert.equal(rows.get(data.id)?.irr, 'Proved');
    assert.equal(rows.get(data.id)?.gal, 'Proved');
  }
  const displayed = rows.get(meixner.id);
  hasMath(displayed.tex + '\n' + displayed.text, 'Z^g+aD/A', 'The actual catalogue exposes the linear factorization boundary');
  hasMath(displayed.tex, 'a>0', 'The displayed catalogue retains the positive-shape hypothesis');
});

test('broader complex-shape and arbitrary-matrix records are not upgraded by the new subfamilies', async () => {
  const rows = await records();
  for (const id of ['meixner-fixed-shape-coordinate-powers', 'meixner-pollaczek-fixed-shape-coordinate-powers', 'one-moving-graph-potential']) {
    const row = rows.get(id);
    assert.ok(row, 'The broader record is retained: ' + id);
    assert.ok(['Partial', 'Not determined'].includes(row.gal), id + ' keeps its unresolved general Galois status');
    assert.equal(selectedEntries.has(id), false, id + ' is not presented as a complete headline');
  }
  const complex = entry('complex-meixner-krawtchouk', 'meixner-complex-shapes-through-five-distinguished-powers');
  hasMath(complex.definition, '2\\le n\\le5');
  hasMath(complex.definition, '(a)_n\\ne0');
  hasMath(rows.get(complex.id).tex, '2\\le n\\le5', 'The displayed complex-shape record retains its finite degree bound');
});

test('all-complex Laguerre states the n=1 exception and both exceptional quadratic actions', async () => {
  const data = entry('classical-pencils-complex-shapes', 'adjacent-laguerre-all-shifts-powers');
  const current = highlight(data.id);
  assert.equal(data.outcome, 'Factored as specified');
  hasMath(data.definition, 'n,d,b\\ge1');
  for (const text of [data.irreducibility, current.irreducibility]) {
    const scope = text.replace(/\\\(|\\\)|\s+/g, '').replace(/\\ge(?:q)?/g, '≥');
    assert.match(scope, /(?:[Nn]onsingular[^.]*n≥2|n≥2[^.]*[Nn]onsingular)/,
      'The nonsingular irreducibility assertion excludes the potentially reducible n=1 case');
    assert.match(text, /\bn\s*=\s*1\b|\blinear\b/i, 'The linear binomial boundary is stated in the summary');
  }
  assert.match(data.galois, /C_?4|C_\{4\}/, 'The norm-sign exception is not replaced by the ordinary norm-index group');
  const published = await pageInfo(notePage('laguerre-all-complex-shape-pencils'));
  hasMath(published.tex, 'AX^d+B-a_0-Dt^b');
  hasMath(published.tex, '(-1)^{v_1+v_2}\\operatorname{sgn}(\\pi)=1');
  hasMath(published.tex, 'C_4');
  assert.match(published.text, /both are even[^.]*two geometric irreducible factors/i);
});

test('earlier Krawtchouk scopes retain their hypotheses beneath the full fixed-cutoff completion', async () => {
  const strict = entry('complex-meixner-krawtchouk', 'krawtchouk-strict-cutoffs-all-shifts-powers');
  const saturated = entry('krawtchouk-saturated-cutoffs', 'krawtchouk-saturated-prime-to-six-degrees-all-shifts');
  hasMath(strict.definition, 'N>n\\ge2');
  hasMath(strict.galois, 'J=\\gcd(d,bn)');
  hasMath(saturated.definition, '\\gcd(n,6)=1');
  hasMath(saturated.galois, 'J=\\gcd(d,j,b(n-j))');
  hasMath(saturated.galois, 'J=\\gcd(d,n,b(n-j))');
  hasMath(saturated.galois, 'n!(-1)^jD^{n-j}/A^n');
  const current = highlight('krawtchouk-fixed-cutoff-complete-ranges');
  assert.deepEqual(new Set(current.entryIds), new Set([
    'krawtchouk-fixed-cutoff-coordinate-powers',
    'krawtchouk-saturated-all-shifts-powers'
  ]));
  hasMath(current.scope, 'N\\ge n\\ge1');
  assert.match(current.irreducibility, /degree-one binomial factorization/);
  const rows = await records();
  for (const id of current.entryIds) assert.equal(rows.get(id)?.gal, 'Proved');
  const completed = await json('content/named-updates/2026-12-14-partial-completions/saturated-krawtchouk-all-shifts.json');
  const allShifts = completed.entries.find(row => row.id === 'krawtchouk-saturated-all-shifts-powers');
  hasMath(allShifts.definition, 'n\\ge2');
  hasMath(allShifts.galois, 'G_{\\gcd(d,j,b(n-j))}');
  hasMath(allShifts.galois, 'G_{\\gcd(d,n,b(n-j))}');
  const proof = await read('dist/' + notePage('saturated-krawtchouk-all-shifts'));
  assert.match(prose(proof), /square and cube radical/);
  assert.match(prose(proof), /whole polynomial is the single cyclic group/);
  for (const data of [strict, saturated]) assert.equal(rows.get(data.id)?.gal, 'Proved');
  hasMath(rows.get(strict.id).tex, 'N>n\\ge2', 'The displayed strict cutoff does not become saturated');
  hasMath(rows.get(saturated.id).tex, '\\gcd(n,6)=1', 'The displayed saturated scope retains its degree restriction');
  const grid = entry('krawtchouk-saturated-cutoffs', 'krawtchouk-saturated-grid-gcd-prime-to-six');
  hasMath(grid.definition, '\\gcd(\\gcd(n,j),6)=1');
  assert.match(grid.note, /square[^.]{0,50}cube|cube[^.]{0,50}square/i, 'The earlier scope retains its documented square/cube limitation');
});

test('finite seed tables and restricted-shift results stay on family pages rather than headlines', async () => {
  const excluded = [
    'meixner-complex-shapes-through-five-distinguished-powers',
    'meixner-complex-shapes-through-five-nongrid-powers',
    'meixner-all-complex-quadratic-shifts',
    'krawtchouk-saturated-degrees-through-ten-all-shifts',
    'krawtchouk-saturated-all-degree-nongrid-powers',
    'krawtchouk-saturated-grid-gcd-prime-to-six',
    'al-salam-carlitz-i-primitive-orders-through-sixteen',
    'al-salam-carlitz-ii-primitive-orders-through-sixteen',
    'al-salam-carlitz-i-quadratic-all-bases-shifted-powers',
    'al-salam-carlitz-ii-quadratic-all-bases-shifted-powers',
    'wall-quadratic-all-nonzero-bases-shifted-powers',
    'q-charlier-quadratic-all-nonzero-bases-shifted-powers',
    'q-laguerre-quadratic-all-nonzero-bases-shifted-powers'
  ];
  const rows = await records();
  for (const id of excluded) {
    assert.equal(selectedEntries.has(id), false, id + ' is not a selected headline record');
    assert.ok(rows.has(id), id + ' remains available in the detailed catalogue');
  }
});

test('the all-four-kinds Chebyshev headline includes the faithful raw-polynomial bridge', async () => {
  const current = highlight('chebyshev-coefficient-two-all-kinds-powers');
  assert.ok(current.aliases.includes('chebyshev-coefficient-two-even-powers'));
  hasMath(current.scope, 'P\\in\\{D,E,V,W\\}');
  hasMath(current.scope, 'n,m\\ge1');
  assert.ok(current.proofs.some(proof => proof.slug === 'odd-first-kind-all-powers' && proof.anchor === 'first-kind-raw-polynomial-bridge'));
  const data = entry('odd-first-kind-all-powers', 'chebyshev-first-kind-odd-indices-all-powers');
  hasMath(data.galois, 'N=m');
  hasMath(data.galois, 'N=2m');
  hasMath(data.galois, '\\delta=1,\\varepsilon=-1');
  hasMath(data.irreducibility, 'X^m-4\\varepsilon');
  const published = await pageInfo(notePage('odd-first-kind-all-powers'));
  assert.equal(published.counts.get('first-kind-raw-polynomial-bridge'), 1);
  hasMath(published.tex, '(u-1)/2');
  hasMath(published.tex, '\\kappa\\,2^{\\mathbf1_{D\\mid N}}');
  hasMath(published.tex, 'X^8+X^4-4');
  assert.match(published.text, /splitting degree 16[^.]*splitting degree 32/);
  assert.match(published.text, /joint action on all roots is faithful/i);
});

test('q-family summaries distinguish geometric kernels from full arithmetic groups', async () => {
  const slugs = ['al-salam-carlitz-i-quadratic-all-bases', 'al-salam-carlitz-ii-quadratic-all-bases',
    'al-salam-carlitz-i-cubic-coordinate-powers', 'al-salam-carlitz-ii-cubic-coordinate-powers',
    'wall-quadratic-all-bases', 'q-charlier-quadratic-all-bases', 'q-laguerre-quadratic-all-bases'];
  const rows = await records();
  for (const slug of slugs) for (const data of manifests.get(slug).entries) {
    assert.match(data.galois, /geometric/i, data.id + ' explicitly labels its geometric group');
    assert.match(data.galois, /arithmetic/i, data.id + ' separately describes arithmetic lifts');
    hasMath(data.field, '\\mathbb C(t)');
    hasMath(data.field, 'k(t)');
    assert.match(rows.get(data.id)?.text ?? '', /geometric/i, 'The published record preserves the geometric label');
    assert.match(rows.get(data.id)?.text ?? '', /arithmetic/i, 'The published record preserves the arithmetic label');
  }
  for (const slug of ['wall-rational-compositions', 'q-charlier-fixed-morse-chebyshev-groups', 'q-laguerre-fixed-morse-chebyshev-groups']) {
    const data = manifests.get(slug).entries[0];
    assert.match(data.galois, /geometric group/i);
    assert.match(data.galois, /arithmetic group/i);
    hasMath(data.galois, 'k(\\zeta_e+\\zeta_e^{-1})');
    assert.match(data.galois, /multipliers agree modulo/, 'The cyclotomic action is shared across the Chebyshev blocks');
  }
});

test('q-Laguerre transfers preserve the negative spectral variable and inverse-base exceptions', async () => {
  const fixed = entry('q-laguerre-fixed-morse-chebyshev-groups', 'q-laguerre-fixed-morse-chebyshev-maps-all-positive-bases');
  hasMath(fixed.definition, '\\mathcal L_{n,q}(-R(X),Dt^s)');
  const quadratic = entry('q-laguerre-quadratic-all-bases', 'q-laguerre-quadratic-all-nonzero-bases-shifted-powers');
  for (const transform of ['Q=q^{-1}', 'A_0=-A', 'B_0=-B', 'D_0=D']) hasMath(quadratic.definition, transform);
  assert.match(quadratic.note, /q=-1\/3/);
  assert.match(quadratic.note, /B=-1/);
  const rows = await records();
  hasMath(rows.get(fixed.id).tex, '\\mathcal L_{n,q}(-R(X),Dt^s)', 'The rendered catalogue must not lose the minus sign');
  hasMath(rows.get(quadratic.id).tex, 'B_0=-B');
});

test('current application introductions retain the exceptional norm constants and arithmetic extension', async () => {
  const meixner = await pageInfo(notePage('meixner-positive-shapes-all-powers'));
  const pollaczek = await pageInfo(notePage('meixner-pollaczek-positive-shapes-all-powers'));
  const krawtchouk = await pageInfo(notePage('krawtchouk-strict-cutoffs-all-shifts'));
  const row = (page, keys, expected, label) => {
    const matches = page.setupRows.filter(cells => keys.every((key, index) => cells[index] === compact(key)));
    assert.equal(matches.length, 1, label + ' occurs exactly once in the current introduction');
    assert.deepEqual(matches[0].slice(keys.length), expected.map(compact), label + ' keeps its exact index and norm constant');
  };
  row(meixner, ['Direct', 'B=0'], ['\\gcd(d,bn)', '(-1)^n(a)_nD^n/A^n'], 'Direct zero-shift Meixner');
  row(meixner, ['Transformed', 'B=0'], ['\\gcd(d,n)', '(-1)^n(a)_n/A^n'], 'Transformed zero-shift Meixner');
  row(pollaczek, ['B=i\\lambda'], ['\\gcd(d,n)', '(-i)^n(2\\lambda)_n/A^n'], 'Positive imaginary Pollaczek shift');
  row(pollaczek, ['B=-i\\lambda'], ['\\gcd(d,n)', 'i^n(2\\lambda)_n/A^n'], 'Negative imaginary Pollaczek shift');
  row(krawtchouk, ['Direct', 'B=0'], ['\\gcd(d,bn)', 'C_{N,n}D^n/A^n'], 'Direct zero-shift strict Krawtchouk');
  row(krawtchouk, ['Either', 'B=N'], ['\\gcd(d,n)', '(-1)^nC_{N,n}/A^n'], 'Opposite-endpoint strict Krawtchouk');
  for (const page of [meixner, pollaczek, krawtchouk]) {
    hasMath(page.setupTex, 'K=k(\\zeta_d,\\eta)', 'The current introduction states its exact constant field');
    hasMath(page.setupTex, '\\zeta_J^{\\sum v_i}=\\tau(\\eta)/\\eta', 'Arithmetic rotations retain their constant-field character');
    hasMath(page.setupTex, '[K:k]d^nn!/J', 'The arithmetic order includes the constant-field degree');
    assert.match(page.setupText, /arithmetic action/i);
  }
  hasMath(pollaczek.setupTex, 'i,\\lambda,A,B,E\\in k', 'The general Pollaczek normalization includes i');
  hasMath(pollaczek.setupTex, '\\lambda,A,E\\in k', 'The imaginary-axis normalization retains the smaller coefficient field');
  assert.match(pollaczek.setupText, /imaginary.axis/);
  assert.match(pollaczek.setupText, /adjoining[^.]*unnecessary/, 'The special normalization does not force adjoining i');
});

test('every current headline touched by the edition reaches its actual proof anchor', async () => {
  const editionIds = new Set([...manifests.values()].flatMap(data => data.entries.map(row => row.id)));
  const relevant = highlights.filter(item => item.entryIds.some(id => editionIds.has(id)));
  assert.ok(relevant.length > 0);
  const report = await audit(), routes = new Map(report.routes.map(route => [route.source, route]));
  const applicationHeadlines = new Set(['meixner-positive-shapes-all-shifts-powers',
    'meixner-pollaczek-positive-shapes-all-complex-shifts', 'adjacent-laguerre-all-shifts-powers',
    'krawtchouk-fixed-cutoff-complete-ranges']);
  for (const current of relevant) {
    assert.ok(current.proofs.length, current.id + ' supplies a proof');
    for (const proof of current.proofs) {
      const sourcePath = notePage(proof.slug), source = await pageInfo(sourcePath);
      const moved = routes.get(sourcePath + '#' + proof.anchor);
      assert.equal(source.counts.get(proof.anchor), 1, current.id + ' has a live proof link: ' + proof.slug + '#' + proof.anchor);
      const target = await pageInfo(moved?.page ?? sourcePath);
      assert.equal(target.counts.get(moved?.anchor ?? proof.anchor), 1, current.id + ' reaches one canonical theorem anchor');
      if (applicationHeadlines.has(current.id)) {
        assert.ok(target.breadcrumbs.includes('../families/' + current.family + '.html'),
          current.id + ' lands on its family application, including generated introductory anchors');
      }
    }
  }
});

test('every new note has one family or shared-method owner and every scoped anchor resolves', async () => {
  const report = await audit(), routes = new Map(report.routes.map(route => [route.source, route]));
  const owners = [...organization.families, ...organization.shared];
  assert.deepEqual(report.unassignedNotes, []);
  assert.deepEqual(report.unassignedRecords, []);
  for (const chapter of edition.chapters) {
    const data = manifests.get(chapter.slug), sourcePath = notePage(chapter.slug);
    const primary = owners.filter(owner => (owner.primary ?? []).includes(chapter.slug));
    const splits = owners.flatMap(owner => (owner.sections ?? []).filter(section => section.note === chapter.slug).map(section => ({owner, section})));
    assert.ok(splits.length > 0 || primary.length === 1, chapter.slug + ' has an unambiguous owner or complete partition');
    assert.deepEqual(data.proofFiles, [chapter.slug + '.html']);
    const source = await pageInfo(sourcePath);
    if (!splits.length) assert.ok(source.breadcrumbs.includes('../families/' + primary[0].id + '.html'), chapter.slug + ' publishes the correct owner breadcrumb');
    for (const row of data.entries) for (const section of row.sections ?? []) {
      const key = sourcePath + '#' + section.id, moved = routes.get(key);
      assert.equal(source.counts.get(section.id), 1, key + ' keeps its original route');
      const targetPath = moved?.page ?? sourcePath, anchor = moved?.anchor ?? section.id;
      const target = await pageInfo(targetPath);
      assert.equal(target.counts.get(anchor), 1, key + ' reaches one actual destination');
      if (moved) {
        assert.ok(source.aliases.has(section.id), key + ' publishes a moved-proof alias');
        const actual = new URL(source.aliases.get(section.id), 'https://atlas.test/' + sourcePath);
        assert.equal(actual.pathname + actual.hash, '/' + targetPath + '#' + anchor);
      }
      const recordOwner = organization.families.find(owner => owner.entryIds?.includes(row.id));
      if (recordOwner) assert.ok(target.breadcrumbs.includes('../families/' + recordOwner.id + '.html'), row.id + ' points to its family application rather than only the mixed method');
    }
  }
});

test('all new mixed-note intervals preserve their mathematics and anchors under the assigned owners', async () => {
  const report = await audit();
  const sourceIds = new Set([...organization.families, ...organization.shared].flatMap(owner => (owner.sections ?? []).map(section => section.note)));
  for (const required of ['classical-pencils-complex-shapes', 'complex-meixner-krawtchouk', 'meixner-all-positive-shapes', 'meixner-complex-shape-addendum']) {
    assert.ok(sourceIds.has(required), required + ' retains its family-by-family split');
  }
  for (const slug of sourceIds) {
    const source = report.sources.find(item => item.source === slug);
    assert.ok(source, slug + ' is present in the completed split audit; rebuild after adding the edition');
    const original = await read(folder + slug + '.html');
    const originalIds = allIds(original), preservedIds = [];
    let end = 0, formulaCount = 0;
    for (const part of source.parts) {
      assert.equal(part.start, end, slug + ' has no gaps or overlaps');
      assert.ok(part.end > part.start);
      end = part.end;
      formulaCount += part.expressions;
      const actual = (await pageInfo(part.page)).parts.get(slug + ':' + part.start);
      assert.ok(actual, slug + ' retains its interval starting at ' + part.start);
      assert.equal(actual.mathSha256, part.mathSha256, slug + ' preserves the ordered mathematics');
      assert.deepEqual(actual.anchors, part.anchors, slug + ' preserves every original anchor in its interval');
      preservedIds.push(...actual.anchors);
      if (part.expressions || part.anchors.length) {
        assert.ok(part.family, slug + ' leaves no substantive family chapter on the mixed compatibility page');
        assert.ok((await pageInfo(part.page)).breadcrumbs.includes('../families/' + part.family + '.html'), part.page + ' exposes its assigned owner');
      }
    }
    assert.equal(formulaCount, source.expressions);
    assert.deepEqual(preservedIds, originalIds, slug + ' preserves all original anchors in source order');
  }
  const method = await pageInfo(notePage('complex-meixner-radical-twist-method'));
  for (const [id, count] of method.counts) assert.equal(count, 1, 'The separate addendum method has no duplicated bibliography ID: ' + id);
});
