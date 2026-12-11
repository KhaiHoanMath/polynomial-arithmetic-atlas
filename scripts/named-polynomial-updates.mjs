// Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
// Authored updates are build inputs. Only their rendered HTML enters dist/.
import {readFile} from 'node:fs/promises';
import {selectedFamilyEditions,applySelectedFamilyNotices} from './selected-family-editions.mjs';
import {continuationEditions,applyContinuationNotices} from './continuation-editions.mjs';
import {completedFamilyEditions,applyCompletedFamilyNotices} from './completed-family-editions.mjs';
import {wholeFamilyEditions,applyWholeFamilyNotices} from './whole-family-editions.mjs';
import {furtherFamilyEditions,applyFurtherFamilyNotices} from './further-family-editions.mjs';
import {uniformFamilyEditions,applyUniformFamilyNotices} from './uniform-family-editions.mjs';

const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const plain=s=>String(s).replace(/<[^>]*>/g,' ').replace(/\\[\[\]()]/g,' ').replace(/\s+/g,' ').trim();
// A getter must capture only its finished page. Capturing applyEdition's whole
// scope retains every previous, large catalogue while the proof chapters live.
const finishedPage=html=>()=>html;
const once=(html,pattern,replacement,label)=>{
  const matches=[...html.matchAll(new RegExp(pattern.source,pattern.flags.includes('g')?pattern.flags:pattern.flags+'g'))];
  if(matches.length!==1)throw Error(`Expected one ${label}; found ${matches.length}`);
  return html.replace(pattern,replacement);
};
function insertSection(html,section){
  const marker=html.includes('<section id="comments"')?'<section id="comments"':'</main>';
  return html.replace(marker,section+marker);
}

function newCatalogueEntry(row,sources,math){
  if(!row.definition||!row.field||!row.topic||!row.insertBefore)throw Error('A new entry needs a definition, field, topic and insertion point: '+row.id);
  const refs=sources.map(s=>`<li><a href="${esc(s.url)}">${esc(s.label)}</a>. ${esc(s.scope)}</li>`).join('');
  return `<article class="named-entry" id="item-${row.id}" data-named-entry data-search="${esc(plain([row.title,row.definition,row.topic].join(' ')))}" data-topic="${esc(row.topic)}" data-outcome="Irreducible in stated scope" data-irr="Proved" data-gal="Proved" data-review="Proof audited" data-contribution="${esc(JSON.stringify(['Proof in these notes']))}"><div class="named-definition"><p class="named-topic">${esc(row.topic)}</p><h2><a href="#item-${row.id}">${esc(row.title)}</a></h2><p>${math(row.definition)}</p><p class="named-field"><strong>Base field</strong> ${math(row.field)}</p></div><div class="named-result"><h3>Irreducibility / factorization</h3><span class="named-status status-proved">Proved</span><p></p></div><div class="named-result"><h3>Galois group</h3><span class="named-status status-proved">Proved</span><p></p></div><div class="named-entry-footer"><div class="named-attribution"><span class="named-status status-proved">Proof in these notes</span><details><summary>Contribution and attribution</summary><p></p></details></div><p class="named-proof-links"><strong>Proof notes:</strong></p><details class="named-references"><summary>References and review scope</summary><ul>${refs}</ul><p><strong>Review record:</strong></p></details></div></article>`;
}

function reviewMetadata(row){
  const review=row.reviewStatus??'Proof audited';
  const contribution=row.contributionStatus??'Proof in these notes';
  if(!['Proof audited','Source checked'].includes(review))throw Error('Invalid scoped review status: '+review);
  if(!['Proof in these notes','Proposed theorem'].includes(contribution))throw Error('Invalid scoped contribution status: '+contribution);
  return {review,contribution};
}

