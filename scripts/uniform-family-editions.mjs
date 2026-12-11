// Exact scopes from the two complete-family reports and the supplied portrait manuscript.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./uniform-family-chapters.json',import.meta.url),'utf8'));
const connections={
  'uniform-methods-overview':['uniform-classifications-overview','uniform-families-scope-index'],
  'uniform-classifications-overview':['uniform-methods-overview','uniform-families-scope-index'],
  'laguerre-integral-earlier-band':['laguerre-integral-complete-band','laguerre-negative-integral-band'],
  'laguerre-integral-complete-band':['laguerre-integral-earlier-band','laguerre-two-block-newton','consecutive-smooth-pell','laguerre-negative-integral-band'],
  'laguerre-two-block-newton':['laguerre-integral-complete-band'],
  'consecutive-smooth-pell':['laguerre-integral-complete-band'],
  'necklace-level-compositions':['arithmetic','uniform-methods-overview'],
  'balanced-continuous-dual-hahn':['positive-pencil-fixed-sum-families'],
  'positive-pencil-fixed-sum-families':['balanced-continuous-dual-hahn'],
  'newton-translation-principles':['newton-polynomial-compositions','newton-rational-compositions'],
  'newton-polynomial-compositions':['newton-rational-compositions','fixed-q-polynomial-compositions'],
  'newton-rational-compositions':['newton-polynomial-compositions','meixner-rational-parameter-powers'],
  'fixed-complex-q-families':['askey-wilson-complex-bases','fixed-q-polynomial-compositions'],
  'askey-wilson-complex-bases':['fixed-complex-q-families'],
  'multiple-hermite-rational-compositions':['one-moving-graph-potential','newton-translation-principles'],
  'stern-period-four-factorization':['quadratic-trace-lucas-factorization','stern-lucas-source-comparison'],
  'quadratic-trace-lucas-factorization':['stern-period-four-factorization','quartic-octic-complete-factorization','totally-real-norm-families'],
  'quartic-octic-complete-factorization':['totally-real-norm-families','quadratic-trace-lucas-factorization'],
  'totally-real-norm-families':['quartic-octic-complete-factorization'],
  'uniform-methods-verification':['uniform-classifications-verification'],
  'uniform-classifications-verification':['uniform-methods-verification'],
  'uniform-families-scope-index':['uniform-methods-overview','uniform-classifications-overview']
};

const chapterOrder=new Map(configuration.chapters.map((chapter,index)=>[chapter.slug,index]));
export const uniformFamilyEditions=[...configuration.chapters.map((chapter,index)=>({
  slug:chapter.slug,
  title:chapter.title,
  description:chapter.title+'. Full argument, exact parameter and field hypotheses, exceptions, and source attribution.',
  folder:configuration.folder,
  manifest:chapter.slug+'.json',
  dateLabel:'11 December 2026',
  numberedSections:true,
  relatedChapters:(connections[chapter.slug]??[]).filter(slug=>!chapterOrder.has(slug)||chapterOrder.get(slug)<index)
})),{
  slug:'dynamical-portraits',
  title:'Misiurewicz portraits: uniform manuscript claims and certified examples',
  description:'Precise prime-degree irreducibility claims, their complete-section proof, independent finite Galois certificates, and the unresolved general questions.',
  folder:configuration.folder,
  manifest:'dynamical-portraits.json',
  dateLabel:'11 December 2026',
  numberedSections:true,
  relatedChapters:['uniform-classifications-overview']
}];

