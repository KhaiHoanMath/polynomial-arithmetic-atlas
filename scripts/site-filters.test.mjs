// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { JSDOM } from 'jsdom';

const script=await readFile(new URL('../static/assets/site.js',import.meta.url),'utf8');
const html=`<!doctype html><html><body><form data-filter-form data-noun="references">
 <input name="q"><select name="subject"><option value="">All subjects</option><option>foundations</option><option>finite-fields</option><option>galois</option></select>
 <select name="kind"><option value="">All types</option><option>Paper</option><option>Book</option></select>
 <select name="status"><option value="">All statuses</option><option>Preprint theorem</option><option>Published theorem</option></select>
 <select name="sort"><option value="default">Default</option><option value="title">Title</option></select><p data-filter-count></p></form>
 <p data-empty hidden>No matches</p><div data-filter-list>
 <article id="shared" data-filter-item data-subject="foundations finite-fields" data-kind="Paper" data-status="Preprint theorem" data-search="Frobenius"><h2>Frobenius</h2></article>
 <article id="book" data-filter-item data-subject="finite-fields" data-kind="Book" data-status="Published theorem" data-search="Finite fields"><h2>Finite fields</h2></article>
 <article id="group" data-filter-item data-subject="galois" data-kind="Paper" data-status="Published theorem" data-search="Galois groups"><h2>Galois groups</h2></article>
 </div></body></html>`;
function setup(query='') {
 const dom=new JSDOM(html,{url:'https://example.org/bibliography.html'+query,runScripts:'outside-only',pretendToBeVisual:true});
 dom.window.HTMLElement.prototype.scrollIntoView=function(){};
 dom.window.eval(script);
 const visible=()=>[...dom.window.document.querySelectorAll('[data-filter-item]')].filter(node=>!node.hidden).map(node=>node.id);
 const select=(name,value)=>{const control=dom.window.document.querySelector(`[name="${name}"]`);control.value=value;control.dispatchEvent(new dom.window.Event('change'));};
 return {dom,visible,select};
}

test('subject links include shared references and combine correctly with type and status filters',()=>{
 const {dom,visible,select}=setup('?subject=finite-fields');
 try {
  assert.deepEqual(visible(),['shared','book']);
  select('kind','Paper');
  assert.deepEqual(visible(),['shared']);
  select('status','Published theorem');
  assert.deepEqual(visible(),[]);
  select('status','Preprint theorem');
  assert.deepEqual(visible(),['shared']);
  assert.equal(dom.window.document.querySelector('[data-filter-count]').textContent,'1 of 3 references shown');
  select('subject','galois');
  assert.deepEqual(visible(),[]);
 } finally {dom.window.close();}
});

test('a permanent reference link remains reachable through an active subject filter',()=>{
 const {dom,visible}=setup('?subject=finite-fields#group');
 try {
  assert.deepEqual(visible(),['shared','book','group']);
  assert.equal(dom.window.location.hash,'#group');
  assert.equal(dom.window.document.querySelector('[name="subject"]').value,'');
 } finally {dom.window.close();}
});
