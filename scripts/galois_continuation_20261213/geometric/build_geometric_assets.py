"""Prepare Atlas fragments and draft records without editing the shared site."""
from pathlib import Path
from html.parser import HTMLParser
import json
import subprocess
import re

HERE=Path(__file__).resolve().parent
NOTES={
    'laguerre_all_cyclic_rational_covers':'laguerre-all-cyclic-rational-parameter-covers',
    'big_q_hermite_quadratic_seed_powers':'continuous-big-q-hermite-quadratic-seed-powers',
    'big_q_hermite_minus_one_all_degrees':'continuous-big-q-hermite-minus-one-all-degrees',
    'laguerre_chebyshev_parameter_covers':'laguerre-chebyshev-parameter-covers',
}
SOURCES={
 'quadratic':dict(label='Conrad, Quadratic characters associated to quadratic fields',url='https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf',scope='Lemma 1.1 and Theorems 3.3–3.4: exact quadratic conductors and cyclotomic actions, directly inspected.'),
 'laguerre':dict(label='Hajir, On the Galois group of generalized Laguerre polynomials, JTNB 17 (2005)',url='https://ftp5.gwdg.de/pub/EMIS/journals/JTNB/2005-2/article6.pdf',scope='Equation (1.1), printed page 518, supplies Schur’s monic discriminant formula; the original Schur paper was not inspected.'),
 'q':dict(label='Koekoek and Swarttouw, The Askey-scheme and its q-analogue',url='https://tudelft.roelofkoekoek.nl/documents/as98.pdf',scope='Equation (3.18.4), printed page 104, supplies the continuous big q-Hermite recurrence. The monic variable here is Y=2x.'),
 'binomial':dict(label='Koley and Reddy, Irreducibility of x^n−a, arXiv:2006.03787v1',url='https://arxiv.org/pdf/2006.03787v1',scope='Theorem 1 states the classical Vahlen–Capelli rational binomial criterion; attribution is retained.'),
}

DATA=[
 dict(source='laguerre_all_cyclic_rational_covers',
 title='Generalized Laguerre under every cyclic rational parameter cover',
 definition=r'\(\mathcal L_n(X^d;R(t))\), where \(\mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)\), \(n\ge2,d\ge1\), and \(R\in\mathbb Q(t)\) is nonconstant with cyclic geometric covering extension. All nonzero rational multipliers and both rational and nonrational branch pairs are included.',
 irreducibility=r'Arithmetic irreducibility fails exactly for \(n=2\), branch pair \(\{-2,\infty\}\), even cover degree and rational-square multiplier \(\eta\). The two displayed degree-\(d\) factors are irreducible. Every other case is irreducible over \(\mathbb Q(t)\); the geometric two-block exception is stated separately.',
 galois=r'The complete seven-row geometric exception table has exact arithmetic constants and permutation actions for every rational multiplier. Every \(n\ge6\) has full \(C_d\wr S_n\) and its full semilinear arithmetic group. Nonrational branch pairs give the full groups in every \(n\ge2\). Quadratic constants are \(\mathbb Q(\zeta_d,\sqrt{D\eta})\), with explicit conductor action; quartic exceptions have a complete rational-radical rule. Regular \(A_4\), regular \(A_5\), and all rational twists of the quaternionic octic are explicit.',
 note=r'The degree-one boundary is completely factored in the proof. For \(n\ge6\), a further corollary permits every rational parameter map with genus-zero geometric Galois closure. This extends the earlier multiplier-one theorem.',
 outcome='Factorization criterion',topic='Orthogonal and hypergeometric polynomials',
 insertBefore='laguerre-normalized-cyclic-parameter-covers',sources=['laguerre','quadratic','binomial'],
 sections=[('complete-geometric-classification','Complete geometric table'),('completely-evaluated-arithmetic-groups','Exact arithmetic actions'),('a-stronger-full-group-theorem-for-every-degree-at-least-six','Rational Galois closures'),('explicit-regular-alternating-and-quaternionic-examples','Alternating groups and quaternionic octics')]),
 dict(source='big_q_hermite_quadratic_seed_powers',
 title='Continuous big q-Hermite quadratic seed at every nonzero rational base',
 definition=r'\(P_2(B+X^d;t^b,q)\), where \(P_2(Y;a,q)=(Y-a)(Y-qa)-(1-q)\), \(q\in\mathbb Q\setminus\{0,1\}\), \(B\in\mathbb Q\), and \(d,b\ge1\).',
 irreducibility=r'Every polynomial in this scope is geometrically irreducible of degree \(2d\).',
 galois=r'Usually the geometric group is \(C_d\wr S_2\), with constants \(\mathbb Q(\zeta_d)\) and full semilinear arithmetic action. Exactly two mechanisms alter it: \(q=-1,B=0\) gives \(X^{2d}-t^{2b}-2\), with geometric \(C_{2d}\) and constants \(\mathbb Q(\zeta_{2d})\); on \(B^2=4q/(q-1)\), even \(d\) gives the rotation-parity kernel, constants \(\mathbb Q(\zeta_d,\sqrt q)\), and an explicit quadratic-character action. The power \(b\) creates no additional exception.',
 note=r'This evaluates every rational base and shift at seed degree two inside the predecessor’s finite-exception and branch-generator procedure. The zero base and repeated-square base \(q=1\) are separate.',
 outcome='Irreducible in stated scope',topic='Basic hypergeometric polynomials',
 insertBefore='continuous-big-q-hermite-fixed-complex-base-polynomial-compositions',sources=['q','quadratic'],
 sections=[('exact-normalization-and-complete-statement','Complete classification'),('private-simple-zeros-in-every-generic-case','Kummer independence'),('every-relation-on-the-square-norm-curve','Exact exceptional relation module')]),
 dict(source='big_q_hermite_minus_one_all_degrees',
 title='Continuous big q-Hermite at base −1: every degree and the joint residual action',
 definition=r'\(P_n(B+X^d;t^b,-1)\), with the monic continuous big q-Hermite recurrence, \(n,d,b\ge1\), and \(B\in\mathbb Q\). Put \(A_B=(B+X^d)^2-t^{2b}-2\) and \(C_B=X^d+B-t^b\).',
 irreducibility=r'\(P_{2m}=A_B^m\) and \(P_{2m+1}=A_B^mC_B\). The block \(A_B\) is always geometrically irreducible. For \(B\ne0\), so is \(C_B\); at \(B=0\), its complete cyclotomic-binomial factorization is explicit.',
 galois=r'For odd \(n\ge3\), the exact geometric joint group is \((C_d\wr S_2)\times C_d\) for \(B\ne0\), and \(C_{2d}\times C_{d/\gcd(d,b)}\) for \(B=0\). Constants are respectively \(\mathbb Q(\zeta_d)\) and \(\mathbb Q(\zeta_{2d})\). Arithmetic actions use one common cyclotomic multiplier and the displayed complete rotation conditions. Even indices and index one are fully included.',
 note='The periodic factorization and its complete-period block were known. The new private-ramification argument evaluates the joint field with the residual and its exact arithmetic coupling in every degree.',
 outcome='Factored as specified',topic='Basic hypergeometric polynomials',
 insertBefore='continuous-big-q-hermite-complete-period-powers',sources=['q'],
 sections=[('factorization-in-every-seed-degree','Factors and multiplicities'),('exact-joint-groups-for-odd-seed-degree','Exact joint groups'),('proof-of-the-joint-field-assertions','Private ramification')]),
 dict(source='laguerre_chebyshev_parameter_covers',
 title='Generalized Laguerre under every Chebyshev parameter cover',
 definition=r'\(\mathcal L_n(X^d;T_b(t))\), where \(\mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)\), \(T_b(\cos\theta)=\cos(b\theta)\), and \(n,d,b\ge1\).',
 irreducibility=r'Always irreducible over \(\mathbb Q(t)\). Geometrically irreducible except for \(n=1\) and even \(d,b\); that case has the two irreducible factors \(X^{d/2}\pm\sqrt2\,T_{b/2}(t)\).',
 galois=r'Every \(n\ge3\) has full geometric \(C_d\wr S_n\), full semilinear arithmetic action, and constants \(\mathbb Q(\zeta_d)\). At \(n=2\), only even \(d,b\) give a drop, to the kernel of rotation parity times sign. At \(n=1\), only even \(d,b\) reduce the geometric group to \(C_{d/2}\). Both exceptional rows have constants \(\mathbb Q(\zeta_d,\sqrt2)\) and exact actions controlled by the conductor-eight character.',
 note=r'The proof uses the common branch set \(\{-1,\infty\}\) of the Laguerre seed and a dihedral normal closure. Rational source-coordinate changes preserve the theorem; arbitrary target changes require another branch comparison.',
 outcome='Irreducible in stated scope',topic='Orthogonal and hypergeometric polynomials',
 insertBefore='laguerre-normalized-cyclic-parameter-covers',sources=['laguerre','quadratic'],
 sections=[('exact-statement','All indices'),('the-rational-normal-closure-and-its-branch-intersection','Two-point intersection'),('index-one-and-arithmetic-irreducibility','Arithmetic transitivity')]),
]

