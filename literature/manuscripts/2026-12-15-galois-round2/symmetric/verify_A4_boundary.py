#!/usr/bin/env python3
"""Exact identities and faithful root actions for the A4 quartic boundary."""
import hashlib,itertools,json,pathlib,sys
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'krawtchouk'))
from verify_krawtchouk_conic import valuations

def affine(n,u=1,v0=0,v1=0,translations=None):
    b=translations or [0]*n;out=[];nz=[1,2,3]
    for j in range(n):
        w=(v0+j*v1)%3
        c1=nz[w];c2=nz[(u+w)%3]
        assert c1^c2==nz[(2*u+w)%3]
        for x in range(4):
            image=(c1 if x&1 else 0)^(c2 if x&2 else 0)^b[j]
            out.append(4*j+image)
    return Permutation(out)

def cube(r):return all(v%3==0 for v in valuations(r).values())

def test(n,s,a,q):
    a,q=S.Rational(a),S.Rational(q);gens=[]
    for j in range(n):
        for b in (1,2):
            tt=[0]*n;tt[j]=b;gens.append(affine(n,translations=tt))
    geogens=list(gens)
    if s%3:geogens.append(affine(n,v0=1))
    geo=PermutationGroup(geogens)
    if s%3:
        phase={(v0,v1) for v0 in range(3) for v1 in (range(3) if n>1 and not cube(q) else [0])}
    else:
        aa,qq=valuations(a),valuations(q);pp=sorted(set(aa)|(set(qq) if n>1 else set()))
        phase={(sum(aa.get(p,0)*v for p,v in zip(pp,vs))%3,
                sum(qq.get(p,0)*v for p,v in zip(pp,vs))%3 if n>1 else 0)
               for vs in itertools.product(range(3),repeat=len(pp))}
    arith=PermutationGroup(gens+[affine(n,u,v0,v1) for u in (1,-1) for v0,v1 in phase])
    g=4**n*(3 if s%3 else 1);order=4**n*2*len(phase)
    assert geo.order()==g and arith.order()==order
    assert sorted(map(len,geo.orbits()))==[4]*n
    assert sorted(map(len,arith.orbits()))==[4]*n
    individual=[]
    for j in range(n):
        projected=PermutationGroup([Permutation([p(4*j+x)-4*j for x in range(4)]) for p in arith.generators])
        expected=8 if not s%3 and cube(a*q**j) else 24
        assert projected.order()==expected
        individual.append(expected)
    return dict(n=n,s=s,a=str(a),q=str(q),geometric_order=g,arithmetic_order=order,
                constant_degree=order//g,individual_arithmetic_orders=individual)

def main():
    x,z,Y,w,p,q0,z0,b=S.symbols('x z Y w p q0 z0 b')
    f=8*x**4-8*x**3-z*(8*x+1)
    assert S.factor(S.discriminant(f,x))==-110592*z*z*(8*z+1)**2
    R=Y**3+S.Rational(3,2)*z*Y-z*z+z/8
    assert S.expand(R.subs({z:w**3,Y:w*w-w/2}))==0
    assert S.cancel(((4*z-2*Y)/(4*Y+1)).subs({z:w**3,Y:w*w-w/2})-w)==0
    rel=S.Poly(x**4-x**3-z0*x+z0*b-(x*x+p*x+q0)**2,x)
    sol=S.solve(rel.all_coeffs(),(p,q0,z0,b),dict=True)
    assert sol==[{p:-S.Rational(1,2),q0:-S.Rational(1,8),z0:-S.Rational(1,8),b:-S.Rational(1,8)}]
    rows=[]
    for n,s,a,q in [(1,1,1,2),(1,3,1,2),(1,3,2,2),(2,1,1,2),
                    (2,3,1,2),(2,3,2,3),(3,6,1,8),(4,3,2,-16),
                    (4,6,-8,2),(3,2,2,8),(3,4,-2,-8)]:
        rows.append(test(n,s,a,q))
    out=dict(status='pass',symbolic_identities=['discriminant','resolvent','inverse','unique_normalization'],
             cases=rows,source_sha256=hashlib.sha256((HERE/'all_A4_rational_maps.tex').read_bytes()).hexdigest(),
             script_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest())
    (HERE/'verify_A4_boundary.json').write_text(json.dumps(out,indent=2))
    print('PASS',len(rows),'faithful joint actions and all individual factor groups')
if __name__=='__main__':main()
