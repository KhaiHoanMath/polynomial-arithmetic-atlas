"""Independent modular test of the full abelian squareclass basis."""
import json
import sys
from flint import nmod_poly
from verify_ramanujan import trace_polynomial, primes, quotient_cert, roles, data_rank


def basis_row(span, r):
    for pivot in sorted(span,reverse=True):
        if r & (1<<pivot):
            r ^= span[pivot]
    if r:
        span[r.bit_length()-1] = r


def check(r):
    k=r['k']
    h,multiplicities=trace_polynomial(k)
    m=len(h)-1
    assert multiplicities == [int(k%2==0),int(k%3==0)]
    assert r['m']==m and quotient_cert(m,r)
    ignored={'k','m','cyclotomic_multiplicities','extra_quadratics','constraints'}
    verified={q:roles(h,q) for q in {q for key,q in r.items() if key not in ignored}}
    for key,q in r.items():
        if key not in ignored:
            assert q in primes(q) and key in verified[q]
    assert (m==1 or data_rank(r,'difference_')==2) and data_rank(r,'total_')==2
    extra=[t for t,d in [(-1,2),(-3,3)] if k%d==0]
    assert extra==r['extra_quadratics']
    generators=2+(m>1)+len(extra)
    span={}
    for q in primes(4000)[1:]:
        f=nmod_poly(h,q)
        if f.degree()!=m:
            continue
        sign=(-1)**m*h[-1]
        values=[sign*int(f(-2)), sign*int(f(2))]
        if m>1:values.append(int(f.discriminant()))
        values.extend(extra)
        if any(a%q==0 for a in values):
            continue
        vec=sum((pow(a%q,(q-1)//2,q)==q-1)<<i for i,a in enumerate(values))
        basis_row(span,vec)
        if len(span)==generators:
            return
    raise ArithmeticError(k)


with open(sys.argv[1]) as f:
    data=json.load(f)
assert list(range(1,401))==[r['k'] for r in data]
for r in data:check(r)
print('Independently replayed all 400 symmetric quotients, full local-sign kernels, and enlarged quadratic class bases, entirely modulo finite primes.')
