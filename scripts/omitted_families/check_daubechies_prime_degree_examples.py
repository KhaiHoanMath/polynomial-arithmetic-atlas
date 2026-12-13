#!/usr/bin/env python3
"""Exact small certificates accompanying the proved prime-degree theorem.

These finite calculations check displayed identities and examples. The
unbounded prime-degree result is proved separately using Nagura and Jones.
"""
from __future__ import annotations
import argparse
import json
from math import gcd
import os
from pathlib import Path
os.environ.setdefault("SYMPY_GROUND_TYPES", "python")
import sympy as s

checks = 0
def require(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)

def valuation(a,p):
    a=int(a)
    require(a != 0,"Displayed shifted coefficients are nonzero")
    answer=0
    while a % p == 0:
        a//=p
        answer+=1
    return answer

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("daubechies_prime_degree_examples.json"))
    args=parser.parse_args()
    X=s.symbols("X")
    local=[]
    for n,p in [(3,5),(5,7),(7,11),(11,17),(13,17),(17,23),(19,23),(10,17)]:
        require(s.isprime(p) and n+1<p<2*n+1,"Local prime hypotheses")
        f=sum(s.binomial(2*n+1,j)*X**j for j in range(n+1))
        shifted=s.Poly(s.expand(f.subs(X,X-1)),X)
        formula=sum((-1)**(n-i)*s.binomial(2*n+1,i)*s.binomial(2*n-i,n-i)*X**i for i in range(n+1))
        require(s.expand(shifted.as_expr()-formula)==0,"Shifted coefficient identity")
        r=2*n+1-p
        ell=p-n-1
        vals=[valuation(shifted.nth(i),p) for i in range(n+1)]
        require(vals==[0 if i==r else 1 for i in range(n+1)],"Two-edge Newton polygon")
        if s.isprime(n):
            require(gcd(r,ell)==1,"Prime-degree cycle lengths are coprime")
        else:
            require((r,ell)==(4,6) and gcd(r,ell)==2,"Even-degree example does not isolate a six-cycle")
        local.append({"n":n,"p":p,"cycle_lengths":[r,ell],"shifted_coefficient_valuations":vals})
    P=sum(s.binomial(5+j,j)*X**j for j in range(6))
    R=X**3-18*X**2-3*X+18
    Q=X**2-5
    require(s.Poly(P+7*Q*R,X,modulus=37).is_zero,"Quintic mod-37 factorization")
    require(pow(5,18,37)==36,"Quadratic factor is irreducible")
    remainder=s.rem(X**37-X,R,X,modulus=37)
    require(s.Poly(remainder+12*X+2,X,modulus=37).is_zero,"Cubic Frobenius remainder")
    bezout=-3*R+(9*X**2+3*X-9)*(-12*X-2)
    require(s.Poly(bezout-1,X,modulus=37).is_zero,"Cubic has no finite-field root")
    require(s.gcd(s.Poly(P,X,modulus=37),s.Poly(s.diff(P,X),X,modulus=37)).degree()==0,"Quintic reduction is squarefree")
    data={
        "scope":"Exact finite identities and prime-degree base cases; the all-prime-degree proof is separate.",
        "newton_examples":local,
        "degree_five":{
            "polynomial":str(P),"prime":37,"scalar":-7,
            "factors":[str(Q),str(R)],"factor_degrees":[2,3],
            "quadratic_Euler_power":36,"cubic_Frobenius_remainder":str(remainder),
            "cubic_Bezout_identity_mod_37":"-3R+(9X^2+3X-9)(-12X-2)=1",
            "group":"S5", "group_reason":"Transitivity, a tame four-cycle at7 and a three-cycle from37 force order120."
        },
        "checks":{"assertions":checks,"status":"passed"}
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data["checks"],sort_keys=True))
    print(args.output)

if __name__=="__main__":
    main()
