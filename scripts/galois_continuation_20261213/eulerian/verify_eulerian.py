#!/usr/bin/env python3
"""Exact proof identities; finite ranges are diagnostics, not uniform proofs."""
from fractions import Fraction
from pathlib import Path
import json
import sympy as sp

x,r,t,eta=sp.symbols('x r t eta')
C={1:sp.Integer(1)}
for n in range(1,13):
    C[n+1]=sp.Poly((1+r*n*x)*C[n]+x*(1-x)*sp.diff(C[n],x),x,r).as_expr()
identities=0
for n in range(2,14):
    D=n-1
    assert C[n].subs(x,0)==1 and C[n].subs(r,0)==1
    assert sp.expand(C[n].subs(x,1)-sp.prod(1+j*r for j in range(1,D+1)))==0
    assert sp.expand(sp.Poly(C[n],x).LC()-sp.prod(1+(r-1)*j for j in range(1,D+1)))==0
    identities+=4
bases={2:(1-x)**2,3:(1-x)**2*(1-sp.Rational(5,3)*x),4:(1-x)**2*(33*x*x-36*x+8)/8}
for j,f in bases.items():
    assert sp.expand(C[j+1].subs(r,-sp.Rational(1,j))-f)==0
sturm_checks=0
for j in (2,3,4):
    f=sp.Poly(bases[j],x)
    for n in range(j+1,31):
        if n>j+1:
            f=sp.Poly((1-sp.Rational(n-1,j)*x)*f.as_expr()+x*(1-x)*f.diff().as_expr(),x)
        quotient,rem=sp.div(f,sp.Poly((1-x)**2,x))
        assert rem.is_zero and quotient.eval(0)==1 and quotient.eval(1)!=0
        if quotient.degree()>0:
            assert sp.gcd(quotient,quotient.diff()).degree()==0
            assert quotient.count_roots(0,1)==quotient.degree()
        sturm_checks+=1
disc3=sp.factor(sp.discriminant(C[3],x))
disc4=sp.factor(sp.discriminant(C[4],x))
assert sp.expand(disc3-4*r*(2*r+1))==0
q=181*r*r-26*r-27
assert sp.expand(disc4-4*r*r*(2*r+1)*(3*r+1)*q)==0
branch=(2*r+1)*(3*r+1)*q
assert sp.gcd(branch,sp.diff(branch,r))==1
assert sp.gcd(branch,r*(2*r-1)*(3*r-2))==1
assert sp.discriminant(q,r)==20224
residue_checks=0
for d in range(1,101):
    for a in range(d):
        for e in (0,1):
            if a==e==0:continue
            u,v=Fraction(a,d),Fraction(e,2)
            support=tuple(i for i,z in enumerate((-u+v,-u,v,2*u)) if z.denominator!=1)
            if len(support)<=2:
                assert (e==1 and a==0 and support==(0,2)) or (d%2==0 and a==d//2 and ((e==0 and support==(0,1)) or (e==1 and support==(1,2))))
            residue_checks+=1
N=1/(r*(2*r-1));S=r*(2*r+1)
for lam,mu,E,expr in (
    (0,-sp.Rational(1,2),2*eta,S/((r+sp.Rational(1,2))**2*t**2)),
    (0,sp.Rational(1,2),2*eta,4*eta**2*t**2*(r-sp.Rational(1,2))**2*N),
    (-sp.Rational(1,2),sp.Rational(1,2),eta,N*S/t**2),
):
    R=(lam-mu*eta*t*t)/(1-eta*t*t)
    assert sp.cancel(expr.subs(r,R)-E)==0
R=(t*t+1)/(2*(t*t-1))
F=sp.cancel(C[3].subs({x:x*x,r:R})*(t*t-1)**2)
assert sp.expand(F-((t*t+1)*x**4+2*(t**4-1)*x*x+(t*t-1)**2))==0
out={
 'proof_inputs':{'starting_identities':3,'discriminant_identities':2,'visible_constant_identities':3},
 'diagnostics':{'recurrence_identity_checks':identities,'sturm_checks_through_index_30':sturm_checks,'character_residue_checks_d_le_100':residue_checks},
 'scope':'Uniform conclusions use the written inductive and field-theoretic proofs, not finite diagnostic ranges.',
 'result':'passed'}
Path(__file__).with_name('eulerian_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
