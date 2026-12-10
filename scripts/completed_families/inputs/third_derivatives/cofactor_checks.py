"""Exact certificates for eight fixed-cofactor third-derivative families.

Run with Python, python-flint, and SymPy installed, without -O.
Finite Galois assertions are verified from explicit modular factors;
no Galois-group oracle is used.  The resultant table is computed over Q.
"""
from pathlib import Path
from math import gcd, lcm, isqrt
import json
import sympy as s
from flint import fmpz_poly, nmod_poly
from third_certificates import verify_case, check_factor

if not __debug__:
    raise RuntimeError("Run this verifier without -O.")

ROOT = Path(__file__).resolve().parent
x = s.symbols("x")
PHI = [
    (x-1)*(2*x*x-7*x+11)/6,
    -(x-1)*(x*x-5*x-2)/(6*x),
    (x-1)*(2*x*x+5*x-1)/(6*x*x),
    (x-1)*(11*x*x-7*x+2)/(6*x*x*x),
]
B = [s.factor(1-x*s.diff(h, x)) for h in PHI]

def integer_poly(h):
    p = s.Poly(s.expand(h), x)
    assert all(c.q == 1 for c in p.all_coeffs())
    return fmpz_poly([int(p.nth(i)) for i in range(p.degree()+1)])

def resultant(h, g):
    # FLINT directly preserves the degree-swap sign; this also checks norms.
    return int(integer_poly(h).resultant(integer_poly(g)))

assert resultant(x+1, -(x-1)**3) == 8

def modpoly(h, p):
    g = s.Poly(s.expand(h), x)
    return nmod_poly([int(g.nth(i)) % p for i in range(g.degree()+1)], p)

def rational_value(h, a, p):
    num, den = s.together(h).as_numer_denom()
    return int(modpoly(num, p)(a))*pow(int(modpoly(den, p)(a)), -1, p) % p

def finite_cases():
    needed = set()
    for m, ps in [
        (2,[3,5,7]), (3,[3,5,7]), (4,[3,5,7,11,13,17]),
        (6,[3,5,7,13,19,37,61]), (8,[3,5,7,13,17,19,37]),
        (10,[3,5,7,13,19]), (12,[3,5,7,11,17,19]),
        (18,[3,5,7,11,13,17,43,61,67]),
    ]:
        needed |= {m*p+j for p in ps for j in range(4)}
    needed.remove(10)
    data = json.loads((ROOT/"cofactor_certificates.json").read_text())
    assert [c["n"] for c in data] == sorted(needed)
    groups = {c["n"]: verify_case(c)[:2] for c in data}
    assert all((g == "A") == (n % 2 == 0 and isqrt(n)**2 == n)
               for n, (g,d) in groups.items())
    print("Verified", len(data), "finite cases; largest n =", max(needed))
    print("Alternating cases:", [n for n,(g,d) in groups.items() if g == "A"])
    return groups

