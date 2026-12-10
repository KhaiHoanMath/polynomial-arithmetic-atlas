// Reviewed manuscript chapters. Their order preserves cumulative catalogue links.
import {readFile} from 'node:fs/promises';
const folder='2026-12-10-selected';
const chapter=(slug,title,description,relatedChapters=[])=>({
  folder,manifest:`${slug}.json`,slug,title,description,relatedChapters,
  dateLabel:'10 December 2026',numberedSections:true
});

export const selectedFamilyEditions=[
  chapter('gutkin-irreducibility','Gutkin polynomials: irreducibility at every index',
    'The complete Gutkin irreducibility proof, its order-two Gegenbauer consequence, and coprimality at distinct indices.',['special']),
  chapter('gutkin-trace-primitivity','Gutkin traces: primitivity at every large index',
    'Local root-field separation and different exponents exclude nontrivial blocks for every index greater than 1000.',['gutkin-irreducibility']),
  chapter('gutkin-trace-alternating','Gutkin traces: alternating containment',
    'Supported inertia elements and a complete smooth-neighbor calculation determine the large-index trace groups.',['gutkin-trace-primitivity']),
  chapter('gutkin-gegenbauer-groups','Complete Galois groups of Gutkin and order-two Gegenbauer polynomials',
    'Exact trace and signed groups in every degree, including the unique Gutkin exception at index ten.',['special','gutkin-irreducibility','gutkin-trace-primitivity','gutkin-trace-alternating']),
  chapter('boros-moll-complete','Boros–Moll polynomials: irreducibility and symmetric groups in every degree',
    'A projective resultant bound and effective complex estimates prove irreducibility and the full symmetric group for every positive index.',['round2-orthogonal']),
  chapter('gould-hopper-all-irreducible','All Gould–Hopper residuals are irreducible',
    'Irreducibility over the rational function field for every order and degree, with the paired-root reductions stated explicitly.',['gould-hopper-sixty-four-bands','gould-hopper-almost-all-orders']),
  chapter('gould-hopper-order-groups','Gould–Hopper groups in fixed orders through 3000',
    'The complete arithmetic group for m at least 65 and orders 2 through 3000, its diagonal geometric group, and a uniform eventual theorem.',['gould-hopper-all-irreducible','gould-hopper-sixty-four-bands','gould-hopper-almost-all-orders']),
  chapter('middle-derivative-irreducibility','Irreducibility up to the middle derivative',
    'All middle derivatives of geometric sums are irreducible; together with Laishram–Yadav this expands the variable-degree binomial range.',['binomial-truncations-through-fifteen','borisov-complete-irreducibility']),
  chapter('second-derivative-groups','Galois groups for all second derivatives',
    'The exact alternating or symmetric group in every degree, with the single dihedral exception and explicit integer-square tests.',['middle-derivative-irreducibility','binomial-truncations-through-fifteen','borisov-complete-galois-groups']),
  chapter('bateman-dyadic-groups','Terminating Bateman polynomials at powers of two and their successors',
    'Dyadic comparison and local discriminant transport prove the symmetric group in every degree 2^e and 2^e+1.',['bateman-prime-power-groups','bateman-cofactor-groups']),
  chapter('bateman-second-successor','Terminating Bateman polynomials of degree 2^e+2',
    'A second contiguity transport completes the third binary sequence, with the small degrees checked separately.',['bateman-dyadic-groups','bateman-prime-power-groups']),
  chapter('windmill-inertia-classification','Windmill independence polynomials: the complete inertia classification',
    'Irreducibility, alternating containment, and exact discriminant tests for every degree and every odd prime clique size.',['windmill-all-odd-primes']),
  chapter('windmill-odd-degree-groups','Windmill independence polynomials: symmetric groups in every odd degree',
    'An odd-degree nonsquare theorem leaves one exact square test for all alternating windmill groups.',['windmill-inertia-classification','windmill-all-odd-primes']),
  chapter('perron-prime-degree-groups','Perron trinomials in every prime degree',
    'Complete Galois groups at every integral dominant coefficient in prime degree, including exact alternating tests.',['perron-two-common-primes']),
  chapter('mignotte-prime-degree-groups','Mignotte polynomials in every odd prime degree',
    'Complete Galois groups at every integral parameter, with the pure-binomial case and all square-test alternatives explicit.'),
  chapter('selected-polynomial-families','Irreducibility and Galois groups in selected polynomial families',
    'A guide to fifteen proof chapters, their precise scopes, primary references, and reproducible finite calculations.')
];

export async function applySelectedFamilyNotices({pages,math}){
  const notices=JSON.parse(await readFile(new URL('selected_families/earlier_page_updates.json',import.meta.url),'utf8'));
  const quote=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  for(const item of notices){
    const file='named-polynomials/notes/'+item.page;
    let html=pages[file]();
    if(!html.includes(`id="${item.anchor}"`))throw Error('Missing earlier-page heading: '+item.anchor);
    const replacement=math(item.html);
    if(item.mode==='insert-after-heading'){
      const heading=new RegExp(`<h[23] id="${quote(item.anchor)}">[\\s\\S]*?</h[23]>`);
      const matches=[...html.matchAll(new RegExp(heading.source,'g'))];
      if(matches.length!==1)throw Error('Ambiguous earlier-page heading: '+item.anchor);
      html=html.replace(heading,h=>h+replacement);
    }else if(item.mode==='replace-sentence'){
      const pattern=new RegExp(item.needle.trim().split(/\s+/).map(quote).join('\\s+'),'g');
      if([...html.matchAll(pattern)].length!==1)throw Error('Ambiguous earlier-page sentence: '+item.anchor);
      html=html.replace(pattern,()=>replacement);
    }else{
      const matches=[...html.matchAll(/<p\b[^>]*>[\s\S]*?<\/p>/g)].filter(m=>m[0].includes(item.needle));
      if(matches.length!==1)throw Error('Ambiguous earlier-page paragraph: '+item.anchor);
      html=html.replace(matches[0][0],replacement);
    }
    pages[file]=()=>html;
  }
}
