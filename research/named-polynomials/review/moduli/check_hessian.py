"""Compare CM orbit degrees with exact rational factorization for two Hessian maps.
Requires python-flint 0.9.0. The arithmetic and polynomial sides are independent.
"""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import json
from flint import fmpz_poly

def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c-b*d)
def conjugate(x):
    a,b=x;return (a-b,-b)
def norm(x):return mul(x,conjugate(x))[0]
def minus(x,y):return (x[0]-y[0],x[1]-y[1])
units=((1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1))
def canonical(x):return max(mul(x,u) for u in units)
def divides(g,x):
    c,d=mul(conjugate(g),x);Q=norm(g)
    return c%Q==0 and d%Q==0
def local_degree(g,phi,W):
    reps=[]
    for v in W:
        if all(not divides(g,minus(v,w)) for w in reps):reps.append(v)
    return phi[g]//len(reps)

def run(nmax):
    alpha=(1,2);powers=[(1,0)]
    for _ in range(nmax):powers.append(mul(powers[-1],alpha))
    maximum=max(norm(minus(a,v)) for a in powers[1:] for v in units)
    limit=isqrt(4*maximum//3)+2
    ideals=sorted({canonical((i,j)) for i in range(-limit,limit+1)
                 for j in range(-limit,limit+1) if 0<norm((i,j))<=maximum},key=norm)
    phi={}
    for g in ideals:
        phi[g]=norm(g)-sum(v for h,v in phi.items() if divides(h,g))
    results=[]
    for name,W in [('Hesse parameter',((1,0),(-1,0))),('normalized j',units)]:
        seen=set()
        x=fmpz_poly([0,1]);A=x;B=fmpz_poly([1]);exact={}
        for n in range(1,nmax+1):
            if name=='Hesse parameter':A,B=4*B**3-A**3,3*A**2*B
            else:A,B=(4*B-A)**3,27*A**2*B
            content=gcd(int(A.content()),int(B.content()))
            A,B=A//content,B//content
            f=(A-x*B)
            for j in range(1,n):
                if n%j==0:f=f//exact[j]
            f=f//int(f.content())
            exact[n]=f
            actual=sorted(h.degree() for h,e in f.factor()[1] for _ in range(e))
            active=set(g for g in ideals if norm(g)>1 and g not in seen
                       and any(divides(g,minus(powers[n],v)) for v in W))
            seen |= active
            degrees=[]
            while active:
                g=active.pop();other=canonical(conjugate(g))
                d=local_degree(g,phi,W)
                split_three=name=='Hesse parameter' and divides((2,0),g)
                if g!=other:
                    active.remove(other)
                    degrees.extend([2*d//3]*3 if split_three else [2*d])
                elif split_three:
                    degrees.extend([d//3,2*d//3])
                else:degrees.append(d)
            assert sorted(degrees)==actual,(name,n,degrees,actual)
            results.append(dict(map=name,period=n,degree=f.degree(),factors=actual))
    return results
if __name__=='__main__':
    data=run(6)
    print('verified',len(data),'exact-period polynomials',sum(r['degree'] for r in data),'roots')
    Path(__file__).with_name('hessian-checks.json').write_text(json.dumps(data,indent=2)+'\n')
