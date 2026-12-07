#!/usr/bin/env python3
"""Exact checks for the complete rank-three Hall/Macdonald proof.

No numerical approximations or network access.  The universal identities use
independent symbols for X^a and X^b, so they do not test only finitely many
indices.  Separate Weyl-sum calculations and cyclotomic Taylor jets corroborate
the delicate sixth-order branch-value formula.  These algebra checks supplement,
but do not replace, the covering-space proof in the third geometric chapter.
Requires SymPy.
"""
from functools import lru_cache
from itertools import permutations
import math
import sympy as S

x, y, t, e, v, a, b, p, q, pa, pb, xi = S.symbols(
    'x y t e v a b p q pa pb xi')
n = a-b
D = a-2*b


def grouped_num(x, y, t, p, q, pa, pb):
    """Numerator over (y-1)(x-y)(x-1); pa=y^a, pb=y^b."""
    lb = y*pb-t*pb+t*y-1
    ell = y*pa-t*pa+t*y*pb-pb
    middle = -pa*(y-t*x)*(y-t)*(x-t)+(1-t*x)*(1-t*y)*(x-t*y)
    return p*lb*(x-t*y)*(x-t)+q*middle+ell*(y-t*x)*(1-t*x)


def quotient_jet(numerator, denominator, variable, order):
    np, dp = S.Poly(numerator, variable), S.Poly(denominator, variable)
    out = []
    for k in range(order+1):
        out.append(S.factor((np.nth(k)-sum(dp.nth(j)*out[k-j]
                        for j in range(1,k+1)))/dp.nth(0)))
    return out


@lru_cache(None)
def hall(aa, bb):
    """Independent six-term Weyl symmetrization, not the grouped formula."""
    variables = (x, y, S.Integer(1))
    lam = (aa, bb, 0)
    vandermonde = S.prod(variables[i]-variables[j]
                        for i in range(3) for j in range(i+1,3))
    numerator = 0
    for perm in permutations(range(3)):
        inversions = sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        numerator += ((-1)**inversions
            * S.prod(variables[perm[i]]**lam[i] for i in range(3))
            * S.prod(variables[perm[i]]-t*variables[perm[j]]
                     for i in range(3) for j in range(i+1,3)))
    return S.Poly(S.cancel(numerator/vandermonde), x, y, t).as_expr()


# Check the grouped identity and t=-1 alternant against independent Weyl sums.
for aa in range(2,11):
    for bb in range(1,aa):
        f = hall(aa,bb)
        g = grouped_num(x,y,t,x**aa,x**bb,y**aa,y**bb)
        denom = (y-1)*(x-y)*(x-1)
        assert S.expand(denom*f-g)==0, (aa,bb,'grouping')
        alt = x**aa*(y**bb-1)-x**bb*(y**aa-1)+y**aa-y**bb
        assert S.expand(denom*f.subs(t,-1)
                 -(y+1)*(x+y)*(x+1)*alt)==0, (aa,bb,'alternant')
print('Independent Weyl sum / grouped formula / t=-1 alternant: a<=10 PASS', flush=True)

# Universal odd-gcd expansion, treating a,b and the powers p,q independently.
y0=-1+e
t0=-1+v*e
power2=lambda j:1-j*e+j*(j-1)*e**2/2
num=grouped_num(x,y0,t0,p,q,power2(a),-power2(b))
den=(y0-1)*(x-y0)*(x-1)
jet=quotient_jet(num,den,e,2)
assert jet[0]==0
assert S.factor(jet[1]-(p-v*q-1))==0
r1=S.factor(jet[2].subs(v,(p-1)/q)/q)
r1crit=S.factor(r1.subs(p,-b/n))
separating=2*a/(q**2*n**2)*(n*q*x-D)/(x*x-1)
assert S.factor(S.diff(r1crit-separating,x))==0
z=S.symbols('z')
assert S.factor((n*q*x-D)*(z*z*x*x-1)
       -(n*q*z*x-D)*(x*x-1)
       -(z-1)*x*(n*q*(z*x*x+1)-D*x*(z+1)))==0
print('Universal odd-gcd first critical-value correction: PASS', flush=True)

# Universal even-gcd expansion and the critical polynomial.
t0=-1+v*e**2
power3=lambda j:power2(j)-j*(j-1)*(j-2)*e**3/6
num=grouped_num(x,y0,t0,p,q,power3(a),power3(b))
jet=quotient_jet(num,den,e,3)
H=p-q+1
J=b*p-a*q+n
assert jet[0]==jet[1]==0
assert S.factor(jet[2]-(v*H+J/2))==0
r1=S.factor(-jet[3].subs(v,-J/(2*H))/H)
assert S.factor(S.diff(r1+q*J/H**2*x/(x*x-1),x))==0
critical=(a*b*p-a*b*q)*H-J*(a*p-b*q)
assert S.factor(critical-(n*n*p*q-a*D*p-b*b*q))==0
assert S.factor(n*n-a*D-b*b)==0
print('Universal even-gcd first correction and critical equation: PASS', flush=True)

