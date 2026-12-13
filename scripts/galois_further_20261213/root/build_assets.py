"""Reproduce the five branch-cover proof fragments and four scoped entries.

This only writes the explicitly named proof fragments and manifests; central
chapter lists, build scripts and deployment are deliberately separate.
"""
from pathlib import Path
import json,re,subprocess
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[2]
OUT=REPO/'content/named-updates/2026-12-13-galois-further-completions'
OUT.mkdir(parents=True,exist_ok=True)
notes={
 'parameter_branch_intervals.md':'parameter-branch-intersection',
 'wall_nonpositive_shifts.md':'wall-nonpositive-shift-covers',
 'q_charlier_nonpositive_shifts.md':'q-charlier-nonpositive-shift-covers',
 'charlier_positive_branch_covers.md':'charlier-positive-branch-covers',
 'laguerre_positive_branch_covers.md':'laguerre-positive-branch-covers',
}
rendered={}
for name,slug in notes.items():
 md=(ROOT/name).read_text().split('\n',1)[1]
 html=subprocess.run(['pandoc','--from=markdown+tex_math_single_backslash',
                      '--to=html5','--mathjax'],input=md,text=True,
                     capture_output=True,check=True).stdout
 html=re.sub(r'<span\s+class="math (?:inline|display)">(.*?)</span>',
             r'\1',html,flags=re.S)
 assert f'id="{slug}-theorem"' in html
 assert 'class="math ' not in html
 (OUT/(slug+'.html')).write_text(html)
 rendered[slug]=html

method_sources=[
 dict(label='Milne, Fields and Galois Theory, version 5.10 (2022)',url='https://www.jmilne.org/math/CourseNotes/FT.pdf',scope='Standard Galois intersection and compositum theory. The exact arithmetic transfer is proved in the note.'),
 dict(label='Stacks Project, Section 53.12, Tag 0C1B',url='https://stacks.math.columbia.edu/tag/0C1B',scope='Riemann–Hurwitz in characteristic zero; used to exclude nontrivial covers of the projective line branched at at most one point.')]
ks=dict(label='Koekoek–Swarttouw, The Askey-scheme (1998)',url='https://tudelft.roelofkoekoek.nl/documents/as98.pdf',scope='Sections 3.20, 3.23 and 3.24: Wall, q-Charlier and Al-Salam–Carlitz I definitions and recurrences. The new group conclusions are established by the supplied proof.')
method_link=dict(label='Atlas: Exact group preservation from disjoint branch loci',url='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/parameter-branch-intersection.html',scope='Complete geometric and arithmetic group, constant-field and irreducible-orbit preservation, proved for every stated branch-cover family.')
affine=dict(label='Atlas: Explicit Charlier and Laguerre affine actions',url='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/charlier-laguerre-affine-actions.html',scope='Sections 1, 7 and 8: the exact uncomposed groups, diagonal norm index, both exceptional quadratics, and their constants and arithmetic factors. Hypotheses and normalizations independently compared.')
conrad=dict(label='Conrad, Quadratic characters associated to quadratic fields',url='https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf',scope='Fundamental-discriminant conductor criterion and the restriction character on a quadratic constant field.')
review=('The full proof and quantified boundaries were independently audited. The branch argument uses the splitting field of the entire spectral-power polynomial, so it preserves radical relations, arithmetic constants and every factor orbit. Charlier and Laguerre formulas were independently checked against the baseline affine-action theorem, including both quadratic exceptions. The Wall verifier checks exact finite normalization identities; the uniform conclusion comes from the proof.')
def base(slug,title,definition,topic,before,outcome='Irreducible in stated scope'):
 return dict(id=slug,title=title,definition=definition,
  field=r'\(\mathbb C(t)\); \(\mathbb Q(t)\) for rational fixed data',
  topic=topic,insertBefore=before,irreducibilityStatus='Proved',
  galoisStatus='Proved',outcome=outcome,review=review,
  sections=[dict(id=slug+'-theorem',title='Complete statement and proof')])

