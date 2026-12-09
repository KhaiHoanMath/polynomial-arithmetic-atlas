#!/usr/bin/env python3
"""Exact finite inputs for the all-rational-shape Frobenius--Euler cubic proof.

Python standard library only.  This is a finite lemma verifier, not a numerical
rank calculation or a bounded search for rational points.  The accompanying
proof explains why these finite lemmas exhaust the descent.
"""

from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "content/named-updates/2026-12-10-important/frobenius-cubic-certificates.json"
ZERO = (0, 0, 0)
ONE = (1, 0, 0)
THETA = (0, 1, 0)
BASIS = (ONE, THETA, (0, 0, 1))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, c):
    return tuple(c * x for x in a)


def mul(a, b):
    """Multiply in Q[T]/(T^3+3T+2), in the integral power basis."""
    c = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    for j in (4, 3):
        c[j - 2] -= 3 * c[j]
        c[j - 3] -= 2 * c[j]
    return tuple(c[:3])


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def matrix(a):
    cols = [mul(a, e) for e in BASIS]
    return [[cols[j][i] for j in range(3)] for i in range(3)]


def norm(a):
    return det3(matrix(a))


def trace(a):
    m = matrix(a)
    return sum(m[i][i] for i in range(3))


def norm_form(v):
    a, b, c = v
    return (a**3 - 6*a*a*c + 3*a*b*b + 6*a*b*c + 9*a*c*c
            - 2*b**3 - 6*b*c*c + 4*c**3)


def second_form(v):
    a, b, c = v
    return 3*a*a - 12*a*c + 3*b*b + 6*b*c + 9*c*c


# Sparse polynomial arithmetic, used to verify identities as polynomials.
def padd(*polys):
    out = {}
    for p in polys:
        for e, c in p.items():
            out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c}


def pscale(p, c):
    return {e: c*v for e, v in p.items() if c*v}


def pmul(p, q):
    out = {}
    for e, c in p.items():
        for f, d in q.items():
            g = tuple(x+y for x, y in zip(e, f))
            out[g] = out.get(g, 0) + c*d
    return {e: c for e, c in out.items() if c}


def ppow(p, n):
    out = {(0,)*len(next(iter(p))): 1}
    for _ in range(n):
        out = pmul(out, p)
    return out


def symbolic_norm_check():
    variables = [{tuple(int(i == j) for i in range(3)): 1} for j in range(3)]
    matrices = [matrix(e) for e in BASIS]
    m = [[padd(*(pscale(variables[k], matrices[k][i][j]) for k in range(3)))
          for j in range(3)] for i in range(3)]
    terms = []
    for perm, sign in (((0,1,2),1), ((1,2,0),1), ((2,0,1),1),
                       ((0,2,1),-1), ((1,0,2),-1), ((2,1,0),-1)):
        terms.append(pscale(pmul(pmul(m[0][perm[0]], m[1][perm[1]]),
                                      m[2][perm[2]]), sign))
    assert padd(*terms) == {
        (3,0,0): 1, (2,0,1): -6, (1,2,0): 3, (1,1,1): 6,
        (1,0,2): 9, (0,3,0): -2, (0,1,2): -6, (0,0,3): 4,
    }


def identity_checks():
    # Variables z,u; all denominators of H_3 have already been cleared.
    one, z, u = {(0,0):1}, {(1,0):1}, {(0,1):1}
    zp1 = padd(z, one)
    transformed = padd(ppow(zp1,3), pscale(ppow(zp1,2),-3),
                       pscale(pmul(padd(one,u),zp1),3),
                       pscale(padd(one,pscale(u,4),ppow(u,2)),-1))
    expected = padd(ppow(z,3),pscale(pmul(u,z),3),pscale(u,-1),
                    pscale(ppow(u,2),-1))
    assert transformed == expected
    disc = padd(pscale(ppow(pscale(u,3),3),-4),
                pscale(ppow(pscale(pmul(u,padd(one,u)),-1),2),-27))
    assert disc == pscale(pmul(ppow(u,2),padd(ppow(u,2),pscale(u,6),one)),-27)
    x = padd(pscale(z,4),pscale(one,3))
    assert padd(ppow(x,3),pscale(x,-51),pscale(one,142)) == pscale(
        padd(pscale(ppow(z,3),4),pscale(ppow(z,2),9),pscale(z,-6),one),16)
    # General halving identities: r_i^2=x-alpha_i, sum alpha_i=0.
    r = [{tuple(int(i == j) for i in range(3)): 1} for j in range(3)]
    xh = pscale(padd(*(ppow(v,2) for v in r)),F(1,3))
    roots = [padd(xh,pscale(ppow(v,2),-1)) for v in r]
    s1 = padd(*r)
    s2 = padd(pmul(r[0],r[1]),pmul(r[0],r[2]),pmul(r[1],r[2]))
    yh = pscale(pmul(pmul(r[0],r[1]),r[2]),-1)
    qx = padd(xh,s2)
    qy = padd(pscale(yh,-1),pscale(pmul(s1,s2),-1))
    assert ppow(qy,2) == pmul(pmul(padd(qx,pscale(roots[0],-1)),
                                      padd(qx,pscale(roots[1],-1))),
                                  padd(qx,pscale(roots[2],-1)))
    acurve = padd(pmul(roots[0],roots[1]),pmul(roots[0],roots[2]),
                  pmul(roots[1],roots[2]))
    assert padd(pscale(ppow(qx,2),3),acurve) == pscale(pmul(s1,qy),-2)
    assert padd(ppow(s1,2),pscale(qx,-2)) == xh
    assert padd(pscale(pmul(s1,padd(qx,pscale(xh,-1))),-1),pscale(qy,-1)) == yh


