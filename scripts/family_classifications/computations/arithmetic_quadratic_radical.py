"""Exact groups of X^(2d)-X^d-c by quadratic powers and degree <= 6 tests.

Research implementation, 12 December 2026.  No factorization or Galois
calculation of the degree-2d polynomial is used by classify().
SymPy is used for exact number-field arithmetic and bounded-degree factoring.
Hermite normal form chooses coherent radical constants by a finite exact
search over at most d^2 pairs. No numerical approximation is used.
"""
from __future__ import annotations

from fractions import Fraction as Q
from math import gcd, isqrt
from itertools import product
import json
import sympy as sp
from sympy.polys.numberfields import primitive_element
from sympy.matrices.normalforms import hermite_normal_form


def sfpart(n):
    """Return signed squarefree s and v > 0 with n = s v²."""
    # A deterministic check also for levels above SymPy's 64-bit primality
    # guarantee. Factorization is only used to propose the prime divisors.
    factors = sp.factorint(abs(n))
    s = -1 if n < 0 else 1
    v = 1
    for p, e in factors.items():
        p, e = int(p), int(e)
        if p >= 1 << 64:
            from flint import fmpz
            if not fmpz(p).is_prime():
                raise ArithmeticError("Uncertified factor in quadratic discriminant")
        if e % 2:
            s *= p
        v *= p ** (e // 2)
    assert s * v * v == n
    return s, v


def mul(a, b, D):
    return (a[0]*b[0] + D*a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def power(a, n, D):
    ans = (Q(1), Q(0))
    while n:
        if n & 1:
            ans = mul(ans, a, D)
        a = mul(a, a, D)
        n //= 2
    return ans


def integer_power_roots(n, d):
    r, ok = sp.integer_nthroot(abs(n), d)
    if not ok:
        return []
    r = int(r)
    if n < 0:
        return [-r] if d % 2 else []
    return [r] if d % 2 or not r else [r, -r]


def quadratic_power_root(c, d, e, f, w, sf, v):
    """Find b in K with b^d = (alpha^e beta^f)^w, or return None.

    All possible integral traces and norms are checked in an explicit finite
    region.  The norm test is done first and usually makes the region small.
    """
    alpha = (Q(1, 2), Q(v, 2))
    beta = (Q(1, 2), Q(-v, 2))
    a = mul(power(alpha, e, sf), power(beta, f, sf), sf)
    aw = power(a, w, sf)
    if sf == 1:
        value = aw[0] + aw[1]
        assert value.denominator == 1
        roots = integer_power_roots(value.numerator, d)
        return ((Q(roots[0]), Q(0)), a) if roots else (None, a)
    norms = integer_power_roots((-c)**(w*(e+f)), d)
    for M in norms:
        if sf < 0:
            if M <= 0:
                continue
            bound = isqrt(4*M)
        else:
            exponent = (w*(e+f) + d - 1)//d
            bound = 2*(abs(c)+2)**exponent
        for T in range(-bound, bound+1):
            disc = T*T-4*M
            if disc % sf:
                continue
            s2 = disc//sf
            if s2 < 0:
                continue
            s = isqrt(s2)
            if s*s != s2:
                continue
            for sign in ([1] if s == 0 else [1, -1]):
                b = (Q(T, 2), Q(sign*s, 2))
                if power(b, d, sf) == aw:
                    return b, a
    return None, a


def eval_poly(coeffs, value, field):
    ans = field.zero
    for a in coeffs:
        ans = ans*value + field.convert(a)
    return ans


def key(a):
    return tuple((int(x.numerator), int(x.denominator)) for x in a.to_list())


def group_orbits(perms, degree):
    unseen = set(range(degree))
    out = []
    while unseen:
        seed = min(unseen)
        orbit = {p[seed] for p in perms}
        assert seed in orbit
        out.append(sorted(orbit))
        unseen -= orbit
    return out


def classify(c, d, include_elements=False):
    """Return the exact group and factor-orbit degrees for one integral level.

    In the noncyclotomic branch, include_elements=True also expands the full
    affine-pair permutation group.  Levels c=0 and c=-1 return the direct
    cyclotomic group descriptions from Section 8 of the accompanying proof;
    their element lists are not expanded by this optional flag.
    """
    if not __debug__:
        raise RuntimeError("Run without Python -O. The consistency checks use assertions.")
    if type(c) is not int or type(d) is not int or d < 1:
        raise ValueError("c must be integral and d positive")
    if c == 0:
        return {"c": c, "d": d, "case": "zero level", "group": "U_d",
                "order": int(sp.totient(d)),
                "factor_degrees": [1] + [int(sp.totient(k)) for k in sp.divisors(d)],
                "zero_multiplicity": d}
    if c == -1:
        N = 6*d
        return {"c": c, "d": d, "case": "cyclotomic level", "group": "U_(6d)",
                "order": int(sp.totient(N)),
                "factor_degrees": [int(sp.totient(6*k)) for k in sp.divisors(d)
                                   if gcd(d//k, 6) == 1]}

    sf, v = sfpart(1+4*c)
    split = sf == 1
    wK = 6 if sf == -3 else 2
    w = gcd(d, wK)
    x = sp.Symbol('x')
    zeta = sp.exp(2*sp.pi*sp.I/d) if d > 1 else sp.Integer(1)
    radical = sp.sqrt(sf)
    generators = [zeta] if split else [zeta, radical]
    polynomial, coeffs, representations = primitive_element(generators, x, ex=True)
    theta = sum(a*b for a,b in zip(coeffs, generators))
    field = sp.QQ.algebraic_field(theta)
    # Keep powers and factor tests in the same exact primitive-element basis.
    assert field.mod.to_list() == sp.Poly(polynomial, x).all_coeffs()
    z = field.new(representations[0])
    rr = field.one if split else field.new(representations[1])
    assert z**d == field.one and rr**2 == field.convert(sf)
    alpha = (field.one + v*rr)/field.convert(2)
    beta = (field.one - v*rr)/field.convert(2)
    zp = [z**j for j in range(d)]
    zlog = {key(a): j for j,a in enumerate(zp)}
    assert len(zlog) == d

    def pair_to_field(a):
        aa = field.convert(sp.Rational(a[0].numerator, a[0].denominator))
        bb = field.convert(sp.Rational(a[1].numerator, a[1].denominator))
        return aa+bb*rr

    relations = {}
    bounded_tests = 0
    max_test_degree = 0
    for e,f in product(range(d), repeat=2):
        bpair, _ = quadratic_power_root(c,d,e,f,w,sf,v)
        if bpair is None:
            continue
        b = pair_to_field(bpair)
        a = alpha**e * beta**f
        assert b**d == a**w
        tau = a / b**(d//w)
        js = [j for j in range(w) if zp[(d//w)*j] == tau]
        assert len(js) == 1
        j = js[0]
        target = b*zp[j]
        bounded_tests += 1
        max_test_degree = max(max_test_degree, w)
        poly = sp.Poly.from_list(
            [field.one] + [field.zero] * (w - 1) + [-target], x, domain=field)
        factors = poly.factor_list()[1]
        root = None
        for fac, mult in factors:
            if fac.degree() == 1:
                aa,bb = fac.rep.to_list()
                root = -bb/aa
                break
        if root is not None:
            assert root**d == a
            relations[(e,f)] = root

    # Build the full-rank inverse-image lattice of R in Z^2.  Its two HNF
    # basis vectors need only two choices of radical constants.  Search over
    # their d^2 possible root-of-unity labels, imposing the d-axis identities.
    R = set(relations)
    assert all(((e+e2)%d,(f+f2)%d) in R for e,f in R for e2,f2 in R)
    generators = [(d,0),(0,d)] + sorted(R)
    lattice = sp.Matrix(2,len(generators),lambda i,j: generators[j][i])
    basis = hermite_normal_form(lattice)
    inverse = basis.inv()
    axes = inverse*sp.diag(d,d)
    assert all(t.q == 1 for t in axes)
    raw=[]
    for k in range(2):
        e,f = int(basis[0,k]),int(basis[1,k])
        raw.append(relations[(e%d,f%d)]*alpha**(e//d)*beta**(f//d))
    labels=None
    for j1,j2 in product(range(d),repeat=2):
        lam1,lam2=raw[0]*zp[j1],raw[1]*zp[j2]
        if (lam1**int(axes[0,0])*lam2**int(axes[1,0]) == alpha and
            lam1**int(axes[0,1])*lam2**int(axes[1,1]) == beta):
            labels=(lam1,lam2)
            break
    assert labels is not None
    kappa={}
    for r in R:
        coordinates=inverse*sp.Matrix(r)
        assert all(t.q == 1 for t in coordinates)
        kappa[r]=labels[0]**int(coordinates[0])*labels[1]**int(coordinates[1])
        assert kappa[r]**d == alpha**r[0]*beta**r[1]
    assert kappa[(0,0)] == field.one
    for e,f in R:
        for ee,ff in R:
            r = ((e+ee)%d,(f+ff)%d)
            expected = kappa[r] * alpha**((e+ee)//d) * beta**((f+ff)//d)
            if kappa[(e,f)]*kappa[(ee,ff)] != expected:
                raise ArithmeticError("Exact lattice coherence failed")

    # Enumerate the known abelian base group; verify the proposed images in F.
    units = [u for u in range(d) if gcd(u,d)==1] if d > 1 else [0]
    automorphisms = []
    for eps,u in product(([0] if split else [0,1]), units):
        images = [zp[u%d]] if split else [zp[u%d], (-1)**eps*rr]
        theta_image = sum((field.convert(a)*b for a,b in zip(coeffs,images)), field.zero)
        if eval_poly(field.mod.to_list(),theta_image,field) != field.zero:
            continue
        auto = lambda y, ti=theta_image: eval_poly(y.to_list(),ti,field)
        if auto(z) != zp[u%d] or auto(rr) != (-1)**eps*rr:
            continue
        automorphisms.append((eps,u,theta_image))
    assert len(automorphisms) == field.mod.degree()

    elements=[]
    permutations=[]
    for eps,u,theta_image in automorphisms:
        constraints=[]
        for r in sorted(R):
            sr = (r[1],r[0]) if eps else r
            lhs = eval_poly(kappa[r].to_list(),theta_image,field)/kappa[sr]
            assert key(lhs) in zlog
            constraints.append((r,zlog[key(lhs)]))
        for t1,t2 in product(range(d),repeat=2):
            if all((r[0]*t1+r[1]*t2-j)%d==0 for r,j in constraints):
                elements.append((t1,t2,eps,u))
                perm=[]
                for i in range(2):
                    for j in range(d):
                        perm.append((i^eps)*d + (u*j+(t1,t2)[i])%d)
                permutations.append(tuple(perm))
    expected = len(automorphisms)*d*d//len(R)
    assert len(elements) == expected
    assert len(set(permutations)) == expected
    orbits=group_orbits(permutations,2*d)
    result={"c":c,"d":d,"squarefree_discriminant":sf,"base_degree":len(automorphisms),
            "w":w,"bounded_tests":bounded_tests,"max_test_degree":max_test_degree,
            "relation_count":len(R),"relations":[list(r) for r in sorted(R)],
            "radical_kernel_order":d*d//len(R),"order":len(elements),
            "factor_degrees":[len(o) for o in orbits],"coherence":"exactly verified"}
    if include_elements:
        result["elements"]=[list(g) for g in elements]
        result["permutations"]=[list(p) for p in permutations]
    return result


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('c',type=int)
    p.add_argument('d',type=int)
    p.add_argument('--elements',action='store_true')
    args=p.parse_args()
    print(json.dumps(classify(args.c,args.d,include_elements=args.elements),indent=2))
