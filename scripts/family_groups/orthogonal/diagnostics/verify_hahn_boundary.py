from pathlib import Path
import json
import sympy as S

z,d,w,s,T,m=S.symbols("z d w s T m")

def g(N,t):
    return S.prod(t-j+S.Rational(N-1,2) for j in range(N))

def folded(n):
    N=n+1
    gn=g(N,z)
    f=S.Poly(S.expand((gn.subs(z,z+d)-gn.subs(z,z-d))/(2*d)),z,d)
    h=0
    for (i,j),c in f.terms():
        assert i%2==n%2 and j%2==0
        h += c*w**((i-n%2)//2)*s**(j//2)
    return S.Poly(h,w).monic().as_expr()

records=[]
for n in range(2,25):
    N=n+1; mm=n//2
    H=folded(n)
    split=S.Poly(g(n,z)/z**(n%2),z).as_expr().expand()
    splitw=sum(c*w**(i//2) for (i,),c in S.Poly(split,z).terms())
    assert S.expand(H.subs(s,S.Rational(1,4))-splitw)==0
    assert S.discriminant(H.subs(s,0),w)!=0
    lead=sum(c*w**i for (i,j),c in S.Poly(H,w,s).terms() if i+j==mm)
    leading_expected=sum(S.binomial(N,2*k+(N%2==0))*w**k for k in range(mm+1))
    leading_expected=S.Poly(leading_expected,w).monic().as_expr()
    assert S.expand(lead-leading_expected)==0
    if mm>=2:
        B=w*w+S.Rational(5*(N*N-7),6)*w+S.Rational(3*N**4-70*N*N+259,48)
        if n%2:
            common=S.prod(w-S.Rational(2*j+1,2)**2 for j in range(mm-2))
        elif n==4:
            common=1
        else:
            common=w*S.prod(w-j*j for j in range(1,mm-2))
        assert S.expand(H.subs(s,9)-common*B)==0
        D=4*N**4-35*N*N+112
        assert S.discriminant(B,w)==S.Rational(D,9)
        assert (2*N*N-9)**2<D<(2*N*N-8)**2
        assert S.discriminant(H.subs(s,9),w)!=0
    records.append({'n':n,'degree_folded':mm,'split_fiber':True,'unramified_zero':True,'leading_polynomial':True,'quadratic_fiber':mm>=2})

A1=m*(2*m+1)/3
A2=m*(m-1)*(2*m-1)*(2*m+1)/30
A3=m*(m-1)*(m-2)*(2*m-3)*(2*m-1)*(2*m+1)/630
centered=S.factor(A3-(m-2)*A1*A2/m+(m-1)*(m-2)*A1**3/(3*m**2))
expected=8*m*(m-2)*(m-1)*(m+2)*(2*m+1)*(4*m+5)/2835
assert S.simplify(centered-expected)==0
out={'exact_indices_checked':list(range(2,25)),'checks':records,'symbolic_centered_coefficient':str(centered),'status':'all passed; diagnostics support identities, not a substitute for the all-index proof'}
Path(__file__).with_name('hahn_boundary_verification.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'indices':len(records),'symbolic_centered_coefficient':str(centered),'all_passed':True}))
