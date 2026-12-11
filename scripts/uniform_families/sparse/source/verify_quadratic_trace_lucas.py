"""Exact diagnostics for the full quadratic-trace Lucas family.

Standard library only. Uses integer-polynomial arithmetic from the
companion verify_periodic_stern.py in the same directory.
"""
from pathlib import Path
import json
import verify_periodic_stern as p

counts={}

def check(kind,condition,detail=None):
    assert condition,(kind,detail)
    counts[kind]=counts.get(kind,0)+1

def C(a,d):
    return p.clear_compose(p.psi(d),[1,0,a,0,1],[0,0,0,1])

def B(a,d):
    A=[1,a,1]
    return p.clear_compose(p.psi(d),p.add(p.power(A,2),[0,0,0,-2]),[0,0,0,1])

def D(d):
    return [v*(-1)**i for i,v in enumerate(B(-1,d))]

def prime_power_base(n):
    ps=p.prime_divisors(n)
    return ps[0] if len(ps)==1 else None

for d in range(3,161):
    expected=1
    if d==4:expected=0
    elif d%4==0:
        if d&(d-1)==0:expected=2
        elif d%8==4:
            prime=prime_power_base(d//4)
            if prime:expected=prime
    check('real_trace_norm',abs(p.psi(d)[0])==expected,d)
    if expected>1:
        check('nonunit_trace_sign_involution',all(v==0 for i,v in enumerate(p.psi(d)) if i%2),d)

exceptions={
 (-1,3):p.mul([1,1],[1,-1,0,1]),
 (-1,6):p.mul([-1,1],[-1,-1,0,1]),
 (1,4):p.mul([1,1,1],[1,-1,1]),
 (2,4):p.power([1,0,1],2),
}
for pair,rhs in exceptions.items():
    check('exceptional_quartic_norm',C(*pair)==rhs,pair)
check('exceptional_Lucas_block',B(-1,3)==p.mul([-1,1],[-1,1,-2,1]))
check('exceptional_alternating_block',D(3)==p.mul([1,1],[1,1,2,1]))

for a in range(-1,10):
    for k in range(1,31):
        rhs=p.product(B(a,d) for d in p.divisors(k) if d>=3)
        if k%2==0:rhs=p.mul(rhs,[1,a,1])
        check('full_Lucas_factorization',rhs==p.lucas(k,[1,a,1],[0,0,0,1]),(a,k))
    v0,v1=[2],[1,a,1]
    for k in range(1,31):
        rhs=p.product(B(a,d) for d in p.divisors(2*k) if d>=3 and k%d!=0)
        if k%2:rhs=p.mul(rhs,[1,a,1])
        check('companion_Lucas_factorization',rhs==v1,(a,k))
        v0,v1=v1,p.add(p.mul([1,a,1],v1),p.neg(p.shift(v0,3)))

for a in range(-1,6):
    for d in range(3,37):
        rhs=C(a,2*d) if d%2==0 else p.mul(C(a,d),C(a,2*d))
        check('trace_square_identity',p.compose(B(a,d),[0,0,1])==rhs,(a,d))
        if d%2:
            check('odd_trace_sign_exchange',[v*(-1)**i for i,v in enumerate(C(a,d))]==C(a,2*d),(a,d))

for k in range(1,41):
    q=(8**k-(-1)**k)//9
    rhs=p.product(D(d) for d in p.divisors(k) if d>=3)
    if k%2==0:rhs=p.mul(rhs,[1,1,1])
    check('alternating_octal_Stern_factorization',rhs==p.stern(q),k)

T=[1,2,3,4,1]
for b in [7,14,28,35,49,56]:
    M=p.word_matrix(6,b)
    check('period_six_word_trace',p.add(M[0][0],M[1][1])==T,b)
    check('period_six_word_determinant',p.add(p.mul(M[0][0],M[1][1]),p.neg(p.mul(M[0][1],M[1][0])))==[0]*6+[1],b)
    for k in range(1,17):
        n=b*(64**k-1)//63
        rhs=p.mul(p.stern(b),p.product(D(d) for d in p.divisors(2*k) if d>=3))
        check('period_six_Stern_factorization',rhs==p.stern(n),(b,k))

# The additional three-parameter cubic family has three explicit
# rational-trace exceptional cases, and one endpoint relative case.
for b in range(1,31):
    for t in [-2,-1,0,1,2]:
        c=b+t+1
        if 1<=c<=2*b:
            check('relative_cubic_exception',p.mul([1,1],[c,-t-1,1])==[c,b,-t,1],(b,c,t))
            check('relative_cubic_discriminant',(t+1)**2-4*c<0,(b,c,t))
    check('relative_cubic_endpoint',p.mul([2,1],[b,0,1])==[2*b,b,2,1],b)

out={'status':'PASS','checks_by_kind':counts,'total_checks':sum(counts.values()),
 'scope':'Exact formulas and divisors are checked; infinite irreducibility is proved by the written norm and degree arguments.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
