#!/usr/bin/env python3
"""Exact certificates for the p=13,17,23,41 supplement."""
from pathlib import Path
import argparse
import json
from fractions import Fraction
from flint import nmod_poly, fmpq, fmpq_poly
from verify_yamamura_small_primes import SETS, harmonic_tree, leading, vp_int, vp_rat

EXCLUSIONS={13:3,17:3,23:11,41:5}

def prime_divisors(n):
    out=[]
    q=2
    while q*q<=n:
        if n%q==0:
            out.append(q)
            while n%q==0:n//=q
        q+=1
    if n>1:out.append(n)
    return out

def fields():
    rows=[]
    for p,r in EXCLUSIONS.items():
        X=nmod_poly([0,1],p)
        for h in range(1,p):
            f=nmod_poly([pow(j,-1,p) for j in range(1,h+1)],p)
            lc,factors=f.factor()
            rebuilt=nmod_poly([int(lc)],p)
            factors_out=[]
            for g,e in factors:
                d=g.degree()
                rebuilt*=g**e
                assert X.pow_mod(p**d,g)==X%g
                for q in prime_divisors(d):
                    assert g.gcd(X.pow_mod(p**(d//q),g)-X)==1
                odd=p**d-1
                while odd%2==0:odd//=2
                odd_root=X.pow_mod(odd,g)==1
                is_one=g==X-1
                without=odd
                while without%r==0:without//=r
                test=X.pow_mod(without,g)
                if odd_root and not is_one:
                    assert test!=1, (p,r,h,str(g),odd,without)
                factors_out.append({"factor":str(g),"degree":d,"multiplicity":e,
                                    "odd_order":odd_root,"root_is_one":is_one,
                                    "odd_part_p_power_minus_one":odd,
                                    "r_free_part":without,
                                    "X_to_r_free_part_mod_factor":str(test)})
            assert rebuilt==f
            rows.append({"p":p,"forbidden_divisor":r,"h":h,
                         "partial_log_over_X":str(f),"leading_coefficient":int(lc),
                         "factors":factors_out})
    return rows

def diagnostics(bound):
    H=Fraction(0)
    rows=[]
    for n in range(1,bound+1):
        H+=Fraction(1,n)
        ps=[p for p,r in EXCLUSIONS.items() if n%p==0 and n%r!=0] if n%2 else []
        if not ps:continue
        D=fmpq_poly([1]+[fmpq(1,j) for j in range(1,n+1)]).discriminant()
        D=Fraction(int(D.numerator),int(D.denominator))
        checks=[]
        for p in ps:
            a,_=leading(n,p);b=vp_int(n,p);c=vp_rat(H+1,p)
            actual=vp_rat(D,p)
            prediction=b-a*(n-p**b)+(p**b-1)*c
            assert actual==prediction and actual%2==b%2
            checks.append({"p":p,"a":a,"b":b,"c":c,"valuation":actual})
        rows.append({"n":n,"checks":checks})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--discriminants-through",type=int,default=0)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("yamamura_harmonic_primes_certificate.json"))
    args=parser.parse_args()
    for p in EXCLUSIONS:
        SETS[p]=[p-1,p*(p-1),p*p-1]
    result={"harmonic_trees":[harmonic_tree(p) for p in EXCLUSIONS],
            "finite_field_tables":fields()}
    if args.discriminants_through:
        result["discriminant_diagnostics"]=diagnostics(args.discriminants_through)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({
        "harmonic_candidates": sum(
            t["tested_children"] for t in result["harmonic_trees"]),
                      "finite_field_polynomials":len(result["finite_field_tables"]),
                      "discriminants":len(result.get("discriminant_diagnostics",[])),
                      "output":str(args.output)}))

if __name__=="__main__":main()