def quadrics(d):
    # Monomial order a^2,b^2,c^2,ab,ac,bc,w^2.
    terms = [mul(d,mul(e,e)) for e in BASIS]
    terms += [scale(mul(d,mul(BASIS[i],BASIS[j])),2)
              for i,j in ((0,1),(0,2),(1,2))]
    return [[v[1] for v in terms]+[2], [v[2] for v in terms]+[-3]]


def evalq(q, v):
    a,b,c,w = v
    return sum(x*y for x,y in zip(q,(a*a,b*b,c*c,a*b,a*c,b*c,w*w)))


def main():
    data = json.loads(DATA.read_text())
    identity_checks()
    symbolic_norm_check()
    alpha = (-6,2,-3)
    assert add(add(mul(mul(alpha,alpha),alpha),scale(alpha,-51)),(142,0,0)) == ZERO
    assert -4*3**3-27*2**2 == -216
    assert -4*(-51)**3-27*142**2 == -13824
    assert all(r**3+3*r+2 for r in (-2,-1,1,2))

    integral_candidates = {}
    for p in (2,3):
        survivors = []
        for v in product(range(p),repeat=3):
            if not any(v):
                continue
            q = tuple(F(t,p) for t in v)
            coeffs = (trace(q),F(trace(q)**2-trace(mul(q,q)),2),norm(q))
            if all(t.denominator == 1 for t in coeffs):
                survivors.append(v)
        assert not survivors
        integral_candidates[p] = p**3-1
    mod3_table = [[*v,norm(v)%27] for v in product(range(3),repeat=3)
                  if any(v) and second_form(v)%9 == 0]
    assert mod3_table == data["integral_basis_mod3_table"]

    h = lambda t:t**3+3*t+2
    lo, hi = F(-3,5),F(-59,100)
    assert h(lo) < 0 < h(hi)
    # U(t)=1+t-t^2 is increasing throughout [lo,hi].
    assert F(1,25) == 1+lo-lo**2 < 1+hi-hi**2 < F(1,16)
    assert F(5,1)**2 < (3*3)*3   # 5/sqrt(3)<3, using positive squares.
    c_bound = (1+5+F(3,2)*F(3,5)*3)/(3*(1+F(59,100)**2))
    b_bound = 3+2*F(3,5)
    a_bound = 1+4*F(3,5)+2*F(3,5)**2
    assert c_bound < 3 and b_bound < 5 and a_bound < 5
    # Minkowski constant < 16*(5/2)/(3*3)=40/9<5.
    assert F(5,2)**2 > 6 and F(40,9) < 5

    U, A, pi = (1,1,-1),(0,-1,-1),(3,-1,1)
    AU = mul(A,U)
    assert AU == (0,-3,-5)
    for name, value in (("theta",THETA),("theta_plus_one",(1,1,0)),
                        ("pi",pi),("U",U),("A",A),("AU",AU)):
        assert norm(value) == data["norms"][name]
    units = []
    for v in product(range(-4,5),range(-4,5),range(-2,3)):
        assert norm_form(v) == norm(v)
        assert second_form(v) == (trace(v)**2-trace(mul(v,v)))//2
        if norm(v) == 1:
            units.append(list(v))
    assert units == data["unit_box_solutions"]
    assert len(list(product(range(-4,5),range(-4,5),range(-2,3)))) == 405

    generators = ((-1,0,0),U,THETA,(1,1,0),pi)
    norm_square_reps = set()
    for exponents in product((0,1),repeat=5):
        v = ONE
        for e,g in zip(exponents,generators):
            if e:
                v = mul(v,g)
        nv = norm(v)
        if nv > 0 and isqrt(nv)**2 == nv:
            norm_square_reps.add(v)
    assert norm_square_reps == {ONE,A,U,AU}

    parity_rows = 0
    for name, d in (("A",A),("U",U),("AU",AU)):
        qs = quadrics(d)
        assert qs == data["coverings"][name]["quadrics"]
        rows = []
        for v in product(range(2),repeat=4):
            if not any(v) or any(evalq(q,v)%2 for q in qs):
                continue
            residues = [evalq(q,v)%4 for q in qs]
            assert residues != [0,0]
            rows.append({"parity":list(v),"residues":residues})
        assert rows == data["coverings"][name]["parity_rows"]
        parity_rows += len(rows)
        # Independent direct modulo-four check, retaining primitive vectors.
        assert not any(any(t%2 for t in v) and all(evalq(q,v)%4 == 0 for q in qs)
                       for v in product(range(4),repeat=4))
    assert parity_rows == 9

    f = lambda x:x**3-51*x+142
    for p in (5,7):
        points = [(x,y) for x,y in product(range(p),repeat=2) if (y*y-f(x))%p == 0]
        assert 1+len(points) == data["finite_field_orders"][str(p)]
        assert (-16*(4*(-51)**3+27*142**2))%p != 0
    slope = F(3*3**2-51,2*4)
    x2 = slope*slope-2*3
    y2 = slope*(3-x2)-4
    assert (x2,y2) == (3,-4)
    assert {F(F(y,4)-1,2) for y in (4,-4)} == {0,-1}
    assert all((a*a+b*b)%3 for a,b in product(range(3),repeat=2) if a or b)

    print("PASS: exact Frobenius--Euler cubic transformation and discriminant;")
    print("      polynomial halving identities; 33 integral-basis candidates;")
    print("      all 405 bounded unit candidates; four norm-square classes;")
    print("      three derived coverings and all nine primitive parity rows;")
    print("      good-reduction orders 3 and 9, and the rational order-three point.")


if __name__ == "__main__":
    main()
