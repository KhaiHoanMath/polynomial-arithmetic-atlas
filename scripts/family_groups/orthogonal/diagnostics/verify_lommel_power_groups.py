#!/usr/bin/env python3
"""Exact identity/degeneration diagnostics for four all-power Lommel proofs."""
import json
from pathlib import Path
import sympy as sp

X,Y,Z,a,A,t=sp.symbols("X Y Z a A t")

def g(n,order=a):
    return sp.Poly(sum(
        (-1)**j*sp.binomial(n-j,j)*sp.rf(order+j,n-2*j)*Y**j
        for j in range(n//2+1)
    ).expand(),Y).as_expr()

hm,h=sp.Integer(0),sp.Integer(1)
cluster_count=0
for n in range(25):
    formula=sp.expand(sum(
        (-1)**j*sp.binomial(n-j,j)*sp.rf(a+j,n-2*j)*(2*X)**(n-2*j)
        for j in range(n//2+1)
    ))
    assert sp.expand(h-formula)==0
    if n>=2:
        m=n//2
        G=g(n)
        for k in range(1,m+1):
            B=g(n-2*k,k+1)
            assert sp.expand(G.subs(a,1-k)-(-Y)**k*B)==0
            assert sp.degree(G.subs(a,1-k),Y)==m
            assert B.subs(Y,0)!=0
            assert sp.gcd(sp.Poly(B,Y),sp.Poly(sp.diff(B,Y),Y)).degree()==0
            assert sp.diff(sp.rf(a,n),a).subs(a,1-k)!=0
            cluster_count+=1
    hm,h=h,sp.expand(2*X*(a+n)*h-hm)

q_limit_checks=0
for d in [1,2,3,5]:
    q=1-t**d;c=1-a*t**d
    for j in range(1,13):
        den1=sp.Poly((1-c*q**(j-1)).expand(),t)
        den2=sp.Poly((1-c*q**j).expand(),t)
        assert min(mon[0] for mon,_ in den1.terms())==d
        assert min(mon[0] for mon,_ in den2.terms())==d
        assert den1.coeff_monomial(t**d)==a+j-1
        assert den2.coeff_monomial(t**d)==a+j
        classical_num=c*q**(j-1)
        if j%2:
            s=(j-1)//2;evenodd_num=q**s
        else:
            s=j//2;evenodd_num=c*q**(3*s-1)
        assert classical_num.subs(t,0)==1
        assert evenodd_num.subs(t,0)==1
        q_limit_checks+=2

def at_zero(expr):
    num,den=sp.fraction(sp.cancel(expr))
    pn,pd=sp.Poly(num,t),sp.Poly(den,t)
    vn=min(mon[0] for mon,_ in pn.terms())
    vd=min(mon[0] for mon,_ in pd.terms())
    assert vn>=vd
    return sp.Integer(0) if vn>vd else sp.cancel(pn.coeff_monomial(t**vn)/pd.coeff_monomial(t**vd))

ri_coefficient_checks=0
for n in range(1,13):
    for d in [1,2,3]:
        q=t**d;c=A*t**(d*(1-n))
        Sm,S=sp.Integer(0),sp.Integer(1)
        for j in range(n):
            f0=c*q**j/(1-c*q**j)
            fprev=c*q**(j-1)/(1-c*q**(j-1))
            b_lim=at_zero(f0)
            a_lim=at_zero(f0*fprev)
            assert sp.cancel(b_lim-(-1 if j<n-1 else A/(1-A)))==0
            assert sp.cancel(a_lim-(1 if j<n-1 else -A/(1-A)))==0
            ri_coefficient_checks+=2
            Sm,S=S,sp.cancel((Z-b_lim)*S-Z*a_lim*Sm)
        target=sum(Z**j for j in range(1,n+1))-A/(1-A)
        assert sp.cancel(S-target)==0
    Gn=sum(Z**j for j in range(1,n+1))
    assert sp.gcd(sp.Poly(Gn,Z),sp.Poly(sp.diff(Gn,Z),Z)).degree()==0
    assert sp.gcd(sp.Poly(Gn+1,Z),sp.Poly(sp.diff(Gn,Z),Z)).degree()==0
    if n>=2:
        assert sp.gcd(sp.Poly(sp.diff(Gn,Z),Z),sp.Poly(sp.diff(Gn,Z,2),Z)).degree()==0
        H=Gn+1
        assert sp.expand(H+(Z-1)*sp.diff(H,Z)-(n+1)*Z**n)==0

out={
    "purpose":"Exact diagnostics supporting a symbolic all-index proof",
    "sympy_version":sp.__version__,
    "classical_recurrence_degrees":"0 through 24",
    "classical_cluster_checks":cluster_count,
    "parity_q_coefficient_limits":q_limit_checks,
    "type_ri_coefficient_limits":ri_coefficient_checks,
    "type_ri_degrees":"1 through 12, powers 1,2,3",
    "all_passed":True,
}
Path(__file__).with_name("lommel_power_verification.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out))

