// Reviewed manuscript chapters and their links to earlier proved scopes.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./completed_families/editions.json',import.meta.url),'utf8'));
const replaceOnce=(html,pattern,replacement,label)=>{
  if([...html.matchAll(new RegExp(pattern.source,'g'))].length!==1)throw Error('Expected one '+label);
  return html.replace(pattern,replacement);
};
const connections={
  'gould-hopper-complete-arithmetic':['gould-hopper-arithmetic','gould-hopper-all-irreducible','gould-hopper-expanded-regions'],
  'gould-hopper-fixed-sign-irreducibility':['gould-hopper-all-irreducible'],
  'gould-hopper-complete-quadratics':['prime-index-factorial-trinomials'],
  'gould-hopper-through-two-hundred-fifty-six':['gould-hopper-sixty-four-bands','gould-hopper-folded-cubics','gould-hopper-folded-quartics'],
  'gould-hopper-fixed-arithmetic-rule':['gould-hopper-order-groups','gould-hopper-almost-all-orders'],
  'third-geometric-complete-families':['third-derivative-prime-offsets','third-derivative-even-block-exclusions'],
  'third-geometric-divisibility-families':['binomial-truncations-through-fifteen','middle-derivative-irreducibility'],
  'bateman-uniform-binary':['bateman-small-offsets','bateman-binary-obstruction-towers'],
  'bateman-uniform-successor':['bateman-dyadic-groups','bateman-second-successor']
};

export const completedFamilyEditions=configuration.documents.flatMap(document=>document.units.map(unit=>({
  ...unit,
  folder:configuration.folder,
  manifest:`${unit.slug}.json`,
  dateLabel:'10 December 2026',
  numberedSections:true,
  relatedChapters:connections[unit.slug]??[]
})));

