"""Check the finite characteristic-zero identities in the three-prime necklace proof."""
from fractions import Fraction
import sympy as sp

u,v,t = sp.symbols('u v t')

def P(x):
    return x**6-x**3-x**2+x

H, rem = sp.div(P(u)-P(v),u-v,v)
assert rem == 0 and sp.expand(H.subs({u:0,v:0})) == 1
Hstar=sp.expand((u*v)**5*H.subs({u:1/u,v:1/v}, simultaneous=True))
res=sp.Poly(sp.resultant(H,Hstar,v),u)
content, factors = res.factor_list()
assert content == -1
small = {sp.Poly(f,u):e for f,e in [(u-1,2),(u+1,2),(u**2-u+1,1)]}
big = {}
for f,e in factors:
    if f.degree() <= 2:
        assert small.pop(f) == e
    else:
        assert e == 1 and f.LC() == 1 and f.is_irreducible
        big[f.degree()]=f
assert not small and set(big)=={8,36}

for d, power, value in [(8,15,-90),(36,5,-196)]:
    # Newton sums follow from the quotient's multiplication trace.
    A=big[d]
    trace=sum(int((sp.Poly(u**(power+j),u)%A).nth(j)) for j in range(d))
    assert trace == value and abs(value) > d*Fraction(7,6)**power
assert Fraction(7,6)**15>7 and Fraction(13,10)**8>8
Phi=sp.Poly(u**2-u+1,u)
assert sp.Poly(P(u)-3,u)%Phi == 0
assert sp.Poly(sp.diff(P(u),u)-(10-11*u),u)%Phi == 0
assert sp.diff(P(u),u).subs(u,1)!=0 and sp.diff(P(u),u).subs(u,-1)!=0
assert sp.expand(H.subs(v,0)-(u**2-1)*(u**3+u-1))==0
axis=sp.Poly(H.subs(v,0),u)
assert axis.TC() and sp.gcd(axis,axis.diff()).degree()==0
D=sp.Poly(sp.discriminant(P(u)-t,u),t)
assert D.as_expr()==46656*t**5+34992*t**4+72684*t**3+46953*t**2-5600*t-1116
assert D.gcd(D.diff()).degree()==0
print('Verified the resultant, two irreducible integer factors, power sums, cyclotomic evaluations, axis transversality and Morse discriminant.')
