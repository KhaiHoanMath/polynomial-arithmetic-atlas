"""Recompute the exact certificates in classical_examples.json with Python and SymPy."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import prod
from pathlib import Path
import json
import sympy as sp

T, x, y, u, v, z = sp.symbols("T x y u v z")


def primitive(expr, var=T):
    p = sp.Poly(expr, var, domain=sp.QQ).clear_denoms()[1].primitive()[1]
    return p if p.LC() > 0 else -p


def trott_bits():
    """Use the projective dual coordinate (A+2B+3C)/(2A+3B+7C)."""
    f1 = 49*u**4 - 150*u**2 + 49
    f2 = 39556*u**4 - 27900*u**2 + 3969
    f3 = 992*u**4 - 1550*u**2 + 117
    def lin(A, B, C):
        return T*(2*A+3*B+7*C) - (A+2*B+3*C)
    cases = [(f1,(1,-u,0)), (f2,(1,0,-u)), (f2,(0,1,-u)),
             (f3,(1,1,-u)), (f3,(1,-1,-u))]
    factors = [primitive(sp.resultant(f,lin(*p),u)) for f,p in cases]
    F4 = u**4-sp.Rational(25,9)*u**2+sp.Rational(104,279)
    assert primitive(F4,u) == primitive(f3.subs(u,3*u/4),u)
    p = sp.resultant(u**2+v**2-sp.Rational(25,9),lin(u,v,-1),v)
    factors.append(primitive(sp.resultant(F4,p,u)))
    assert len(set(f.as_expr() for f in factors)) == 6
    assert [f.degree() for f in factors] == [4,4,4,4,4,8]
    assert all(f.is_irreducible for f in factors)
    return [[int(c) for c in reversed(f.all_coeffs())] for f in factors]


def klein_bits():
    modulus = sp.Poly(sp.cyclotomic_poly(7,z),z)
    unit = (1,2,3,4,5,6)
    def polysum(zs):
        pol = sp.Poly(sum(z**(i%7) for i in zs),z)
        return pol.rem(modulus)
    def coeffs(orbit):
        polys = [sp.Poly(1,z)]
        for root in orbit:
            new = [sp.Poly(0,z) for _ in range(len(polys)+1)]
            for j,c in enumerate(polys):
                new[j] -= (c*root).rem(modulus)
                new[j+1] += c
            polys = new
        assert all(c.degree() <= 0 for c in polys)
        return [int(c.nth(0)) for c in polys]
    orbits, seen = [], set()
    for i in range(7):
        E = frozenset(polysum([6*i*k]) for k in unit)
        if E not in seen:
            orbits.append(E)
            seen.add(E)
    for i,j in combinations(range(7),2):
        E = frozenset((polysum([3*i*k,3*j*k])**2).rem(modulus) for k in unit)
        if E not in seen:
            orbits.append(E)
            seen.add(E)
    assert len(set.union(*(set(E) for E in orbits))) == 28
    factors = [coeffs(E) for E in orbits]
    assert sorted(len(f)-1 for f in factors) == [1,3,6,6,6,6]
    return factors


def schur_lines():
    # Reduction at a split prime proves all candidate coordinates distinct.
    p = 337
    w = pow(int(sp.primitive_root(p)),(p-1)//12,p)
    graphs = set()
    joins = set()
    for a in (1,5,7,11):
        W = pow(w,a,p)
        i, omega = pow(W,3,p), pow(W,4,p)
        rt3 = (W+pow(W,-1,p))%p
        forms = []
        for j in range(3):
            d = pow(omega,j,p)
            forms.append((1,0,0,d))
        for j in range(3):
            for k in range(3):
                d,e = pow(omega,j,p),pow(omega,k,p)
                forms.append(tuple(t*pow(rt3,-1,p)%p for t in (-1,e,2*d,d*e)))
        current = [tuple(pow(i,sign,p)*b%p for b in matrix)
                   for matrix in forms for sign in range(4)]
        roots = [0,1,omega,omega**2%p]
        pairs = [(q,r) for q in roots for r in roots]
        if a==1:
            all_graphs = [set() for _ in current]
            all_joins = [set() for _ in pairs]
        for orbit, value in zip(all_graphs,current): orbit.add(value)
        for orbit, value in zip(all_joins,pairs): orbit.add(value)
        graphs.update(current)
        joins.update(pairs)
    assert (len(graphs),len(joins)) == (48,16)
    counts = Counter(len(e) for e in set(frozenset(E) for E in all_graphs))
    counts.update(len(e) for e in set(frozenset(E) for E in all_joins))
    assert counts=={1:6,2:19,4:5}
    return dict(sorted(counts.items()))


def fano_degree(ds):
    n = 1+sum(d+1 for d in ds)//2
    p = sp.Poly((x-1)*prod(prod(j*x+d-j for j in range(d+1)) for d in ds),x)
    return int(p.nth(n))


def rank_mod_prime(A, p=101):
    A = [list(row) for row in A]
    rank = 0
    for j in range(len(A[0])):
        e = next((i for i in range(rank,len(A)) if A[i][j]%p),None)
        if e is None: continue
        A[rank],A[e] = A[e],A[rank]
        inv = pow(A[rank][j],-1,p)
        for i in range(rank+1,len(A)):
            t = A[i][j]*inv%p
            if t:
                for k in range(j,len(A[i])): A[i][k]=(A[i][k]-t*A[rank][k])%p
        rank += 1
    return rank


def fano_jets(ds):
    """Check the full-rank and corank-one constructions, using exact minors modulo 101."""
    ds = sorted(ds,reverse=True)
    evens = [i for i,d in enumerate(ds) if d%2==0]
    odds = [i for i,d in enumerate(ds) if d%2]
    if len(evens)%2: return 0
    cols,off = [],[sum(d+1 for d in ds[:i]) for i in range(len(ds))]
    for i in odds: cols.extend([[(i,j)] for j in range(0,ds[i],2)])
    for a,b in zip(evens[::2],evens[1::2]):
        cols.extend([[(a,j)] for j in range(0,ds[a],2)])
        cols.extend([[(b,j)] for j in range(1,ds[b],2)])
        cols.append([(a,ds[a]-1),(b,0)])
    size = sum(d+1 for d in ds)
    def matrix():
        M = [[0]*size for _ in range(size)]
        for k,block in enumerate(cols):
            for i,j in block:
                for t in range(2): M[off[i]+j+t][2*k+t]=1
        return M
    assert rank_mod_prime(matrix())==size
    i = odds[0] if odds else evens[0]
    k = cols.index([(i,0)])
    cols[k] = [(i,1)]
    M = matrix()
    assert rank_mod_prime(M)==size-1 and not any(M[off[i]])
    return 1


def main():
    F=x*(y**5+1)+x*x*y*y-x**4*y-2*y**3
    assert sp.expand(sp.discriminant(F,y)+x**3*(x**5-1)**2*(256*x**10-837*x**5+3456))==0
    assert sp.expand(sp.discriminant(F,x)+y**2*(y**5-1)**2*(27*y**10+446*y**5+27))==0
    D=sp.sqrt(-15)
    a=(837+435*D)/512
    w=(11-3*D)/16
    assert sp.simplify(w**5-a/sp.conjugate(a))==0
    samples = sum(fano_jets(ds) for nrows in range(1,5)
                  for ds in combinations_with_replacement(range(2,9),nrows))
    report = dict(trott_factors_ascending=trott_bits(),klein_bitangent_factors_ascending=klein_bits(),
                  schur_line_orbits=schur_lines(),fano_jet_patterns=samples,
                  fano_degrees={str(ds):fano_degree(ds) for ds in ((5,),(3,3),(3,5),(4,4),(5,5))})
    destination = Path(__file__).with_name('classical_examples.json')
    serialized = json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if destination.exists():
        assert serialized==destination.read_text()
    else:
        destination.write_text(serialized)
    print(f"{samples} Fano derivative patterns; all classical certificates verified.")

if __name__=="__main__":
    main()
