"""Exact finite identities used in the two balanced continuous dual Hahn proofs."""
import json
import sympy as s

Y, a, X = s.symbols('Y a X')

def hahn(n, aa, bb, cc):
    return s.expand(sum(
        s.rf(-n, k)/s.factorial(k)
        *s.rf(aa+bb+k, n-k)*s.rf(aa+cc+k, n-k)
        *s.prod(Y+(aa+i)**2 for i in range(k))
        for k in range(n+1)))

factorizations=[]
for n in range(1, 6):
    for r in range(1, n+1):
        lhs=(-1)**n*hahn(n,a,-a-r+1,a)
        rhs=s.prod(Y+(a+i)**2 for i in range(r))*(-1)**(n-r)*hahn(n-r,a+r,1-a,a)
        assert s.expand(lhs-rhs)==0
        factorizations.append({'n':n,'r':r,'symbolic_parameter':'a'})

cubic=Y**3-7*Y**2+s.Rational(28,3)*Y-s.Rational(28,27)
assert s.discriminant(cubic,Y)==784
integral=s.expand(27*cubic.subs(Y,X/3))
assert integral==X**3-21*X**2+84*X-28
values=[int(integral.subs(X,k))%5 for k in range(5)]
assert values==[2,1,4,2,1]
assert all(values)
print(json.dumps({
    'factorizations':factorizations,
    'cubic_discriminant':784,
    'cubic_values_mod_5':values,
    'conclusion':'All exact checks passed. The all-degree conclusions use the written proof.'
},indent=2))
