"""Independent exact diagnostics for the final proof audit; no finite-to-infinite inference."""
import itertools
import json
import math
from pathlib import Path

import sympy as S

T, z, beta, q = S.symbols("T z beta q")
counts = {}

U = {-1: S.Integer(0), 0: S.Integer(1)}
for j in range(1, 11):
    U[j] = S.expand(z * U[j - 1] - U[j - 2])
for m in range(1, 11):
    for odd in (False, True):
        A = U[m] if odd else U[m] + U[m - 1]
        B = U[m - 1] if odd else U[m - 1] + U[m - 2]
        rho = A / B
        rhs = ((2*m+1)*z*rho-2*m*rho**2-2*(m+1)) if odd else (
            2*m*z*rho-(2*m-1)*rho**2-(2*m+1))
        assert S.cancel((z*z-4)*S.diff(rho,z)-rhs) == 0
        n = 2*m + int(odd)
        t = S.Symbol("t")
        fn = T**n + 1 + (1-t)*sum(T**j for j in range(1,n))
        folded = T**m * (A-t*B).subs(z,T+1/T)
        assert S.cancel(fn-(T+1)**int(odd)*folded) == 0
        assert S.gcd(S.Poly(A,z),S.Poly(B,z)).degree() == 0
counts["hall_littlewood_exact_derivative_and_fold_checks"] = 20

def jacobi_explicit(m,A,B,w):
    return sum(S.prod(m+A-i for i in range(j))/S.factorial(j)
               *S.prod(m+B-i for i in range(m-j))/S.factorial(m-j)
               *((w-1)/2)**(m-j)*((w+1)/2)**j for j in range(m+1))

for n in range(2,11):
    m,delta = divmod(n,2)
    J = S.expand(sum(S.rf(beta,k)*S.rf(beta,n-k)/S.factorial(k)/S.factorial(n-k)*T**k
                   for k in range(n+1)))
    target = S.cancel(T**m*jacobi_explicit(m,S.Rational(2*delta-1,2),beta-S.Rational(1,2),-(T+1/T)/2))
    residual = S.cancel(J/(T+1)**delta)
    p1,p2 = S.Poly(residual,T),S.Poly(target,T)
    assert S.cancel(residual*p2.LC()-target*p1.LC()) == 0
    limiting = S.Poly(J.subs(beta,1-n),T)
    hyper = T*sum(S.rf(2-n,j)*S.rf(1-n,j)/S.rf(2,j)/S.factorial(j)*T**j for j in range(n-1))
    assert S.expand(limiting.as_expr()-limiting.coeff_monomial(T)*hyper) == 0
    assert limiting.degree() == n-1 and limiting.coeff_monomial(T) != 0
    nozero = S.Poly(S.cancel(limiting.as_expr()/T),T)
    assert S.gcd(nozero,nozero.diff()).degree() == 0
counts["jack_quadratic_transform_and_divisor_checks"] = 9

def add(a,b):
    c=dict(a)
    for e,v in b.items(): c[e]=c.get(e,0)+v
    return {e:v for e,v in c.items() if v}

def mul(a,b):
    c={}
    for e,v in a.items():
        for f,w in b.items(): c[e+f]=c.get(e+f,0)+v*w
    return {e:v for e,v in c.items() if v}

def recurrence(n,r,b,s):
    # Coefficient dictionaries: X-degree -> q-exponent -> integer.
    old={0:{0:1}}; now={1:{0:1}}
    if n==0: return old
    for j in range(1,n):
        nxt={k+1:dict(v) for k,v in now.items()}
        aj={r*j+b:-1,r*j+b+s*j:1}
        for k,v in old.items(): nxt[k]=add(nxt.get(k,{}),mul(v,aj))
        old,now=now,nxt
    return now

endpoint=0
for n,r,b,s in itertools.product(range(2,13),range(-3,4),(-2,1),range(1,4)):
    p=recurrence(n,r,b,s); m=n//2; h=r+s
    for k in range(m+1):
        a=p[n-2*k]
        if h>0:
            assert max(a)==h*k*(n-k)+b*k and a[max(a)]==1
            endpoint+=1
        if r:
            expected=r*(k*k if r>0 else k*(n-k))+b*k
            assert min(a)==expected and a[min(a)]==(-1)**k
            endpoint+=1
counts["q_hermite_endpoint_coefficients"] = endpoint

for n,s,b in itertools.product(range(3,16,2),range(1,4),(-2,1)):
    m=n//2; r=s
    c=recurrence(n,r,b,s)[1]
    c={e:(-1)**m*v for e,v in c.items()}
    target={s*m*m+b*m:1}
    target=mul(target,{s*j:1 for j in range(2*m+1)})
    for j in range(1,m+1): target=mul(target,{0:1,s*(2*j-1):-1})
    assert c==target
counts["q_hermite_collision_case_product_identities"] = 42

def binomial_actions(a,b):
    g=math.gcd(a,b); M=math.lcm(a,2*g)
    ans=[]
    for H in range(M):
        if math.gcd(H,M)!=1: continue
        for k in range(a):
            if (2*k+1-H)%(2*g): continue
            ans.append((H,k,tuple((H*j+k)%a for j in range(a))))
    return g,M,ans

binomial_cases=0
for a,b in itertools.product(range(1,13),range(1,13)):
    g,M,actions=binomial_actions(a,b)
    perms={p for _,_,p in actions}
    phi=sum(math.gcd(H,M)==1 for H in range(M))
    assert len(actions)==len(perms)==a//g*phi
    # Exact closure is small for these binomial actions.
    for p in perms:
        for r in perms: assert tuple(p[r[j]] for j in range(a)) in perms
    geom=[p for H,_,p in actions if H==1]
    assert len(geom)==a//g
    binomial_cases+=1
counts["odd_binomial_faithful_action_order_and_closure_checks"] = binomial_cases

out=Path(__file__).with_name("exact-check-results.json")
out.write_text(json.dumps({"status":"passed","sympy":S.__version__,"checks":counts},indent=2)+"\n")
print(out.read_text())
