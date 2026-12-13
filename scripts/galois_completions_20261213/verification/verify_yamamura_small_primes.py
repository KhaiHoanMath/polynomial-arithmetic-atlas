#!/usr/bin/env python3
"""Exact finite ingredients and diagnostic discriminants for the small-prime theorem.

The proof is in yamamura_small_primes.md.  The harmonic trees are exhaustive
finite proof inputs.  Optional discriminants are independent diagnostics.
The standard-library part proves all harmonic tables; python-flint is used
for finite-field identities and optional exact rational discriminants.
"""
from __future__ import annotations
import argparse
import json
from fractions import Fraction
from pathlib import Path

SETS = {
    3: [2, 7, 22],
    5: [4, 20, 24],
    7: [6, 42, 48, 295, 299, 337, 341, 2096, 2390,
        14675, 16731, 16735, 102728],
}

def vp_int(a: int, p: int) -> int:
    if a == 0:
        raise ValueError("valuation of zero")
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e

def vp_rat(x: Fraction, p: int) -> int:
    return vp_int(x.numerator, p) - vp_int(x.denominator, p)

def leading(n: int, p: int) -> tuple[int, int]:
    a, P = 0, 1
    while P*p <= n:
        a, P = a+1, P*p
    return a, n//P

def harmonic_tree(p: int) -> dict:
    """One integer-modulus prefix pass; no rational reconstruction assumptions.

    Let A=floor(log_p(max candidate)).  All p^A/j are p-integral.
    Their sum modulo p^(A+3), divided exactly by p^A, gives H_n mod p^3
    when H_n is p-integral.  Every candidate below is integral, either
    directly (n<p) or by H_(pu+r)=H_u/p+sum_{p not|j}1/j.
    """
    parents = [0] + SETS[p]
    candidates = {p*u+r for u in parents for r in range(p)} - {0}
    stop = max(candidates)
    A, _ = leading(stop, p)
    modulus = p**(A+3)
    scale = p**A
    h = 0
    residues = {}
    for n in range(1, stop+1):
        u, e = n, 0
        while u % p == 0:
            u //= p
            e += 1
        h = (h + p**(A-e)*pow(u, -1, modulus)) % modulus
        if n in candidates:
            assert h % scale == 0, (p, n, "not integral")
            residues[n] = h//scale
    assert {n for n,r in residues.items() if r % p == 0} == set(SETS[p])
    assert all(residues[n] != 0 for n in candidates), "need more precision"
    rows = []
    for u in parents:
        row = [None if p*u+r == 0 else residues[p*u+r] for r in range(p)]
        rows.append({"parent":u, "H_children_mod_p3":row,
                     "valuations":[None if x is None else vp_int(x,p) for x in row]})
    positive = []
    for n in SETS[p]:
        e = vp_int(residues[n], p)
        positive.append({"n":n,"valuation":e,"unit_mod_p":residues[n]//p**e % p})
    return {"p":p,"scale_exponent":A,"modulus":modulus,
            "tested_children":len(candidates),"last_child":stop,
            "J":SETS[p],"rows":rows,"positive":positive}

def finite_field_tables() -> list[dict]:
    from flint import nmod_poly
    out=[]
    for p in SETS:
        X=nmod_poly([0,1],p)
        if p == 7:
            # The two explicit identities printed in the proof.
            Q=X**4+3*X**3+4*X**2+6*X+5
            R=3*X**3+4*X**2+2*X+2
            assert X.pow_mod(49,Q)-X%Q == R
            assert (X**2+4*X)*Q+(2*X**3+2*X**2+4)*R == 1
        for h in range(1,p):
            f=nmod_poly([pow(j,-1,p) for j in range(1,h+1)],p)
            lc,factors=f.factor()
            rebuilt=nmod_poly([int(lc)],p)
            rows=[]
            for factor,mult in factors:
                rebuilt *= factor**mult
                degree=factor.degree()
                # Verify irreducibility directly, without trusting factor().
                assert X.pow_mod(p**degree,factor) == X % factor
                primes=[]
                dd=degree
                q=2
                while q*q<=dd:
                    if dd%q==0:
                        primes.append(q)
                        while dd%q==0:dd//=q
                    q+=1
                if dd>1:primes.append(dd)
                for q in primes:
                    assert factor.gcd(X.pow_mod(p**(degree//q),factor)-X)==1
                odd=p**degree-1
                while odd%2==0:odd//=2
                odd_root=(X.pow_mod(odd,factor)==1)
                is_one=(factor == X-1)
                assert odd_root == is_one, (p,h,factor,odd)
                rows.append({"factor":str(factor),"multiplicity":mult,
                             "degree":degree,"odd_part_field_order":odd,
                             "X_to_odd_mod_factor":str(X.pow_mod(odd,factor)),
                             "odd_order_roots":odd_root})
            assert rebuilt == f
            out.append({"p":p,"leading_digit":h,"partial_log_over_X":str(f),
                        "leading_coefficient":int(lc),"factors":rows})
    return out

def discriminant_diagnostics(bound: int) -> list[dict]:
    from flint import fmpq_poly, fmpq
    out=[]
    H=Fraction(0)
    for n in range(1,bound+1):
        H += Fraction(1,n)
        ps=[p for p in SETS if n%p==0] if n%2 else []
        if not ps:continue
        f=fmpq_poly([1]+[fmpq(1,j) for j in range(1,n+1)])
        disc=f.discriminant()
        d=Fraction(int(disc.numerator),int(disc.denominator))
        checks=[]
        for p in ps:
            b=vp_int(n,p)
            actual=vp_rat(d,p)
            if (p,n)==(3,21):
                assert actual == -34
                checks.append({"p":p,"actual":actual,"exception":True})
                continue
            a,_=leading(n,p)
            c=vp_rat(1+H,p)
            predicted=b-a*(n-p**b)+(p**b-1)*c
            assert actual==predicted, (n,p,actual,predicted)
            assert actual%2==b%2
            checks.append({"p":p,"b":b,"a":a,"c":c,
                           "actual":actual,"predicted":predicted})
        out.append({"n":n,"checks":checks})
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--discriminants-through",type=int,default=0)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("yamamura_small_primes_certificate.json"))
    args=parser.parse_args()
    result={"harmonic_trees":[harmonic_tree(p) for p in SETS],
            "finite_field_tables":finite_field_tables()}
    if args.discriminants_through:
        result["discriminant_diagnostics"] = discriminant_diagnostics(
            args.discriminants_through)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({
        "harmonic_candidates": sum(
            x["tested_children"] for x in result["harmonic_trees"]),
                      "finite_field_polynomials":len(result["finite_field_tables"]),
                      "discriminants":len(result.get("discriminant_diagnostics",[])),
                      "output":str(args.output)}))

if __name__ == "__main__":
    main()
