"""Build only the independently reviewed perfect-cover supplement."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import subprocess

p=Path(__file__).resolve().parent
slug='perfect-parameter-cover-groups'
md=(p/'perfect_parameter_covers.md').read_text().split('\n',1)[1].lstrip()
html=subprocess.run(['pandoc','--from=markdown+tex_math_single_backslash',
    '--to=html5','--mathjax'],input=md,text=True,capture_output=True,check=True).stdout
html=re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>',r'\1',html)
(p/(slug+'.html')).write_text(html)

parameter=r'Put \(R_8(t)=(t^2+13t+49)(t^2+5t+1)^3/(1728t)\), and let \(R=A\circ R_8\circ B\), with arbitrary \(A,B\in\operatorname{PGL}_2(\mathbb Q)\).'
common=dict(field=r'\(\mathbb C(t)\) and \(\mathbb Q(t)\), with \(t\) transcendental.',
    irreducibilityStatus='Proved',galoisStatus='Proved',outcome='Irreducible in stated scope',
    archiveEarlierLinks=False,
    attribution='The modular map is classical. The proof combines the established seed groups with an elementary perfect-quotient intersection lemma; no historical-priority claim is made.',
    review='Independent proof audit passed. Both modular identities, all discriminants and the resultant were checked exactly; the primary map formulas were independently inspected.',
    note='The normal closure of this explicit rational parameter map has positive genus. Its perfect geometric monodromy preserves the complete seed group and constants. This does not classify every positive-genus parameter map.',
    sections=[dict(id='a-disjointness-criterion-without-a-genus-restriction',title='Perfect-quotient disjointness'),
              dict(id='an-explicit-degree-eight-parameter-map',title='Explicit modular cover'),
              dict(id='complete-laguerre-and-eulerian-consequences',title='Complete polynomial groups')])

entries=[]
e=common.copy()
e.update(id='laguerre-modular-degree-eight-parameter-groups',
    title='Generalized Laguerre under the perfect modular parameter cover',
    definition=parameter+r' Take \(\mathcal L_n(X^d;R(t))\), where \(\mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)\), with every \(n,d\ge1\).',
    irreducibility=r'Every member is geometrically and arithmetically irreducible of degree \(nd\), including \(n=1\).',
    galois=r'The exact geometric group is \(C_d\wr S_n\), of order \(n!d^n\). The arithmetic group is \(C_d^n\rtimes(S_n\times(\mathbb Z/d)^*)\), of order \(n!d^n\varphi(d)\), acting by \((i,j)\mapsto(\sigma(i),uj+v_i)\) with every parameter allowed. Constants are exactly \(\mathbb Q(\zeta_d)\). There are no low-index exceptions.',
    topic='Orthogonal and hypergeometric polynomials',insertBefore='laguerre-all-cyclic-rational-parameter-covers')
entries.append(e)
e=common.copy()
e.update(id='higher-eulerian-modular-degree-eight-parameter-groups',
    title='Higher-order Eulerian polynomials under the perfect modular parameter cover',
    definition=parameter+r' Define \(C_1=1\), \(C_{n+1}=(1+rnY)C_n+Y(1-Y)\partial_YC_n\). Take \(C_n(X^d;R(t))\) with every \(n\ge2,d\ge1\).',
    irreducibility=r'Every member is geometrically and arithmetically irreducible of degree \(d(n-1)\), including indices two and three.',
    galois=r'Put \(N=n-1\). The exact geometric group is \(C_d\wr S_N\), of order \(N!d^N\). The arithmetic group is \(C_d^N\rtimes(S_N\times(\mathbb Z/d)^*)\), of order \(N!d^N\varphi(d)\), with every rotation, spectral permutation and common cyclotomic multiplier allowed. Constants are exactly \(\mathbb Q(\zeta_d)\).',
    topic='Combinatorial polynomials',insertBefore='higher-eulerian-genus-zero-order-groups')
entries.append(e)
for e in entries:
    e.update(catalogueTitle=e['title'],catalogueDefinition=e['definition'],summary=e['galois'])
data=dict(proofFiles=[slug+'.html'],
    summary='A perfect-quotient intersection criterion preserves the full geometric and arithmetic seed groups under an explicit modular cover of positive-genus normal closure, in every Laguerre and every nonconstant Eulerian index.',
    entries=entries,sources=[
      dict(label='Kilford–McMurdy, Slopes of the U7 operator, LMS J. Comput. Math. 15 (2012), 113–139',
        url='https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A534E976EDF8ACAD16258D0165E0B355/S1461157012000095a.pdf/slopes_of_the_u7_operator_acting_on_a_space_of_overconvergent_modular_forms.pdf',
        scope='Equations (3) and (4), printed page 115, give the classical level-seven map and its square identity; both were directly inspected.'),
      dict(label='Morain, Computing the cardinality of CM elliptic curves using torsion points, JTNB 19 (2007)',
        url='https://www.numdam.org/item/JTNB_2007__19_3_663_0.pdf',
        scope='Table 1, printed page 666, independently records the unscaled degree-eight modular map.')])
(p/(slug+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

class H(HTMLParser):
    def __init__(self):super().__init__();self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
h=H();h.feed(html)
assert all(s['id'] in h.ids for e in entries for s in e['sections'])
print(json.dumps(dict(status='passed',html=slug+'.html',catalogue=slug+'.json',scoped_entries=len(entries))))