export function applyUniformFamilyNotices({pages,math}){
  const panel=math(String.raw`<section class="named-reader" id="uniform-family-reports" aria-labelledby="uniform-family-reports-title">
    <h2 id="uniform-family-reports-title">Uniform classifications and exact boundaries</h2>
    <p>The two complete-family reports are available in ${configuration.chapters.length} proof chapters. The <a href="notes/uniform-families-scope-index.html">scope index</a> distinguishes fixed parameters, independent parameters, the coefficient field, and the allowed substitutions.</p>
    <ul class="named-contribution-list">
      <li><a href="notes/laguerre-integral-complete-band.html">Integral Laguerre, rook and matching families</a>: every degree and power for \(0\le a\le2160\), with the exact quadratic, quartic and degree-one exceptions. The separate <a href="notes/laguerre-negative-integral-band.html">negative-parameter theorem</a> covers \(-1806\le a\le-1\).</li>
      <li><a href="notes/necklace-level-compositions.html">Necklace levels and compositions</a>: all-index coprime and size criteria, prime-power index families, and complete exceptional dyadic factorizations.</li>
      <li><a href="notes/newton-rational-compositions.html">Newton expansions under rational composition</a>: a uniform theorem from degree five, with sharp lower-degree boundaries and explicit classical and \(q\)-family applications.</li>
      <li><a href="notes/positive-pencil-fixed-sum-families.html">Fifty-seven fixed-sum Hahn families</a> and <a href="notes/askey-wilson-complex-bases.html">fixed complex bases</a>: full statements include the exceptional and root-of-unity cases.</li>
      <li><a href="notes/stern-period-four-factorization.html">Ordinary Stern words of period at most four</a>, <a href="notes/quadratic-trace-lucas-factorization.html">quadratic-trace Lucas sequences</a>, and <a href="notes/ihara-hashimoto-reducibility.html">whole Ihara–Hashimoto polynomials</a>: complete classifications in the stated scopes.</li>
      <li><a href="notes/dynamical-portraits.html">Misiurewicz portraits</a>: a separately labelled uniform manuscript claim, conditional group criteria, and independently certified finite examples.</li>
    </ul>
    <p>Every entry has independent irreducibility and Galois-group statuses. The <a href="notes/uniform-classifications-verification.html">verification guide</a> separates exhaustive finite proof inputs from diagnostic examples; neither replaces an infinite-range proof.</p>
  </section>`);
  const methods=math(String.raw`<section class="named-reader" id="uniform-methods-panel" aria-labelledby="uniform-methods-title">
    <h2 id="uniform-methods-title">Methods at a glance: uniform arguments</h2>
    <div class="table-scroll"><table><thead><tr><th>Method</th><th>What it proves</th><th>Boundary that matters</th></tr></thead><tbody>
      <tr><td><a href="notes/laguerre-two-block-newton.html">Two valuation blocks and a finite Pell reduction</a></td><td>Uniform exclusion of possible Laguerre factor degrees, followed by exhaustive exact certification.</td><td>The parameter interval is bounded; the degree is not.</td></tr>
      <tr><td><a href="notes/newton-rational-compositions.html">Leading forms, genus and intermediate fields</a></td><td>Irreducibility after every fixed rational substitution for a Newton expansion in degree at least five.</td><td>The rational function is independent of the free parameter. Degree four has a real obstruction.</td></tr>
      <tr><td><a href="notes/positive-pencil-fixed-sum-families.html">Positive matrix pencils and primitive leading forms</a></td><td>Noncommutation forces absolute irreducibility and survives every polynomial substitution.</td><td>Positivity and the primitive action on distinct slopes are hypotheses.</td></tr>
      <tr><td><a href="notes/multiple-hermite-rational-compositions.html">A free translation and Gauss's lemma</a></td><td>Rational substitutions of a translated irreducible polynomial remain irreducible after clearing the denominator.</td><td>The translation parameter stays transcendental.</td></tr>
      <tr><td><a href="notes/totally-real-norm-families.html">House bounds and norm descent</a></td><td>Relative cubic and quartic classifications give explicit irreducible factors over the rationals.</td><td>The coefficient field and every real conjugate must meet the stated conditions.</td></tr>
    </tbody></table></div>
    <p>The proof notes identify their classical inputs and the argument supplied in the manuscript. Finite verification and source comparison do not establish historical priority.</p>
  </section>`);
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    const before=pages[file]();
    const marker=/<nav class="named-section-nav"[^>]*>[\s\S]*?<\/nav>/g;
    if([...before.matchAll(marker)].length!==1)throw Error('Expected one uniform-report panel location: '+name);
    const after=before.replace(marker,navigation=>navigation+panel+(name==='contributions'?methods:''));
    pages[file]=()=>after;
  }
  const catalogue='named-polynomials.html';
  const before=pages[catalogue]();
  const marker=/<div class="container named-page">/g;
  if([...before.matchAll(marker)].length!==1)throw Error('Expected one catalogue uniform-report location');
  const notice='<aside class="named-latest-result"><p><strong>Uniform classifications.</strong> New proofs cover integral Laguerre parameters through 2160, rational Newton compositions, necklace levels, periodic Stern sequences and further exact scopes. <a href="named-polynomials/notes/uniform-families-scope-index.html">Read the scope index</a> or <a href="named-polynomials/contributions.html#uniform-methods-panel">compare the methods</a>. The <a href="named-polynomials/notes/dynamical-portraits.html">dynamical portrait manuscript</a> has its own claim and verification labels.</p></aside>';
  const after=before.replace(marker,navigation=>navigation+notice);
  pages[catalogue]=()=>after;
}
