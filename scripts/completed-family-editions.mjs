// Reviewed manuscript chapters and their links to earlier proved scopes.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./completed_families/editions.json',import.meta.url),'utf8'));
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
    [['gould-hopper-arithmetic','gould-hopper-all-irreducible','gould-hopper-expanded-regions','gould-hopper-sixty-four-bands','gould-hopper-order-groups','gould-hopper-almost-all-orders'],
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
}
