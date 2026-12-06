import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const require=createRequire(import.meta.url);
const edition=path.dirname(fileURLToPath(import.meta.url));
const {JSDOM}=require(require.resolve('jsdom',{paths:[edition,process.env.POLYNOMIAL_ATLAS_TEST_NODE_MODULES||'']}));

const archive=path.dirname(edition);
const html=readFileSync(process.argv[2]||path.join(archive,'rebuilt/named-polynomial-index.html'),'utf8');
const rows=JSON.parse(readFileSync(path.join(archive,'catalogue/families.json'),'utf8'));
const dom = new JSDOM(html, {
  url:'https://private-review.invalid/index.html?irr=Open&gal=Partial&review=New+proof+supplied',
  runScripts:'dangerously', pretendToBeVisual:true,
  beforeParse(window){window.HTMLElement.prototype.scrollIntoView=function(){};},
});
const w=dom.window, d=w.document;
assert.equal(d.querySelectorAll('script').length,1);
const visible=()=>Array.from(d.querySelectorAll('article.entry')).filter(el=>!el.hidden);
const change=(id,value)=>{const el=d.querySelector('#'+id);el.value=value;el.dispatchEvent(new w.Event('input',{bubbles:true}));};
const reset=()=>d.querySelector('#reset').click();
assert.deepEqual(visible().map(e=>e.id).sort(),['item-apery-zeta2-polynomials','item-apery-zeta3-polynomials']);
assert.equal(d.querySelector('#show-filters').getAttribute('aria-expanded'),'true');
reset();assert.equal(visible().length,479);
change('search','apery');assert.equal(visible().length,2);
assert.equal(new URL(w.location.href).searchParams.get('q'),'apery');
reset();change('search','Delannoy');assert.equal(visible().length,1);assert.equal(visible()[0].id,'item-legendre-parity');
reset();change('search','goncarov');assert.equal(visible().length,1);
reset();change('irr','Proved');change('gal','Partial');assert.equal(visible().length,25);
change('topic','Orthogonal polynomials');assert(visible().some(e=>e.id==='item-multiple-hermite-independent-centers'));
reset();change('review','Certificates replayed');assert.deepEqual(visible().map(e=>e.id),['item-fekete-prime','item-truncated-binomial-sextic-arithmetic']);
reset();change('search','no_such_polynomial_entry');assert.equal(visible().length,0);assert.equal(d.querySelector('#empty').hidden,false);
// Following a directory deep link reveals an entry even when the current filter hid it.
w.history.replaceState(null,'','#item-apery-zeta2-polynomials');w.dispatchEvent(new w.HashChangeEvent('hashchange'));
assert.equal(d.querySelector('#item-apery-zeta2-polynomials').hidden,false);
assert.equal(d.querySelector('#search').value,'');
// A proof link must expand its chapter and instantiate its deferred mathematical content.
w.history.replaceState(null,'','#proof-multiple--multiple-hermite-polynomials-with-independent-centers');
w.dispatchEvent(new w.HashChangeEvent('hashchange'));
assert(d.getElementById('proof-multiple--multiple-hermite-polynomials-with-independent-centers'));
assert.equal(d.getElementById('proof-multiple').open,true);
// Invalid query values cannot silently hide the whole catalogue; history navigation restores valid ones.
w.history.replaceState(null,'','?gal=not-a-status&q=apery');w.dispatchEvent(new w.PopStateEvent('popstate'));
assert.equal(d.querySelector('#gal').value,'');assert.equal(visible().length,2);
reset();
for(const chapter of d.querySelectorAll('details.chapter')){
  chapter.open=true;chapter.dispatchEvent(new w.Event('toggle'));
}
const ids=Array.from(d.querySelectorAll('[id]')).map(e=>e.id);
assert.equal(new Set(ids).size,ids.length,'duplicate HTML IDs');
const missing=[];
for(const a of d.querySelectorAll('a[href^="#"]')){
  const id=decodeURIComponent(a.getAttribute('href').slice(1));
  if(id&&!d.getElementById(id))missing.push(id);
}
assert.deepEqual([...new Set(missing)],[],'broken in-document links');
assert.equal(d.querySelectorAll('article.entry').length,rows.length);
assert.equal(d.querySelectorAll('details.chapter').length,48); // 47 chapters plus manuscript guide.
for(const row of rows){
  const entry=d.getElementById('item-'+row.id);assert(entry);
  assert.equal(entry.dataset.ir,row.irStatus);assert.equal(entry.dataset.gal,row.gStatus);
  assert(entry.querySelector('.proof-locator a'),'missing proof passage for '+row.id);
}
assert.equal(d.querySelectorAll('.katex-error').length,0);
console.log(JSON.stringify({entries:rows.length,proofChapters:47,uniqueIds:ids.length,
  internalLinks:d.querySelectorAll('a[href^="#"]').length,
  checks:['independent status filters','accent-insensitive aliases','persisted query','empty state','reset',
    'hidden entry deep link','lazy proof expansion','history restoration','invalid query','all internal anchors',
    'all entry proof locators','no math errors']},null,2));
w.close();