const editions=[
  {folder:'2026-12-07',manifest:'entries.json',slug:'continuation-2026-12-07',
   title:'Prime-power Padé polynomials, Stern towers and further exact groups',
   description:'Exact Galois groups for Stern dyadic towers, prime-power Padé polynomials, and further arithmetic and geometric ranges.',
   heading:'Further proved ranges · 7 December 2026'},
  {folder:'2026-12-07-second',manifest:'pade-diagonals.json',slug:'pade-near-diagonals',
   title:'Five complete Padé diagonals',
   relatedChapters:['guide','continuation-2026-12-07'],
   description:'Irreducibility in every degree and exact alternating or symmetric groups on five adjacent Padé diagonals.'},
  {folder:'2026-12-07-second',manifest:'gould-hopper.json',slug:'gould-hopper-arithmetic',
   title:'Complete arithmetic groups for a Gould–Hopper band',
   relatedChapters:['additional','continuation-2026-12-07'],
   description:'Full arithmetic Galois actions, geometric groups, constant fields and explicit rational specializations in a uniform Gould–Hopper band.'},
  {folder:'2026-12-07-second',manifest:'stern.json',slug:'stern-complete-families',
   title:'Complete factorizations and Galois groups for two Stern families',
   relatedChapters:['euler'],
   description:'Exact irreducible factors and complete splitting groups for two unbounded families of ordinary Stern polynomials.'},
  {folder:'2026-12-07-second',manifest:'binary-stern.json',slug:'binary-stern-arithmetic',
   title:'Factor degrees and irreducible towers for Stern (0,1)-polynomials',
   relatedChapters:['euler','continuation-2026-12-07'],
   description:'Every factor degree modulo two, a sharper prime-index irreducibility criterion, and complete dyadic irreducibility from odd-degree seeds.'},
  {folder:'2026-12-07-second',manifest:'quadrinomial.json',slug:'quadrinomial-prime-groups',
   title:'Prime-degree quadrinomials and every power composition',
   relatedChapters:['arithmetic'],
   description:'Full symmetric groups for irreducible Newman quadrinomials of prime degree congruent to three modulo four, and exact groups after every power substitution.'},
  {folder:'2026-12-07-second',manifest:'rank-three-symmetric.json',slug:'rank-three-symmetric-groups',
   title:'Galois groups of rank-three symmetric polynomials',
   relatedChapters:['combinatorial','continuation-2026-12-07'],
   description:'Full signed groups for balanced Hall–Littlewood, Jack and Macdonald polynomials, and full symmetric groups in further rank-three ranges.'},
  {folder:'2026-12-07-second',manifest:'heron.json',slug:'heron-galois-groups',
   title:'Generalized Heron polynomials through the hexagon',
   relatedChapters:['additional'],
   description:'Absolute irreducibility in every polygon size and complete arithmetic and geometric Galois groups through the hexagon.'},
  {folder:'2026-12-07-third',manifest:'bateman.json',slug:'bateman-prime-power-groups',
   title:'Three complete infinite families of terminating Bateman polynomials',
   relatedChapters:['round2-orthogonal'],
   description:'Full symmetric groups at odd-exponent odd-prime powers, degrees (p−1)p^r, and degrees p^(2r+1)+1, with alternating containment in every irreducible degree at least eight.'},
  {folder:'2026-12-07-third',manifest:'rank-three-complete.json',slug:'rank-three-complete-groups',
   title:'Complete rank-three Hall–Littlewood, Jack and Macdonald groups',
   relatedChapters:['combinatorial','rank-three-symmetric-groups'],
   supersedes:['rank-three-symmetric-groups'],
   description:'Every positive-degree rank-three residual is irreducible, with symmetric group except for the precise balanced wreath-product case.'},
  {folder:'2026-12-07-third',manifest:'sparse-complete.json',slug:'quadrinomial-and-stern-groups',
   title:'Prime-degree quadrinomials and six complete binary Stern towers',
   relatedChapters:['arithmetic','euler','quadrinomial-prime-groups','binary-stern-arithmetic'],
   supersedes:['quadrinomial-prime-groups','binary-stern-arithmetic'],
   description:'An exact alternating-or-symmetric classification at non-Fermat primes, full power-composition groups, and six additional complete dyadic Stern towers.'},
  {folder:'2026-12-07-third',manifest:'gould-hopper-extended.json',slug:'gould-hopper-extended-groups',
   title:'Gould–Hopper groups through folded degree eight and beyond',
   relatedChapters:['additional','gould-hopper-arithmetic'],
   supersedes:['gould-hopper-arithmetic'],
   description:'Complete arithmetic groups in a larger uniform band, an explicit growing-degree region, and new quadratic-boundary results.'},
  {folder:'2026-12-07-fourth',manifest:'bateman-cofactors.json',slug:'bateman-cofactor-groups',
   title:'Bateman cofactor families and local discriminants',
   relatedChapters:['round2-orthogonal','bateman-prime-power-groups'],
   supersedes:['bateman-prime-power-groups'],
   description:'Irreducibility for prime-power multiples with cofactors through 4,500,000, exact local discriminant squareclasses, and further infinite symmetric-group families.'},
  {folder:'2026-12-07-fourth',manifest:'sparse-complete.json',slug:'quadrinomial-and-perron-groups',
   title:'All prime-degree quadrinomials and further Perron groups',
   relatedChapters:['arithmetic','quadrinomial-prime-groups','quadrinomial-and-stern-groups','continuation-2026-12-07'],
   supersedes:['quadrinomial-prime-groups','quadrinomial-and-stern-groups'],
   description:'An exact alternating-or-symmetric classification for every prime-degree all-odd quadrinomial, and new complete symmetric-group ranges for Perron trinomials.'},
  {folder:'2026-12-07-fourth',manifest:'gould-hopper.json',slug:'gould-hopper-almost-all-orders',
   title:'Gould–Hopper groups for almost every order',
   relatedChapters:['additional','gould-hopper-arithmetic','gould-hopper-extended-groups'],
   supersedes:['gould-hopper-extended-groups'],
   description:'A three-prime criterion, exact constants and rational specializations, and complete groups for all but a power-saving number of orders at each large degree.'},
  {folder:'2026-12-07-fourth',manifest:'sparse-apery.json',slug:'apery-prime-groups',
   title:'Prime-degree Galois groups of both Apéry families',
   relatedChapters:['apery'],
   supersedes:['apery'],
   description:'Irreducibility implies the full symmetric group at every odd prime degree, with non-Wieferich prime-power irreducibility and exact certificates at 1093 and 3511.'},
  {folder:'2026-12-07-fourth',manifest:'geometric.json',slug:'higher-rank-symmetric-groups',
   title:'Complete Hall–Littlewood, Jack and Macdonald groups',
   relatedChapters:['combinatorial','rank-three-symmetric-groups','rank-three-complete-groups'],
   supersedes:['rank-three-complete-groups'],
   description:'Absolute irreducibility and exact arithmetic and geometric groups in every rank at least three, including all higher-rank and even-staircase cases.'},
  {folder:'2026-12-07-fifth',manifest:'pasternack.json',slug:'pasternack-all-degrees',
   title:'Pasternack polynomials: irreducibility and Galois groups in every degree',
   relatedChapters:['round2-orthogonal'],
   supersedes:['round2-orthogonal'],
   description:'Complete generic irreducibility and the full signed symmetric arithmetic and geometric Galois groups for every noncentral Pasternack residual.'},
  {folder:'2026-12-07-fifth',manifest:'sparse-complete.json',slug:'perron-ramification-completions',
   title:'Perron trinomials: common-prime and regular-prime completions',
   relatedChapters:['arithmetic','quadrinomial-and-perron-groups'],
   supersedes:['quadrinomial-and-perron-groups'],
   description:'Full symmetric groups in unbounded composite-degree ranges and for every coefficient at each regular prime degree outside one residue class.'},
  {folder:'2026-12-07-fifth',manifest:'bateman-small-offsets.json',slug:'bateman-small-offsets',
   title:'Bateman polynomials: prime-power offsets and exact groups',
   relatedChapters:['round2-orthogonal','bateman-prime-power-groups','bateman-cofactor-groups'],
   supersedes:['bateman-cofactor-groups'],
   description:'New infinite irreducibility and symmetric-group families, including every degree p^(2r)+p, with exact local discriminant and squareclass formulas.'},
  {folder:'2026-12-07-fifth',manifest:'apery.json',slug:'apery-successor-families',
   title:'Apéry polynomials: infinite towers and successor Galois groups',
   relatedChapters:['apery','apery-prime-groups'],
   supersedes:['apery-prime-groups'],
   description:'The missing ternary irreducibility tower, prime-power successor families, and exact discriminant calculations determining full symmetric groups.'},
  {folder:'2026-12-08-sixth',manifest:'apery-dyadic.json',slug:'apery-dyadic-irreducibility',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: irreducibility in every dyadic degree',
   relatedChapters:['apery','apery-prime-groups','apery-successor-families'],
   supersedes:['apery-successor-families'],
   description:'A complete second-valuation proof over the two-adic field for every ζ(3) Apéry polynomial whose degree is a power of two.'},
  {folder:'2026-12-08-sixth',manifest:'perron-seventeen.json',slug:'perron-common-seventeen',
   dateLabel:'8 December 2026',
   title:'Perron trinomials: the complete composite common-seventeen range',
   relatedChapters:['arithmetic','quadrinomial-and-perron-groups','perron-ramification-completions'],
   supersedes:['perron-ramification-completions'],
   description:'Full symmetric groups in every composite degree with common prime seventeen and coefficient valuation one, for both constant signs.'},
  {folder:'2026-12-08-sixth',manifest:'gould-hopper.json',slug:'gould-hopper-sixty-four-bands',
   dateLabel:'8 December 2026',
   title:'Gould–Hopper polynomials: complete groups through folded degree sixty-four',
   relatedChapters:['additional','gould-hopper-arithmetic','gould-hopper-extended-groups','gould-hopper-almost-all-orders'],
   supersedes:['gould-hopper-almost-all-orders'],
   description:'Complete arithmetic and geometric groups, constant fields and rational specializations in sixty-four folded-degree bands, with no bound on the order.'},
  {folder:'2026-12-08-sixth',manifest:'apery-quinary.json',slug:'apery-quinary-completion',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: completing every odd-prime successor tower',
   relatedChapters:['apery','apery-prime-groups','apery-successor-families','apery-dyadic-irreducibility'],
   supersedes:['apery-successor-families'],
   description:'A uniform binary cluster proof closes the exceptional quinary tower and completes irreducibility of A_(p+1)p^r for every odd prime p and every nonnegative exponent.'},
  {folder:'2026-12-08-sixth',manifest:'apery-larger-groups.json',slug:'apery-larger-symmetric-groups',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: nine larger full symmetric groups',
   relatedChapters:['apery','apery-successor-families','apery-dyadic-irreducibility','apery-quinary-completion'],
   description:'Exact Frobenius and discriminant certificates determine the complete symmetric groups in nine degrees from sixty-four through 3750.'},
  {folder:'2026-12-08-sixth',manifest:'schur-prime-classes.json',slug:'schur-prime-residue-classes',
   dateLabel:'8 December 2026',
   title:'Schur falling factorials: complete groups in unbounded prime classes',
   relatedChapters:['arithmetic'],
   description:'Both unit perturbations have the full symmetric group in 426 of 480 reduced prime residue classes modulo 1800; a separately attributed literature theorem covers almost every prime degree.'},
  {folder:'2026-12-08-sixth',manifest:'bateman-cubic-offsets.json',slug:'bateman-binary-obstruction-towers',
   dateLabel:'8 December 2026',
   title:'Bateman polynomials: a binary obstruction and complete offset towers',
   relatedChapters:['round2-orthogonal','bateman-prime-power-groups','bateman-cofactor-groups','bateman-small-offsets'],
   supersedes:['bateman-small-offsets'],
   description:'A uniform factor-degree obstruction proves irreducibility and full symmetric groups in further prime-power offset towers, including even-exponent cubic offsets.'},
  {folder:'2026-12-08-sixth',manifest:'apery-factor-degrees-predecessors.json',slug:'apery-factor-degrees-predecessors',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: factor degrees and further predecessor towers',
   relatedChapters:['apery','apery-successor-families','apery-dyadic-irreducibility','apery-quinary-completion','apery-larger-symmetric-groups'],
   description:'Every local factor has degree divisible by four when the degree is divisible by four, completing predecessor irreducibility for every odd prime outside one residue class modulo eight.'},
  {folder:'2026-12-08-sixth',manifest:'apery-binary-gap-towers.json',slug:'apery-binary-gap-towers',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: uniform binary gaps and Fermat-prime towers',
   relatedChapters:['apery','apery-dyadic-irreducibility','apery-factor-degrees-predecessors','apery-larger-symmetric-groups'],
   description:'A uniform weighted coefficient comparison proves further predecessor prime classes and the entire predecessor tower at every Fermat prime, without a Wieferich assumption.'},
  {folder:'2026-12-08',manifest:'borisov.json',slug:'borisov-small-offset-groups',
   dateLabel:'8 December 2026',
   title:'Borisov abc-polynomials: complete small offsets and further groups',
   relatedChapters:['round2-orthogonal'],
   description:'Complete irreducibility for twenty-five small offsets, full groups for seven offsets, an exact projective exception, and general twice-prime and prime-coordinate group theorems.'},
  {folder:'2026-12-08',manifest:'families-wronskian.json',slug:'wronskian-hermite-hook-groups',
   dateLabel:'8 December 2026',
   title:'Wronskian Hermite polynomials: two rows and their conjugates',
   relatedChapters:['special'],
   description:'Complete groups for every (n,1) and (n,2) residual and their conjugate partitions, with the exact quadratic and sextic normalization exceptions.'},
  {folder:'2026-12-08',manifest:'apery-bateman.json',slug:'apery-bateman-prime-ranges',
   dateLabel:'8 December 2026',
   title:'Apéry and Bateman: prime ranges and cofactor towers',
   relatedChapters:['apery','round2-orthogonal','apery-successor-families','bateman-small-offsets','bateman-cofactor-groups','apery-binary-gap-towers','bateman-binary-obstruction-towers'],
   description:'Effective eventual irreducibility along every fixed-cofactor Bateman tower, complete additional ternary towers, and new prime-offset Apéry and Bateman results.'},
  {folder:'2026-12-08',manifest:'sparse-perron.json',slug:'perron-two-common-primes',
   dateLabel:'8 December 2026',
   title:'Perron trinomials: further complete common-divisor ranges',
   relatedChapters:['arithmetic','quadrinomial-and-perron-groups','perron-ramification-completions','perron-common-seventeen'],
   description:'Full symmetric groups in further common-divisor ranges, proved by explicit local ramification, transposition blocks and unconditional discriminant bounds.'},
  {folder:'2026-12-08-seventh',manifest:'borisov-powerful-offsets.json',slug:'borisov-powerful-offsets',
   dateLabel:'8 December 2026',
   title:'Borisov abc-polynomials: powerful offsets and complete even-offset groups',
   relatedChapters:['round2-orthogonal','borisov-small-offset-groups'],
   description:'Five further complete irreducibility offsets, ten further complete Galois-group classifications, and exact groups in fourteen infinite ranges.'},
  {folder:'2026-12-08-seventh',manifest:'families-staircase.json',slug:'wronskian-staircase-groups',
   dateLabel:'8 December 2026',
   title:'Wronskian Hermite polynomials: staircase tails and exact signed groups',
   relatedChapters:['special','wronskian-hermite-hook-groups'],
   description:'Complete irreducibility and exact groups for seventeen staircase tails, an extended positive branch, and every normalization and conjugate-partition exception.'},
  {folder:'2026-12-08-seventh',manifest:'apery-bateman.json',slug:'apery-binary-blocks',
   dateLabel:'8 December 2026',
   title:'Apéry polynomials: every binary width and complete irreducibility families',
   relatedChapters:['apery','apery-dyadic-irreducibility','apery-factor-degrees-predecessors','apery-binary-gap-towers','apery-bateman-prime-ranges'],
   description:'A uniform local factor-degree theorem for every power of two gives further complete predecessor towers and prime-offset families.'},
  {folder:'2026-12-08-seventh',manifest:'sparse-perron.json',slug:'perron-common-prime-powers',
   dateLabel:'8 December 2026',
   title:'Perron trinomials: prime-power common divisors and exact groups',
   relatedChapters:['arithmetic','perron-ramification-completions','perron-common-seventeen','perron-two-common-primes'],
   supersedes:['perron-two-common-primes'],
   description:'Further complete symmetric-group ranges from explicit local ramification, transposition blocks and unconditional discriminant bounds.'},
  {folder:'2026-12-09',manifest:'heron-uniform.json',slug:'heron-uniform-monodromy',
   dateLabel:'9 December 2026',
   title:'Generalized Heron polynomials: Galois groups in every size',
   relatedChapters:['additional','heron-galois-groups'],
   supersedes:['heron-galois-groups'],
   description:'A uniform proof of the exact arithmetic and geometric groups for every cyclic polygon, with semicyclic and signed-area companion theorems.'},
  {folder:'2026-12-09',manifest:'tutte-hypercube.json',slug:'tutte-hypercube-monodromy',
   dateLabel:'9 December 2026',
   title:'Hypercube Tutte polynomials: the full group in every dimension',
   relatedChapters:['geometric'],
   description:'An independently checked exposition of Jacob Noel’s theorem: absolute irreducibility and full symmetric monodromy for every hypercube dimension.'},
  {folder:'2026-12-09',manifest:'fano-lines-uniform.json',slug:'fano-lines-uniform-groups',
   dateLabel:'9 December 2026',
   title:'Finite line-Fano problems: the complete generic groups',
   relatedChapters:['round2-geometry'],
   description:'A complete proof in every line multidegree, with the two classical Weyl exceptions and a unique simple branch point in all other cases.'},
  {folder:'2026-12-09',manifest:'riley-complete.json',slug:'riley-twist-complete-groups',
   dateLabel:'9 December 2026',
   title:'Twist-knot Riley polynomials: complete groups for every twist',
   relatedChapters:['round2-geometry'],
   description:'Full symmetric groups for every nonzero twist index, including arithmetic and geometric groups for the variable-meridian-trace family.'},
  {folder:'2026-12-09',manifest:'legendre-complete.json',slug:'legendre-complete-groups',
   dateLabel:'9 December 2026',
   title:'Legendre and type-B Narayana polynomials: complete groups',
   relatedChapters:['guide','new-review','source-audit','euler','combinatorial'],
   description:'Complete irreducibility and full signed Galois groups for Legendre residuals and their type-B Narayana transforms, with separate attribution.'},
  {folder:'2026-12-09',manifest:'lobatto-complete.json',slug:'lobatto-complete-groups',
   dateLabel:'9 December 2026',
   title:'Gauss–Lobatto and type-A Narayana polynomials: complete groups',
   relatedChapters:['guide','euler','combinatorial'],
   description:'Irreducibility and the full signed Galois group in every positive residual degree, with a complete finite bridge and precise parity conventions.'},
  {folder:'2026-12-09',manifest:'fano-all-planes.json',slug:'fano-all-planes-groups',
   dateLabel:'9 December 2026',
   title:'Finite Fano problems: complete generic Galois groups',
   relatedChapters:['round2-geometry','fano-lines-uniform-groups'],
   supersedes:['fano-lines-uniform-groups'],
   description:'A uniform proof of irreducibility and exact arithmetic and geometric groups for every finite generic Fano problem, with the two classical Weyl exceptions.'},
  {folder:'2026-12-09-continuation',manifest:'central-binomial-complete.json',slug:'central-binomial-complete-groups',
   dateLabel:'9 December 2026',
   title:'Central-binomial Taylor polynomials: exact groups in every degree',
   relatedChapters:['guide'],
   description:'A complete proof of irreducibility, the exact alternating degrees, every symmetric group, and the number-field and reduction criteria.'},
  {folder:'2026-12-09-continuation',manifest:'catalan-complete.json',slug:'catalan-complete-groups',
   dateLabel:'9 December 2026',
   title:'Catalan Taylor polynomials: the symmetric group in every degree',
   relatedChapters:['guide'],
   description:'The complete irreducibility and symmetric-group proofs, including the two-block Frobenius argument, exact finite bridge and number-field extension.'},
  {folder:'2026-12-09-continuation',manifest:'radau-complete.json',slug:'radau-complete-groups',
   dateLabel:'9 December 2026',
   title:'Gauss–Radau polynomials: irreducibility and full groups in every degree',
   relatedChapters:['guide','legendre-complete-groups','lobatto-complete-groups'],
   description:'An all-degree theorem for both uniform-weight Radau families, proved by a specialized resultant comparison and local symmetric-group witnesses.'},
  {folder:'2026-12-09-continuation',manifest:'tutte-parallel.json',slug:'tutte-parallel-complete-groups',
   dateLabel:'9 December 2026',
   title:'Tutte parallel extensions: a complete generic group theorem',
   relatedChapters:['geometric'],
   description:'Full geometric and arithmetic symmetric groups outside finitely many rational hyperplanes, including all common factors of the multiplicities.'},
  {folder:'2026-12-09-continuation',manifest:'kaneko-zagier-complete.json',slug:'kaneko-zagier-complete-groups',
   dateLabel:'9 December 2026',
   title:'Kaneko–Zagier polynomials: all four families in every degree',
   relatedChapters:['guide'],
   description:'The checked complete irreducibility and symmetric-group proof, including both endpoint estimates, explicit infinite cutoffs and every finite certificate.'},
  {folder:'2026-12-09-continuation',manifest:'half-integral-complete.json',slug:'half-integral-taylor-complete-groups',
   dateLabel:'9 December 2026',
   title:'Three half-integral Taylor sequences: complete groups in every degree',
   relatedChapters:['guide','central-binomial-complete-groups'],
   description:'Every square-root Taylor section has symmetric group; the parameters three-halves and five-halves have complete alternating-or-symmetric classifications in every degree.'},
  {folder:'2026-12-09-continuation',manifest:'cube-root-complete.json',slug:'cube-root-taylor-complete-groups',
   dateLabel:'9 December 2026',
   title:'Cube-root Taylor polynomials: the symmetric group in every degree',
   relatedChapters:['guide','half-integral-taylor-complete-groups'],
   description:'A complete all-degree proof using two Nagura primes, an explicit modulus-18 prime estimate, every finite bridge and the exact discriminant.'},
  {folder:'2026-12-09-continuation',manifest:'general-binomial-complete.json',slug:'binomial-effective-classification',
   dateLabel:'9 December 2026',
   title:'Rational binomial sections: an effective eventual classification',
   relatedChapters:['guide','central-binomial-complete-groups','half-integral-taylor-complete-groups'],
   description:'A checked explicit threshold, exact alternating-or-symmetric group over every number field, and exact leading constant for the exceptional degree count.'},
  {folder:'2026-12-09-completions',manifest:'radau-complete.json',slug:'radau-endpoint-complete-groups',
   dateLabel:'9 December 2026',
   title:'Gauss–Radau and azimuth-one Zernike polynomials: complete groups',
   relatedChapters:['guide','legendre-complete-groups','lobatto-complete-groups'],
   description:'Irreducibility and full symmetric groups for every Gauss–Radau degree, with full signed groups for every azimuth-one Zernike residual.'},
  {folder:'2026-12-09-completions',manifest:'jacobi02-complete.json',slug:'jacobi-two-zero-complete-groups',
   dateLabel:'9 December 2026',
   title:'The Jacobi pair (2,0) and azimuth-two Zernike polynomials',
   relatedChapters:['guide','radau-endpoint-complete-groups'],
   description:'Complete irreducibility and exact groups for the Jacobi pair (2,0) and azimuth-two Zernike residuals, including the unique cyclic quartic exception.'},
  {folder:'2026-12-09-completions',manifest:'jacobi03-complete.json',slug:'jacobi-three-zero-complete-groups',
   dateLabel:'9 December 2026',
   title:'The Jacobi pair (3,0) and azimuth-three Zernike polynomials',
   relatedChapters:['guide','radau-endpoint-complete-groups','jacobi-two-zero-complete-groups'],
   description:'Irreducibility and exact full groups in every degree for the fixed Jacobi pair (3,0), its reflection and the azimuth-three Zernike residuals.'},
  {folder:'2026-12-09-completions',manifest:'jacobi04-complete.json',slug:'jacobi-four-zero-complete-groups',
   dateLabel:'9 December 2026',
   title:'The Jacobi pair (4,0) and azimuth-four Zernike polynomials',
   relatedChapters:['guide','radau-endpoint-complete-groups','jacobi-two-zero-complete-groups','jacobi-three-zero-complete-groups'],
   description:'Complete irreducibility and exact groups in every degree, including the cyclic cubic quotient and its degree-six signed group of order twenty-four.'},
  {folder:'2026-12-09-completions',manifest:'jacobi05-complete.json',slug:'jacobi-five-zero-complete-groups',
   dateLabel:'9 December 2026',
   title:'The Jacobi pair (5,0) and azimuth-five Zernike polynomials',
   relatedChapters:['guide','radau-endpoint-complete-groups','jacobi-four-zero-complete-groups'],
   description:'Irreducibility and full groups in every degree, proved by endpoint-one resultants, a wider wild-prime interval and explicit avoidance of both quadratic central numerators.'},
  {folder:'2026-12-09-completions',manifest:'taylor-complete.json',slug:'catalan-central-binomial-complete-groups',
   dateLabel:'9 December 2026',
   title:'Catalan and central-binomial Taylor polynomials: complete groups',
   relatedChapters:['arithmetic','source-audit','new-review'],
   description:'Complete all-degree irreducibility and exact symmetric or alternating Galois groups for Catalan and central-binomial sections, with every finite input checked.'},
  {folder:'2026-12-09-completions',manifest:'normalized-geometric-complete.json',slug:'normalized-geometric-complete-groups',
   dateLabel:'9 December 2026',
   title:'Normalized geometric-sum pencils: every rational polynomial coefficient',
   relatedChapters:['geometric','source-audit','new-review'],
   description:'Absolute irreducibility and full arithmetic and geometric symmetric groups for every normalized rational polynomial coefficient, with complete thick-edge cycle corollaries.'},
  {folder:'2026-12-09-completions',manifest:'kaneko-zagier-complete.json',slug:'kaneko-zagier-independent-audit',
   dateLabel:'9 December 2026',
   title:'Kaneko–Zagier polynomials: the complete four-family theorem',
   relatedChapters:['guide','source-audit','new-review','legendre-complete-groups'],
   description:'The complete four-family irreducibility and symmetric-group theorem, with an audited all-degree argument and both independent exact finite verifications.'},
  {folder:'2026-12-09-completions',manifest:'windmill-thirty-four.json',slug:'windmill-thirty-four',
   dateLabel:'9 December 2026',
   title:'Thirty-four-blade windmill polynomials: every odd prime',
   relatedChapters:['geometric'],
   description:'Complete irreducibility and exact alternating-or-symmetric groups for every odd prime, including an explicit alternating example with an elementary primality certificate.'},
  {folder:'2026-12-09-completions',manifest:'windmill-unbounded.json',slug:'windmill-unbounded-groups',
   dateLabel:'9 December 2026',
   title:'Windmill polynomials: complete groups in unbounded degrees',
   relatedChapters:['geometric','windmill-thirty-four'],
   description:'An exact all-prime alternating-or-symmetric classification in unbounded degree families, with a uniform symmetric subfamily and an explicit reciprocity proof at every wild coefficient prime.'},
  {folder:'2026-12-10-continuation',manifest:'jacobi079-complete.json',slug:'jacobi-seven-nine-complete-groups',
   dateLabel:'10 December 2026',
   title:'Jacobi parameters seven and nine: complete quotient and Zernike groups',
   relatedChapters:['guide','radau-endpoint-complete-groups','jacobi-five-zero-complete-groups'],
   description:'Irreducibility and full symmetric groups in every degree at endpoint parameters seven and nine, with full signed groups at both Zernike orders.'},
  {folder:'2026-12-10-continuation',manifest:'jacobi068-complete.json',slug:'jacobi-six-eight-complete-groups',
   dateLabel:'10 December 2026',
   title:'Jacobi parameters six and eight: complete groups and every exception',
   relatedChapters:['guide','radau-endpoint-complete-groups','jacobi-seven-nine-complete-groups'],
   description:'Complete factorization and exact quotient and signed groups in every degree at endpoint parameters six and eight, including the split quadratic and the two parity-coupled signed groups.'},
  {folder:'2026-12-10-continuation',manifest:'matching-strips-complete.json',slug:'matching-strips-complete-groups',
   dateLabel:'10 December 2026',
   title:'Matching and rook polynomials: nine complete rectangular strips',
   relatedChapters:['rectangular'],
   description:'Complete irreducible factorizations and exact Galois actions for every degree at rectangular offsets two through ten, including all smaller signed groups and reducible exceptions.'},
  {folder:'2026-12-10-continuation',manifest:'windmill-residue-complete.json',slug:'windmill-residue-complete-groups',
   dateLabel:'10 December 2026',
   title:'Windmill polynomials: odd progressions, even residues and prime-power predecessors',
   relatedChapters:['geometric','windmill-thirty-four','windmill-unbounded-groups'],
   description:'Exact groups for every odd coefficient prime in four complete degree ranges, including prime-power predecessors and uniformly symmetric arithmetic progressions.'},
  {folder:'2026-12-10-continuation',manifest:'stern-even.json',slug:'stern-all-power-groups',
   dateLabel:'10 December 2026',
   title:'Stern seeds and Newman pentanomials: every positive power substitution',
   relatedChapters:['euler','arithmetic','binary-stern-arithmetic','quadrinomial-and-stern-groups'],
   description:'Irreducibility and exact Galois groups for every positive power substitution in six Stern seeds, including an unrestricted Newman pentanomial family and the precise cyclotomic correction.'},
  {folder:'2026-12-10-important',manifest:'lommel-half-even-complete.json',slug:'lommel-half-even-complete-groups',
   dateLabel:'10 December 2026',
   title:'Lommel polynomials: every even index at order one half',
   relatedChapters:['round2-orthogonal'],
   description:'Complete irreducibility and exact signed Galois groups at every even index, with an explicit integer determinant classification and a full-wreath progression.'},
  {folder:'2026-12-10-important',manifest:'elliptic-all-levels.json',slug:'elliptic-all-levels-groups',
   dateLabel:'10 December 2026',
   title:'Elliptic division and modular polynomials: complete groups at every level',
   relatedChapters:['modular'],
   description:'Two unrestricted integer families give irreducible division and modular polynomials at every torsion level, with exact root actions and the mixed-level quadratic correction.'},
  {folder:'2026-12-10-important',manifest:'frobenius-cubic-complete.json',slug:'frobenius-cubic-complete-groups',
   dateLabel:'10 December 2026',
   title:'Frobenius–Euler cubics: every rational shape',
   relatedChapters:['guide'],
   description:'Complete rational-shape irreducibility and exact cubic groups, proved by an explicit elliptic-curve descent with every finite input verified.'},
  {folder:'2026-12-10-carlitz',manifest:'carlitz-irreducibility.json',slug:'carlitz-complete-irreducibility',
   dateLabel:'10 December 2026',
   title:'Carlitz q-Eulerian polynomials: irreducibility in every index',
   relatedChapters:['combinatorial'],
   description:'Absolute irreducibility of every Carlitz residual, a general criterion from two coefficient layers, and precisely scoped power and rational substitutions.'},
  {folder:'2026-12-10-carlitz',manifest:'carlitz-galois.json',slug:'carlitz-complete-galois-groups',
   dateLabel:'10 December 2026',
   title:'Carlitz q-Eulerian polynomials: complete Galois groups',
   relatedChapters:['combinatorial','carlitz-complete-irreducibility'],
   supersedes:['combinatorial'],
   description:'Full arithmetic and geometric wreath-product groups in every index, with independent reciprocal-pair flips and a complete proof using moving root valuations.'},
  {folder:'2026-12-10-carlitz',manifest:'perturbations.json',slug:'carlitz-perturbations',
   dateLabel:'10 December 2026',
   title:'Valuation lines and the Galois groups of perturbed Carlitz polynomials',
   relatedChapters:['carlitz-complete-irreducibility','carlitz-complete-galois-groups'],
   description:'Exact groups for interior Carlitz monomials with any integral exponent and nonzero algebraic integer multiplier, and for one freely varying coefficient under strict convexity.'},
  {folder:'2026-12-10-borisov',manifest:'irreducibility.json',slug:'borisov-complete-irreducibility',
   dateLabel:'10 December 2026',
   title:'Irreducibility of Borisov’s abc-polynomials',
   description:'The exact coprimality criterion for all positive endpoints of sum at least three, with local root counts, a resultant bound and reproducible finite and interval checks.'},
  {folder:'2026-12-10-borisov',manifest:'galois.json',slug:'borisov-complete-galois-groups',
   dateLabel:'10 December 2026',
   title:'Galois groups of Borisov’s abc-polynomials',
   relatedChapters:['borisov-small-offset-groups','borisov-powerful-offsets'],
   supersedes:['borisov-small-offset-groups','borisov-powerful-offsets'],
   description:'Exact Galois groups for every coprime pair, the two exceptional sextics, simultaneous splitting fields and the frequency of alternating groups.'},
  {folder:'2026-12-10-five',manifest:'binomial-truncations-through-fifteen.json',slug:'binomial-truncations-through-fifteen',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'Binomial truncations through degree fifteen and derivatives of geometric sums',
   relatedChapters:['binomial-arithmetic', 'round2-orthogonal'],
   supersedes:['binomial-arithmetic'],
   description:'Classification of all four exceptional pairs, derivatives in the same residual degrees, and the order-one Cesàro polynomial in every degree.'},
  {folder:'2026-12-10-five',manifest:'binomial-sextic-conjecture.json',slug:'binomial-sextic-conjecture',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'The Filaseta–Moy sextic conjecture',
   description:'A reflection-invariant resolvent, genus-two descent and elliptic Chabauty identify precisely the exceptions at eight and ten.'},
  {folder:'2026-12-10-five',manifest:'binomial-degrees-seven-to-fifteen.json',slug:'binomial-degrees-seven-to-fifteen',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'Binomial truncations of degrees seven through fifteen',
   description:'All admissible upper indices by local tests, certified Thue equations, units and a modular argument.'},
  {folder:'2026-12-10-five',manifest:'geometric-sum-all-coefficients.json',slug:'geometric-sum-all-coefficients',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'Geometric-sum pencils with arbitrary polynomial coefficients',
   relatedChapters:['normalized-geometric-complete-groups', 'geometric'],
   supersedes:['normalized-geometric-complete-groups'],
   description:'All arithmetic and geometric groups for nonzero polynomial coefficients in characteristic zero, including exceptional cubics and quartics.'},
  {folder:'2026-12-10-five',manifest:'shareshian-wachs-complete.json',slug:'shareshian-wachs-complete',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'Shareshian–Wachs q-Eulerian and q-derangement polynomials',
   relatedChapters:['combinatorial'],
   description:'Both generic residuals and the full group on reciprocal pairs over rational and algebraically closed constants.'},
  {folder:'2026-12-10-five',manifest:'windmill-all-odd-primes.json',slug:'windmill-all-odd-primes',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'Windmill independence polynomials at every odd prime',
   relatedChapters:['windmill-thirty-four', 'windmill-unbounded-groups', 'windmill-residue-complete-groups'],
   supersedes:['windmill-thirty-four', 'windmill-unbounded-groups', 'windmill-residue-complete-groups'],
   description:'Alternating containment and the two exact square tests in every degree and for every odd prime clique size.'},
  {folder:'2026-12-10-five',manifest:'lommel-three-orders.json',slug:'lommel-three-orders',
   dateLabel:'10 December 2026',numberedSections:true,
   title:'The two root actions for three Lommel orders',
   relatedChapters:['lommel-half-even-complete-groups', 'round2-orthogonal'],
   supersedes:['lommel-half-even-complete-groups'],
   description:'Irreducibility and exact groups on squares and noncentral roots in both parities at orders one half, one and three halves.'},
  ...selectedFamilyEditions,
  ...continuationEditions,
  ...completedFamilyEditions,
  ...wholeFamilyEditions,
  ...furtherFamilyEditions,
  ...uniformFamilyEditions
];