def resultant_tables():
    output = {}
    for m in (6,8,10,12,18):
        ordinary = [set() for _ in range(4)]
        collisions = [set() for _ in range(4)]
        details = []
        for d in s.divisors(m):
            if d <= 1:
                continue
            q = s.cyclotomic_poly(d,x)
            for j in range(4):
                num,den = s.together(PHI[j]).as_numer_denom()
                r = abs(resultant(q,num))
                assert r > 0
                bad = [int(p) for p in s.factorint(r) if p > 3]
                ordinary[j].update(bad)
                details.append({"kind":"ordinary","order":int(d),
                                "j":j,"resultant":str(r),"primes":bad})
        for a in range(1,m):
            if gcd(a,m) != 1:
                continue
            for d in s.divisors(m):
                if d <= 2:
                    continue
                q = s.cyclotomic_poly(d,x)
                e = int(s.n_order(a,d))
                for j in range(4):
                    product = s.Integer(1)
                    for r in range(e):
                        num,den = s.together(B[j].subs(x,x**pow(a,r,d))).as_numer_denom()
                        v = s.rem(num*s.invert(den,q),q,x)
                        product = s.rem(product*v,q,x)
                    diff = s.together(B[j].subs(x,-1)**e-product)
                    num,den = diff.as_numer_denom()
                    r = abs(resultant(q,num))
                    assert r > 0
                    bad = [int(p) for p in s.factorint(r)
                           if p > 3 and int(p)%m == a]
                    collisions[j].update(bad)
                    details.append({"kind":"collision","residue":a,
                                    "order":int(d),"orbit_length":e,
                                    "j":j,"resultant":str(r),"primes":bad})
        output[str(m)] = {"ordinary":[sorted(v) for v in ordinary],
                          "collision":[sorted(v) for v in collisions],
                          "details":details}
    expected = {
        "6": {"ordinary":[[5,61],[37],[37],[5,61]],
              "collision":[[7,13],[19],[19],[7,13]]},
        "8": {"ordinary":[[5,13,6857],[5,17],[5,17],[5,13,6857]],
              "collision":[[5,7,13,19,109,577],[5,7,13,19,37],
                           [5,7,13,19,37],[5,7,13,19,109,577]]},
        "10": {"ordinary":[[5,11,41,61,1571],[5,11,101,751],
                              [5,11,101,751],[5,11,41,61,1571]],
               "collision":[[7,13,19,1381,4261],[7,11,13,19,31],
                            [7,11,13,19,31],[7,13,19,1381,4261]]},
        "12": {"ordinary":[[5,7,13,61,277],[17,37,709],
                              [17,37,709],[5,7,13,61,277]],
               "collision":[[7,13,17,37,61],[5,7,17,19],
                            [5,7,17,19],[7,13,17,37,61]]},
        "18": {"ordinary":[[5,61,199,9721,179533],[37,2557,25183],
                              [37,2557,25183],[5,61,199,9721,179533]],
               "collision":[[7,13,19,43,67,109,127,307],[19,5779],
                            [19,5779],[7,13,19,43,67,109,127,307]]},
    }
    for m in expected:
        for kind in expected[m]:
            assert output[m][kind] == expected[m][kind], (m,kind,output[m][kind])
    print("Verified exact resultant tables for m=6,8,10,12,18")
    return output

def exceptional_local_tables():
    tables = []
    for p in (109,577,6857):
        h0 = nmod_poly([-1]+[0]*7+[1],p)
        fac = h0.factor()[1]
        product = nmod_poly([1],p)
        for h,k in fac:
            assert k == 1
            check_factor(h,p)
            product *= h
        assert product == h0
        e = int(s.n_order(p,8))
        for j in (0,3):
            rows = []
            for h,k in fac:
                f = h.degree()
                root = -int(h[0]) % p if f == 1 else None
                if root == 1:
                    continue
                num,den = s.together(B[j]).as_numer_denom()
                norm = int(h.resultant(modpoly(num,p))) * pow(
                    int(h.resultant(modpoly(den,p))),-1,p) % p
                eigen_denominator = pow(norm,e//f,p)
                num,den = s.together(PHI[j]).as_numer_denom()
                ordinary = int(h.resultant(modpoly(num,p))) != 0
                rows.append({"factor":[int(v) for v in h],"root":root,
                             "degree":f,"norm_B":norm,
                             "eigen_denominator":eigen_denominator,
                             "ordinary":ordinary})
            number_exceptional = sum(r["degree"] for r in rows if not r["ordinary"])
            assert number_exceptional == (1 if p == 6857 else 0)
            singletons = [r for r in rows if r["degree"] == 1 and r["ordinary"]
                          and all(t is r or not t["ordinary"] or
                                  t["eigen_denominator"] != r["eigen_denominator"]
                                  for t in rows)]
            assert singletons, (p,j)
            if p == 6857:
                assert any(r["root"] == p-1 for r in singletons)
            tables.append({"p":p,"j":j,"operator_power":e,
                           "rows":rows,"isolated_roots":[r["root"] for r in singletons]})
    print("Verified isolated wild characters at p=109,577,6857")
    return tables

if __name__ == "__main__":
    finite_cases()
    data = {"resultants":resultant_tables(),"exceptional_local":exceptional_local_tables()}
    (ROOT/"cofactor_local_certificates.json").write_text(json.dumps(data,indent=2)+"\n")
    print("All cofactor certificates passed. Run exception10.py for the exceptional sextic.")
