#!/usr/bin/env python3
"""Standard-library replay, independent of discovery and Galois routines."""
from fractions import Fraction as F
import json,math
from pathlib import Path
from verify_laguerre_small_seed_certificates import irreducible,prime,resultant

SHAPES=[(a,b) for b,aa in [(3,[-2,-1,1,2]),(4,[-3,-1,1,3]),
                          (5,[-4,-3,-2,-1,1,2,3,4])] for a in aa]

def seed(a,b,n):
    z=[F(1)]
    for j in range(n):z.append(z[-1]*F(a+b*j,b*(j+1)))
    return [v/z[-1]for v in z]

def resolvent(f):
    E,D,C,B,_=f
    return [4*C*E-B*B*E-D*D,B*D-4*E,-C,F(1)]

def disc(f):
    n=len(f)-1;den=math.lcm(*(z.denominator for z in f))
    g=[int(z*den)for z in f];dg=[i*g[i]for i in range(1,len(g))]
    return F((-1)**(n*(n-1)//2)*resultant(g,dg),g[-1]*den**(2*n-2))

def sf(z):
    v=z.numerator*z.denominator;out=-1 if v<0 else 1;v=abs(v);p=2
    while p*p<=v:
        e=0
        while v%p==0:v//=p;e+=1
        if e%2:out*=p
        p+=1
    return out*v

def main():
    data=json.loads(Path(__file__).with_name('taylor_small_seed_certificates.json').read_text())
    got=set()
    for row in data['certificates']:
        a,b,n,k,p=[row[q]for q in ['a','b','n','kind','prime']]
        assert (a,b)in SHAPES and n in [3,4]and prime(p)
        f=seed(a,b,n)
        if k=='resolvent':assert n==4;f=resolvent(f)
        else:assert k=='seed'
        assert list(map(F,row['coefficients']))==f
        assert all(z.denominator%p for z in f)
        mod=[z.numerator*pow(z.denominator,-1,p)%p for z in f]
        assert irreducible(mod,p),(a,b,n,k,p)
        key=(a,b,n,k);assert key not in got;got.add(key)
    want={(a,b,n,'seed')for a,b in SHAPES for n in [3,4]}
    want|={(a,b,4,'resolvent')for a,b in SHAPES}
    assert got==want
    for row in data['seed_table']:
        a,b=row['a'],row['b']
        assert (a,b)in SHAPES
        for q in row['degrees']:
            n=q['n'];f=seed(a,b,n);s=F(a,b)
            assert list(map(F,q['coefficients']))==f
            d=disc(f);assert d==F(q['discriminant'])
            cn=F(1)
            for j in range(n):cn*=F(a+b*j,b*(j+1))
            identity=(-1)**(n*(n-1)//2)*s*(s+n)**(n-1)/cn**n
            assert d==identity and sf(d)==q['squareclass']
            if n==3:assert d<0 and q['group']=='S3'
            if n==4:assert sf(d)not in [1,-3]and q['group']=='S4'
            if n==2:
                reducible=(b==5 and a in [-1,-2])
                assert (sf(d)==1)==reducible
                assert q['group']==('1'if reducible else 'C2')
            assert q['roots_of_unity_order']==(4 if sf(d)==-1 else 2)
    for a,k in [(-1,2),(-2,3)]:
        f=seed(a,5,2)
        assert f==[F(-25,k),F(5)-F(5,k),F(1)]
    print('PASS:48 finite-field witnesses;16 cubic S3 groups;16 quartic S4 groups;64 exact discriminants; all quadratic boundaries and roots of unity.')

if __name__=='__main__':main()
