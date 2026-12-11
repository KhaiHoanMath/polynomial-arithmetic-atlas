// Complete 11 December proofs, with separate scopes for irreducibility and groups.
import {readFileSync} from 'node:fs';

const configuration=JSON.parse(readFileSync(new URL('./whole-family-chapters.json',import.meta.url),'utf8'));
const connections={
  'orthogonal-complete-irreducibility':['guide'],
  'pasternack-hahn-all-powers':['pasternack-all-degrees'],
  'orthogonal-all-power-transfers':['zernike','jacobi-two-zero-complete-groups','jacobi-three-zero-complete-groups','jacobi-four-zero-complete-groups','jacobi-five-zero-complete-groups'],
  'narayana-direct-irreducibility':['legendre-complete-groups','lobatto-complete-groups'],
  'classical-irreducibility-and-normalizations':['classics','round2-orthogonal'],
  'jacobi-edge-direct-resultants':['radau-endpoint-complete-groups'],
  'legendre-direct-resultants':['legendre-complete-groups'],
  'legendre-first-derivative-resultants':['lobatto-complete-groups'],
  'whole-polynomial-families':['arithmetic'],
  'factorial-all-residues':['cubic-step-exponential-zero','cubic-step-exponential-one','prime-index-factorial-trinomials'],
  'newman-symmetric-outer':['stern-all-power-groups']
};

export const wholeFamilyEditions=configuration.chapters.map(chapter=>({
  slug:chapter.slug,
  title:chapter.title,
  description:chapter.title+'. Complete statements, proof dependencies and exact exceptional cases.',
  folder:configuration.folder,
  manifest:chapter.slug+'.json',
  dateLabel:'11 December 2026',
  numberedSections:true,
  relatedChapters:connections[chapter.slug]??[]
}));

export function applyWholeFamilyNotices({pages,math}){
  const panel=math(`<section class="named-reader" id="whole-family-reports" aria-labelledby="whole-family-reports-title">
    <h2 id="whole-family-reports-title">Complete irreducibility and power substitutions</h2>
    <p>Two reports contain ${configuration.chapters.length} linked chapters. The first gives direct proofs and exact finite certificates for orthogonal families. The second treats necklace derivatives, factorial sections and Newman pentanomials.</p>
    <ul class="named-contribution-list">
      <li><a href="notes/orthogonal-complete-irreducibility.html">Jacobi and related families</a>: all-index proofs, generic Hahn and Pasternack power substitutions, and exact normalization and exception tables.</li>
      <li><a href="notes/whole-polynomial-families.html">Necklace, factorial and Newman families</a>: complete residual factorizations, every power substitution in the stated scopes, and generic level groups.</li>
      <li><a href="notes/orthogonal-certificate-guide.html">Finite certificates</a>: every omitted index is covered, using exact inequalities or checked modular factor-degree obstructions.</li>
      <li><a href="notes/whole-family-sources-verification.html">Proof inputs and attribution</a>: primary-source theorems, antecedent manuscripts, and the limits of each conclusion.</li>
    </ul>
    <p>Irreducibility and the Galois group have separate status columns. A result over a rational function field concerns an indeterminate parameter; numerical specializations require their own arguments.</p>
  </section>`);
  for(const name of ['proofs','contributions','review']){
    const file=`named-polynomials/${name}.html`;
    const before=pages[file]();
    const marker=/<nav class="named-section-nav"[^>]*>[\s\S]*?<\/nav>/g;
    if([...before.matchAll(marker)].length!==1)throw Error('Expected one report-panel location: '+name);
    const after=before.replace(marker,navigation=>navigation+panel);
    pages[file]=()=>after;
  }

  const notices=[
    ['guide','The <a href="orthogonal-complete-irreducibility.html">direct irreducibility report</a> supplies alternative complete proofs and all-power extensions. Earlier Galois-group theorems retain their original parameter ranges. The new proofs do not by themselves determine the groups after arbitrary power substitutions.'],
    ['new-review','The <a href="necklace-derivative-strong-irreducibility.html">necklace derivative proof</a> now establishes strong irreducibility in every squarefree core and every positive power. The <a href="jacobi-gegenbauer-complete-irreducibility.html">orthogonal report</a> proves the two higher half-integral Gegenbauer sequences, including the exceptional quadratic at parameter seven halves. These results supersede the corresponding earlier provisional irreducibility assessments.'],
    ['source-audit','The 11 December <a href="orthogonal-complete-irreducibility.html">orthogonal proofs</a> and <a href="whole-polynomial-families.html">necklace, factorial and Newman proofs</a> identify the exact current scopes and external inputs. Their full proof text and finite verification records are linked from the catalogue.']
  ];
  for(const [slug,note]of notices){
    const file=`named-polynomials/notes/${slug}.html`;
    const before=pages[file]();
    const marker=/<div class="container (?:narrow page-content|named-page named-prose named-note-page)">/;
    if(!marker.test(before))throw Error('Missing whole-family notice location: '+slug);
    const after=before.replace(marker,opening=>opening+'<aside class="named-latest-result"><p><strong>Direct proofs and extensions.</strong> '+math(note)+'</p></aside>');
    pages[file]=()=>after;
  }
}
