"""Exact identity checks supporting the uniform proofs; no numeric root tests."""
import json
from pathlib import Path
import sympy as s

Y,a,b,c,t=s.symbols("Y a b c t")
count=0
def poch(z,q,k):
    return s.prod((1-z*q**i for i in range(k)), start=s.S.One)
def wall(n,q,aa):
    return s.expand(sum((poch(q**(-n),q,k)*q**k/poch(q,q,k)
             *poch(aa*q**(k+1),q,n-k)*Y**k for k in range(n+1)),s.S.Zero))
def little(n,q,aa,bb):
    return s.expand(sum((poch(q**(-n),q,k)*poch(aa*bb*q**(n+1),q,k)
            /poch(aa*q,q,k)/poch(q,q,k)*q**k*Y**k for k in range(n+1)),s.S.Zero))
def check(v):
    global count
    assert s.cancel(v)==0, s.factor(v)
    count+=1
for q in (s.Rational(1,2),s.Rational(2,3),s.Integer(2),s.Rational(3,2)):
    for n in range(1,7):
        H=wall(n,q,a)
        check(s.Poly(H,Y).LC()-(-1)**n*q**(-s.Rational(n*(n-1),2)))
        check(H.subs(a,0)-poch(q**(1-n)*Y,q,n))
        for j in range(1,n+1):
            scalar=poch(q**(-n),q,j)*q**j*poch(q,q,n-j)/poch(q,q,j)
            check(H.subs(a,q**(-j))-scalar*Y**j*
                  wall(n-j,q,q**j)/poch(q**(j+1),q,n-j))
        C=sum((poch(q**(-n),q,k)*poch(Y,q,k)/poch(q,q,k)
              *(-q**(n+1))**k*c**(n-k) for k in range(n+1)),s.S.Zero)
        L=sum((poch(q**(-n),q,k)*poch(-Y,q,k)/poch(q,q,k)
              *q**((n+1)*k)*t**(n-k) for k in range(n+1)),s.S.Zero)
        check(C-q**(n*(n+1)//2)*wall(n,1/q,-c))
        check(L-(-1)**n*q**(n*(n+1)//2)*wall(n,1/q,t).subs(Y,-Y))
        aa=s.Rational(1,3) if q<1 else s.Integer(2)
        J=little(n,q,aa,b)
        for j in range(n):
            bb=q**(-n-j-1)/aa
            reduced=s.Poly(J.subs(b,bb),Y)
            check(reduced.as_expr()-little(j,q,aa,bb))
            assert reduced.degree()==j
            assert all(v>0 for v in reduced.all_coeffs())
            assert s.diff(s.Poly(J,Y).LC(),b).subs(b,bb)!=0
            count+=3
            for k in range(j):
                A=q**k*(1-aa*q**(k+1))*(1-aa*bb*q**(k+1))/(
                    (1-aa*bb*q**(2*k+1))*(1-aa*bb*q**(2*k+2)))
                assert A<0
                count+=1
                if k:
                    Ck=aa*q**k*(1-q**k)*(1-bb*q**k)/(
                       (1-aa*bb*q**(2*k))*(1-aa*bb*q**(2*k+1)))
                    assert Ck<0
                    count+=1
        # Check the monic Wall recurrence at this positive fixed shape.
        Rn=wall(n,q,aa); Rn=Rn/s.Poly(Rn,Y).LC()
        Rnext=wall(n+1,q,aa); Rnext=Rnext/s.Poly(Rnext,Y).LC()
        Rprev=wall(n-1,q,aa); Rprev=Rprev/s.Poly(Rprev,Y).LC()
        Bn=q**n*(1+aa-aa*q**n*(1+q))
        En=aa*q**(2*n-1)*(1-q**n)*(1-aa*q**n)
        check(Rnext-(Y-Bn)*Rn+En*Rprev)
        assert En>0
        count+=1
out={"status":"passed","exact_checks":count,"degrees":"1 through 6",
     "bases":["1/2","2/3","2","3/2"],
     "method":"rational arithmetic, finite sums, exact polynomial identities",
     "scope_note":"The all-degree proofs are in positive_q_families.tex; these checks validate their identities."}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