wall=base('wall-nonpositive-shift-covers',
 'Wall polynomials: all nonpositive shifts and unrestricted-length parameter covers',
 r'\(H_{n,Q}(AX^d+B,R(t))\), where \(H_{n,Q}(Y,z)=\sum_{k=0}^n\frac{(Q^{-n};Q)_kQ^k}{(Q;Q)_k}Y^k(zQ^{k+1};Q)_{n-k}\), \(Q>1\), \(n,d\ge1\), \(B\le0\) real and \(A\ne0\). The nonconstant \(R\in\mathbb R(t)\) has every finite branch value in \(( -\infty,0]\). Also included is \(R(t)=Dt^r\) for arbitrary nonzero complex \(D\) and \(r\ge1\).',
 'Basic hypergeometric polynomials','little-q-laguerre-wall')
wall.update(
 irreducibility=r'Every member is geometrically irreducible of degree \(nd\), and therefore arithmetically irreducible for rational fixed data.',
 galois=r'The exact geometric group is \(C_d\wr S_n\). For rational data the exact arithmetic group is \(C_d^n\rtimes(S_n\times(\mathbb Z/d)^*)\), acting by \((i,j)\mapsto(\sigma(i),uj+v_i)\). Its constants are exactly \(\mathbb Q(\zeta_d)\); the orders are \(d^n n!\) and \(d^n n!\varphi(d)\).',
 note=r'Both the degree and spectral power are unrestricted. Parameter towers \(S_0=t\), \(S_j=-(-S_{j-1})^{m_j}-a_j\), with every \(m_j\ge1\), \(a_j\ge0\), have arbitrary length. Degree zero is a unit. No numerical-specialization claim is made.',
 attribution='Classical Wall and Al-Salam–Carlitz definitions and recurrence identities retain Koekoek–Swarttouw attribution. The supplied proof uses dual parameter interlacing, negative-definite Jacobi matrices, an isolated simple root valuation and branch intersection to complete every stated shift and cover. No historical-priority claim is made.',
 summary='Every nonpositive Wall shift at base Q>1 has the full wreath group under every spectral power and every stated parameter cover, with exact arithmetic constants.')

qchar=base('q-charlier-nonpositive-shift-covers',
 'q-Charlier polynomials: all nonpositive shifts and unrestricted-length parameter covers',
 r'\(\mathcal C_{n,q}(AX^d+B,R(t))\), where \(\mathcal C_{n,q}(Y,c)=\sum_{k=0}^n\frac{(q^{-n};q)_k(Y;q)_k}{(q;q)_k}(-q^{n+1})^k c^{n-k}\), \(0<q<1\), \(n,d\ge1\), real \(B\le0\), and \(A\ne0\). The nonconstant \(R\in\mathbb R(t)\) has every finite branch value in \([0,\infty)\). Also included is \(R(t)=Dt^r\) for every \(D\in\mathbb C^*\), \(r\ge1\).',
 'Basic hypergeometric polynomials','q-charlier')
qchar.update(
 irreducibility=wall['irreducibility'],galois=wall['galois'],
 note=r'The identity \(\mathcal C_{n,q}(Y,c)=q^{n(n+1)/2}H_{n,q^{-1}}(Y,-c)\) transfers the entire splitting field. Positive towers \(R_0=t\), \(R_j=R_{j-1}^{m_j}+a_j\), \(m_j\ge1,a_j\ge0\), have arbitrary length. The alternative q-Charlier family and arbitrary complex bases remain separate.',
 attribution='The classical q-Charlier normalization is due to its standard Askey-scheme sources. The exact finite-sum transformation and the complete Wall shift/branch theorem prove the stated extension. No historical-priority claim is made.',
 summary='All nonpositive shifts for 0<q<1, all spectral powers and every stated positive-branch parameter cover have exact geometric and arithmetic wreath groups.')

charlier=base('charlier-positive-branch-covers',
 'Charlier polynomials under positive-branch parameter covers of arbitrary length',
 r'\(C_n(AX^d+B;R(t))\), where \(C_n(Y;s)=\sum_{j=0}^n\binom njY^{\underline j}(-s)^{n-j}\), \(n,d\ge1\), \(A\ne0\), real \(B\le0\), and nonconstant \(R\in\mathbb R(t)\). Every finite branch value of \(R\) is strictly positive if \(B=0\), and nonnegative if \(B<0\).',
 'Orthogonal polynomials','charlier-coordinate-powers','Factored as specified')
