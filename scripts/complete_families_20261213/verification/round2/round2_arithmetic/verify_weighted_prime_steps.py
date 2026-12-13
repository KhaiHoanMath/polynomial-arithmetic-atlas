"""Exact algebra checks; uniform proofs are in weighted_prime_step_section.tex."""
import json
from math import gcd
from pathlib import Path
import sympy as S
x,y,a,b,A=S.symbols("x y a b A")
def v2(t):
    assert t
    k=0
    while t%2==0:
        t//=2
        k+=1
    return k
symbolic=[]
for s in [3,5,7,9,11]:
    m,n=s-1,2*s-1
    N=2*m
    P=x**n-a*x**(n-1)-b*x**s+a*b
    C=y**3+(s-2)*b*y**2-n*b*y+s*b*b
    delta=S.discriminant(P,x)
    H=S.Poly(S.cancel(-delta/(a**m*b**(2*m-1))),a)
    assert all(k[0]%m==0 for k,c in H.terms())
    HA=S.expand(sum(c*A**(k[0]//m) for k,c in H.terms()))
    assert S.Poly(HA,A).nth(3)==N**(2*m)
    assert S.Poly(HA,A).nth(0)==m**m*s**s*b**(s+1)
    BB=S.Poly(S.Poly(HA,A).nth(1),b)
    CC=S.Poly(S.Poly(HA,A).nth(2),b)
    assert BB.nth(0)==0 and CC.nth(0)==0
    assert BB.nth(1)==-n**n
    assert BB.nth(2)==m*s*s*n**(n-2)
    assert BB.nth(3)==-S.Rational(m,2)*s**3*n**(n-5)*((m-1)*s*n-4*m*m)
    assert all(int(z)%(2**(m*v2(N)))==0 for z in CC.all_coeffs())
    Q=n*x**m-N*a*x**(m-1)-s*b
    R=-m*x**(m+2)+(s-2)*a*x**(m+1)+a*n*x-N*a*a
    assert S.expand(s*P-x**(m-1)*R-Q*(x**(m+1)-a))==0
    assert S.expand((x**(2*m)-b)*S.diff(P,x)-x**m*C.subs(y,x**m)-2*m*x**(2*m-1)*P)==0
    assert S.discriminant(x**s+x**m+1,x)==(-1)**(s*m//2)*(s**s+m**m)
    if s<=7:
        B=S.rem(A*(y*y-b)**m-y**s*(y-b)**m,C,y)
        expected=b**(3*m)*(b-1)**m*HA
        assert S.expand(S.resultant(C,B,y)-expected)==0
        T=S.Matrix([[0,0,-s*b*b],[1,0,n*b],[0,1,-(s-2)*b]])
        I=S.eye(3)
        matrix=A*(T*T-b*I)**m-T**s*(T-b*I)**m
        assert S.expand(matrix.det()-expected)==0
        assert S.expand(S.resultant(Q,R,x)-s*H.as_expr())==0
    symbolic.append({"s":s,"degree":n,"coefficient_identities":True,
                     "cubic_resultant_and_matrix":"verified" if s<=7 else "not repeated"})
even=[]
for s in [3,5,7,11,17,19,23,31]:
    m,n=s-1,2*s-1
    for av in [3,5,-7]:
        for bv in [-2,-6,2,10]:
            if gcd(av,bv)!=1:continue
            D=int(S.discriminant(x**n-av*x**(n-1)-bv*x**s+av*bv,x))
            assert v2(D)==2*m and (D//2**(2*m))%8==n%8
            even.append((s,av,bv))
odd=[]
for s in [7,11,19,23,31,43]:
    m,n=s-1,2*s-1
    for av in [2,3,5,7,-2,-3]:
        for bv in [-3,-7,-11,5,13]:
            if gcd(av,bv)!=1:continue
            D=int(S.discriminant(x**n-av*x**(n-1)-bv*x**s+av*bv,x))
            e=m*(1+v2(av))
            assert v2(D)==e and (D//2**e)%8==(-s*bv)%8
            odd.append((s,av,bv))
report={"symbolic":symbolic,"even_weight_parameter_checks":len(even),
        "odd_weight_parameter_checks":len(odd),"status":"All exact checks passed"}
Path(__file__).with_name("verification_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
