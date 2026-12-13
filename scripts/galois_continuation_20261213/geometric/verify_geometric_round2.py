"""Exact diagnostics for the four geometric round-two proofs.

The unbounded statements are proved in the Markdown notes. No numerical
experiment is used to replace a relation calculation or a branch proof.
"""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sympy as S
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.polys.numberfields import galois_group

X,Y,t,s,u,q,B,a = S.symbols('X Y t s u q B a')


def laguerre(n, Y=Y, parameter=s):
    return S.expand(sum((-1)**(n+j)*S.binomial(n,j)*
        S.prod(parameter+k for k in range(j+1,n+1))*Y**j
        for j in range(n+1)))


def is_rational_square(expr):
    coefficient,factors=S.factor_list(S.cancel(expr))
    coefficient=S.Rational(coefficient)
    if coefficient < 0:
        return False
    return (S.integer_nthroot(int(coefficient.p),2)[1] and
            S.integer_nthroot(int(coefficient.q),2)[1] and
            all(e%2==0 for f,e in factors))


def check_laguerre():
    count=0
    for n in range(2,7):
        poly=laguerre(n)
        expected=S.prod(j**j*(s+j)**(j-1) for j in range(2,n+1))
        assert S.factor(S.discriminant(poly,Y)-expected)==0
        count+=1
    classes={2:s+2,3:3*(s+2),4:3*(s+2)*(s+4),
             5:15*(s+2)*(s+4)}
    for n,value in classes.items():
        disc=S.discriminant(laguerre(n),Y)
        assert is_rational_square(disc/value)
    for n,value in {2:s+1,3:3*(s+1)*(s+3),4:3*(s+1)*(s+3)}.items():
        norm=S.prod(s+j for j in range(1,n+1))
        assert is_rational_square(norm*S.discriminant(laguerre(n),Y)/value)
    j,k=S.symbols('j k')
    R=(-j+k*u)/(1-u)
    assert S.cancel((R+j)*(R+k)-(k-j)**2*u/(1-u)**2)==0
    w=1-u
    f4=w**4*X**4-8*w**3*X**3+12*(1+u)*w**2*X**2-16*u*(1+u)*w*X+4*u*(1+u)*(3*u-1)
    f5=w**5*X**5-5*(3-u)*w**4*X**4+20*(3-u)*w**3*X**3-20*(1+u)*(3-u)*w**2*X**2+20*u*(1+u)*(3-u)*w*X-4*u*(3*u-1)*(1+u)*(3-u)
    for n,f in [(4,f4),(5,f5)]:
        assert S.cancel(f-w**n*laguerre(n,X,(-2+4*u)/w))==0
        eta=3 if n==4 else 15
        specialization=S.Poly(S.expand(f.subs(u,eta)),X).primitive()[1]
        G,_=galois_group(specialization)
        assert G.order()==(12 if n==4 else 60)
    for b in range(1,17):
        A=S.expand(sum((-1)**j*S.binomial(b,2*j)*t**(b-2*j)
                       for j in range(b//2+1)))
        C=S.expand(sum((-1)**j*S.binomial(b,2*j+1)*t**(b-2*j-1)
                       for j in range((b-1)//2+1)))
        assert S.gcd(A,C)==1
        assert S.expand(S.diff(A,t)*C-A*S.diff(C,t)-b*(t*t+1)**(b-1))==0
        assert S.expand((A-S.I*C)*(t+S.I)**b-(A+S.I*C)*(t-S.I)**b)==0
    return dict(discriminants=count,quadratic_squareclasses=7,
                regular_alternating_specializations=[12,60],
                nonrational_branch_maps=16)


def quartic_action(u,v0,v1,swap):
    return tuple(4*(i^swap)+(u*j+(v0 if i==0 else v1))%4
                 for i in range(2) for j in range(4))


def check_quaternion_twists():
    geometric=[]
    for v0 in range(4):
        for v1 in range(4):
            for swap in range(2):
                if (v0+v1+2*swap)%4==0:
                    geometric.append(Permutation(quartic_action(1,v0,v1,swap)))
    G=PermutationGroup(geometric)
    assert G.order()==8 and G.is_transitive()
    assert Counter(int(g.order()) for g in geometric)=={1:1,2:1,4:6}
    result=[]
    for eta,relative,smod in [(1,1,4),(4,2,2),(2,4,1),(-4,1,4)]:
        coeff,factors=S.factor_list(X**4-eta,X,extension=S.I)
        assert len(factors)==4//relative
        assert all(S.degree(f,X)==relative and e==1 for f,e in factors)
        permutations=[]
        for unit in (1,3):
            residue=3 if eta==-4 and unit==3 else 0
            for v0 in range(4):
                for v1 in range(4):
                    for swap in range(2):
                        if (v0+v1+2*swap-residue)%smod==0:
                            permutations.append(Permutation(quartic_action(unit,v0,v1,swap)))
        A=PermutationGroup(permutations)
        assert A.order()==len(permutations)==64//smod
        result.append(dict(eta=eta,constant_degree=2*relative,
                           arithmetic_order=int(A.order())))
    return result


def check_q_seed():
    P=(Y-a)*(Y-q*a)-(1-q)
    N=S.expand(P.subs(Y,B))
    assert S.expand(S.discriminant(P,Y)-((1-q)**2*a*a+4*(1-q)))==0
    assert S.expand(S.discriminant(N,a)-(q-1)*((q-1)*B*B-4*q))==0
    a0=(1+q)*B/(2*q)
    curve=B*B/(B*B-4)
    assert S.cancel((N-q*(a-a0)**2).subs(q,curve))==0
    assert S.cancel(2*B-(1+q)*a0+B*(q-1)**2/(2*q))==0
    assert S.cancel((N.subs(a,0)-(q+1)**2/(q-1)).subs(q,curve))==0
    astar=(1+q)*B/q
    assert S.cancel(2*B-(1+q)*astar+B*(q*q+1)/q)==0
    relations=0
    for d in range(1,97):
        lattice=[(e,f) for e in range(d) for f in range(d)
                 if 2*e%d==0 and 2*f%d==0 and (e+f)%d==0]
        expected=[(0,0)] if d%2 else [(0,0),(d//2,d//2)]
        assert lattice==expected
        relations+=1
    examples=[(X**6-7*X**3+11,36),(3*X**4+2*X**2-9,8),
              (36*X**4-92*X**2+9,4),(X**4-3,8),(X**6-3,12)]
    for f,order in examples:
        G,_=galois_group(f,X)
        assert G.order()==order
    assert S.expand(3*P.subs({Y:1+X**2,q:-S.Rational(1,3),a:t})-
                    (3*X**4+(6-2*t)*X**2-(t+1)**2))==0
    return dict(symbolic_identities=7,exact_relation_modules=relations,
                independent_specialization_orders=[order for f,order in examples])


def check_minus_one():
    previous,current=S.Integer(1),Y-a
    A=Y*Y-a*a-2
    for n in range(1,25):
        expected=A**(n//2)*(Y-a if n%2 else 1)
        assert S.expand(current-expected)==0
        following=S.expand((Y-a*(-1)**n)*current-(1-(-1)**n)*previous)
        previous,current=current,following
    for d in range(1,13):
        for b in range(1,13):
            h=gcd(d,b)
            product=S.prod(t**((b//h)*S.totient(e))*
                           S.cyclotomic_poly(e,X**(d//h)/t**(b//h))
                           for e in S.divisors(h))
            assert S.expand(product-X**d+t**b)==0
    return dict(periodic_factorizations=24,binomial_factorizations=144)


def check_chebyshev():
    for b in range(1,25):
        T=S.chebyshevt(b,t)
        assert S.gcd(T,S.diff(T,t))==1
        if b%2:
            assert T.subs(t,-1)==-1
            assert S.diff(T,t).subs(t,-1)==b*b
        else:
            assert S.expand(T+1-2*S.chebyshevt(b//2,t)**2)==0
        z=S.symbols('z')
        assert S.cancel(T.subs(t,(z+1/z)/2)-(z**b+z**(-b))/2)==0
    G,_=galois_group(X**4-6*X**2+6,X)
    assert G.order()==8
    G,_=galois_group(X**4-2,X)
    assert G.order()==8
    return dict(chebyshev_identities=24,arithmetic_specialization_orders=[8,8])


def main():
    result=dict(status='passed',laguerre=check_laguerre(),
                quaternion_twists=check_quaternion_twists(),
                quadratic_q_seed=check_q_seed(),minus_one=check_minus_one(),
                chebyshev=check_chebyshev())
    Path(__file__).with_name('geometric_round2_checks.json').write_text(
        json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
