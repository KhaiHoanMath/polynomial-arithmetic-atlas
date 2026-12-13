// Test-only readers for the lightweight catalogue and its complete family records.
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {elementRange} from '../family-organization.mjs';

export const decodeAttribute = value => String(value ?? '').replace(/&(?:amp|lt|gt|quot|apos|nbsp|#\d+|#x[0-9a-f]+);/gi, entity => {
  const named = {'&amp;':'&', '&lt;':'<', '&gt;':'>', '&quot;':'"', '&apos;':"'", '&nbsp;':'\u00a0'};
  if (entity.startsWith('&#')) {
    const number = entity[2].toLowerCase() === 'x' ? parseInt(entity.slice(3, -1), 16) : Number(entity.slice(2, -1));
    return String.fromCodePoint(number);
  }
  return named[entity.toLowerCase()];
});
export const attribute = (opening, name) => {
  const match = opening.match(new RegExp('(?:^|\\s)' + name + '="([^"]*)"'));
  return match ? decodeAttribute(match[1]) : undefined;
};
export function recordArticles(html) {
  return [...html.matchAll(/<article\b[^>]*\bdata-named-entry\b[\s\S]*?<\/article>/g)].map(match => {
    const body = match[0], opening = body.slice(0, body.indexOf('>') + 1);
    const id = attribute(opening, 'id')?.replace(/^item-/, '');
    assert.ok(id, 'Every catalogue record has its stable item ID');
    const attributes = Object.fromEntries([...opening.matchAll(/\s([\w-]+)="([^"]*)"/g)]
      .map(item => [item[1], decodeAttribute(item[2])]));
    return {id, body, opening, attributes, start:match.index};
  });
}

export async function readCompleteCatalogueRecords(root = new URL('../../', import.meta.url)) {
  const html = await readFile(new URL('dist/named-polynomials.html', root), 'utf8');
  const index = recordArticles(html), records = new Map(), groups = new Map();
  for (const row of index) {
    assert.equal(records.has(row.id), false, 'Exactly one index row: ' + row.id);
    const links = [...row.body.matchAll(/<a\b[^>]*\bdata-complete-record\b[^>]*>/g)];
    assert.equal(links.length, 1, row.id + ' has one authoritative complete-record link');
    const target = attribute(links[0][0], 'href');
    const resolved = new URL(target, 'https://atlas.test/named-polynomials.html');
    const page = resolved.pathname.slice(1), scope = decodeURIComponent(resolved.hash.slice(1));
    assert.equal(resolved.origin, 'https://atlas.test');
    assert.match(page, /^named-polynomials\/families\/[a-z0-9-]+\.html$/);
    assert.equal(scope, 'scope-' + row.id, row.id + ' retains its complete family-scope anchor');
    const record = {id:row.id, indexBody:row.body, attributes:row.attributes,
      page, target, scope, guide:attribute(row.opening, 'data-guide'),
      irr:attribute(row.opening, 'data-irr'), gal:attribute(row.opening, 'data-gal'),
      review:attribute(row.opening, 'data-review')};
    records.set(row.id, record);
    const entries = groups.get(page) ?? [];
    entries.push(record);
    groups.set(page, entries);
  }
  for (const [page, entries] of groups) {
    const content = await readFile(new URL('dist/' + page, root), 'utf8');
    const articles = recordArticles(content), byId = new Map();
    for (const article of articles) {
      assert.equal(byId.has(article.id), false, page + ' repeats a complete record: ' + article.id);
      byId.set(article.id, article);
    }
    for (const record of entries) {
      const full = byId.get(record.id);
      assert.ok(full, record.id + ' has its original complete article on ' + page);
      const safe = record.scope.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const scopes = [...content.matchAll(new RegExp('<details\\b[^>]*\\bid="' + safe + '"[^>]*>', 'g'))];
      assert.equal(scopes.length, 1, page + ' has one ' + record.scope);
      const range = elementRange(content, scopes[0].index);
      assert.ok(full.start >= range.openEnd && full.start + full.body.length <= range.endStart,
        record.id + ' is inside its linked family-scope disclosure');
      Object.assign(record, {body:full.body, fullAttributes:full.attributes});
    }
  }
  return records;
}

export function completeRecordLinks(record, currentOnly = false) {
  let body = record.body;
  if (currentOnly) {
    body = [...body.matchAll(/<(?:p|div)\b[^>]*class="[^"]*\bnamed-proof-links\b[^"]*"[^>]*>/g)]
      .map(match => {
        const range = elementRange(record.body, match.index);
        return record.body.slice(range.start, range.end);
      }).join('\n');
  }
  return [...body.matchAll(/\bhref="([^"]*)"/g)].map(match =>
    new URL(decodeAttribute(match[1]), 'https://atlas.test/' + record.page).pathname +
    new URL(decodeAttribute(match[1]), 'https://atlas.test/' + record.page).search +
    new URL(decodeAttribute(match[1]), 'https://atlas.test/' + record.page).hash);
}