export async function applyNamedUpdates(context){
  for(const edition of editions)await applyEdition({...context,edition});
  await applySelectedFamilyNotices(context);
  applyContinuationNotices(context);
  applyCompletedFamilyNotices(context);
  applyWholeFamilyNotices(context);
  applyFurtherFamilyNotices(context);
  applyUniformFamilyNotices(context);
  const auditNotices={
    'round2-geometry':'The complete Fano and twist-knot Riley proofs were independently checked on 9 December 2026. The current statements and expanded arguments are in <a href="fano-all-planes-groups.html">Finite Fano problems in every plane dimension</a> and <a href="riley-twist-complete-groups.html">Twist-knot Riley polynomials</a>. The broader two-bridge problem retains its separate partial status.',
    'guide':'The 9 December 2026 checks establish the complete stated groups for <a href="legendre-complete-groups.html">Legendre and type-B Narayana residuals</a>, <a href="lobatto-complete-groups.html">Gauss–Lobatto and type-A Narayana residuals</a>, <a href="radau-endpoint-complete-groups.html">Gauss–Radau polynomials</a>, and <a href="kaneko-zagier-independent-audit.html">all four Kaneko–Zagier families</a>. The additional fixed Jacobi pairs <a href="jacobi-two-zero-complete-groups.html">(2,0)</a>, <a href="jacobi-three-zero-complete-groups.html">(3,0)</a>, <a href="jacobi-four-zero-complete-groups.html">(4,0)</a> and <a href="jacobi-five-zero-complete-groups.html">(5,0)</a> are also complete in every degree, together with the corresponding Zernike groups and their exact exceptional cases. Each proof records its exact finite inputs and infinite-range argument.',
    'new-review':'The earlier provisional assessments are superseded in the scopes proved in the complete chapters for <a href="legendre-complete-groups.html">Legendre</a>, <a href="lobatto-complete-groups.html">Gauss–Lobatto</a>, <a href="kaneko-zagier-independent-audit.html">Kaneko–Zagier</a>, <a href="catalan-central-binomial-complete-groups.html">Catalan and central-binomial sections</a>, and <a href="normalized-geometric-complete-groups.html">normalized rational geometric-sum pencils</a>. These 9 December 2026 audits include all required finite inputs. The manuscripts are research preprints. New complete fixed-parameter proofs for <a href="radau-endpoint-complete-groups.html">Gauss–Radau and Zernike</a> are separately attributed; unrestricted parameter entries keep their stated partial scope.',
    'source-audit':'The current complete proof audits are <a href="legendre-complete-groups.html">Legendre</a>, <a href="lobatto-complete-groups.html">Gauss–Lobatto</a>, <a href="kaneko-zagier-independent-audit.html">the four Kaneko–Zagier families</a>, <a href="catalan-central-binomial-complete-groups.html">Catalan and central-binomial sections over the rationals</a>, and <a href="normalized-geometric-complete-groups.html">normalized rational geometric-sum pencils</a>. Their checked dependency chains, dated 9 December 2026, supersede earlier provisional assessments only in those exact scopes. Preprint provenance and broader unresolved questions remain explicit.'
  };
  for(const [slug,notice]of Object.entries(auditNotices)){
    const file=`named-polynomials/notes/${slug}.html`;
    const old=context.pages[file]();
    context.pages[file]=()=>once(old,/<div class="container (?:narrow page-content|named-page named-prose named-note-page)">/,
      opening=>opening+`<aside class="named-latest-result"><p><strong>Updated proof assessment.</strong> ${notice}</p></aside>`,`${slug} proof assessment`);
  }

  const carlitzChapter='named-polynomials/notes/combinatorial.html';
  const oldCarlitz=context.pages[carlitzChapter]();
  context.pages[carlitzChapter]=()=>once(oldCarlitz,/<p>The distinct Carlitz polynomial[\s\S]*?<\/p>/,
    paragraph=>paragraph.replace('After its removal the signed upper bound again agrees with the','In the earlier finite specialization comparison, after removing that factor, the signed upper bound agreed with the')+
      `<p><strong>Current generic theorem.</strong> ${context.math('For every \\(n\\ge3\\), the Carlitz residual is absolutely irreducible and both function-field Galois groups are exactly \\(C_2\\wr S_{\\lfloor(n-1)/2\\rfloor}\\).')} The <a href="carlitz-complete-irreducibility.html">complete irreducibility proof</a> and <a href="carlitz-complete-galois-groups.html">complete group proof</a> replace the former finite index bound for this generic family. The <a href="shareshian-wachs-complete.html">two Shareshian–Wachs families</a> have an all-index proof of their own. Numerical specializations require separate arguments.</p>`,
    'earlier Carlitz finite comparison');
  const reviewFile='named-polynomials/review.html';
  let currentReview=context.pages[reviewFile]();
  currentReview=once(currentReview,/<tr><td>7\. Carlitz q-Eulerian polynomials<\/td>[\s\S]*?<\/tr>/,
    `<tr><td>7. Carlitz q-Eulerian polynomials</td><td>Two boundary coefficient layers give an all-index integrality obstruction. Independent pair flips and coherent block labels along a radial interval determine the full group.</td><td>The <a href="notes/carlitz-complete-irreducibility.html">irreducibility proof</a> and <a href="notes/carlitz-complete-galois-groups.html">Galois proof</a> now complete every generic index. Newton polygons, Hensel lifting, Hermite–Biehler theory and Berkovich’s local isomorphism theorem remain attributed classical inputs. The explicit added constructions are proved in full; no unrestricted method-priority claim is made.</td></tr>`,
    'current Carlitz proof assessment');
  currentReview=once(currentReview,/The full-group and irreducibility bounds retain their stated ranges/,
    'This row records the earlier local-expansion results. The <a href="notes/carlitz-complete-galois-groups.html">new Carlitz proof</a> now completes irreducibility and the full generic group at every index. The <a href="notes/shareshian-wachs-complete.html">Shareshian–Wachs proof</a> covers both families in every index with q indeterminate.',
    'Carlitz and Shareshian–Wachs scope distinction');
  currentReview=once(currentReview,/<tr><td>5\. Borisov abc-polynomials<\/td>[\s\S]*?<\/tr>/,
    '<tr><td>5. Borisov abc-polynomials</td><td>The <a href="notes/borisov-complete-irreducibility.html">coprimality criterion</a> covers every positive pair of sum at least three. The <a href="notes/borisov-complete-galois-groups.html">classification for coprime pairs</a> includes both exceptional sextics and the simultaneous action.</td><td>Computer-assisted proof. Independent finite and interval checks supplement the resultant argument. The group proof uses local subfields, block products and three classification theorems. <a href="notes/borisov-complete-irreducibility.html#bor-irr-11-sub-22">Reproduce the calculations</a>.</td></tr>',
    'Borisov proof review');
  context.pages[reviewFile]=()=>currentReview;

  const orthogonal=once(context.pages['named-polynomials/notes/round2-orthogonal.html'](),
    /<h2 id="proof-round2-orthogonal--borisov-s-abc-polynomials">[^<]+<\/h2>/,
    h=>h+'<p>The earlier prime cases below now have a general proof. See <a href="borisov-complete-irreducibility.html">irreducibility for every coprime pair</a> and <a href="borisov-complete-galois-groups.html">the complete Galois group classification</a>.</p>',
    'Borisov chapter cross-reference');
  context.pages['named-polynomials/notes/round2-orthogonal.html']=()=>once(orthogonal,
    /<p>These first criteria use Jones’s classification\. The <a href="#proof-round2-orthogonal--classical-boros-moll-group-proof">classical-proof appendix<\/a> later in this chapter proves the conditional all-index theorem, and hence these group conclusions, without the classification of finite simple groups\.<\/p>/,
    '<p>These Pasternack criteria use Jones’s classification of primitive groups containing a cycle. The later Boros–Moll appendix gives a classification-free argument for that separate family.</p>',
    'Pasternack classification dependency');
  // Keep earlier proofs accessible and direct readers to the current scope.
  for(const [slug,pattern,note] of [
    ['binomial-arithmetic',/The unrestricted conjecture beyond the displayed bound and unbounded classes remains open\./,'The later <a href="binomial-sextic-conjecture.html">genus-two proof</a> covers all upper indices.'],
    ['geometric',/The general complex question at arbitrary even degree of [\s\S]*? remains separate\./,'The <a href="geometric-sum-all-coefficients.html">classification in characteristic zero</a> covers arbitrary polynomial degrees.'],
    ['guide',/For ordinary truncated binomials /,'The <a href="binomial-truncations-through-fifteen.html">classification through degree fifteen</a> has no upper bound on the binomial index. For ordinary truncated binomials '],
    ['round2-orthogonal',/Uniform irreducibility is their published conjecture\./,'Their conjecture on uniform irreducibility follows from the <a href="binomial-truncations-through-fifteen.html#five-c-ces">all-degree Cesàro corollary</a>.']
  ]){
    const path='named-polynomials/notes/'+slug+'.html';
    const before=context.pages[path]();
    context.pages[path]=()=>once(before,pattern,note,slug+' scope');
  }
  for(const [slug,section,note] of [
    ['round2-orthogonal','classical-and-basic-lommel-polynomials','See the <a href="lommel-three-orders.html">classification at orders ½, 1 and ³⁄₂</a> for both parities in every index.'],
    ['round2-orthogonal','cesaro-polynomials-and-derivatives-of-geometric-sums','The <a href="binomial-truncations-through-fifteen.html#five-c-ces">first derivative</a> and the <a href="second-derivative-groups.html#sel-gr-main">second derivative</a> have complete classifications in all degrees. The <a href="middle-derivative-irreducibility.html#sel-tr-main">middle-derivative theorem</a> also gives irreducibility of every positive-degree third derivative. Its <a href="third-derivative-prime-offsets.html#cont-thm-main">three prime-offset families</a> now have complete groups, and every index from 6 through 150 is certified. At even indices the <a href="third-derivative-even-block-exclusions.html">uniform block exclusions</a> leave only systems with both block size and block count at least four. The unrestricted third-derivative group problem remains open; the <a href="binomial-truncations-through-fifteen.html#five-c-mobius">classification through residual degree fifteen</a> remains valid.'],
    ['combinatorial','independence-and-domination-on-stars-and-windmills','For the independence polynomial with an odd prime clique size, see the <a href="windmill-all-odd-primes.html">classification for every blade count of at least two</a>.'],
    ['combinatorial','local-expansions-and-constant-fields-of-generic-q-eulerian-families','The <a href="shareshian-wachs-complete.html">two Shareshian–Wachs theorems</a> now cover every index with the parameter indeterminate.'],
    ['geometric','exact-quadratic-tests-for-normalized-geometric-sum-pencils-over-complex-constants','The <a href="geometric-sum-all-coefficients.html#five-g-theorem">all-degree proof</a> excludes every possible projective exception for normalized polynomial coefficients.']
  ]){
    const path='named-polynomials/notes/'+slug+'.html';
    const before=context.pages[path]();
    const heading=new RegExp('<h2 id="proof-'+slug+'--'+section+'">[\\s\\S]*?</h2>');
    context.pages[path]=()=>once(before,heading,h=>h+'<p>'+note+'</p>',section);
  }
  const file='named-polynomials.html';
  let html=context.pages[file]();
  // Derive both displayed status tables from the final catalogue, after every scoped update.
  const statuses=['Proved','Claimed','Partial','Open','Not determined','Not applicable'];
  const counts={irr:Object.fromEntries(statuses.map(s=>[s,0])),gal:Object.fromEntries(statuses.map(s=>[s,0]))};
  const records=[...html.matchAll(/<article\b[^>]*\bdata-named-entry\b[^>]*>/g)];
  // Scoped additions can introduce a subject after the original page is built.
  // Derive the choices from the final records so every subject is filterable.
  const topics=[...new Set(records.map(([record])=>{
    const topic=record.match(/\bdata-topic="([^"]+)"/)?.[1];
    if(!topic)throw Error('A final catalogue record has no subject');
    return topic;
  }))].sort((a,b)=>a.localeCompare(b,'en'));
  html=once(html,/<select name="topic">[\s\S]*?<\/select>/,
    '<select name="topic"><option value="">All subjects</option>'+topics.map(topic=>`<option value="${topic}">${topic}</option>`).join('')+'</select>',
    'final subject filter');
  const reviewLabels=[...new Set(records.map(([record])=>record.match(/\bdata-review="([^"]+)"/)?.[1]).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'en'));
  html=once(html,/<select name="review">[\s\S]*?<\/select>/,
    '<select name="review"><option value="">All review records</option>'+reviewLabels.map(label=>`<option value="${label}">${label}</option>`).join('')+'</select>',
    'final review filter');
  const determinations=new Map();
  for(const [record] of records){
    const slug=record.match(/\bid="item-([^"]+)"/)?.[1];
    const result={};
    for(const key of ['irr','gal']){
      const status=record.match(new RegExp(`\\bdata-${key}="([^"]+)"`))?.[1];
      if(!statuses.includes(status))throw Error('Invalid final catalogue status: '+status);
      counts[key][status]++;
      result[key]=status;
    }
    determinations.set(slug,result);
  }

  // Completeness is relative to the stated field. Read final statuses after
  // all updates, then distinguish whole families from narrower theorems by hand.
  const groups=[
    {id:'complete-families',title:'Complete results for whole families',short:'Whole families',
     description:'All indices of the named family are covered over the stated field.',
     entries:[
      ['adlermoser-burchnallchaundy-generic-kdv-integration-constants','Adler–Moser polynomials with independent constants'],
      ['borisov-abc-polynomials','Borisov abc-polynomials for all coprime positive pairs of sum at least three'],
      ['borosmoll-polynomials','Boros–Moll polynomials in every degree'],
      ['carlitz-q-eulerian-polynomials','Carlitz q-Eulerian polynomials with q indeterminate'],
      ['catalan-taylor-polynomials','Catalan Taylor polynomials'],
      ['central-binomial-taylor-polynomials','Central-binomial Taylor polynomials'],
      ['cesaro-polynomials-of-order-one-first-derivatives-of-geometric-sums','Cesàro polynomials of order one in every degree'],
      ['constant-coefficient-geometric-sum-pencils','Constant-coefficient geometric-sum pencils'],
      ['coordinate-double-discriminant','Coordinate double discriminants (factorization and content)'],
      ['extended-binary-hamming-weights','Extended binary Hamming weight enumerators'],
      ['first-order-reed-muller-weights','First-order binary Reed–Muller weight enumerators'],
      ['gauss-lobatto-legendre','Gauss–Lobatto nodes for the uniform weight'],
      ['gauss-radau-legendre','Gauss–Radau nodes for the uniform weight'],
      ['geometric-sum-pencils-with-a-polynomial-common-coefficient','Geometric-sum pencils with every nonzero polynomial coefficient in characteristic zero'],
      ['goncarov-independent-nodes','Gončarov polynomials with independent nodes'],
      ['gutkin-billiard-polynomial-asilomar-conjecture','Gutkin residual polynomials at every index'],
      ['halllittlewood-jack-and-macdonald-polynomials-in-higher-rank','Hall–Littlewood, Jack and Macdonald polynomials in ranks ≥ 3'],
      ['heine-stieltjes-packets','Heine–Stieltjes polynomials across all Heun accessory values'],
      ['heun-spectral','Heun spectral polynomials with independent parameters'],
      ['heun-higher-order','Higher-order Heun–Van Vleck spectral polynomials'],
      ['higher-plane-polynomials-of-finite-fano-problems','Higher-plane polynomials of finite Fano problems'],
      ['kaneko-zagier','Kaneko–Zagier polynomials for all four sign choices'],
      ['legendre-parity','Legendre polynomials after removing the central zero when present'],
      ['line-polynomials-of-finite-fano-problems','Line polynomials of finite Fano problems'],
      ['multiple-hermite-independent-centers','Multiple Hermite polynomials with independent centers (arithmetic groups)'],
      ['narayana-polynomials-type-a','Narayana polynomials of type A'],
      ['narayana-polynomials-type-b','Narayana polynomials of type B'],
      ['necklace-generic-levels','Necklace polynomials at a generic level'],
      ['full-signed-divisor-generic-levels','Every full divisor-sign pattern at a generic level, under every power'],
      ['signed-divisor-operator-generic-levels','Signed divisor operators with pairwise coprime squarefree steps at a generic level'],
      ['ore-scalar-pencil','Ore scalar pencils in every rank and coefficient support'],
      ['pasternack-polynomials-and-the-centered-gram-pencil','Pasternack polynomials with an indeterminate parameter'],
      ['riley-polynomials-of-twist-knots','Riley polynomials for all twist knots'],
      ['riley-twist-variable-meridian-trace','Riley polynomials for all twist knots with variable meridian trace'],
      ['robbins-generalized-heron-polynomials','Robbins generalized Heron polynomials'],
      ['shareshianwachs-q-derangement-polynomials','Shareshian–Wachs q-derangement residuals with q indeterminate'],
      ['shareshianwachs-q-eulerian-polynomials','Shareshian–Wachs q-Eulerian residuals with q indeterminate'],
      ['strictly-convex-coefficient-pencils','Strictly convex coefficient valuations with one varying coefficient'],
      ['windmill-graph-independence-polynomials-for-prime-clique-sizes','Windmill independence polynomials for all odd prime clique sizes']
     ]},
    {id:'complete-subfamilies',title:'Complete results for subfamilies',short:'Subfamilies',
     description:'Factorization and the Galois group are known throughout the stated range.',
     entries:[
      ['bateman-dyadic-three-sequences','Terminating Bateman polynomials in all degrees 2^e, 2^e+1 and 2^e+2'],
      ['bateman-four-all-exponent-towers','Bateman polynomials in four prime-power towers, at every positive exponent'],
      ['bateman-two-successor-towers','Bateman polynomials in two complete successor towers'],
      ['three-halves-binomial-taylor-polynomials','Binomial Taylor polynomials at s = 3/2'],
      ['five-halves-binomial-taylor-polynomials','Binomial Taylor polynomials at s = 5/2'],
      ['interior-binomial-truncations-through-fifteen','Binomial truncations through degree fifteen at every admissible upper index'],
      ['carlitz-interior-monomial-perturbations','Carlitz q-Eulerian polynomials with an interior monomial and nonzero algebraic integer multiplier'],
      ['cube-root-taylor-polynomials','Cube-root Taylor polynomials (s = −1/3)'],
      ['geometric-sum-derivatives-through-fifteen','Derivatives of geometric sums through residual degree fifteen'],
      ['second-derivatives-geometric-sums','Second derivatives of geometric sums in every degree'],
      ['gegenbauer-order-two','Order-two Gegenbauer polynomials after removing the central zero'],
      ['gould-hopper-orders-through-three-thousand','Gould–Hopper residuals with m ≥ 65 and orders 2–3000'],
      ['gould-hopper-expanded-regions','Gould–Hopper residuals in the expanded degree, index and order ranges'],
      ['gould-hopper-folded-three-four','Gould–Hopper folded cubics and quartics in every order, generically and at both fixed signs'],
      ['gould-hopper-quadratic-cores-complete','Gould–Hopper quadratic cores in every order, generically and at both fixed signs'],
      ['gould-hopper-full-groups-through-two-hundred-fifty-six','Gould–Hopper full groups in folded degrees 3–256, in every order and at both signs'],
      ['gould-hopper-complete-classes-of-orders','Gould–Hopper exact groups in every degree for the stated classes of orders'],
      ['gould-hopper-large-full-groups','Gould–Hopper full groups in the large uniform range'],
      ['gould-hopper-prime-order-quadratic','Gould–Hopper folded quadratics of every prime order in residues zero and one'],
      ['factorial-trinomials-prime-index','Factorial trinomials of every prime index in residues zero and one'],
      ['third-derivatives-prime-offsets','Third geometric derivatives at three prime offsets and every index through 150'],
      ['third-derivatives-fixed-cofactors','Third geometric derivatives at eight fixed cofactors and all four offsets'],
      ['third-derivatives-divisibility-families','Third geometric derivatives with cofactors dividing p − 1 or p + 1'],
      ['elliptic-primitive-all-levels-two-families','Elliptic division polynomials at all levels for the specified curves and their twists'],
      ['frobenius-euler-cubic-rational-shapes','Frobenius–Euler cubics at every admissible rational shape'],
      ['independence-polynomial-of-a-complete-bipartite-graph','Independence polynomials of complete bipartite graphs with unequal parts'],
      ['jacobi-endpoint-orders-one-to-five','Jacobi polynomials at endpoint parameters 1–5'],
      ['jacobi-endpoint-six-eight','Jacobi polynomials at endpoint parameters 6 and 8'],
      ['jacobi-endpoint-seven-nine','Jacobi polynomials at endpoint parameters 7 and 9'],
      ['kishiyamada-quintics-first-dihedral-family','Kishi–Yamada quintics in the first dihedral family'],
      ['lommel-polynomials-at-orders-one-half-one-and-three-halves','Lommel polynomials at orders 1/2, 1 and 3/2 in every index'],
      ['matching-rectangular-strips-two-to-ten','Matching polynomials of rectangular strips with offsets 2–10'],
      ['modular-polynomials-all-levels-two-families','Modular polynomials at all levels for the specified curves and their twists'],
      ['mignotte-odd-prime-degree','Mignotte polynomials in every odd prime degree'],
      ['newman-pentanomial-all-power-families','Newman pentanomials from two reciprocal patterns under every power substitution'],
      ['nonintegral-binomial-taylor-polynomials','Nonintegral binomial Taylor polynomials from the effective degree bound onward'],
      ['perron-prime-degree','Perron trinomials in every prime degree'],
      ['truncated-binomial-sextic-arithmetic','Sextic truncated binomial expansions for every n ≥ 8'],
      ['square-root-taylor-polynomials','Square-root Taylor polynomials (s = −1/2)'],
      ['stern-six-seeds-all-power-compositions','Stern polynomials from six seeds under every power substitution'],
      ['tutte-polynomial-of-parallel-extensions','Tutte polynomials of parallel extensions outside the exceptional hyperplanes'],
      ['zernike-orders-one-to-five','Zernike polynomials at orders 1–5'],
      ['zernike-orders-six-eight','Zernike polynomials at orders 6 and 8'],
      ['zernike-orders-seven-nine','Zernike polynomials at orders 7 and 9']
     ]},
    {id:'partial-results',title:'Partial results',short:'Partial results',
     description:'Factorization or the exact Galois group remains open in part of the family.',
     entries:[
      ['factorial-multisections-all-residues','Factorial multisections in every natural residue: complete all-power irreducibility'],
      ['cubic-step-exponential-residuals','Cubic-step exponential residuals: complete irreducibility in every degree and residue; groups in the stated ranges'],
      ['shifted-factorial-ternary-sections','Ternary shifted factorial sections: complete factorization under every power'],
      ['shifted-factorial-height-two-sections','Height-two shifted factorial sections: complete factorization under every power'],
      ['newman-symmetric-outer-residuals','Symmetric-outer Newman pentanomials: exact cyclotomic factors and strongly irreducible residuals'],
      ['necklace-derivative-residual','Necklace derivative residuals: strong irreducibility in every index'],
      ['necklace-level-discriminants','Necklace level discriminants: complete factorization in every index'],
      ['signed-divisor-derivative-residuals','Signed divisor derivatives: exact cyclotomic factors and strongly irreducible residuals'],
      ['weighted-divisor-operator-polynomials','Weighted divisor operators: complete irreducibility in the stated valuation range'],
      ['hahn-centered-fixed-shapes-all-powers','Centered Hahn residuals at five fixed shapes under every power'],
      ['hahn-fixed-edge-shapes-all-powers','Hahn polynomials at nine fixed endpoint shapes under every power'],
      ['gegenbauer-five-halves-seven-halves','Gegenbauer polynomials at parameters five halves and seven halves: complete factorization'],
      ['iliev-xu-diagonal-hahn-boundary','Iliev–Xu Hahn polynomials: the complete equal-parameter boundary'],
      ['apery-zeta2-polynomials','Apéry polynomials for ζ(2)'],
      ['apery-zeta3-polynomials','Apéry polynomials for ζ(3)'],
      ['bateman-polynomials-terminating-2f2-sequence','Bateman polynomials (terminating ₂F₂)'],
      ['third-derivatives-geometric-sums','Third geometric derivatives: all-index irreducibility and partial group classification'],
      ['cauchyliouvillemirimanoff-polynomials-odd-indices','Cauchy–Liouville–Mirimanoff polynomials at odd indices'],
      ['exponential-pade-numerator-and-denominator','Exponential Padé polynomials'],
      ['hajir-laguerre','Generalized Laguerre polynomials (Hajir’s family)'],
      ['gouldhopper-higher-hermite-polynomials','Gould–Hopper polynomials'],
      ['gould-hopper-fixed-sign-residuals','Gould–Hopper residuals at both fixed signs: all-index irreducibility and partial group classification'],
      ['higher-order-eulerian-polynomials-of-stirling-permutations','Higher-order Eulerian polynomials at fixed orders'],
      ['ljunggrenmills-quadrinomials','Ljunggren–Mills quadrinomials'],
      ['yamamura-logarithmic-taylor','Logarithmic Taylor polynomials'],
      ['mignotte-root-separation-polynomials-at-integral-parameters','Mignotte polynomials'],
      ['nanningas-even-index-polynomials-in-the-fermat-family','Nanninga polynomials'],
      ['necklace-at-six-times-a-prime','Necklace residuals at six times a prime'],
      ['perron-s-dominant-coefficient-trinomials','Perron trinomials'],
      ['polynomials-with-stern-number-coefficients','Polynomials with Stern-number coefficients'],
      ['schurs-unit-perturbations-of-falling-factorials','Schur perturbations of falling factorials'],
      ['stern-0-1-polynomials-dilcherstolarsky','Stern (0,1)-polynomials of Dilcher and Stolarsky'],
      ['stern-polynomials-klavzarmilutinovicpetr','Stern polynomials of Klavžar, Milutinović and Petr'],
      ['truncated-binomial','Truncated binomial expansions in unrestricted degree'],
      ['wronskian-hermite-general-partitions','Wronskian Hermite polynomials for general partitions'],
      ['wronskian-hermite-two-row-partitions','Wronskian Hermite polynomials for two-row partitions']
     ]}
  ];
  const seen=new Set();
  const sections=groups.map(({id,title,description,entries})=>{
    const requiresComplete=id!=='partial-results';
    const links=entries.map(([slug,label])=>{
      const result=determinations.get(slug);
      if(!result)throw Error('Missing contribution entry: '+slug);
      if(seen.has(slug))throw Error('Duplicate contribution entry: '+slug);
      seen.add(slug);
      const complete=result.irr==='Proved'&&['Proved','Not applicable'].includes(result.gal);
      if(complete!==requiresComplete)throw Error('Review the result scope for '+slug);
      return `<li><a href="#item-${slug}">${esc(label)}</a></li>`;
    }).join('');
    return `<section id="${id}" aria-labelledby="${id}-title" class="named-result-group">
      <h2 id="${id}-title">${esc(title)} <span class="named-group-count">${entries.length}</span></h2>
      <p>${esc(description)}</p>
      <ul class="named-contribution-list">${links}</ul>
    </section>`;
  }).join('');
  const jumps=groups.map(({id,short,entries})=>`<a href="#${id}">${esc(short)} (${entries.length})</a>`).join('');
  const index=`<details class="named-reader named-at-glance" id="new-results" open>
    <summary>New results at a glance</summary>
    <nav class="named-group-nav" aria-label="Jump to results by scope">${jumps}</nav>
    <div class="named-result-groups">${sections}</div>
  </details>`;
  const table=`<table><caption>Determinations in the stated scope</caption><thead><tr><th>Status</th><th>Irreducibility / factorization</th><th>Galois group</th></tr></thead><tbody>${statuses.map(s=>`<tr><th scope="row">${s}</th><td>${counts.irr[s]}</td><td>${counts.gal[s]}</td></tr>`).join('')}<tr><th scope="row">Total</th><td>${records.length}</td><td>${records.length}</td></tr></tbody></table>`;
  const tablePattern=/<table><caption>Determinations in the stated scope<\/caption>[\s\S]*?<\/table>/;
  const indexedCatalogue=once(html,/<div class="container named-page">/,opening=>opening+index,'catalogue update index');
  context.pages[file]=finishedPage(once(indexedCatalogue,tablePattern,table,'catalogue determination totals'));
  const review=context.pages['named-polynomials/review.html']();
  context.pages['named-polynomials/review.html']=finishedPage(once(review,tablePattern,table,'review determination totals'));
}

