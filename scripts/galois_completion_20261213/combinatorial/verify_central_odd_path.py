#!/usr/bin/env python3
"""Exact finite diagnostics; the all-degree result is the written proof."""
from math import factorial,gcd,lcm
from pathlib import Path
import json,time
import sympy as s
from sympy.combinatorics import Permutation,PermutationGroup
X,T,Z=s.symbols('X T Z')

def polynomials(n):
    p=[s.Integer(1),X]
    while len(p)<=n:p.append(s.expand(X*p[-1]-p[-2]))
    return p

def identities():
    p=polynomials(49);counts=dict(determinants=0,factorizations=0,derivatives=0,
      differential_equations=0,rational_differential_identities=0,fibers=0,shift_values=0)
    for n in range(2,26):
        d,q=p[n]-p[n-2],p[n-1]
        assert s.expand(p[2*n-1]-q*d)==0
        counts['factorizations']+=1
        prev,cur=s.Integer(1),X
        for vertex in range(2,2*n):prev,cur=cur,s.expand((X-(T if vertex==n else 0))*cur-prev)
        assert s.expand(cur-q*(d-T*q))==0
        counts['determinants']+=1
        assert s.expand(s.diff(d,X)-n*q)==0
        counts['derivatives']+=1
        assert s.expand((4-X**2)*s.diff(d,X,2)-X*s.diff(d,X)+n*n*d)==0
        counts['differential_equations']+=1
        assert s.expand((4-X**2)*(s.diff(d,X)*q-d*s.diff(q,X))-n*(4-X**2)*q*q-n*d*d+X*d*q)==0
        counts['rational_differential_identities']+=1
        assert s.gcd(d,q)==s.gcd(d,s.diff(d,X))==s.gcd(q,s.diff(q,X))==1
        counts['fibers']+=1
        for b in [-1,0,1]:
            pv,qv=d.subs(X,b),q.subs(X,b)
            assert (pv==0)==(b==0 and n%2==1)
            assert (qv==0)==((b==0 and n%2==0) or (b!=0 and n%3==0))
            if pv==0:assert (-1)**(n+1)*qv==(-1)**((n-1)//2)
            if qv==0:assert (-1)**n*pv==(2 if b==1 else 2*(-1)**(n//(2 if b==0 else 3)))
            counts['shift_values']+=1
    return counts

def discriminants():
    p=polynomials(12);result=[]
    for n in range(2,13):
        d=s.Poly(s.discriminant(p[n]-p[n-2]-T*p[n-1],X),T)
        assert d.degree()==2*n-2 and d.gcd(d.diff()).degree()==0 and d.eval(0)!=0
        result.append(dict(n=n,degree=d.degree(),squarefree=True))
    return result

def perm(n,d,pi,c,e):
    return Permutation([d*pi[i]+(c*j+e[i])%d for i in range(n) for j in range(d)])

def geom_generators(n,d,h):
    pi=list(range(n));zero=[0]*n;result=[]
    for i in range(n-1):
        sigma=pi.copy();sigma[i],sigma[i+1]=sigma[i+1],sigma[i]
        result.append(perm(n,d,sigma,1,zero))
        e=zero.copy();e[i]=1;e[-1]=-1
        result.append(perm(n,d,pi,1,e))
    e=zero.copy();e[-1]=h;result.append(perm(n,d,pi,1,e))
    return result

def chi(epsilon,c):return (-1)**((c*c-1)//8+((c-1)//2 if epsilon==-2 else 0))

def groups():
    result=[]
    for n in [2,3,4]:
      for d in [1,2,3,4,6,8,12,16]:
        for h in ([1,d] if d>1 else [1]):
          base=geom_generators(n,d,h);geo=PermutationGroup(base);go=factorial(n)*d**n//h
          assert geo.order()==go and geo.is_transitive()
          for epsilon in [1,-1]:
            ell=d if epsilon==1 else lcm(d,2*h);gens=base.copy()
            for c in range(1,ell+1):
                if gcd(c,ell)!=1:continue
                e=[0]*n
                if epsilon==-1:e[0]=((c-1)//2)%h
                gens.append(perm(n,d,list(range(n)),c,e))
            arith=PermutationGroup(gens);degree=int(s.totient(ell))
            assert arith.order()==go*degree
            result.append(dict(case='numerator_or_ordinary',n=n,d=d,h=h,epsilon=epsilon,
                               geometric_order=go,arithmetic_order=arith.order(),constant_degree=degree))
        base=geom_generators(n,d,d);go=factorial(n)*d**(n-1)
        for epsilon in [2,-2]:
            gens=base.copy();kappa=2 if d%8==0 else 1
            e=[0]*n;e[0]=kappa;gens.append(perm(n,d,list(range(n)),1,e))
            for c in range(1,d+1):
                if gcd(c,d)!=1:continue
                e=[0]*n
                if kappa==2:e[0]=int(chi(epsilon,c)==-1)
                gens.append(perm(n,d,list(range(n)),c,e))
            arith=PermutationGroup(gens);degree=d*int(s.totient(d))//kappa
            assert arith.order()==go*degree
            result.append(dict(case='denominator',n=n,d=d,h=d,epsilon=epsilon,
                               geometric_order=go,arithmetic_order=arith.order(),constant_degree=degree))
    return result

def characters():
    result=[]
    for d in [8,16,24,32,40,48]:
        modulus=s.Poly(s.cyclotomic_poly(d,Z),Z)
        root2=s.Poly(Z**(d//8)+Z**(7*d//8),Z).rem(modulus)
        rootminus=s.Poly(Z**(d//4)*root2.as_expr(),Z).rem(modulus)
        for epsilon,root in [(2,root2),(-2,rootminus)]:
            assert (root*root-s.Poly(epsilon,Z)).rem(modulus).is_zero
            for c in range(1,d):
                if gcd(c,d)!=1:continue
                image=s.Poly(root.as_expr().subs(Z,Z**c),Z).rem(modulus)
                assert (image-chi(epsilon,c)*root).rem(modulus).is_zero
            result.append(dict(d=d,epsilon=epsilon,characters_checked=int(s.totient(d))))
    for epsilon in [2,-2]:
        group,_=s.polys.numberfields.galois_group(X**4-epsilon,X)
        assert group.order()==8
    return result

def main():
    started=time.monotonic()
    result=dict(scope='Finite exact diagnostics only; the all-degree theorem is the written proof.',
                identities=identities(),discriminants=discriminants(),
                permutation_groups=groups(),cyclotomic_characters=characters())
    result['elapsed_seconds']=round(time.monotonic()-started,3)
    Path(__file__).with_name('central_odd_path_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(passed=True,identities=result['identities'],discriminants=len(result['discriminants']),
         permutation_group_cases=len(result['permutation_groups']),cyclotomic_character_cases=len(result['cyclotomic_characters']),
         elapsed_seconds=result['elapsed_seconds']),indent=2))

if __name__=='__main__':main()
