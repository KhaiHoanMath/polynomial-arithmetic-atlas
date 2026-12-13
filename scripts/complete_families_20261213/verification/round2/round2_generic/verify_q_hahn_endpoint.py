"""Exact supplementary checks for the q-Hahn endpoint B=a*q.

The all-degree proof uses the terminating q-Chu--Vandermonde identity.
This independent finite replay checks both resulting polynomial
identities directly from the defining finite sum, with rational data.
Run with Python 3 and SymPy; no numerical approximation is used.
"""
import json
from pathlib import Path
import sympy as sp

Y, b = sp.symbols('Y b')
COUNTS = {}

def check(label, statement):
    if not statement:
        raise AssertionError(label)
    COUNTS[label] = COUNTS.get(label, 0) + 1

def poch(z, q, k):
    return sp.prod(1-z*q**j for j in range(k))

def qh(n, a, beta, N, q):
    return sp.Poly(sp.expand(sum(
        poch(q**(-n), q, k)*poch(a*beta*q**(n+1), q, k)
        *poch(Y, q, k)*q**k
        /(poch(a*q, q, k)*poch(q**(-N), q, k)*poch(q, q, k))
        for k in range(n+1))), Y)

def main():
    shapes = [(sp.Rational(1,2), sp.Rational(1,3)),
              (sp.Rational(2,3), sp.Rational(7,5)),
              (sp.Rational(3,5), sp.Rational(11,7))]
    for q, a in shapes:
        for n in range(1,6):
            for N in range(n,2*n+2):
                beta = q**(-N-n-1)/a
                P = qh(n,a,beta,N,q)
                grid = sp.Poly(sp.prod(Y-a*q**i for i in range(1,n+1))
                               /poch(a*q,q,n),Y)
                check('endpoint_full_grid', P == grid)
                # Evaluate the defining sum at Y=a*q; cancellation is exact.
                value = sp.expand(sum(poch(q**(-n),q,k)
                    *poch(a*b*q**(n+1),q,k)*q**k
                    /(poch(q**(-N),q,k)*poch(q,q,k))
                    for k in range(n+1)))
                claimed = sp.expand(sp.prod(a*b*q**(n+1)-q**(j-N)
                    for j in range(n))/poch(q**(-N),q,n))
                check('endpoint_parameter_identity', sp.expand(value-claimed)==0)
                check('nonzero_parameter', beta != 0)
                check('endpoint_root', P.eval(a*q)==0)
                check('simple_spectral_root', P.diff().eval(a*q)!=0)
                check('simple_parameter_zero', sp.diff(value,b).subs(b,beta)!=0)
    report = {'status':'passed',
              'arithmetic':'exact rational and polynomial arithmetic',
              'scope':'q-Hahn B=a*q endpoint; three rational shapes, 1<=n<=5, n<=N<=2*n+1',
              'checks':COUNTS,'total_checks':sum(COUNTS.values())}
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__ == '__main__':
    main()
