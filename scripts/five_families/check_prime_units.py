"""Independent finite checks of the two prime-degree endpoint sieves and unit tests.

Run with python-flint against the checks directory from the verification package.
Only the literal coefficient triples and proposed units are read from the GP inputs.
The six modular exceptions require the separate Hecke computation in brandt.py.
"""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import re
import sys
from flint import nmod_mat, nmod_poly

if not __debug__:
    raise RuntimeError("Run without -O")

EXCEPTIONS = {(7,5111040,13),(11,88179840,13),(11,25395793920,13),
              (385,22674816,13),(2187,394240,13),(2560,168399,13)}


def primes(m):
    return [p for p in range(2,m+1) if all(p%d for d in range(2,isqrt(p)+1))]


def valuation(x,p):
    assert x
    e = 0
    while x%p==0:
        e += 1
        x //= p
    return e


def span(sizes,d):
    choices = {0}
    for h in sizes:
        choices |= {i+h for i in choices}
    return {i for i in choices if 0<i<=d//2}


@cache
def polygon(d,p,e):
    if p**e <= d:
        return set(range(1,d//2+1))
    hull = [(0,0)]
    for i in range(1,d+1):
        h = e-valuation(i,p)
        while len(hull)>1:
            (a,b),(c,f) = hull[-2:]
            if (c-a)*(h-f) > (i-c)*(f-b):
                break
            hull.pop()
        hull.append((i,h))
    sizes = []
    for (x,y),(u,v) in zip(hull,hull[1:]):
        m = gcd(u-x,v-y)
        sizes.extend([(u-x)//m]*m)
    return span(sizes,d)


def degrees(n,d,p):
    f = nmod_poly([comb(n,i) for i in reversed(range(d+1))],p)
    return span([g.degree() for g,h in f.factor()[1] for _ in range(h)],d)


def sieve(d):
    all_degrees = set(range(1,d//2+1))
    states = [(1,1,all_degrees)]
    for p in primes(d-1):
        cutoff = max((d*valuation(i,p)+d-i-1)//(d-i) for i in range(1,d))
        assert p**cutoff > d
        new = states.copy()
        for v in range(1,min(cutoff,d)):
            allowed = set().union(*(polygon(d,p,e) for e in range(v,cutoff,d)))
            for a,b,h in states:
                if h&allowed:
                    new.extend([(a*p**v,b,h&allowed),(a,b*p**v,h&allowed)])
        states = new
    forms = {(a,b,t):h for a,b,h in states if a<b for t in (1,d)}
    assert len(forms)=={11:28952,13:45764}[d]
    m = d*d
    deg = [degrees(n,d,d) for n in range(m)]
    roots = [sum(comb(d*x,i)*pow(-x,d-i,m) for i in range(d+1))%m for x in range(m)]
    powers = [pow(x,d,m) for x in range(d)]
    for a,b,t in list(forms):
        allowed = set()
        for u in range(d):
            v = (a*u-t)*pow(b,-1,d)%d
            n = a*powers[u]%m
            if (n-b*powers[v]-t)%m:
                continue
            if t==d:
                allowed |= deg[n]
            else:
                rem = n%d
                good = ((pow(a,d,m)-a)%m==0 if rem==0 else
                        (pow(b,d,m)-b)%m==0 if rem==1 else roots[n]==0)
                if good:
                    allowed |= all_degrees
        forms[a,b,t] = forms[a,b,t]&allowed
    forms = {k:h for k,h in forms.items() if h}
    assert len(forms)=={11:10219,13:15064}[d]
    counts = []
    for q in primes({11:947,13:1093}[d]):
        if (q-1)%d:
            continue
        cls = [pow(i,(q-1)//d,q) for i in range(q)]
        possibilities = {(cls[d],cls[d]):all_degrees.copy()}
        for n in range(1,q):
            if n != d:
                key = cls[n],cls[(n-d)%q]
                possibilities.setdefault(key,set()).update(degrees(n,d,q))
        new = {}
        for a,b,t in forms:
            c = d//t
            key = cls[c*a%q],cls[c*b%q]
            h = forms[a,b,t]&possibilities.get(key,set())
            if h:
                new[a,b,t] = h
        forms = new
        counts.append(len(forms))
    assert counts=={11:[1713,614,277,186,169,147,129,117,107,102,99,96,92,90,90,89],
                    13:[3184,848,331,145,96,79,67,55,50,45,41,41,41,40]}[d]
    return set(forms)


def parse_unit(s,d):
    coefficients = [Q(0)]*d
    for term in s.replace(" ","").replace("-","+-").split("+"):
        if not term:
            continue
        c,variable,k = term.partition("x")
        i = (int(k[1:]) if k else 1) if variable else 0
        c = c.rstrip("*")
        coefficients[i] += Q(-1 if c=="-" else c or 1)
    C = lcm(*(u.denominator for u in coefficients))
    return [int(C*u) for u in coefficients], C


def unit_proof(u,C,D,d):
    # Tr(theta^i) vanishes for 1<=i<d. Compute integral numerators
    # of power sums, then reconstruct the characteristic polynomial.
    w = [1]+[0]*(d-1)
    traces = [None]
    coeff = [1]
    for i in range(1,d+1):
        v = [0]*(2*d-1)
        for j,s in enumerate(w):
            for k,t in enumerate(u):
                v[j+k] += s*t
        w = [s+D*t for s,t in zip(v,v[d:]+[0])]
        tr = d*w[0]
        assert tr%(C**i)==0
        traces.append(tr//(C**i))
        total = -sum(coeff[i-j]*traces[j] for j in range(1,i+1))
        assert total%i==0
        coeff.append(total//i)
    assert abs(coeff[-1])==1


def residue_test(d,D,M,q,units,known):
    if M%q==0 or not D%q or pow(D,(q-1)//d,q)==1:
        return False
    r = d//2
    x = nmod_poly([0,1],q*q)
    def digit(u):
        v = u.pow_mod(q**d-1,x**d-D)-1
        assert all(int(t)%q==0 for t in v)
        return [int(v[j])//q for j in range(d)]
    V = [digit(nmod_poly(u,q*q)*pow(C,-1,q*q)) for u,C in units]
    if nmod_mat(V,q).rank()!=r:
        return False
    V.append([1]+[0]*(d-1))
    result = set()
    for a in range(q+1):
        norm = 1 if a==q else (a**d-D)%q
        if pow(M*pow(norm,-1,q),(q-1)//d,q)!=1:
            continue
        # Replace the inverse of a-theta by its norm multiple.
        w = [0,1]+[0]*(d-2) if a==q else [pow(a,j,q) for j in reversed(range(d))]
        delta = digit(1+0*x if a==q else a-x)
        s = nmod_mat(V+[w],q).rank()
        if nmod_mat(V+[w,delta],q).rank()==s:
            if s != r+2:
                return False
            result.add(a)
    return result==known


def main(folder,d):
    name = "allthue.gp" if d==11 else "allthue13.gp"
    line = (folder/name).read_text().splitlines()[0]
    triples = list(map(tuple,literal_eval(line.split("=")[1].rstrip(";"))))
    assert len(triples)==len(set(triples)) and set(triples)==sieve(d)
    units = {}
    for line in (folder/f"units{d}.gp").read_text().splitlines()[1:]:
        if not line.strip():
            continue
        match = re.fullmatch(r"CACHED\d+\[(\d+)\]=\[(.*)\];",line)
        i = int(match[1])-1
        assert i not in units
        units[i] = [parse_unit(s,d) for s in match[2].split(",")]
    assert set(range(len(triples)))-set(units)=={i for i,t in enumerate(triples) if t in EXCEPTIONS}
    residues,counts = Counter(),Counter()
    for i,units_i in units.items():
        a,b,t = triples[i]
        L = prod(p for p in primes(d-1) if a%p==0)
        C = L**d//a
        assert C*a == L**d
        D,M = C*b,C*t
        for p in primes(d):
            if M%p==0:
                assert valuation(D,p)%d or (p==d and valuation(D**d-D,d)==1)
        assert len(units_i)==d//2
        for u,den in units_i:
            unit_proof(u,den,D,d)
        solutions = [(x,y) for x,y in ((1,-1),(-1,-1),(1,0)) if a*x**d-b*y**d==t]
        assert len(solutions)<=1
        counts[tuple(solutions)] += 1
        for q in ([23,67,89] if d==11 else [53]):
            known = {L*x*pow(y,-1,q)%q if y else q for x,y in solutions}
            if residue_test(d,D,M,q,units_i,known):
                residues[q] += 1
                break
        else:
            raise AssertionError((a,b,t))
    assert [counts[key] for key in [((1,-1),),((-1,-1),),((1,0),),()]] == {
        11:[5,7,1,76],13:[6,6,0,22]}[d]
    print(d,"forms",len(triples),"unit tests",len(units),"inert witnesses",dict(residues))


if __name__=="__main__":
    folder = Path(sys.argv[1])
    for d in (11,13):
        main(folder,d)
    print("PASS. Both sieves, all 649 units and the projective residue checks.")
