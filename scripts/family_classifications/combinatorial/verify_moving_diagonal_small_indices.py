#!/usr/bin/env python3
"""Exact standard-library replay of the four moving-diagonal seed inputs."""
from fractions import Fraction as Q
from math import comb, gcd, lcm
from pathlib import Path
import json
from verify_laguerre_small_seed_certificates import irreducible


def add(f,g):
    h=[Q(0)]*max(len(f),len(g))
    for i,c in enumerate(f): h[i]+=c
    for i,c in enumerate(g): h[i]+=c
    return h


def mul(f,g):
    h=[Q(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g): h[i+j]+=a*b
    return h


def power(f,n):
    h=[Q(1)]
    for _ in range(n): h=mul(h,f)
    return h


def taylor(s,n):
    a=[Q(1)]
    for j in range(1,n+1): a.append(a[-1]*(s+j-1)/j)
    return a


def determinant(M):
    M=[list(map(Q,row)) for row in M]
    ans=Q(1); n=len(M)
    for j in range(n):
        pivot=next((i for i in range(j,n) if M[i][j]),None)
        if pivot is None: return Q(0)
        if pivot!=j: M[j],M[pivot]=M[pivot],M[j];ans=-ans
        v=M[j][j];ans*=v
        for k in range(j,n):M[j][k]/=v
        for i in range(j+1,n):
            v=M[i][j]
            for k in range(j,n):M[i][k]-=v*M[j][k]
    return ans


def disc(f):
    n=len(f)-1; g=[i*f[i] for i in range(1,n+1)]
    F=f[::-1];G=g[::-1];rows=[]
    for j in range(n-1):rows.append([0]*j+F+[0]*(n-2-j))
    for j in range(n):rows.append([0]*j+G+[0]*(n-1-j))
    return (-1)**(n*(n-1)//2)*determinant(rows)/f[-1]


def valuation(x,p):
    assert x
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k


def hull(f,p):
    H=[]
    for i,x in enumerate(f):
        if not x:continue
        v=valuation(x,p)
        while len(H)>1:
            a,b=H[-2];c,d=H[-1]
            if (d-b)*(i-c)>=(v-d)*(c-a):H.pop()
            else:break
        H.append((i,v))
    return H


def modpoly(f,p):
    return [x.numerator*pow(x.denominator,-1,p)%p for x in f]


def main():
    expected=[
        [Q(2),Q(1)],
        [Q(8,3),Q(4,3),Q(1)],
        [Q(16,5),Q(8,5),Q(6,5),Q(1)],
        [Q(128,35),Q(64,35),Q(48,35),Q(8,7),Q(1)]
    ]
    expected_discs=[Q(1),Q(-80,9),Q(-25088,125),
                    Q(12230590464,1500625)]
    rows=[]
    for m in range(1,5):
        C=taylor(Q(1,2),m); f=[x/C[-1] for x in C]
        assert f==expected[m-1]
        assert disc(f)==expected_discs[m-1]
        # Independent original-series division by X-2.
        T=taylor(-Q(2*m+1,2),2*m+1);q=[Q(0)]*(2*m+1)
        q[-1]=T[-1]
        for j in range(2*m-1,-1,-1):q[j]=T[j+1]+2*q[j+1]
        assert T[0]+2*q[0]==0
        R=[v/q[-1] for v in q]
        # The folded product identity, expanded using only rational arithmetic.
        folded=[Q(0)]*(2*m+1)
        for k in range(m+1):
            term=[Q(0)]*(2*k)+[f[k]*4**(m-k)*v
                                       for v in power([-1,1],m-k)]
            folded=add(folded,term)
        assert folded==R
        lam_w=sum(f)/f[0]
        assert lam_w==Q((2*m+1)*comb(2*m,m),4**m)
        row=dict(m=m,fold=[str(v)for v in f],residual=[str(v)for v in R],
                 discriminant=str(disc(f)),norm_w=str(lam_w))
        if m==3:
            assert modpoly(f,11)==[1,6,10,1]
            assert irreducible(modpoly(f,11),11)
            row['irreducible_reduction_prime']=11
        if m==4:
            assert hull(C,2)==[(0,0),(4,-7)]
            e,d,c,b,_=f
            res=[4*c*e-b*b*e-d*d,b*d-4*e,-c,Q(1)]
            assert res==[Q(20480,1715),Q(-21504,1715),Q(-48,35),Q(1)]
            assert modpoly(res,13)==[8,2,12,1]
            assert irreducible(modpoly(res,13),13)
            row['resolvent']=[str(v)for v in res]
            row['irreducible_resolvent_prime']=13
            row['newton_polygon_at_two']=[[0,0],[4,-7]]
        if m>=2:
            p=3 if m==2 else 5;j=(p-1)//2
            translated=[(-1)**k*sum(f[t]*comb(t,k)
                                    for t in range(k,m+1))
                        for k in range(m+1)]
            assert hull(translated,p)==[(0,0),(j,-1),(m,0)]
            e=lcm(j,m-j);value=e//j
            assert value==(m-j)//gcd(m,j)==1
            row['w_packet']=dict(prime=p,j=j,ramification=e,
                                  normalized_valuation_vector=[1]*j+[0]*(m-j))
        rows.append(row)
    out=dict(passed=True,indices=4,cases=rows,
             description='Four seed identities and discriminants; cubic and resolvent Frobenius tests; quartic irreducible 2-adic edge; three primitive square-kernel packets.')
    path=Path(__file__).with_name('moving_diagonal_small_indices_verification.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: four moving-diagonal seeds, all exact identities and discriminants, two irreducible cubic reductions, one primitive quartic edge, three normalized square packets.')


if __name__=='__main__':main()
