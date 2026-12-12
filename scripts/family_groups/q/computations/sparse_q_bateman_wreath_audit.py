#!/usr/bin/env python3
"""Exact finite algebra certificates for the uniform q-Bateman proof.

The theorem for every n,d is proved in the companion note.  This script only
checks the four fixed discriminant identities, sample coefficient valuations,
and finite integer-lattice identities used in that proof.
"""
from pathlib import Path
import json
import sympy as s

q,Y=s.symbols('q Y')
ROOT=Path(__file__).resolve().parents[1]

def qfac(n):
    return s.prod(1-q**i for i in range(1,n+1))

def poch_y(n):
    return s.Poly(s.prod(1-Y*q**i for i in range(n)),Y)

def z_coeffs(n):
    return [s.cancel(q**(j*(j-1))*qfac(n+j)/(qfac(n-j)*qfac(j)**3)) for j in range(n+1)]

def e_coeffs(n,reduction=False):
    coeff=[s.Integer(0)]*(n+1)
    for j in range(n+1):
        c=(-1)**j*q**(j*(j-1)//2-(2*n+1)*j*int(reduction))*qfac(n+j)/(qfac(n-j)*qfac(j)**3)
        p=poch_y(j)
        for k in range(j+1):coeff[k]+=c*p.nth(k)
    return [s.cancel(x) for x in coeff]

def integral_poly(cs):
    den=s.lcm([s.denom(c) for c in cs])
    ints=[s.Poly(s.cancel(c*den),q) for c in cs]
    g=s.gcd_list([p.as_expr() for p in ints])
    return s.Poly(sum(s.cancel(p.as_expr()/g)*Y**j for j,p in enumerate(ints)),Y)

def val0(c):
    a,b=map(lambda z:s.Poly(z,q),s.fraction(s.cancel(c)))
    return min(m[0] for m,c in a.terms())-min(m[0] for m,c in b.terms())

def valinf(c):
    a,b=map(lambda z:s.Poly(z,q),s.fraction(s.cancel(c)))
    return b.degree()-a.degree()

certs={}
for kind in ('argument','newton'):
    for d in (2,3):
        p=integral_poly(z_coeffs(d) if kind=='argument' else e_coeffs(d,True))
        D=s.Poly(s.discriminant(p.as_expr(),Y),q)
        reverse=s.Poly.from_list(list(reversed(D.all_coeffs())),q)
        g=s.gcd(D,reverse).monic()
        factors=s.factor_list(g)[1]
        inds=[]
        noncycl=[]
        for fac,power in factors:
            match=None
            for k in range(1,2*g.degree()**2+3):
                if s.Poly(s.cyclotomic_poly(k,q),q).monic()==fac.monic():
                    match=k;break
            if match is None:noncycl.append(str(fac.as_expr()))
            else:inds.append(match)
        assert not noncycl,(kind,d,noncycl)
        expected={('argument',2):[1,2,3],('argument',3):[1,2,3,4,5],('newton',2):[1,3],('newton',3):[1,4,5]}[(kind,d)]
        assert sorted(inds)==expected,(kind,d,inds)
        certs[f'{kind}_{d}']={'polynomial':str(p.as_expr()),'discriminant_factorization':str(s.factor(D.as_expr())),'reciprocal_gcd':str(s.factor(g.as_expr())),'cyclotomic_indices':sorted(inds)}
        print(kind,d,'PASS',sorted(inds),flush=True)

for n in range(1,8):
    z=z_coeffs(n)
    assert [valinf(c) for c in z]==[j*(j+3-4*n)//2 for j in range(n+1)]
    e=e_coeffs(n)
    assert [val0(c) for c in e]==[1,0]+[j*(j-1) for j in range(2,n+1)]
    assert s.limit(e[0]/q,q,0)==-2
    print('valuation formulas',n,'PASS',flush=True)

e2=e_coeffs(2)
assert s.simplify(sum(c.subs(q,s.I)*Y**j for j,c in enumerate(e2)))==2-Y

# Smith-normal-form certificates for the complete integer valuation lattices.
# Determinantal gcd=1 means these rows span Z^n, hence detect Kummer
# relations for every composite exponent d as well as for primes.
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
lattices={}
for n in range(1,16):
    for kind in ('argument','newton'):
        if kind=='newton' and n==2:
            rows=[[1,0],[0,1]]
        elif n==1:rows=[[1]]
        else:
            w=list(range(n-1,2*n-1)) if kind=='argument' else [1]+[-2*j for j in range(1,n)]
            rows=[w]
            for i in range(n):
                for j in range(i+1,n):
                    v=w[:];v[i],v[j]=v[j],v[i];rows.append(v)
            rows.append([-1]*n)
            if kind=='argument':rows.append([0]+[-1]*(n-1))
        S=smith_normal_form(s.Matrix(rows),domain=ZZ)
        diag=[abs(int(S[i,i])) for i in range(n)]
        assert diag==[1]*n,(n,kind,diag)
        lattices[f'{kind}_{n}']=diag

out={'fixed_discriminants':certs,'valuation_samples':list(range(1,8)),'lattice_samples':lattices,'failures':[]}
(ROOT/'computations'/'sparse_q_bateman_wreath_audit.json').write_text(json.dumps(out,indent=2))
print('ALL EXACT CERTIFICATES PASS',flush=True)