charlier.update(
 irreducibility=r'Every member is geometrically irreducible except \(B=0,n=2,d=2e\), where the complete geometric factors are \(AX^{2e}\pm\sqrt A X^e-R(t)\), each irreducible of degree \(d\). For rational data they remain separate exactly when \(A\) is a rational square; otherwise their product is irreducible over \(\mathbb Q(t)\).',
 galois=r'For \(B<0\) or \(n=1\), and for \(B=0,n=2,d\) odd, the group is \(C_d\wr S_n\). At \(B=0,n\ge3\), it is the exact subgroup \(\sum_i v_i=0\pmod{\gcd(n,d)}\). The arithmetic action adds all common cyclotomic multipliers, with constants \(F_d=\mathbb Q(\zeta_d)\). In the even quadratic exception the joint geometric order is \(2e^2\), the constants are \(K=F_d(\sqrt A)\), and every arithmetic permutation obeys \((-1)^{v_i}=\operatorname{sgn}(\sigma)\tau(\sqrt A)/\sqrt A\) for both coordinates; its order is \(2e^2[K:\mathbb Q]\). The quadratic degree and character are fully evaluated by the fundamental-discriminant conductor test.',
 note=r'The branch condition is imposed on the full spectral-power splitting field. At the origin it excludes branch value zero; thus no degree-one or extra parameter-power factor is omitted. Positive towers of arbitrary length and exponents are included, with strictly positive shifts in the tower when \(B=0\). Degree zero is a unit.',
 attribution='The complete affine-power seed actions retain their prior Atlas attribution, and the positive Poisson measure is classical. The supplied disjoint-branch proof extends the exact geometric/arithmetic action, constants and factor orbits to every stated parameter map. No historical-priority claim is made.',
 summary='Complete Charlier factorization and exact geometric/arithmetic groups under every stated positive-branch cover, with all nonpositive shifts and all spectral powers.')

laguerre=base('laguerre-positive-branch-covers',
 'Laguerre polynomials under positive-branch parameter covers of arbitrary length',
 r'\(\mathcal L_n(AX^d+B;R(t))\), where \(\mathcal L_n(Y;s)=(-1)^nn!L_n^{(s)}(Y)\), \(n,d\ge1\), \(A\ne0\), real \(B\le0\), and nonconstant \(R\in\mathbb R(t)\) has all finite branch values in \([0,\infty)\).',
 'Orthogonal polynomials','laguerre-affine-coordinate-powers','Factored as specified')
laguerre.update(
 irreducibility=r'Every member is geometrically irreducible except \(n=2,B=-1/4,d=2e\), where the complete geometric factors are \(AX^{2e}\pm\sqrt A X^e-R(t)-7/4\), each irreducible of degree \(d\). For rational data the two factors remain separate exactly when \(A\) is a rational square; otherwise their product is irreducible over \(\mathbb Q(t)\).',
 galois=r'Outside the displayed even quadratic exception, the exact geometric group is \(C_d\wr S_n\), the exact arithmetic group is \(C_d^n\rtimes(S_n\times(\mathbb Z/d)^*)\), and its constants are \(F_d=\mathbb Q(\zeta_d)\). In the exception the joint geometric order is \(2e^2\), the constants are \(K=F_d(\sqrt A)\), and all arithmetic actions satisfy \((-1)^{v_i}=\operatorname{sgn}(\sigma)\tau(\sqrt A)/\sqrt A\) for both coordinates, with order \(2e^2[K:\mathbb Q]\). The theorem explicitly evaluates \([K:\mathbb Q]\) and its quadratic character.',
 note=r'Every positive tower \(R_0=t\), \(R_j=R_{j-1}^{m_j}+a_j\), with \(m_j\ge1,a_j\ge0\), is included, with unrestricted length and exponents. The numerical shape is not specialized; the parameter remains transcendental. Degree zero is a unit.',
 attribution='Laguerre orthogonality and the previously proved complete affine spectral-power action retain their original attribution. The supplied branch-intersection and arithmetic-transfer argument proves exact preservation for the entire stated parameter-cover family. No historical-priority claim is made.',
 summary='All nonpositive Laguerre shifts and spectral powers admit a complete factorization and exact group classification under every stated nonnegative-branch parameter cover.')

