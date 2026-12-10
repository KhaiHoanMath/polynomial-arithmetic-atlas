// Proof chapters from the reviewed Ore and polynomial-arithmetic continuation.
const folder='2026-12-10-ore-and-extensions';
const chapter=(slug,title,description,relatedChapters=[])=>({
  folder,manifest:`${slug}.json`,slug,title,description,relatedChapters,
  dateLabel:'10 December 2026',numberedSections:true
});

export const continuationEditions=[
  chapter('ore-scalar-all-ranks','Ore scalar pencils in every rank',
    'Every coefficient support and rank: exact geometric and arithmetic groups, constants, projective and affine equations, and all polynomial decompositions.',['resolvents']),
  chapter('third-derivative-prime-offsets','Third geometric derivatives: irreducibility and exact prime-offset groups',
    'All-index irreducibility from the middle-derivative theorem; exact groups on three prime-offset lines and through index 150, including the exceptional sextic.',['middle-derivative-irreducibility','second-derivative-groups','binomial-truncations-through-fifteen']),
  chapter('gould-hopper-expanded-regions','Gould–Hopper: larger proved regions and a local norm criterion',
    'Exact arithmetic groups throughout an explicit union of degree, total-index and order ranges, with constant fields and rational specializations.',['gould-hopper-order-groups','gould-hopper-sixty-four-bands','gould-hopper-almost-all-orders']),
  chapter('exponential-section-discriminants','Exact local discriminants of exponential sections',
    'All prime-step discriminant valuations and odd-prime square classes, with complete dyadic formulas for sine and cosine cores.',['taylor']),
  chapter('cubic-step-exponential-zero','A complete cubic-step exponential subfamily',
    'Exact folded and unfolded groups at every m congruent to two modulo four, including the unique exceptional sextic.',['taylor','exponential-section-discriminants']),
  chapter('cubic-step-exponential-one','The shifted cubic-step exponential subfamily',
    'Irreducibility and full arithmetic groups in the shifted residue class at every m congruent to two modulo four.',['cubic-step-exponential-zero']),
  chapter('prime-index-factorial-trinomials','Prime-index factorial and Gould–Hopper trinomials',
    'Complete groups for both factorial residue classes at every prime, with the exceptional sextic and the exception-free Gould–Hopper analogues.',['cubic-step-exponential-zero','cubic-step-exponential-one']),
  chapter('gould-hopper-folded-cubics','Gould–Hopper folded cubics in every order',
    'Every order and residue: full specialized and generic arithmetic groups, exact constants and diagonal geometric group.',['gould-hopper-sixty-four-bands','gould-hopper-expanded-regions']),
  chapter('gould-hopper-folded-quartics','Gould–Hopper folded quartics in every order',
    'Every order and residue: full specialized and generic arithmetic groups, exact constants and diagonal geometric group.',['gould-hopper-sixty-four-bands','gould-hopper-folded-cubics']),
  chapter('third-derivative-even-block-exclusions','Block exclusions for every even third derivative',
    'Every even index excludes block size two or three and block count two or three; the remaining group problem is stated explicitly.',['third-derivative-prime-offsets']),
  chapter('polynomial-arithmetic-continuation','Polynomial arithmetic: complete theorems and further deductions',
    'A guide to ten proof chapters, their exact scopes and dependencies, primary references and reproducible finite certificates.',['selected-polynomial-families'])
];

export function applyContinuationNotices({pages,math}){
  const notices=[
    ['binomial-truncations-through-fifteen','five-section-8-1',
      'The <a href="third-derivative-prime-offsets.html#cont-third-all-irreducible">third derivative is irreducible in every positive residual degree</a>. Its <a href="third-derivative-prime-offsets.html#cont-thm-main">three prime-offset families</a> and <a href="third-derivative-prime-offsets.html#cont-thm-finite">every index from 6 through 150</a> now have complete groups. The unrestricted group problem remains open.'],
    ['middle-derivative-irreducibility','sel-tr-sec',
      'Setting k = 3 in the middle-derivative theorem gives <a href="third-derivative-prime-offsets.html#cont-third-all-irreducible">all-index third-derivative irreducibility</a>, with the two smallest degrees checked directly. The same chapter gives exact groups at three prime offsets and through index 150.'],
    ['gould-hopper-arithmetic','gould-hopper-specializations',
      'The <a href="gould-hopper-expanded-regions.html#cont-ghx-specialization">later specialization corollary</a> applies throughout the enlarged generic regions. Separate proofs cover y = 1 in every order and residue for <a href="gould-hopper-folded-cubics.html#cont-gpc-main">folded degree three</a> and <a href="gould-hopper-folded-quartics.html#cont-gpq-main">folded degree four</a>, together with <a href="prime-index-factorial-trinomials.html">prime-order folded quadratics in residues zero and one</a>.'],
    ['resolvents','proof-resolvents--one-parameter-pencils-of-ore-polynomials',
      'The <a href="ore-scalar-all-ranks.html#cont-ore-main">all-rank theorem</a> now covers every coefficient support, including composite reduced rank. It determines the exact geometric and arithmetic groups, constant field, projective and affine actions, and polynomial decompositions. The prime-rank literature and the earlier arguments below remain the starting point for this extension.'],
    ['gould-hopper-order-groups','sel-gh-group',
      'The <a href="gould-hopper-expanded-regions.html#cont-ghx-main">expanded parameter theorem</a> includes every order through 5000 at all folded degrees at least 65, every order through folded degree 78,193,976, and additional explicit regions. The theorem through order 3000 below and its uniform eventual statement remain valid.'],
    ['gould-hopper-sixty-four-bands','gould-hopper-sixty-four-bands',
      'The later <a href="gould-hopper-all-irreducible.html">universal irreducibility proof</a> covers every order and degree. The <a href="gould-hopper-expanded-regions.html">expanded group theorem</a> gives the current explicit large-degree regions. For folded degrees three and four, the <a href="gould-hopper-folded-cubics.html">cubic</a> and <a href="gould-hopper-folded-quartics.html">quartic</a> chapters additionally prove the full group at the specialization y = 1 in every order and residue.']
  ];
  for(const [slug,id,note]of notices){
    const file=`named-polynomials/notes/${slug}.html`;
    const old=pages[file]();
    const pattern=new RegExp(`<h[23] id="${id}">[\\s\\S]*?</h[23]>`,'g');
    if([...old.matchAll(pattern)].length!==1)throw Error('Missing continuation notice heading: '+id);
    pages[file]=()=>old.replace(pattern,h=>h+'<p class="named-latest-result">'+math(note)+'</p>');
  }
}
