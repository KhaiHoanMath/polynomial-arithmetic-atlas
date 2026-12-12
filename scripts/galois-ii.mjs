// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// The snapshot identifies a question. Only live catalogue data supplies its answer.
import {readFile} from 'node:fs/promises';
const snapshot=JSON.parse(await readFile(new URL('../content/galois-ii-audit.json',import.meta.url),'utf8'));
export const volumeII=JSON.parse(await readFile(new URL('./galois-ii-chapters.json',import.meta.url),'utf8'));
const articleForPage=new Map(volumeII.chapters.map(c=>['named-polynomials/notes/'+c.slug+'.html',c.article]));
const kinds=new Map([
  ['Group formula','Uniform formulas'],
  ['Exact tests','Family-specific tests'],
  ['Selected ranges','Selected parameter ranges'],
  ['General procedure','General procedures'],
  ['Earlier volume','First volume'],
  ['Factorization entry','Factorization only'],
  ['Open here','Further questions']
]);

export function auditContent({byId,owners,nav,esc,titles}){
  const records=snapshot.records.map(({id,original,outcome,articles},i)=>{
    const record=byId.get(id);
    if(!record||!kinds.has(outcome))throw Error('Unmatched Volume II record '+id);
    return {id,record,outcome,original,articles,index:i+1};
  });
  if(new Set(records.map(r=>r.id)).size!==110||records.length!==110)throw Error('Incomplete Volume II inventory');
  const statuses=[...new Set(records.map(r=>r.record.gal))].sort();
  const options=(items,getCount)=>items.map(([value,label])=>
    `<option value="${esc(value)}">${esc(label)} (${getCount(value)})</option>`).join('');
  const assessments=options([...kinds],key=>records.filter(r=>r.outcome===key).length);
  const status=options(statuses.map(s=>[s,s]),key=>records.filter(r=>r.record.gal===key).length);
  const complete=records.filter(r=>r.record.gal==='Proved').length;
  const list=records.map(({id,record,outcome,original,articles,index})=>{
    const guide=owners.get(id)?.[0];
    const links=articles.map(key=>{
      const slug=snapshot.sources[key];
      if(!slug||!titles['named-polynomials/notes/'+slug+'.html'])throw Error('No proof for '+key);
      const proof=record.proofs.find(p=>articleForPage.get(p.page)===key);
      const dest=proof?proof.page.slice('named-polynomials/'.length)+(proof.anchor?'#'+proof.anchor:''):'notes/'+slug+'.html';
      return `<a href="${esc(dest)}">${esc(key)}</a>`;
    });
    const who=guide?`<a href="families/${guide}.html#scope-${id}">Family guide</a>`:'';
    return `<tr data-audit-row="${id}" data-assessment="${esc(outcome)}" data-status="${esc(record.gal)}" id="case-${index}">
      <th scope="row"><a href="../named-polynomials.html#item-${id}">${record.titleHtml}</a><small>${[who,...links].filter(Boolean).join(' · ')}</small></th>
      <td data-label="Article scope">${kinds.get(outcome)}</td><td data-label="Earlier status">${esc(original)}</td>
      <td data-label="Current status"><span class="named-status status-${record.gal.toLowerCase().replaceAll(' ','-')}">${esc(record.gal)}</span></td></tr>`;
  }).join('');
  return `<div class="container page-content group-audit">${nav('')}
  <div class="family-directory-intro"><p>Of the 110 records selected for the second volume, <strong>${complete} now have a Galois group determination</strong> throughout the stated range. Some records concern the same family. Select a title to see the precise field, parameters and action.</p>
  <p>The earlier column records the group status at <a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/407ad84bc6797a417325f6e11dce5ca79e770cc5">the original catalogue revision</a>. Article numbers identify the main proof in each volume. A formula or an exact family test may decide every input. A general procedure can still require monodromy or a seed splitting field.</p>
  <p><a href="notes/rational-substitution-actions.html">Rational substitutions</a> · <a href="notes/arithmetic-power-tower-actions.html">Power towers</a> · <a href="review.html#galois-ii">Review and verification</a></p></div>
  <form class="group-audit-filters" data-group-audit>
  <label>Find a family<input type="search" name="query" placeholder="Family, method or article"></label>
  <label>Article scope<select name="assessment"><option value="">All seven categories</option>${assessments}</select></label>
  <label>Current Galois status<select name="status"><option value="">All statuses</option>${status}</select></label>
  <button type="reset">Reset</button><output aria-live="polite">110 records</output></form>
  <p data-audit-empty hidden>No records match these filters.</p>
  <table class="audit-comparison"><thead><tr><th scope="col">Family and proof</th><th scope="col">Article scope</th><th scope="col">Earlier status</th><th scope="col">Current status</th></tr></thead><tbody>${list}</tbody></table></div>`;
}

export function signTest(slug){
  const stern=slug==='stern-offset-seven-actions';
  if(!stern&&slug!=='jones-winding-five')return '';
  const index=stern?'k':'n', low=stern?5:3;
  const explain=stern?String.raw`At index \(2^k-7\), remove the linear factor when \(k\) is even. The test uses the remaining polynomial \(f_{k-2}\).`:
    String.raw`Enter the degree \(n\) of \(Q_n\). For the torus knot \(T(5,b)\) use \(n=(b+3)/2\) with \(b\ge3\) odd and \(5\nmid b\).`;
  const kernel=stern?String.raw`<span data-kernel="odd">All roots belong to this orbit.</span><span data-kernel="even">The extra root \(-1\) is fixed.</span>`:
    String.raw`<span data-kernel="even">On the paired roots of \(Q_n(X^2)\) the kernel consists of the even sign changes \(C_2^{n-1}\).</span><span data-kernel="full">On the paired roots of \(Q_n(X^2)\) all sign changes \(C_2^n\) occur.</span>`;
  return String.raw`<form class="sign-test" data-sign-test="${stern?'stern':'jones'}" id="discriminant-test" hidden>
    <h2>Check a ${stern?'Stern index':'folded degree'}</h2><p>${explain}</p>
    <label>\(${index}\) from ${low} to 5,000<input name="index" type="number" min="${low}" max="5000" step="1" value="7" required></label>
    <div data-sign-output hidden><p aria-live="polite">The discriminant is <strong data-sign-class></strong>. The ${stern?'residual':'folded'} group is the <strong data-sign-name></strong> group of degree <strong data-group-degree></strong>. ${kernel}</p>
    <details><summary>Exact integer discriminant</summary><samp data-integer></samp></details></div></form>`;
}