async function applyEdition({root,pages,titles,layout,math,siteURL,edition}){
  const folder=new URL(`content/named-updates/${edition.folder}/`,root);
  const update=JSON.parse(await readFile(new URL(edition.manifest,folder),'utf8'));
  const page=`named-polynomials/notes/${edition.slug}.html`;
  const relativePage=`notes/${edition.slug}.html`;
  const {title,description}=edition;
  const chapterCount=Object.keys(pages).filter(file=>/^named-polynomials\/notes\/[^/]+\.html$/.test(file)).length+1;
  let catalogue=pages['named-polynomials.html']();
  for(const row of update.entries){
    const {review,contribution}=reviewMetadata(row);
    if(!/^[a-z0-9-]+$/.test(row.id))throw Error('Invalid update entry ID');
    if(!catalogue.includes(`id="item-${row.id}"`)){
      if(!/^[a-z0-9-]+$/.test(row.insertBefore??''))throw Error('Invalid insertion point for '+row.id);
      const before=new RegExp(`<article\\b[^>]*\\bid="item-${row.insertBefore}"[^>]*>`);
      catalogue=once(catalogue,before,opening=>newCatalogueEntry(row,update.sources,math)+opening,`${row.id} insertion point`);
    }
    const pattern=new RegExp(`<article\\b[^>]*\\bid="item-${row.id}"[^>]*>[\\s\\S]*?<\\/article>`,'g');
    catalogue=once(catalogue,pattern,article=>{
      if(row.catalogueTitle)article=once(article,/<h2><a href="#[^"]+">[\s\S]*?<\/a><\/h2>/,
        `<h2><a href="#item-${row.id}">${esc(row.catalogueTitle)}</a></h2>`,`${row.id} title`);
      if(row.catalogueDefinition)article=once(article,/(<div class="named-definition">[\s\S]*?<\/h2>)<p>[\s\S]*?<\/p>/,
        (_,heading)=>heading+`<p>${math(row.catalogueDefinition)}</p>`,`${row.id} definition`);
      if(row.field)article=once(article,/<p class="named-field">[\s\S]*?<\/p>/,`<p class="named-field"><strong>Base field</strong> ${math(row.field)}</p>`,`${row.id} base field`);
      for(const [key,label]of [['irreducibility','Irreducibility / factorization'],['galois','Galois group']]){
        if(!row[key])continue;
        const result=new RegExp(`(<div class="named-result"><h3>${label}<\\/h3><span[^>]*>[^<]*<\\/span><p>)[\\s\\S]*?(<\\/p><\\/div>)`);
        article=once(article,result,(_,a,b)=>a+math(row[key])+b,`${row.id} ${label}`);
        if(row[`${key}Status`]){
          const status=row[`${key}Status`];
          if(!['Proved','Claimed','Partial','Open','Not determined','Not applicable'].includes(status))throw Error('Invalid scoped status update: '+status);
          const badge=new RegExp(`(<h3>${label}<\\/h3>)<span[^>]*>[^<]*<\\/span>`);
          article=once(article,badge,(_,heading)=>`${heading}<span class="named-status status-${status.toLowerCase().replaceAll(' ','-')}">${status}</span>`,`${row.id} ${label} status`);
          const attribute=key==='irreducibility'?'data-irr':'data-gal';
          article=once(article,new RegExp(`${attribute}="[^"]*"`),`${attribute}="${status}"`,`${row.id} ${attribute}`);
        }
      }
      if(row.outcome){
        if(!['Irreducible in stated scope','Factored as specified','Factorization criterion'].includes(row.outcome))throw Error('Invalid scoped outcome update: '+row.outcome);
        article=once(article,/data-outcome="[^"]*"/,`data-outcome="${esc(row.outcome)}"`,`${row.id} outcome`);
      }
      if(row.note){
        if(article.includes('<p class="named-note">'))article=once(article,/(<p class="named-note">)[\s\S]*?(<\/p>)/,(_,a,b)=>a+math(row.note)+b,`${row.id} note`);
        else article=once(article,/<div class="named-entry-footer">/,x=>x+`<p class="named-note">${math(row.note)}</p>`,`${row.id} footer`);
      }
      article=once(article,/(<summary>Contribution and attribution<\/summary><p>)[\s\S]*?(<\/p>)/,(_,a,b)=>a+math(row.attribution)+b,`${row.id} attribution`);
      if(row.archiveEarlierLinks){
        article=once(article,/<p class="named-proof-links"><strong>Proof notes:<\/strong>\s*([\s\S]*?)<\/p>/,
          (_,links)=>'<p class="named-proof-links"><strong>Proof notes:</strong></p><details class="named-references"><summary>Earlier proofs for special cases</summary><p>'+links+'</p></details>',
          row.id+' earlier proofs');
      }
      article=once(article,/(<p class="named-proof-links">)[\s\S]*?(<\/p>)/,whole=>whole.replace('</p>',(whole.includes('<a ')?' · ':' ')+row.sections.map(s=>`<a href="${page}#${s.id}">${esc(s.title)}</a>`).join(' · ')+'</p>'),`${row.id} proof links`);
      article=once(article,/(<p><strong>Review record:<\/strong>)[\s\S]*?(<\/p>)/,(_,a,b)=>a+' '+esc(review)+'. '+math(row.review)+b,`${row.id} review`);
      if(row.replaceReferences){
        const refs=update.sources.map(source=>`<li><a href="${esc(source.url)}">${esc(source.label)}</a>. ${esc(source.scope)}</li>`).join('');
        article=once(article,/(<details class="named-references"><summary>References and review scope<\/summary><ul>)[\s\S]*?(<\/ul>)/,(_,a,b)=>a+refs+b,`${row.id} current references`);
      }
      article=article.replace(/data-review="[^"]*"/,`data-review="${esc(review)}"`);
      article=article.replace(/data-contribution="([^"]*)"/,(_,old)=>{
        const removed=row.removeContributions??[];
        if(removed.some(label=>label!=='Proposed theorem'))throw Error('Invalid retired contribution label');
        const categories=JSON.parse(old.replaceAll('&quot;','"').replaceAll('&amp;','&')).filter(label=>!removed.includes(label));
        if(contribution==='Proposed theorem'){
          const proof=categories.indexOf('Proof in these notes');
          if(proof!==-1)categories.splice(proof,1);
        }
        if(!categories.includes(contribution))categories.push(contribution);
        return `data-contribution="${esc(JSON.stringify(categories))}"`;
      });
      if(row.removeContributions?.includes('Proposed theorem'))article=article.replace(/<span class="named-status status-proposed-theorem">Proposed theorem<\/span>\s*/g,'');
      if(contribution==='Proposed theorem')article=article.replace(/<span class="named-status status-proved">Proof in these notes<\/span>\s*/g,'');
      if(!article.includes('>'+contribution+'</span>'))article=article.replace('<div class="named-attribution">',`<div class="named-attribution"><span class="named-status status-${contribution==='Proposed theorem'?'proposed-theorem':'proved'}">${esc(contribution)}</span>`);
      article=article.replace(/data-search="([^"]*)"/,(_,old)=>`data-search="${row.search?esc(plain(row.search)):old+' '+esc(plain([row.irreducibility,row.galois,row.note].filter(Boolean).join(' ')))}"`);
      // "Proved" requires the whole recorded scope; a new subfamily can change
      // an "Open" record to "Partial" without claiming the general conjecture.
      return article;
    },row.id);
  }
  catalogue=catalogue.replace(/\d+ proof chapters/,`${chapterCount} proof chapters`);
  const entryCount=[...catalogue.matchAll(/<article\b[^>]*\bdata-named-entry\b[^>]*>/g)].length;
  catalogue=catalogue.replace(/\b\d+ scoped entries\b/g,`${entryCount} scoped entries`).replace(/<strong>\d+ entries<\/strong>/,`<strong>${entryCount} entries</strong>`)
    .replace(/\b\d+ records count specified parameter regimes and normalizations, not \d+ distinct families\b/,`${entryCount} records count specified parameter regimes and normalizations, not ${entryCount} distinct families`);
  pages['named-polynomials.html']=finishedPage(catalogue);

  const bodies=await Promise.all(update.proofFiles.map(file=>{
    if(!/^[a-z-]+\.html$/.test(file))throw Error('Invalid proof input filename');
    return readFile(new URL(file,folder),'utf8');
  }));
  for(const [i,body]of bodies.entries()){
    const delimiters=body.match(/(?<!\\)\\[\[\]()]/g)??[];
    let expected=null;
    for(const token of delimiters){
      if(expected===null&&(token==='\\['||token==='\\('))expected=token==='\\['?'\\]':'\\)';
      else if(token===expected)expected=null;
      else throw Error(`Unbalanced mathematical delimiters in ${update.proofFiles[i]}`);
    }
    if(expected!==null)throw Error(`Unclosed mathematical expression in ${update.proofFiles[i]}`);
  }
  const headings=[...bodies.join('\n').matchAll(/<h2 id="([^"]+)">([\s\S]*?)<\/h2>/g)];
  const chapterLinks=edition.numberedSections
    ? '<ul>'+[...bodies.join('\n').matchAll(/<h[23] id="([^"]+)">([\s\S]*?)<\/h[23]>/g)].map(([,id,label])=>`<li><a href="#${id}">${label}</a></li>`).join('')+'</ul>'
    : `<ol>${headings.map(([,id,label],i)=>`<li><a href="#${id}">${label.startsWith(`${i+1}. `)?label.slice(String(i+1).length+2):label}</a></li>`).join('')}</ol>`;
  const contents=`<section class="page-banner"><div class="container"><p class="eyebrow">Proof notes · ${esc(edition.dateLabel??'7 December 2026')}</p><h1>${title}</h1><p class="page-summary">Complete statements and proofs, with precise parameter ranges and primary-source attribution.</p></div></section><div class="container narrow page-content"><nav class="named-note-toc" aria-label="Chapter contents"><h2>Contents</h2>${chapterLinks}</nav><div class="prose-page named-prose named-proof-body">${bodies.join('\n')}</div>${update.entries.length?`<section class="named-related"><h2>Catalogue entries</h2><ul>${update.entries.map(r=>`<li><a href="../../named-polynomials.html#item-${r.id}">${esc(r.title)}</a></li>`).join('')}</ul></section>`:''}<p><a href="../proofs.html">All proof chapters</a></p></div>`;
  const canonical=esc(new URL(page,siteURL).href);
  const metadata=`<link rel="canonical" href="${canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="Polynomial Arithmetic Atlas"><meta property="og:title" content="${esc(title)} · Polynomial Arithmetic Atlas"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${canonical}">`;
  const rendered=layout({title,description,content:math(contents),base:'../../',active:'named'}).replace('</head>',metadata+'</head>');
  pages[page]=finishedPage(rendered);
  titles[page]=title;

  for(const chapter of edition.relatedChapters??[]){
    const file=`named-polynomials/notes/${chapter}.html`;
    if(!pages[file])throw Error('Missing related proof chapter: '+chapter);
    let old=pages[file]();
    if(edition.supersedes?.includes(chapter)){
      const notice=`<aside class="named-latest-result"><p><strong>Later result.</strong> ${math(update.summary)} <a href="${edition.slug}.html">Read the current complete statements</a>. The earlier arguments below retain their original hypotheses.</p></aside>`;
      old=once(old,/<div class="container (?:narrow page-content|named-page named-prose named-note-page)">/,opening=>opening+notice,'later-result notice');
    }
    const continuation=`<section class="container narrow page-content"><h2>${esc(title)}</h2><p>${math(update.summary)}</p><p><a href="${edition.slug}.html">Read the complete statements and proofs</a>.</p></section>`;
    pages[file]=finishedPage(insertSection(old,continuation));
  }

  const summary=`<section class="container narrow page-content"><h2>${esc(edition.heading??title)}</h2><p>${math(update.summary)}</p><ul>${update.entries.map(r=>`<li><a href="../named-polynomials.html#item-${r.id}">${esc(r.title)}</a>: ${math(r.summary)}</li>`).join('')}</ul><p><a href="${relativePage}">Complete statements, proofs and source comparisons</a>.</p><p>The hypotheses, parameter ranges and base fields are specified in each statement.</p></section>`;
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    let old=pages[file]();
    if(name==='proofs'){
      old=old.replace(/\b\d+ chapters\b/g,`${chapterCount} chapters`);
      old=once(old,/(<ol class="named-chapter-directory">[\s\S]*?)(<\/ol>)/,(_,a,b)=>a+`<li><span>${chapterCount}</span><a href="${relativePage}">${esc(title)}</a></li>`+b,'proof chapter directory');
    }
    if(name==='review')old=old.replace('The public repository builds the family section from finished HTML; editable catalogue and proof inputs are kept out of the publication branch.','The repository retains the build inputs needed to maintain this edition; the published website contains the rendered pages and display assets.');
    pages[file]=finishedPage(insertSection(old,summary));
  }
  const sources=`<section class="container narrow page-content"><h2>${esc(edition.slug==='continuation-2026-12-07'?'Sources checked for the 7 December continuation':title+' · sources')}</h2><ul>${update.sources.map(s=>`<li><a href="${esc(s.url)}">${esc(s.label)}</a>. ${esc(s.scope)}</li>`).join('')}</ul><p><a href="${relativePage}">Proofs and source comparisons</a>.</p></section>`;
  const sourcePage=pages['named-polynomials/sources.html']().replace(/\b\d+ distinct source URLs/g,'Source URLs');
  pages['named-polynomials/sources.html']=finishedPage(insertSection(sourcePage,sources));
}