# Derive all ingredients of the sixth-order zero-cluster expansion.
s,r=S.symbols('s r')
fullnum=grouped_num(x,y,t,p,q,pa,pb)
ft=S.diff(fullnum,t).subs(t,-1)/((y-1)*(x-y)*(x-1))
E=lambda c:1+c*s+c*c*s*s/2
subs={x:xi*E(S.Rational(1,2)),y:-E(1),p:E(a/2),q:E(b/2),pa:E(a),pb:E(b)}
nf,df=S.fraction(ft)
vjet=quotient_jet(nf.subs(subs),df.subs(subs),s,2)
h=xi/(xi*xi-1)
k=(xi*xi+1)/(xi*xi-1)
assert vjet[0]==1
assert S.factor(vjet[1]-(a+b)/2)==0
assert S.factor(vjet[2]-(a*a+3*b*b)/8+D*k/2)==0
prefactor=(xi-r)*(xi*r+1)/((xi+r)*(xi*r-1))
h1=S.factor(S.diff(prefactor,r).subs(r,1)/2)
h2=S.factor((S.diff(prefactor,r,2).subs(r,1)+S.diff(prefactor,r).subs(r,1))/8)
assert S.factor(h1+2*h)==0
assert S.factor(h2-2*h*h)==0
A3=S.factor((b**3-a**3+n**3)/24)
A5=S.factor((b**5-a**5+n**5)/1920)
assert S.factor(A3+a*b*n/8)==0
K=S.factor(A5/A3)
assert S.factor(K-(a*a-a*b+b*b)/48)==0
Au3=(a*b**3-b*a**3)/24
assert S.factor(Au3/A3-(a+b)/3)==0
assert S.factor((a+b)/3-n+2*D/3)==0
# Dividing F by V, then moving to the critical point, gives this coefficient.
cmid=S.factor((a+b)**2/8+K+h2-S.Rational(1,12)+(a+b)*h1/2
      +vjet[1]**2-vjet[2]-((a+b)/2+h1)*vjet[1])
C=(7*a*a+17*a*b-17*b*b-12)/144
assert S.factor(cmid+D*D/36-(C+D*k/2+2*h*h))==0
assert S.factor(h.subs(xi,-1/xi)-h)==0
assert S.factor(k.subs(xi,-1/xi)+k)==0
print('Universal sixth-order branch-value expansion and pair separation: PASS', flush=True)

# Independent polynomial checks at larger common-divisor shapes.
for aa,bb in [(12,3),(20,5),(8,2),(16,4),(24,6),(16,6)]:
    f=hall(aa,bb)
    if bb%2:
        leading=S.diff(f,y).subs({y:-1,t:-1})+v*S.diff(f,t).subs({y:-1,t:-1})
        expected=x**aa-1-v*x**bb
    else:
        leading=S.diff(f,y,2).subs({y:-1,t:-1})/2+v*S.diff(f,t).subs({y:-1,t:-1})
        expected=(v+S.Rational(bb,2))*x**aa-(v+S.Rational(aa,2))*x**bb+v+S.Rational(aa-bb,2)
        assert S.rem(S.Poly(f.subs(t,-1),x),S.Poly((x+y)**2*(x+1)**2,x)).is_zero
    assert S.expand(leading-expected)==0,(aa,bb,'blowup')
print('Independent large-gcd blowups and persistent double roots: PASS', flush=True)


def critical_jet_check(aa,bb,order):
    """Use the whole Weyl polynomial in Q[xi]/Phi_order, with exact Taylor jets."""
    cyclo=S.Poly(S.cyclotomic_poly(order,xi),xi,domain=S.QQ)
    def reduce(value):
        numerator,denominator=S.cancel(value).as_numer_denom()
        inv=S.invert(S.Poly(denominator,xi,domain=S.QQ),cyclo)
        return (S.Poly(numerator,xi,domain=S.QQ)*inv).rem(cyclo).as_expr()
    dd=aa-2*bb
    kap=S.Rational(aa*bb*(aa-bb),16)
    hc=reduce(h);kc=reduce(k)
    cc=S.Rational(7*aa*aa+17*aa*bb-17*bb*bb-12,144)
    dt=[S.Integer(0)]*7
    dt[4]=kap
    dt[5]=reduce(-2*kap*hc)
    dt[6]=reduce(kap*(cc+S.Rational(dd,2)*kc+2*hc*hc))
    def jet(poly,maxorder):
        result=[S.Integer(0)]*(maxorder+1)
        for (ii,jj,kk),coeff in S.Poly(poly,x,y,t).terms():
            lin=S.Rational(ii,2)+jj
            quad=-S.Rational(ii*dd,12)
            ex=[S.Integer(1)]
            for j in range(1,maxorder+1):
                ex.append((lin*ex[j-1]+(2*quad*ex[j-2] if j>=2 else 0))/j)
            phase=reduce(coeff*(-1)**(jj+kk)*xi**(ii%order))
            for j in range(maxorder+1):
                # (-1+dt)^kk=(-1)^kk*(1-kk*dt)+O(s^8)
                correction=sum(dt[l]*ex[j-l] for l in range(4,j+1))
                result[j]+=phase*(ex[j]-kk*correction)
        return [reduce(term) for term in result]
    f=hall(aa,bb)
    assert all(value==0 for value in jet(f,6)),(aa,bb,order,'f jet')
    assert all(value==0 for value in jet(S.diff(f,x),4)),(aa,bb,order,'f_x jet')

# Orders 3 and 6 contain the formerly coincident pair xi and -1/xi.
critical_jet_check(24,6,3)
critical_jet_check(24,6,6)
# Order 4 checks the fixed points xi^2=-1 of that involution.
critical_jet_check(16,4,4)
print('Independent whole-polynomial cyclotomic jets through order six: PASS', flush=True)
print('All third geometric checks PASS', flush=True)
