#!/usr/bin/env python3
"""Exact transcription checks for fixed_base_q_families.md.

These checks are not the all-index proofs; the companion text contains those.
Run with Python 3 and SymPy. No network or numerical root finding is used.
"""
import json
from functools import lru_cache
from pathlib import Path
import sympy as s

Y,A,C,a,b,q,t=s.symbols('Y A C a b q t')
checks={}

@lru_cache(None)
def gb(n,k):
    if k<0 or k>n:return s.Integer(0)
    if k==0 or k==n:return s.Integer(1)
    return s.expand(gb(n-1,k-1)+q**k*gb(n-1,k))

def poch(z,Q,k):
    return s.prod(1-z*Q**j for j in range(k))

def lam(n,k,Q):
    return (-1)**k*Q**(k*(k-1)//2-(n-1)*k)*gb(n,k).subs(q,Q)

def J(n,Q):
    return s.expand(sum(lam(n,k,Q)*poch(C,Q,k)*poch(A*Q**k,Q,n-k)*Y**k for k in range(n+1)))

def U(n,Q):
    old,new=s.Integer(1),Y-a-1
    if n==0:return old
    for j in range(1,n):old,new=new,s.expand((Y-(a+1)*Q**j)*new+a*Q**(j-1)*(1-Q**j)*old)
    return new

def U_sum(n,Q):
    return s.expand(sum(gb(n,k).subs(q,Q)*(-a)**(n-k)*Q**((n-k)*(n-k-1)//2)*s.prod(Y-Q**j for j in range(k)) for k in range(n+1)))

def K(n,Q):
    return s.expand(sum(lam(n,k,Q)*poch(-a*Q**n,Q,k)*Y**k for k in range(n+1)))

def root_reduce(expr,ell):
    """Reduce Laurent q coefficients modulo Phi_ell, with q^ell=1 first."""
    expr=s.expand(expr)
    collapsed=0
    for term in s.Add.make_args(expr):
        e=term.as_powers_dict().get(q,s.Integer(0))
        assert e.is_Integer
        collapsed+=term/q**e*q**(int(e)%ell)
    poly=s.Poly(s.expand(collapsed),Y,A,C,a,b)
    phi=s.Poly(s.cyclotomic_poly(ell,q),q)
    return all(s.rem(s.Poly(coef,q),phi).is_zero for coef in poly.coeffs())

count=0
for n in range(0,9):
    assert s.expand(U(n,q)-U_sum(n,q))==0
    count+=1
checks['ASC_I_finite_sum_recurrence']=count

count=0
for ell in range(1,7):
    for n in sorted(set([ell,ell+1,2*ell,2*ell+1])):
        if n>9:continue
        m,r=divmod(n,ell)
        assert root_reduce(J(n,q)-(1-A**ell-(1-C**ell)*Y**ell)**m*J(r,q),ell)
        assert root_reduce(K(n,q)-(1-(1-(-a)**ell)*Y**ell)**m*K(r,q),ell)
        assert root_reduce(U(n,q)-(Y**ell-a**ell-1)**m*U(r,q),ell)
        count+=3
checks['root_unity_block_identities']=count

count=0
for n in range(2,12):
    assert s.expand(U(n,s.Integer(0))-Y**(n-2)*(Y-1)*(Y-a))==0
    count+=1
checks['ASC_I_q_zero']=count

def wall(n,x,shape,Q):
    return sum(lam(n,k,Q)*x**k/poch(shape*Q,Q,k) for k in range(n+1))

def qlag(n,x,shape,Q):
    return sum(lam(n,k,Q)/Q**k*poch(-x,Q,k)*(shape*Q**(n+1))**k for k in range(n+1))/poch(Q,Q,n)

def qchar(n,x,shape,Q):
    return sum(lam(n,k,Q)/Q**k*poch(x,Q,k)*(-Q**(n+1)/shape)**k for k in range(n+1))

count=0
for Q in [s.Rational(1,2),s.Integer(2),s.Integer(-2),s.Rational(3,2)]:
    for n in range(1,6):
        assert s.cancel(wall(n,Y,1/A,1/Q)-poch(Q,Q,n)/poch(A*Q,Q,n)*qlag(n,-Y,A,Q))==0
        assert s.cancel(qchar(n,-Y,-1/A,Q)-poch(Q,Q,n)*qlag(n,Y,A,Q))==0
        count+=2
checks['Wall_qLaguerre_qCharlier_transfers']=count

count=0
for n in range(1,8):
    W=sum(lam(n,k,q)*poch(A*q**k,q,n-k)*Y**k for k in range(n+1))
    P=s.Poly(s.expand(W),A,Y)
    top=sum(c*A**m[0]*Y**m[1] for m,c in P.terms() if sum(m)==n)
    expected=(-1)**n*q**(n*(n-1)//2)*sum(gb(n,k)*q**((1-n)*k)*A**(n-k)*Y**k for k in range(n+1))
    assert s.expand(top-expected)==0
    count+=1
checks['Wall_homogeneous_limit']=count

def big(n,Q):
    old,new=s.Integer(1),Y-a
    if n==0:return old
    for j in range(1,n):old,new=new,s.expand((Y-a*Q**j)*new-(1-Q**j)*old)
    return new

count=0
for Q in [s.Integer(2),s.Integer(-2),s.Rational(1,2),s.Rational(3,2)]:
    for n in range(2,9):
        f=big(n,Q)
        es=[Q**(-j) for j in range(n-1)]+[-sum(Q**(-j) for j in range(n-1))]
        for j,e in enumerate(es):
            subst=s.expand(f.subs(Y,a*Q**j+e/a))
            assert subst.coeff(a,n-2)==0
            count+=1
checks['big_qHermite_second_Laurent_coefficient']=count

count=0
for n in range(1,13):
    assert s.expand(big(n,s.Integer(1))-(Y-a)**n)==0
    m,r=divmod(n,2)
    assert s.expand(big(n,s.Integer(-1))-(Y-a)**r*(Y*Y-a*a-2)**m)==0
    count+=2
checks['big_qHermite_exceptional_bases']=count

g=(t*t+8)/(2*t)
aroot=(t*t+4)/(2*t)
assert s.cancel(big(2,s.Integer(2)).subs({Y:g,a:aroot}))==0
checks['explicit_rational_counterexample']=1

def chihara(n,Q):
    old,new=s.Integer(1),Y-a-b
    if n==0:return old
    for j in range(1,n):
        old,new=new,s.expand((Y-(a+b)*Q**j)*new-(1-Q**j)*(1-a*b*Q**(j-1))*old)
    return new

count=0
z=s.symbols('z')
for n in range(1,9):
    m,r=divmod(n,2)
    assert s.expand(chihara(n,s.Integer(1))-(Y-a-b)**n)==0
    assert s.expand(chihara(n,s.Integer(-1))-(Y-a-b)**r*(Y**2-a**2-b**2-2)**m)==0
    assert s.expand(chihara(n,s.Integer(1)).subs({a:a*z,b:a/z},simultaneous=True)
                    -(Y-a*(z+1/z))**n)==0
    assert s.expand(chihara(n,s.Integer(-1)).subs({a:a*z,b:a/z},simultaneous=True)
                    -(Y-a*(z+1/z))**r*(Y**2-a**2*(z*z+z**-2)-2)**m)==0
    count+=4
checks['ASC_qMeixnerPollaczek_exceptional_bases']=count

count=0
for n in range(0,8):
    rhs=sum(gb(n,k)*poch(a*z,q,k)*z**(n-2*k) for k in range(n+1))
    assert s.expand(big(n,q).subs(Y,z+1/z)-rhs)==0
    conv=sum(gb(n,k)*(-b)**k*q**(k*(k-1)//2)*big(n-k,q) for k in range(n+1))
    assert s.expand(chihara(n,q)-conv)==0
    count+=2
checks['all_complex_base_finite_identities']=count

count=0
for ell in range(1,9):
    D=s.expand(2*s.chebyshevt(ell,Y/2))
    assert root_reduce(big(ell,q)-(D-a**ell),ell)
    assert root_reduce(chihara(ell,q)-(D-a**ell-b**ell),ell)
    count+=2
checks['all_root_unity_Chebyshev_blocks']=count

count=0
for Q in [s.Integer(2),s.Integer(-2),s.Rational(1,2)]:
    for n in range(2,7):
        for j in range(n):
            eta=a*Q**j+a**-1*Q**-j
            bulk=s.Poly(s.expand(a**n*big(n,Q).subs(Y,eta)),a)
            assert bulk.degree()==2*j
            den=s.prod(Q**j-Q**i for i in range(n) if i!=j)
            rr=2*(n-j)-1
            cexpected=gb(n,j).subs(q,Q)*Q**(-j*rr)/poch(Q,Q,n-1-j)
            assert s.cancel(bulk.LC()/den-cexpected)==0
            count+=1
checks['different_order_root_corrections']=count

result={'status':'PASS','checks':checks,'total_exact_identities':sum(checks.values()),'proof_role':'Transcription diagnostics only; all-index proofs are in the companion markdown.'}
out=Path(__file__).with_name('fixed_base_q_verification.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
