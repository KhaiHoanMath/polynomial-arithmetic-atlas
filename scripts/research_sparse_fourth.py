#!/usr/bin/env python3
"""Exact checks for the Perron extensions and semilinear Frobenius argument.

The infinite group theorem is proved in sparse-perron.html. These checks
verify its normalization, Eisenstein/different computations, and inertia
elimination identities; they are not substituted for the local-global proof.
"""
from math import comb, gcd
import sympy as sp

X = sp.symbols('X')


def valuation(a, p):
    if not a:
        return float('inf')
    a = abs(int(a))
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v


def check_local_calculations():
    count = 0
    for p in sp.primerange(5, 100):
        for k in range(-2*p, 2*p + 1):
            if k % p in (0, p-1):
                continue
            c = p*k
            # Coefficients of f(Y-1), in increasing degree order.
            coeff = [comb(p,j)*(-1)**(p-j) for j in range(p+1)]
            coeff[0] += 1-c
            coeff[1] += c
            assert coeff[0] == -p*k
            assert coeff[1] == p*(k+1)
            assert valuation(coeff[0], p) == valuation(coeff[1], p) == 1
            assert coeff[p] == 1
            assert all(valuation(z,p) >= 1 for z in coeff[:-1])
            # pi has normalized valuation 1, and v_E(p)=p.
            terms = [p*valuation(j*coeff[j],p)+j-1 for j in range(1,p+1)]
            assert terms[0] == p and all(v > p for v in terms[1:])
            disc = (-1)**((p-1)//2)*(p**p+(p-1)**(p-1)*c**p)
            assert valuation(disc,p) == p
            assert disc % 2 == 1
            # Doud's reduced fraction n=(p-1)(1+d/t).
            d = (p-(p-1))//gcd(p,p-1)
            t = (p-1)//gcd(p,p-1)
            assert (d,t)==(1,p-1)
            count += 1
    return count


def check_resultants_and_reciprocals():
    count = 0
    for p in (5,7,11,13,17,19):
        for k in (-3,-2,1,2,3,p+1):
            if k % p in (0,p-1):
                continue
            c=p*k
            f=sp.Poly(X**p+c*X+1,X)
            expected=(-1)**((p-1)//2)*(p**p+(p-1)**(p-1)*c**p)
            assert int(f.discriminant())==expected
            assert sp.expand(p*f.as_expr()-X*f.diff().as_expr())==(p-1)*c*X+p
            for eps in (-1,1):
                A=eps*c
                original=X**p+A*X**(p-1)+eps
                reciprocal=sp.expand(eps*X**p*original.subs(X,1/X))
                assert reciprocal==X**p+c*X+eps
            count += 1
    return count


def check_non_p_residue_clusters():
    count=0
    for p in (5,7,11,13,17):
        for k in (1,2,3,p+1):
            if k % p in (0,p-1):
                continue
            f=sp.Poly(X**p+p*k*X+1,X)
            for ell in sp.primerange(2,100):
                if ell==p:
                    continue
                bar=f.set_modulus(ell)
                common=bar.gcd(bar.diff())
                assert common.degree()<=1
                if common.degree()==1:
                    assert ell!=2
                    assert bar.diff().diff().rem(common).degree()==0
                    assert bar.diff().diff().rem(common).as_expr()!=0
                if ((p-1)*p*k)%ell==0:
                    assert common.degree()==0
                count += 1
    return count


def check_semilinear_frobenius():
    """Independently enumerate PΓL_2(F_16), testing the one-fixed-point lemma."""
    q,e,modulus=16,4,0b10011
    def mul(a,b):
        v=0
        while b:
            if b&1:v^=a
            b>>=1;a<<=1
            if a&q:a^=modulus
        return v
    multiplication=[[mul(a,b) for b in range(q)] for a in range(q)]
    def power(a,n):
        v=1
        while n:
            if n&1:v=multiplication[v][a]
            a=multiplication[a][a];n>>=1
        return v
    inv=[0]+[power(a,q-2) for a in range(1,q)]
    counts={1:0,2:0,4:0}
    matrices=[]
    # Canonical representatives: c=1, or c=0 and a=1.
    for a in range(q):
        for b in range(q):
            for d in range(q):
                if multiplication[a][d]!=b:
                    matrices.append((a,b,1,d))
    for b in range(q):
        for d in range(1,q):matrices.append((1,b,0,d))
    assert len(matrices)==q*(q*q-1)
    for s in range(e):
        r=e//gcd(e,s)
        frobenius=[power(x,2**s) for x in range(q)]
        for a,b,c,d in matrices:
            permutation=[]
            for x in frobenius:
                num=multiplication[a][x]^b
                den=multiplication[c][x]^d
                permutation.append(q if den==0 else multiplication[num][inv[den]])
            permutation.append(q if c==0 else multiplication[a][inv[c]])
            assert len(set(permutation))==q+1
            if sum(i==j for i,j in enumerate(permutation))!=1:continue
            seen=set();lengths=[]
            for x in range(q+1):
                if x in seen:continue
                y=x;length=0
                while y not in seen:
                    seen.add(y);length+=1;y=permutation[y]
                lengths.append(length)
            assert sorted(lengths)==[1]+[2*r]*(q//(2*r))
            counts[r]+=1
    assert all(counts.values())
    return counts


def check_dyadic_degree_polygons():
    count=0
    for e in range(2,11):
        n=2**e
        for c in range(-38,39,4):
            if abs(c)<3:continue
            assert c%4==2
            constant=2-c
            assert valuation(constant,2)>=2
            assert valuation(c-n,2)==1
            for j in range(2,n):
                assert valuation(comb(n,j),2)>=1
                assert valuation(comb(n,j),2)*(n-1)>n-j
            count+=1
    return count


if __name__=='__main__':
    print('Perron local coefficient and discriminant checks:',check_local_calculations())
    print('Independent resultant and reciprocal checks:',check_resultants_and_reciprocals())
    print('Non-p repeated-root checks:',check_non_p_residue_clusters())
    print('Semilinear one-fixed-point counts in PΓL_2(F_16):',check_semilinear_frobenius())
    print('Two-power degree Newton polygons:',check_dyadic_degree_polygons())
