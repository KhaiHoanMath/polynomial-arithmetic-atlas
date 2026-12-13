"""Render the reviewed cubic Stern theorem and its exact scoped catalogue row."""
from pathlib import Path
import json,re,subprocess
ROOT=Path(__file__).resolve().parent
md=(ROOT/'stern_cubic_all_powers.md').read_text()
body=md.split('\n',1)[1]
html=subprocess.run(['pandoc','--from=markdown+tex_math_single_backslash',
                     '--to=html5','--mathjax'],input=body,text=True,
                    capture_output=True,check=True).stdout
html=re.sub(r'<span\s+class="math (?:inline|display)">(.*?)</span>',
            r'\1',html,flags=re.S)
assert 'class="math ' not in html
assert not re.search(r'(?<![\\A-Za-z])(?:qquad|quad)(?=[ ,;])',html)
checks=json.loads((ROOT/'stern_cubic_checks.json').read_text())
assert checks['status']=='passed'
entry=dict(
 id='quadratic-seed-stern-cubics-all-powers',
 title='Every cubic quadratic-seed Stern residual under every input power',
 definition=r'\(Q_{p,c}(X^u)=pX^{3u}+(2p-c)X^{2u}+(p+2-c)X^u+1\), where \(p\ge3\) is prime, \(1\le c\le p-2\), and \(u\ge1\). This is the entire cubic-seed slice \(m=2\) of the quadratic-seed Stern family.',
 field=r'\(\mathbb Q\)',topic='Sparse and recursive polynomials',
 insertBefore='quadratic-seed-stern-strong-residuals',
 irreducibilityStatus='Proved',galoisStatus='Proved',
 outcome='Irreducible in stated scope',
 irreducibility=r'Every member is irreducible of degree \(3u\). The prime-leading unit-circle proof handles the seed, and the prime norm proves irreducibility after every input power.',
 galois=(r'The seed is \(C_3\) exactly when its explicit discriminant \(\Delta\) is a square, and \(S_3\) otherwise. The theorem gives the full semilinear group \((e,\sigma,h)\) for every input power and every cyclotomic companion \(u\mid M\), with all quadratic and cubic conductor characters evaluated. The only extra radical exception is \(p=t^2+1\) prime and \(c=(t-1)^2\), for even \(t\ge2\); for even input powers its three rotation coordinates must have common parity. The exact order is \(|G|\varphi(M)u^3/(c_0\kappa\delta)\), where \(c_0\) is the explicitly evaluated cyclotomic intersection degree, \(\kappa\in\{1,2\}\) is the displayed norm-character index, and \(\delta=4\) exactly in the exceptional even-power case. No root-relation rank or field conductor remains unspecified.'),
 note=(r'This completes every allowed prime and coefficient in the cubic slice, including all cyclic seeds and the exceptional \(S_3\) radicals. At input power two the three possible group orders are respectively \(24\), \(48\), and \(12\). The encompassing higher-degree quadratic-seed family remains partial; no generic-specialization inference is used.'),
 attribution=('The existing Atlas quadratic-seed irreducibility theorem and odd-prime norm Kummer method retain their attribution. The proof supplies an exhaustive cubic square-class calculation, its Smith-matrix radical quotient, and a completely explicit cyclic cubic conductor/character computation using classical Cardano, Eisenstein Kummer theory, Frobenius and Kronecker–Weber. No historical-priority claim is made.'),
 review=('The complete proof was independently audited, including the local bad-prime calculation, exhaustive square-class exception, cyclotomic descent, higher-power saturation, retained Eisenstein unit and oriented Frobenius character. Exact bounded diagnostics check 5,724 seeds, all 26 cyclic cases in that range, 708 character-period comparisons, 510 Frobenius factorization comparisons, 24 Smith images and seven actual sextic Galois groups; uniformity comes from the proof.'),
 sections=[dict(id='stern-cubic-all-powers-theorem',title='Complete three-case arithmetic theorem'),
           dict(id='stern-cubic-square-exception',title='The exhaustive radical exception'),
           dict(id='stern-cubic-kummer-action',title='All-power Kummer descent and exact action'),
           dict(id='stern-cubic-cyclic-conductor',title='Explicit cyclic conductor and cubic character')],
 summary='Every cubic seed in the quadratic-seed Stern family has a completely determined arithmetic Galois group under every positive input power, including all cyclic and exceptional radical cases.'
)
parent=dict(
 id='quadratic-seed-stern-strong-residuals',
 title='Quadratic-seed Stern residuals under every power',
 galoisStatus='Partial',
 galois=(r'The entire cubic slice \(m=2\) is now completely determined for every prime \(p\ge3\), every \(1\le c\le p-2\), and every input power. The linked proof gives every \(S_3\) and \(C_3\) seed, the unique extra square-class curve, all cyclotomic intersections, and the exact full root action. The higher-degree slices in this encompassing family remain outside that complete Galois classification.'),
 attribution='The existing full-family irreducibility theorem and original attribution are retained. The added cubic classification is proved in the linked note using the explicit local, Kummer and conductor arguments; no historical-priority claim is made.',
 review=entry['review'],
 sections=[dict(id='stern-cubic-all-powers-theorem',title='Complete cubic slice under every input power')],
 summary='The complete all-power cubic Galois classification is added; the encompassing higher-degree family remains partial.',
 replaceReferences=False)
sources=[
 dict(label='Milne, Class Field Theory, version 4.03 (2020)',url='https://www.jmilne.org/math/CourseNotes/CFT.pdf',scope='Theorem I.4.16 (Kronecker–Weber), Chapter V.1 (arithmetic Frobenius and residue-degree tower rule), and Appendix VII.A (Kummer duality). Primary author source inspected.'),
 dict(label='Silvester, Spearman and Williams, Cyclic Cubic Fields of Given Conductor and Given Index (2006)',url='https://people.math.carleton.ca/~williams/papers/pdf/292.pdf',scope='Introduction: exact cyclic cubic conductor shape and discriminant equal to conductor squared. The present local normalization and character calculation are proved explicitly.'),
 dict(label='Conrad, Quadratic characters associated to quadratic fields',url='https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf',scope='Fundamental-discriminant conductor criterion and quadratic restriction characters.'),
 dict(label='Ulas and Ulas, On certain arithmetic properties of Stern polynomials',url='https://arxiv.org/abs/1102.5109',scope='Background ordinary Stern recurrence; not a source for the new extended-family group theorem.'),
 dict(label='Atlas: Quadratic-seed Stern residuals',url='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/quadratic-seed-stern-residuals.html',scope='Existing full-family strong irreducibility theorem. The present theorem completes precisely its cubic slice.'),
]
manifest=dict(proofFiles=['stern-cubic-all-powers.html'],summary=entry['summary'],entries=[entry,parent],sources=sources)
for record in manifest['entries']:
 for section in record['sections']:assert f'id="{section["id"]}"' in html
(ROOT/'stern-cubic-all-powers.html').write_text(html)
(ROOT/'stern-cubic-all-powers.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'html':'stern-cubic-all-powers.html','manifest':'stern-cubic-all-powers.json','checks':checks['counts']},indent=2))
