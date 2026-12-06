"""Exact rational examples for the Apollonius squared-radius eliminant.

Run: python verify.py
Uses only the Python standard library. All coefficients are in ascending order.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

def add(a, b):
    out = a.copy()
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}

def scale(a, v):
    return {k: v*c for k, c in a.items() if v*c}

def mul(a, b, radices):
    out = {}
    for k, v in a.items():
        for j, w in b.items():
            common = k & j
            factor = prod(r for i, r in enumerate(radices) if common >> i & 1)
            out[k ^ j] = out.get(k ^ j, 0) + v*w*factor
    return {k: v for k, v in out.items() if v}

def block(radii, diagonal, signs):
    # c_1 = 0, c_{i+1} is the ith spatial basis vector of squared length H_i.
    z = [F(h - radii[i+1] + radii[0], 2*h) for i, h in enumerate(diagonal)]
    const = lambda t: {0: F(t)} if t else {}
    w = [{1 << (i+1): e, 1: -1} for i,e in enumerate(signs)]
    A, B = const(-1), {1: F(1)}
    for h, delta, u in zip(diagonal,w,z):
        A = add(A,scale(mul(delta,delta,radii),F(1,h)))
        B = add(B,scale(delta,u))
    C = sum(h*u*u for h,u in zip(diagonal,z))-radii[0]
    BB = mul(B,B,radii)
    AC = scale(A,C)
    assert A and B and C, "degenerate signed-radius block"
    return [const(C*C),add(scale(AC,2),scale(BB,-4)),mul(A,A,radii)],add(BB,scale(AC,-1))

def prime(p):
    return p>1 and all(p%q for q in range(2,isqrt(p)+1))

def evaluate(v, roots,p):
    return sum((c.numerator*pow(c.denominator,-1,p))*prod(x for i,x in enumerate(roots) if k>>i&1) for k,c in v.items())%p

def independent(basis,v):
    for pivot in sorted(basis,reverse=True):
        if v>>pivot&1: v ^= basis[pivot]
    if v: basis[v.bit_length()-1]=v
    return bool(v)

def verify(radii, diagonal):
    d=len(diagonal)
    labels=list(product((1,-1),repeat=d))
    blocks=[block(radii,diagonal,s) for s in labels]
    polynomial=[{0:F(1)}]
    for quad,_ in blocks:
        following=[{} for _ in range(len(polynomial)+2)]
        for i,a in enumerate(polynomial):
            for j,b in enumerate(quad):
                following[i+j]=add(following[i+j],mul(a,b,radii))
        polynomial=following
    assert all(not(set(x)-{0}) for x in polynomial)
    coeff=[x.get(0,F(0)) for x in polynomial]
    denom=lcm(*(v.denominator for v in coeff))
    integers=[int(v*denom) for v in coeff]
    content=gcd(*integers)
    integers=[i//content for i in integers]
    if integers[-1]<0: integers=[-i for i in integers]
    # At a split prime every signed radius has a value modulo p.
    # Nonresidues give the quadratic-character vector of the sign-block fields.
    basis={};cert=[];expected=3 if d==2 else 2**d
    for p in range(3,80_000,2):
        if not prime(p) or any(pow(a,(p-1)//2,p)!=1 for a in radii) or any(h%p==0 for h in diagonal): continue
        roots=[next(v for v in range(1,p) if v*v%p==a%p) for a in radii]
        vals=[evaluate(delta,roots,p) for _,delta in blocks]
        if 0 in vals:continue
        vector=sum(int(pow(v,(p-1)//2,p)==p-1)<<i for i,v in enumerate(vals))
        if independent(basis,vector):cert.append({'prime':p,'square_roots':roots,'nonresidue_blocks':format(vector,'0'+str(2**d)+'b')[::-1]})
        if len(basis)==expected:break
    assert len(basis)==expected,(d,'insufficient primes')
    assert len(integers)==2**(d+1)+1
    return dict(squared_radii=radii,spatial_gram_diagonal=diagonal,sign_patterns=labels,
                coefficients_ascending=integers,verified_squareclass_rank=expected,witnesses=cert)

if __name__=='__main__':
    result=[verify([2,3,5],[100,144]),verify([2,3,5,7],[100,144,169])]
    expected=Path(__file__).with_name('examples.json')
    if expected.exists():
        assert json.loads(json.dumps(result))==json.loads(expected.read_text())
    else: expected.write_text(json.dumps(result,indent=2)+'\n')
    for data in result:
        print(len(data['coefficients_ascending'])-1,data['verified_squareclass_rank'],[w['prime'] for w in data['witnesses']])
