"""Exact normalization checks for the uniform proofs; not the all-index proof."""
import json
from pathlib import Path
import sympy as s

Y, b, z, a, c = s.symbols('Y b z a c')
checks = {}

def record(category, lhs, rhs):
    assert s.expand(lhs-rhs) == 0, (category, s.factor(lhs-rhs))
    checks[category] = checks.get(category, 0)+1

def cdh(n, av, cv):
    return s.Poly((-1)**n * sum(
        s.rf(-n,k)/s.factorial(k)*s.rf(av+b+k,n-k)*s.rf(av+cv+k,n-k)
        *s.prod(Y+(av+j)**2 for j in range(k))
        for k in range(n+1)), Y,b).as_expr()

shapes = [s.Rational(1,8),s.Rational(1,6),s.Rational(1,4),s.Rational(1,3),
          s.Rational(3,8),s.Rational(1,2),s.Rational(5,8),s.Rational(2,3),
          s.Rational(3,4),s.Rational(5,6),s.Rational(7,8),s.Rational(1)]
for av in shapes:
    prev, cur = s.Integer(0), s.Integer(1)
    for j in range(6):
        diag=b*(2*j+2*av)+2*j*j+(4*av-1)*j+av*av
        offsquare=j*(j+2*av-1)*(b+av+j-1)**2
        nxt=s.Poly((Y-diag)*cur-offsquare*prev,Y,b).as_expr()
        n=j+1
        record('balanced_finite_sum_recurrence',cdh(n,av,av),nxt)
        highest=sum(coeff*Y**uy*b**ub for (uy,ub),coeff in s.Poly(nxt,Y,b).terms()
                    if uy+ub==n)
        record('leading_laguerre_form',highest.subs(b,1),
               (-1)**n*s.factorial(n)*s.assoc_laguerre(n,2*av-1,Y))
        prev,cur=cur,nxt

F2=cdh(2,a,c)
Delta=s.discriminant(F2,Y)
record('unbalanced_discriminant',s.discriminant(Delta,b),
       16*(a+c)*(a+c+1)*((a-c)**2-a-c-1))
record('balanced_discriminant',s.discriminant(Delta.subs(c,a),b),
       -32*a*(2*a+1)**2)
record('positive_unbalanced_counterexample',F2.subs({a:s.Rational(5,2),c:s.Rational(1,2)}),
       (Y-2*b-s.Rational(3,4))*(Y-6*b-s.Rational(35,4)))

# Verify the commutator entry without radical simplification assumptions.
h=s.symbols('h')
L=s.Matrix([[2*a,h],[h,2+2*a]])
K=s.Matrix([[a*a,a*h],[a*h,2+(4*a-1)+a*a]])
record('commutator_entry',(L*K-K*L)[0,1],(2*a+1)*h)

# Wilson monic limit, checked directly coefficient by coefficient.
d=s.symbols('d')
av=s.Rational(3,8)
for n in range(1,5):
    T=n+2*av+b+d-1
    W=s.expand((-1)**n*sum(
        s.rf(-n,k)*s.rf(T,k)/s.factorial(k)
        *s.rf(av+b+k,n-k)*s.rf(2*av+k,n-k)*s.rf(av+d+k,n-k)
        *s.prod(Y+(av+j)**2 for j in range(k))
        for k in range(n+1)))
    poly=s.Poly(W,Y)
    limit=sum(s.limit(poly.nth(j)/s.rf(T,n),d,s.oo)*Y**j for j in range(n+1))
    record('wilson_monic_limit',limit,cdh(n,av,av))

cubic=z**3-7*z**2+s.Rational(28,3)*z-s.Rational(28,27)
record('source_small_case_polynomial',cubic,
       -s.factorial(3)*s.assoc_laguerre(3,-s.Rational(2,3),z))
record('source_small_case_discriminant',s.discriminant(cubic,z),s.Integer(784))
record('source_small_case_scaling',27*cubic.subs(z,z/3),z**3-21*z**2+84*z-28)

# The only exceptional cubic in the 47-shape half-integral slope band.
mu=s.symbols('mu')
F3=cdh(3,s.Rational(23,4),s.Rational(23,4))
record('exceptional_cubic_slope',-s.factorial(3)*s.assoc_laguerre(3,s.Rational(21,2),z),
       (2*z-15)*(4*z*z-132*z+1035)/8)
line=s.Poly(s.expand(F3.subs(Y,s.Rational(15,2)*b+mu)),b)
record('exceptional_cubic_forced_intercept',line.nth(2),
       s.Rational(135,2)*mu-s.Rational(39735,32))
record('exceptional_cubic_nonzero_remainder',F3.subs(Y,s.Rational(15,2)*b+s.Rational(883,48)),
       650*b+s.Rational(229325,54))

result={'status':'PASS','total_exact_checks':sum(checks.values()),'checks':checks}
Path(__file__).with_name('balanced_continuous_dual_hahn_verification.json').write_text(
    json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