export function applyCompletedFamilyNotices({pages,math}){
  const notices=[
    [['gould-hopper-arithmetic','gould-hopper-extended-groups','gould-hopper-all-irreducible','gould-hopper-expanded-regions','gould-hopper-sixty-four-bands','gould-hopper-order-groups','gould-hopper-almost-all-orders'],
      'The <a href="gould-hopper-complete-arithmetic.html">complete report</a> now proves irreducibility at both fixed signs in every order and folded degree. It determines the full arithmetic group for every folded degree from 3 through 256, the exact quadratic-core groups in all orders, and the fixed-sign conductor rule throughout the stated larger regions. The unrestricted arithmetic-group question remains partial.'],
    [['third-derivative-prime-offsets','third-derivative-even-block-exclusions','middle-derivative-irreducibility'],
      'The <a href="third-geometric-complete-families.html">completed third-derivative families</a> retain all-index irreducibility and add exact groups at eight fixed cofactors and whenever the cofactor divides p − 1 or p + 1. The sextic exception and the even-square alternating cases are stated explicitly. These are complete infinite subfamilies of the unrestricted group problem.'],
    [['bateman-small-offsets','bateman-binary-obstruction-towers','bateman-dyadic-groups','bateman-second-successor'],
      'The <a href="bateman-uniform-binary.html">uniform binary theorem</a> and <a href="bateman-uniform-successor.html">successor theorem</a> remove the binary-exponent cutoff in their local factor-degree statements and give six further complete symmetric-group families. The <a href="bateman-odd-prime-obstruction.html">degree-366 counterexample</a> concerns a proposed odd-prime local analogue; it does not assert reducibility over the rationals.']
  ];
  for(const [slugs,note]of notices)for(const slug of slugs){
    const file=`named-polynomials/notes/${slug}.html`;
    const old=pages[file]();
    const marker=/<div class="container (?:narrow page-content|named-page named-prose named-note-page)">/g;
    if([...old.matchAll(marker)].length<1)throw Error('Missing completed-family notice location: '+slug);
    const rendered=old.replace(new RegExp(marker.source),opening=>opening+
      '<aside class="named-latest-result"><p><strong>Complete family extensions.</strong> '+math(note)+'</p></aside>');
    pages[file]=()=>rendered;
  }

  const reportCounts={
    gouldHopper:configuration.documents.find(document=>document.key==='gould-hopper-complete').units.length,
    thirdDerivative:configuration.documents.find(document=>document.key==='third-geometric-complete').units.length,
    bateman:configuration.documents.filter(document=>document.key.startsWith('bateman-')).reduce((count,document)=>count+document.units.length,0)
  };
  const reportTotal=Object.values(reportCounts).reduce((sum,count)=>sum+count,0);
  const reports=math(`<section class="named-reader" id="completed-family-reports" aria-labelledby="completed-family-reports-title">
    <h2 id="completed-family-reports-title">Completed-family reports</h2>
    <p>The five reports contain ${reportTotal} proof pages: ${reportCounts.gouldHopper} Gould–Hopper, ${reportCounts.thirdDerivative} third-derivative and ${reportCounts.bateman} Bateman pages.</p>
    <ul class="named-contribution-list">
      <li><a href="notes/gould-hopper-complete-arithmetic.html">Gould–Hopper: complete report</a>. Every fixed-sign residual is irreducible; full arithmetic groups in folded degrees 3–256 and exact groups in the stated larger regions.</li>
      <li><a href="notes/third-geometric-complete-families.html">Third geometric derivatives: complete families</a>. Irreducibility in every positive degree and exact groups for eight fixed cofactors and both cofactor-divisibility families.</li>
      <li><a href="notes/bateman-uniform-binary.html">Bateman: uniform binary theorem</a>. For every \\(n\\ge1\\), each factor degree over \\(\\mathbb Q_2\\) is divisible by \\(2^{v_2(n)}\\); four complete symmetric-group towers.</li>
      <li><a href="notes/bateman-uniform-successor.html">Bateman: uniform successor theorem</a>. For \\(n\\ge9\\), \\(n\\equiv1\\pmod8\\), exactly one factor over \\(\\mathbb Q_2\\) is linear and all other factor degrees are divisible by \\(2^{v_2(n-1)}\\); two complete symmetric-group towers.</li>
      <li><a href="notes/bateman-odd-prime-obstruction.html">Bateman: odd-prime local obstruction</a>. Quadratic factors over \\(\\mathbb Q_3\\) in degrees 366 and 1095 disprove the proposed local analogue; no rational reducibility is asserted.</li>
    </ul>
  </section>`);
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    const old=pages[file]();
    if(old.includes('id="completed-family-reports"'))throw Error('Repeated completed-family report panel: '+name);
    const rendered=replaceOnce(old,/<nav class="named-section-nav"[^>]*>[\s\S]*?<\/nav>/,
      navigation=>navigation+reports,name+' named-section navigation');
    pages[file]=()=>rendered;
  }

  const derivativeFile='named-polynomials/notes/round2-orthogonal.html';
  const derivativePage=pages[derivativeFile]();
  const derivativeNotice='<aside class="named-latest-result"><p><strong>Completed third-derivative families.</strong> The <a href="third-geometric-complete-families.html">complete report</a> adds exact groups at eight fixed cofactors and whenever the cofactor divides p − 1 or p + 1, with all four offsets and every prime parameter in the stated ranges. The exceptional sextic and even-square alternating cases remain explicit; the unrestricted group classification remains partial.</p></aside>';
  const updatedDerivative=replaceOnce(derivativePage,/<h2 id="proof-round2-orthogonal--cesaro-polynomials-and-derivatives-of-geometric-sums">[\s\S]*?<\/h2>/,
    heading=>heading+derivativeNotice,'geometric-derivative section heading');
  pages[derivativeFile]=()=>updatedDerivative;

  const reviewFile='named-polynomials/review.html';
  const reviewPage=pages[reviewFile]();
  const updatedReview=replaceOnce(reviewPage,/<tr><td>16\. Gould–Hopper polynomials<\/td>[\s\S]*?<\/tr>/,
    row=>row.replace(/<\/td><\/tr>$/,' The <a href="notes/gould-hopper-complete-arithmetic.html">complete report</a> adds universal fixed-sign irreducibility, full arithmetic groups in folded degrees 3–256, and exact groups in the stated larger regions.</td></tr>'),
    'Gould–Hopper method-review row');
  pages[reviewFile]=()=>updatedReview;
}