def build():
    for source,slug in NOTES.items():
        md=(HERE/(source+'.md')).read_text().split('\n',1)[1].lstrip()
        for other,target in NOTES.items():
            md=md.replace('`'+other+'.md`','['+other.replace('_',' ')+']('+target+'.html)')
        html=subprocess.run(['pandoc','--from=markdown+tex_math_single_backslash',
            '--to=html5','--mathjax'],input=md,text=True,capture_output=True,check=True).stdout
        html=re.sub(r'<span\s+class="math (?:inline|display)">([\s\S]*?)</span>',r'\1',html)
        (HERE/(slug+'.html')).write_text(html)
    for item in DATA:
        entry=item.copy()
        source=entry.pop('source'); refs=entry.pop('sources'); slug=NOTES[source]
        entry['sections']=[dict(id=i,title=t) for i,t in entry['sections']]
        entry.update(id=slug,catalogueTitle=entry['title'],catalogueDefinition=entry['definition'],
            field=r'\(\mathbb C(t)\) and \(\mathbb Q(t)\), with \(t\) transcendental.',
            irreducibilityStatus='Proved',galoisStatus='Proved',summary=entry['galois'],
            archiveEarlierLinks=False,
            attribution='Atlas proof with explicit classical inputs. No historical-priority claim is made.',
            review='Independent proof audit passed. Exact diagnostic checks corroborate identities and stated examples; every unbounded conclusion is proved in the note.')
        payload=dict(proofFiles=[slug+'.html'],summary=entry['galois'],entries=[entry],sources=[SOURCES[k] for k in refs])
        (HERE/(slug+'.json')).write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
        class IdParser(HTMLParser):
            def __init__(self):
                super().__init__();self.ids=set()
            def handle_starttag(self,tag,attrs):
                attributes=dict(attrs)
                if 'id' in attributes:self.ids.add(attributes['id'])
        parser=IdParser();parser.feed((HERE/(slug+'.html')).read_text())
        assert all(section['id'] in parser.ids for section in entry['sections'])
    print(json.dumps(dict(proofs=list(NOTES.values()),records=len(DATA)),indent=2))

if __name__=='__main__':
    build()
