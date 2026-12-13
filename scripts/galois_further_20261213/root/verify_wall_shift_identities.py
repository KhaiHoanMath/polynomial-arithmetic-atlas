#!/usr/bin/env python3
"""Exact normalization diagnostics for the Wall shift theorem.

These bounded identities support the written all-degree proof. They are not
claimed as a finite substitute for the interlacing or monodromy arguments.
Dependencies: SymPy. No floating-point decisions are used.
"""
import json
import sympy as s

Y,z,x,a,u=s.symbols('Y z x a u')

def poch(v,q,n):
    return s.prod(1-v*q**j for j in range(n))

def wall(n,Q):
    return s.expand(sum(poch(Q**(-n),Q,k)*Q**k/poch(Q,Q,k)*Y**k*
                        poch(z*Q**(k+1),Q,n-k) for k in range(n+1)))

def asc(n,q):
    if n==0:return s.Integer(1)
    f,g=s.Integer(1),x-1-a
    for k in range(1,n):
        f,g=g,s.expand((x-(1+a)*q**k)*g+a*q**(k-1)*(1-q**k)*f)
    return g

def qbin(n,k,Q):
    return s.cancel(poch(Q,Q,n)/(poch(Q,Q,k)*poch(Q,Q,n-k)))

def main():
    counts={k:0 for k in ['dual_identity','wall_recurrence','homogeneous_part',
                          'collapse_factor','zero_parameter','sturm_norm',
                          'q_charlier_transform']}
    for Q in [s.Integer(2),s.Integer(3),s.Rational(3,2)]:
        polynomials=[wall(n,Q) for n in range(8)]
        for n,H in enumerate(polynomials):
            assert s.expand(H.subs(z,0)-poch(Q**(1-n)*Y,Q,n))==0
            counts['zero_parameter']+=1
            if n==0:continue
            dual=s.cancel(x**n*H.subs({Y:1/x,z:Q**(-n)*a/x},simultaneous=True))
            assert s.expand(dual-asc(n,1/Q))==0
            counts['dual_identity']+=1
            homogeneous=sum(c*Y**i*z**j for (i,j),c in s.Poly(H,Y,z).terms() if i+j==n)
            expected=(-1)**n*Q**(n*(n+1)//2)*sum(qbin(n,k,Q)*Y**k*z**(n-k)/Q**(n*k) for k in range(n+1))
            assert s.expand(homogeneous-expected)==0
            counts['homogeneous_part']+=1
            for j in range(1,n+1):
                residual=polynomials[n-j].subs(z,Q**j)
                collapse=H.subs(z,Q**(-j))
                # Normalization is irrelevant; compare monic spectral factors.
                assert s.Poly(collapse,Y).monic()==s.Poly(Y**j*residual,Y).monic()
                counts['collapse_factor']+=1
            for B in [s.Integer(0),s.Integer(-1),s.Rational(-1,7),s.Integer(-9)]:
                f=s.Poly(H.subs(Y,B),z)
                assert f.degree()==n
                assert s.gcd(f,f.diff()).degree()==0
                assert f.count_roots(0,s.oo)==n
                counts['sturm_norm']+=1
            q=1/Q
            C=s.expand(sum(poch(q**(-n),q,k)*poch(Y,q,k)/poch(q,q,k)*(-q**(n+1))**k*a**(n-k) for k in range(n+1)))
            assert s.expand(C-q**(n*(n+1)//2)*H.subs(z,-a))==0
            counts['q_charlier_transform']+=1
        monics=[s.Poly(H,Y).monic().as_expr() for H in polynomials]
        for k in range(1,7):
            b=Q**k*(1+z-z*Q**k*(1+Q))
            e=z*Q**(2*k-1)*(1-Q**k)*(1-z*Q**k)
            assert s.expand(monics[k+1]-(Y-b)*monics[k]+e*monics[k-1])==0
            counts['wall_recurrence']+=1
    print(json.dumps({'status':'PASS','arithmetic':'exact rational and polynomial arithmetic',
                      'purpose':'bounded normalization diagnostics, not the quantified proof',
                      'counts':counts},indent=2))

if __name__=='__main__':main()
