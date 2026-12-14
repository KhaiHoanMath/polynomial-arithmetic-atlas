#!/usr/bin/env python3
"""Exact small-degree private-place certificate, specialized to N=n."""
import json
from pathlib import Path
import sympy as s
Y,p,x,z,u=s.symbols("Y p x z u")

def Q(n):
    return s.expand(sum(s.factorial(n)/s.factorial(k)*(-p)**(n-k)
                        *s.prod(Y-i for i in range(k))
                        for k in range(n+1)))
P=63*u**4-486*u**3+1107*u**2-362*u-784
T=27*u**5-189*u**4+344*u**3+115*u**2-451*u-66
A=57577426641*u**4-15005091969*u**3-343145189726*u**2-602870375283*u-222354244739
B=-134347328829*u**3+130974258996*u**2+798410260431*u+1109639764144
constant=101089503441872
expected={
    2:[-4*z,2*z**2+1],
    3:[-s.Rational(9,4)*(8*z**4-38*z**2+25),
       -s.Rational(27,4)*z*(4*z**2-1)],
    4:[-s.Rational(64,3)*z*P.subs(u,z**2),32*T.subs(u,z**2)]
}
records=[]
for n in (2,3,4):
    q=Q(n)
    delta=s.discriminant(q,Y)
    norm=s.expand(q.subs({Y:z+s.Rational(n,2),p:x+s.Rational(1,2)}))
    dd=s.expand(delta.subs(p,x+s.Rational(1,2)))
    remainder=s.Poly(s.rem(dd,norm,x),x)
    actual=remainder.all_coeffs()
    for a,b in zip(actual,expected[n]):
        assert s.Poly(a-b,z).is_zero
    assert s.gcd(*[s.Poly(c,z) for c in actual[:2]]).degree()==0
    records.append({"n":n,"remainder_coefficients_descending":[str(s.factor(c)) for c in actual]})
assert s.expand(A*P+B*T)==constant

def asc(poly):
    return [int(c) for c in reversed(s.Poly(poly,u).all_coeffs())]
def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):
            out[i+j]+=ai*bj
    return out
ap=conv(asc(A),asc(P)); bt=conv(asc(B),asc(T))
assert [a+b for a,b in zip(ap,bt)]==[constant]+[0]*8
assert s.resultant(P,T,u)==32752999115166528
result={"status":"all exact private-place certificates passed",
        "remainder_certificates":records,
        "bezout":{"P_ascending":asc(P),"T_ascending":asc(T),
                  "A_ascending":asc(A),"B_ascending":asc(B),
                  "constant":constant,"plain_integer_convolution_verified":True},
        "resultant":32752999115166528}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"status":result["status"],"degrees":[2,3,4],
                  "bezout_constant":constant,"integer_convolution":True},indent=2))
