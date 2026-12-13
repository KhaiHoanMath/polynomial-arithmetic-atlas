"""Exact audits of formulas in classical_pencils.tex; not a finite proof."""
from pathlib import Path
import json
import sympy as s

y, t, a, b = s.symbols('y t a b')
checks = []

def check(name, expression):
    residual = s.cancel(s.expand(expression))
    assert residual == 0, (name, residual)
    checks.append(name)

def monic(poly):
    p = s.Poly(poly, y)
    return p.monic().as_expr()

def jacobi_finite(n, alpha, beta):
    # Valid even when a lower-degree recurrence has a zero denominator.
    return s.expand(sum(s.binomial(n+alpha,j)*s.binomial(n+beta,n-j)
                        *(y-1)**(n-j)*(y+1)**j for j in range(n+1))/2**n)

def audit_pair(name, n, P, Q, sigma, tau, eigen, ladder1, ladder2):
    check(name + ': first ladder', sigma*s.diff(P,y) - ladder1)
    check(name + ': second ladder', sigma*s.diff(Q,y) - ladder2)
    W = s.diff(P,y)*Q-P*s.diff(Q,y)
    check(name + ': Wronskian ODE',
          sigma*s.diff(W,y)+tau*W-(eigen(n-1)-eigen(n))*P*Q)
    assert s.Poly(W,y).degree()==2*n-2
    assert s.Poly(W,y).LC()==1
    checks.append(name + ': Wronskian degree and leading coefficient')

for n in range(2, 10):
    P,Q=s.hermite_prob(n,y),s.hermite_prob(n-1,y)
    audit_pair(f'Hermite n={n}',n,P,Q,1,-y,lambda j:j,n*Q,y*Q-P)

for alpha in [s.Rational(-3,4),s.Integer(0),s.Rational(5,2)]:
    for n in range(2,8):
        P=monic(s.assoc_laguerre(n,alpha,y))
        Q=monic(s.assoc_laguerre(n-1,alpha,y))
        audit_pair(f'Laguerre n={n},a={alpha}',n,P,Q,y,alpha+1-y,
                   lambda j:j,n*P+n*(n+alpha)*Q,(y-n-alpha)*Q-P)

for alpha,beta in [(s.Rational(-3,4),s.Rational(-2,3)),(0,0),
                   (s.Rational(1,2),s.Rational(1,2)),(2,3)]:
    for n in range(2,8):
        P=monic(s.jacobi(n,alpha,beta,y))
        Q=monic(s.jacobi(n-1,alpha,beta,y))
        z=s.sympify(alpha+beta);delta=s.sympify(alpha-beta)
        c=4*n*(n+z)*(n+alpha)*(n+beta)/((2*n+z)**2*(2*n+z-1))
        audit_pair(f'Jacobi n={n},a={alpha},b={beta}',n,P,Q,1-y*y,
          beta-alpha-(z+2)*y,lambda j:j*(j+z+1),
          n*(delta/(2*n+z)-y)*P+c*Q,
          -(2*n+z-1)*P+(n+z)*(y+delta/(2*n+z))*Q)

# Symbolic shape checks avoid dependence on a chosen numerical parameter.
for n in [2,3]:
    P=monic(s.jacobi(n,a,b,y));Q=monic(s.jacobi(n-1,a,b,y))
    z=a+b;delta=a-b
    c=4*n*(n+z)*(n+a)*(n+b)/((2*n+z)**2*(2*n+z-1))
    check(f'symbolic Jacobi first ladder n={n}',
          (1-y*y)*s.diff(P,y)-n*(delta/(2*n+z)-y)*P-c*Q)
    check(f'symbolic Jacobi second ladder n={n}',
          (1-y*y)*s.diff(Q,y)+(2*n+z-1)*P-(n+z)*(y+delta/(2*n+z))*Q)

# Nonorthogonal and nonreal parameters, including a lower-degree sequence
# degeneration that does not affect the selected consecutive pair.
for alpha in [s.Rational(-5,2),s.I-1]:
    for n in range(2,5):
        P=monic(s.assoc_laguerre(n,alpha,y))
        Q=monic(s.assoc_laguerre(n-1,alpha,y))
        audit_pair(f'complex Laguerre n={n},a={alpha}',n,P,Q,y,alpha+1-y,
                   lambda j:j,n*P+n*(n+alpha)*Q,(y-n-alpha)*Q-P)