manifests={
 'parameter-branch-intersection':dict(proofFiles=['parameter-branch-intersection.html'],entries=[],summary='A shared proof that a branch-set intersection of size at most one preserves the full geometric and arithmetic root action, constants and factor orbits.',sources=method_sources),
 'wall-nonpositive-shift-covers':dict(proofFiles=['wall-nonpositive-shift-covers.html'],entries=[wall],summary=wall['summary'],sources=[ks,method_link]+method_sources),
 'q-charlier-nonpositive-shift-covers':dict(proofFiles=['q-charlier-nonpositive-shift-covers.html'],entries=[qchar],summary=qchar['summary'],sources=[ks,dict(label='Atlas: Wall nonpositive-shift theorem',url='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/wall-nonpositive-shift-covers.html',scope='Complete shifted Wall groups, transferred by the displayed polynomial identity.'),method_link]),
 'charlier-positive-branch-covers':dict(proofFiles=['charlier-positive-branch-covers.html'],entries=[charlier],summary=charlier['summary'],sources=[dict(label='NIST DLMF, Sections 18.19–18.20',url='https://dlmf.nist.gov/18.19',scope='Classical Charlier normalization and positive Poisson orthogonality.'),affine,conrad,method_link]),
 'laguerre-positive-branch-covers':dict(proofFiles=['laguerre-positive-branch-covers.html'],entries=[laguerre],summary=laguerre['summary'],sources=[dict(label='NIST DLMF, Section 18.3',url='https://dlmf.nist.gov/18.3',scope='Laguerre orthogonality for parameter greater than minus one.'),affine,conrad,method_link]),
}
parent_updates = {'wall-nonpositive-shift-covers': {'id': 'wall-positive-base-polynomial-compositions', 'title': 'Wall polynomials at every positive base other than one', 'galoisStatus': 'Partial', 'galois': 'Within this broader polynomial-composition family, the complete subfamily \\(Q>1\\), \\(G(X)=AX^d+B\\), real \\(B\\le0\\), and every native parameter power has geometric group \\(C_d\\wr S_n\\). For rational fixed data its arithmetic action is the full semilinear wreath action with constants \\(\\mathbb Q(\\zeta_d)\\). The linked theorem also treats rational parameter covers with nonpositive finite branch values. Arbitrary polynomial arguments in the encompassing record are not fully classified.', 'sections': [{'id': 'wall-nonpositive-shift-covers-theorem', 'title': 'Exact nonpositive-shift and parameter-cover scope'}], 'summary': 'The complete nonpositive affine-power subfamily is determined; the encompassing arbitrary-polynomial composition family remains partial.', 'attribution': 'The existing family definition, irreducibility statement and original attribution are retained. The linked proof determines the explicitly stated proper subfamily; no historical-priority claim is made.', 'review': 'The complete proper-subscope proof was independently audited. The encompassing family retains partial Galois status, and its original definition and irreducibility conclusion are unchanged.', 'replaceReferences': False}, 'q-charlier-nonpositive-shift-covers': {'id': 'q-charlier-fixed-base-coordinate-powers', 'title': 'q-Charlier at fixed base under coordinate powers', 'galoisStatus': 'Partial', 'galois': 'The subfamily \\(0<q<1\\), spectral argument \\(AX^d+B\\) with real \\(B\\le0\\), and every native parameter power has exact geometric group \\(C_d\\wr S_n\\), full semilinear arithmetic action for rational fixed data, and constants \\(\\mathbb Q(\\zeta_d)\\). The linked proof also includes rational parameter covers with nonnegative finite branch values. The remaining bases and shifts in this broader record are not completely determined.', 'sections': [{'id': 'q-charlier-nonpositive-shift-covers-theorem', 'title': 'Exact nonpositive-shift and parameter-cover scope'}], 'summary': 'A complete positive-base nonpositive-shift subfamily is determined; the broader fixed-base coordinate-power family remains partial.', 'attribution': 'The existing family definition, irreducibility statement and original attribution are retained. The linked proof determines the explicitly stated proper subfamily; no historical-priority claim is made.', 'review': 'The complete proper-subscope proof was independently audited. The encompassing family retains partial Galois status, and its original definition and irreducibility conclusion are unchanged.', 'replaceReferences': False}}
for slug, row in parent_updates.items():
 manifests[slug]["entries"].append(row)

for slug,data in manifests.items():
 for entry in data['entries']:
  for section in entry['sections']:assert f'id="{section["id"]}"' in rendered[slug]
 (OUT/(slug+'.json')).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'proof_fragments':list(manifests),'new_entries':4,'shared_method_entries':0},indent=2))
