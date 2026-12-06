// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Exercise the generated catalogue with the same script used in the browser.
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {test} from 'node:test';
import {JSDOM} from 'jsdom';

const base=new URL('../',import.meta.url);
const [html,script,rows,contributions]=await Promise.all([
 readFile(new URL('dist/named-polynomials.html',base),'utf8'),
 readFile(new URL('dist/assets/named-polynomials.js',base),'utf8'),
 readFile(new URL('research/named-polynomials/catalogue/families.json',base),'utf8').then(JSON.parse),
 readFile(new URL('research/named-polynomials/catalogue/contributions.json',base),'utf8').then(JSON.parse)
]);
const dom=new JSDOM(html,{url:'https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html?irr=Proved&gal=Open',runScripts:'outside-only',pretendToBeVisual:true});
const w=dom.window,d=w.document;
w.HTMLElement.prototype.scrollIntoView=function(){};
w.eval(script);
const form=d.getElementById('named-filters');
const visible=()=>[...d.querySelectorAll('[data-named-entry]')].filter(e=>!e.hidden).map(e=>e.id.slice(5)).sort();
const set=(name,value)=>{form.elements.namedItem(name).value=value;form.dispatchEvent(new w.Event('change',{bubbles:true}));};
const tick=()=>new Promise(resolve=>w.setTimeout(resolve,5));

test('catalogue filters, provenance and deep links work on generated records',async()=>{
 assert.equal(d.querySelectorAll('[data-named-entry]').length,rows.length);
 assert.deepEqual(visible(),rows.filter(r=>r.irStatus==='Proved'&&r.gStatus==='Open').map(r=>r.id).sort());
 assert.match(d.getElementById('named-count').textContent,/of 479 scoped entries/);
 set('irr','Open');set('gal','Partial');
 assert.deepEqual(visible(),rows.filter(r=>r.irStatus==='Open'&&r.gStatus==='Partial').map(r=>r.id).sort());
 assert.equal(new URL(w.location.href).searchParams.get('irr'),'Open');
 form.reset();await tick();
 assert.equal(visible().length,rows.length);
 assert.equal(new URL(w.location.href).search,'');
 set('q','Delannoy');
 assert.ok(visible().includes('legendre-parity'),'the Legendre normalization is discoverable by its Delannoy alias');
 set('q','');set('contribution','Proposed theorem');
 const records=contributions.entries??contributions;
 assert.deepEqual(visible(),rows.filter(r=>(records[r.id].contributionType??[]).includes('Proposed theorem')).map(r=>r.id).sort());
 set('q','no-such-family-9fbc04');
 assert.equal(visible().length,0);assert.equal(d.getElementById('named-empty').hidden,false);
 w.location.hash='item-yamamura-logarithmic-taylor';
 await tick();
 assert.ok(visible().includes('yamamura-logarithmic-taylor'),'a deep link reveals an entry hidden by filters');
 assert.equal(form.elements.namedItem('q').value,'');
 form.reset();await tick();
 assert.equal(w.location.hash,'');assert.equal(visible().length,rows.length);
 w.history.replaceState(null,'','?irr=invalid-status&gal=Claimed');
 w.dispatchEvent(new w.PopStateEvent('popstate'));
 assert.equal(form.elements.namedItem('irr').value,'');
 assert.deepEqual(visible(),rows.filter(r=>r.gStatus==='Claimed').map(r=>r.id).sort());
 dom.window.close();
});