for alpha,beta,ns in [(s.I,2*s.I,range(2,5)),
                     (s.Rational(1,3),s.Rational(-7,3),[3,4]),
                     (s.Rational(-3,2),s.Rational(-4,3),[2,3,4])]:
    for n in ns:
        P=monic(jacobi_finite(n,alpha,beta))
        Q=monic(jacobi_finite(n-1,alpha,beta))
        z=alpha+beta;delta=alpha-beta
        c=4*n*(n+z)*(n+alpha)*(n+beta)/((2*n+z)**2*(2*n+z-1))
        audit_pair(f'complex Jacobi n={n},a={alpha},b={beta}',n,P,Q,1-y*y,
          beta-alpha-(z+2)*y,lambda j:j*(j+z+1),
          n*(delta/(2*n+z)-y)*P+c*Q,
          -(2*n+z-1)*P+(n+z)*(y+delta/(2*n+z))*Q)
        W=s.Poly(s.diff(P,y)*Q-P*s.diff(Q,y),y,extension=True)
        assert s.gcd(W,W.diff()).degree()==0
        checks.append(f'complex Jacobi n={n},a={alpha},b={beta}: simple critical points')

# A separate discriminant computation checks branch multiplicities and count.
for family,make in [('Hermite',lambda j:s.hermite_prob(j,y)),
                    ('Laguerre',lambda j:monic(s.laguerre(j,y))),
                    ('Jacobi',lambda j:monic(s.jacobi(j,s.Rational(-3,4),s.Rational(-2,3),y)))]:
    for n in range(2,7):
        disc=s.Poly(s.discriminant(make(n)-t*make(n-1),y),t)
        assert disc.degree()==2*n-2
        assert s.gcd(disc,disc.diff()).degree()==0
        assert disc.eval(0)!=0
        checks.append(f'{family} n={n}: discriminant degree, squarefreeness, nonzero at zero')

x=s.symbols('x')
check('Hermite zero-shift displayed example',
      s.hermite_prob(3,x**2)-t**2*s.hermite_prob(2,x**2)
      -(x**6-t**2*x**4-3*x**2+t**2))
check('Laguerre denominator-zero displayed example',
      (x**2+1)**2-4*(x**2+1)+2-t*((x**2+1)-1)
      -(x**4-(t+2)*x**2-1))
check('Path endpoint displayed example',
      s.chebyshevu(4,x**2/2)-t*s.chebyshevu(3,x**2/2)
      -(x**8-3*x**4+1-t*(x**6-2*x**2)))

for n in range(2,11):
    P=monic(s.assoc_laguerre(n,-n,y))
    Q=monic(s.assoc_laguerre(n-1,-n,y))
    check(f'Laguerre alpha=-n numerator n={n}',P-y**n)
    check(f'Laguerre alpha=-n truncated exponential n={n}',
          Q-s.factorial(n-1)*sum(y**j/s.factorial(j) for j in range(n)))
    C=n*Q-y*s.diff(Q,y)
    check(f'Laguerre alpha=-n critical derivative n={n}',s.diff(C,y)-C+Q)
    assert s.degree(C,y)==n-1 and s.gcd(C,s.diff(C,y))==1
    check(f'Laguerre alpha=-n critical value n={n}',
          s.rem(y**n-(y-n)*Q,C,y))
    for m in range(1,n):
        check(f'Laguerre negative shape n={n},m={m}',
              monic(s.assoc_laguerre(n,-m,y))
              -y**m*monic(s.assoc_laguerre(n-m,m,y)))

AA,gg=s.symbols('A gamma',nonzero=True)
for e,r in [(1,1),(2,1),(2,3),(3,2)]:
    check(f'exceptional even-even factorization e={e},r={r}',
      (AA*x**(2*e)-1)**2-AA**2*gg**2*t**(2*r)*x**(2*e)
      -(AA*x**(2*e)-1-AA*gg*t**r*x**e)*(AA*x**(2*e)-1+AA*gg*t**r*x**e))

z=s.symbols('z')
for dd in range(1,9):
    check(f'norm-sign Eisenstein model d={dd}',
          (AA*x**dd-2)**2-(z-4)*(AA*x**dd-1)
          -(AA**2*x**(2*dd)-AA*z*x**dd+z))
    if dd%2==0:
        perms=[]
        for v1 in range(dd):
            for v2 in range(dd):
                for swap in [0,1]:
                    if (v1+v2+swap)%2==0:
                        perms.append(tuple(((i^swap)*dd+(j+[v1,v2][i])%dd)
                                           for i in range(2) for j in range(dd)))
        assert len(set(perms))==dd*dd
        assert {p[0] for p in perms}==set(range(2*dd))
        checks.append(f'norm-sign subgroup d={dd}: exact order and transitivity')
        if dd==2:
            def comp(p,q): return tuple(p[i] for i in q)
            identity=tuple(range(4))
            assert any(comp(comp(p,p),comp(p,p))==identity
                       and comp(p,p)!=identity for p in perms)
            checks.append('norm-sign quartic subgroup is cyclic of order four')

report={'status':'passed','checks':len(checks),'sympy_version':s.__version__,
        'purpose':'Exact normalization and branch-formula audit; the text proves the infinite ranges.',
        'items':checks}
Path(__file__).with_name('verification_results.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='items'},indent=2))
