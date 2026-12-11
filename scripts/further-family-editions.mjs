// Further 11 December reports: exact parameter scopes and independent statuses.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./further-family-chapters.json',import.meta.url),'utf8'));
const connections={
  'further-composition-families':['guide','whole-polynomial-families'],
  'integer-salem-boyd':['arithmetic'],
  'integer-adjacent-chebyshev':['classics'],
  'charlier-polynomial-compositions':['generic-shape-all-powers'],
  'laguerre-polynomial-compositions':['generic-shape-all-powers'],
  'jacobi-rational-compositions':['generic-shape-all-powers'],
  'fixed-cutoff-hahn-rational-compositions':['pasternack-hahn-all-powers'],
  'further-arithmetic-families':['orthogonal-complete-irreducibility'],
  'half-integral-laguerre-powers':['classical-irreducibility-and-normalizations'],
  'gegenbauer-fourteen-positive-shapes':['jacobi-gegenbauer-complete-irreducibility','symmetric-jacobi-direct-resultants'],
  'centered-hahn-fourteen-shapes':['pasternack-hahn-all-powers'],
  'carlitz-independent-coordinate-powers':['carlitz-complete-irreducibility','carlitz-complete-galois-groups']
};

export const furtherFamilyEditions=configuration.chapters.map(chapter=>({
  slug:chapter.slug,
  title:chapter.title,
  description:chapter.title+'. Complete proofs, exact exception lists and primary-source attribution.',
  folder:configuration.folder,
  manifest:chapter.slug+'.json',
  dateLabel:'11 December 2026',
  numberedSections:true,
  relatedChapters:connections[chapter.slug]??[]
}));

export function applyFurtherFamilyNotices({pages,math}){
  const panel=math(String.raw`<section class="named-reader" id="further-family-reports" aria-labelledby="further-family-reports-title">
    <h2 id="further-family-reports-title">Composition theorems and exact exceptions</h2>
    <p>Two further reports add ${configuration.chapters.length} linked proof chapters, with complete statements and the full exceptional factorizations in each stated scope.</p>
    <ul class="named-contribution-list">
      <li><a href="notes/rational-composition-family-index.html">Twenty-three generic orthogonal families</a>: every fixed rational composition in the specified polynomial coordinate, with separate hypotheses for fixed and transcendental \(q\).</li>
      <li><a href="notes/further-arithmetic-families.html">Arithmetic families and their exceptions</a>: Taylor, Laguerre and Gegenbauer sequences, necklace levels, and Hermite Wronskians.</li>
      <li><a href="notes/further-composition-families.html">Integer parameters and polynomial compositions</a>: Salem–Boyd, all four adjacent Chebyshev families, Stern sequences, Charlier and Laguerre.</li>
      <li><a href="notes/multiaffine-torus-pullbacks.html">Coordinate powers and monomial substitutions</a>: multiaffine combinatorial polynomials, symmetric families and Riley components, together with exact low-degree boundaries.</li>
    </ul>
    <p>Each catalogue record states its base field. An indeterminate parameter remains indeterminate, and an irreducibility proof changes the Galois-group column only when it also proves a group statement.</p>
  </section>`);
  const methods=math(String.raw`<section class="named-reader" id="further-methods-title-panel" aria-labelledby="further-methods-title">
    <h2 id="further-methods-title">Methods at a glance: further proofs</h2>
    <div class="table-scroll"><table><thead><tr><th>Argument</th><th>What the proof establishes</th></tr></thead><tbody>
      <tr><td><a href="notes/charlier-polynomial-compositions.html">Ramification at infinity</a></td><td>Symmetric monodromy and small ramification rule out factorization after a polynomial substitution; the degree-two boundaries are explicit.</td></tr>
      <tr><td><a href="notes/fixed-cutoff-hahn-rational-compositions.html">Three Newton bases</a></td><td>Eisenstein specialization and unramified constant fibers give every fixed rational composition for Hahn and q-Hahn at each finite cutoff.</td></tr>
      <tr><td><a href="notes/gegenbauer-fourteen-positive-shapes.html">Resultants, local distances and norms</a></td><td>A uniform large-degree argument and exhaustive exact finite certificates prove the fourteen positive half-integral sequences and their power exceptions.</td></tr>
      <tr><td><a href="notes/multiaffine-torus-pullbacks.html">Coordinate valuations</a></td><td>Primitive valuations control power substitutions and dominant monomial maps, with a separate complete binomial boundary.</td></tr>
      <tr><td><a href="notes/integer-salem-boyd.html">Roots on and off the unit circle</a></td><td>Trace bounds, Rouché's theorem and Kronecker's theorem give exact cyclotomic factors and the unique noncyclotomic residual.</td></tr>
    </tbody></table></div>
    <p>The chapters credit the classical ingredients and identify the argument supplied here. No unrestricted historical-priority claim is made.</p>
  </section>`);
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    const before=pages[file]();
    const marker=/<nav class="named-section-nav"[^>]*>[\s\S]*?<\/nav>/g;
    if([...before.matchAll(marker)].length!==1)throw Error('Expected one further-report panel location: '+name);
    const after=before.replace(marker,navigation=>navigation+panel+(name==='contributions'?methods:''));
    pages[file]=()=>after;
  }
}
