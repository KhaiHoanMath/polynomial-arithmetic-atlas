"""Check the mixed torsion criterion using actual, possibly inseparable division polynomials."""
import json
from functools import cache
from math import gcd
from pathlib import Path
from flint import nmod_poly
from check_division import criterion,point_trace,prime

def predicted(p,t,n):
    level=1
    m=n
    while m%p==0:level*=p;m//=p
    if t%p==0:return None # supersingular, no roots
    u=next(y for y in range(1,level) if y%p and (y*y-t*y+p)%level==0)
    r=(level-level//p)//2
    if not criterion(t,p,m):return False
    if next(i for i in range(1,2*r+1) if pow(u,i,level) in (1,level-1))!=r:return False
    s=3 if m==2 else (m*m-1)//2 if prime(m) else 6 if m==4 else 12
    if gcd(r,s)!=1:return False
    if m==2:return True
    delta=1 if m==4 else -1
    return pow(u,r*s,level)!=pow(delta,r,level)

def compute(p,A,B):
    x=nmod_poly([0,1],p);f=x**3+A*x+B
    @cache
    def psi(n):
        if n in (1,2):return nmod_poly([1],p)
        if n==3:return 3*x**4+6*A*x**2+12*B*x-A**2
        if n==4:return 2*(x**6+5*A*x**4+20*B*x**3-5*A**2*x*x-4*A*B*x-8*B**2-A**3)
        m=n//2
        if n%2==0:return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)
        u=psi(m+2)*psi(m)**3;v=psi(m-1)*psi(m+1)**3
        return u-16*f**2*v if m%2 else 16*f**2*u-v
    @cache
    def full(n):
        pol=psi(n) if n%2 else psi(n)*f
        if not pol:raise AssertionError((p,A,B,n))
        return {tuple(map(int,g.coeffs())) for g,e in pol.factor()[1]}
    t=point_trace(p,A,B);out=[]
    for n in range(2,43):
        if n%p:continue
        m=n
        while m%p==0:m//=p
        if m==1:continue
        roots=full(n).copy()
        for d in range(2,n):
            if n%d==0:roots-=full(d)
        degrees=sorted(len(y)-1 for y in roots)
        expect=predicted(p,t,n)
        if expect is None:assert not degrees,(p,A,B,n,degrees)
        else:assert (len(degrees)==1)==expect,(p,A,B,n,t,degrees)
        out.append(dict(n=n,degrees=degrees))
    return dict(p=p,A=A,B=B,trace=t,levels=out)
if __name__=='__main__':
    # Supersingular even-index normalized polynomials may specialize identically
    # to zero at some mixed indices; the ordinary checks avoid that denominator.
    rows=[]
    for p in (5,7,11):
        for A in range(p):
            for B in range(p):
                if (4*A**3+27*B**2)%p and point_trace(p,A,B)%p:
                    rows.append(compute(p,A,B))
    print(len(rows),'ordinary curves',sum(len(r['levels']) for r in rows),'mixed levels')
    Path(__file__).with_name('mixed-checks.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
