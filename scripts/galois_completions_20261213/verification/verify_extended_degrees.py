#!/usr/bin/env python3
"""Exact certificates from three necessary square-fiber coefficients."""
import json, sys, time
from pathlib import Path
import sympy as sp

sys.set_int_max_str_digits(0)

a,t,z=sp.symbols("a t z")
out=[]
for n in map(int,sys.argv[1:] or ["14"]):
    started=time.time()
    m=n//2
    prev,cur=sp.Poly(0,z),sp.Poly(1,z)
    for r in range(n):
        prev,cur=cur,sp.Poly((z-(n-1-2*r)*t)*cur.as_expr()
                             +r*(a+r-1)*(1-t*t)*prev.as_expr(),z)
    root=sp.Poly(z**m,z)
    for j in range(1,m+1):
        root+=sp.Poly(sp.expand((cur-root**2).nth(n-j)/2)*z**(m-j),z)
    rem=cur-root**2
    coeffs=[]
    for j in range(m-1,-1,-1):
        raw=sp.factor(rem.nth(j))
        if raw==0:continue
        primitive=sp.Poly(raw,a,t).clear_denoms()[1].primitive()[1].as_expr()
        coeffs.append((j,primitive))
    print(f"n={n}: forced remainder built ({time.time()-started:.1f}s)",flush=True)
    resultants=[]
    # In degree divisible by four the first and third coefficients are both
    # odd in t, and their resultant vanishes identically.  Use the fourth
    # coefficient instead.  In the other even degrees use the third.
    other_indices=[1,3 if n%4==0 else 2]
    for j in other_indices:
        rr=sp.Poly(sp.resultant(coeffs[0][1],coeffs[j][1],t),a)
        resultants.append(rr)
        print(f"n={n}: resultant pair 0,{j}, degree={rr.degree()} ({time.time()-started:.1f}s)",flush=True)
    common=sp.gcd(resultants[0],resultants[1]).monic()
    c,factors=sp.factor_list(common.as_expr(),a)
    assert all(all(v>0 for v in sp.Poly(poly,a).all_coeffs()) for poly,e in factors),(n,factors)
    # An exact Euclidean certificate verifies the asserted gcd and excludes
    # specialization issues: after dividing both resultants by common, their
    # Bezout identity is a nonzero rational constant 1.
    first=resultants[0].exquo(common)
    second=resultants[1].exquo(common)
    u,v,h=sp.gcdex(first,second)
    assert h.as_expr()==1, h
    assert sp.expand((u*first+v*second).as_expr())==1
    out.append({"degree":n,"remainder_coefficients":[[j,str(v)] for j,v in coeffs[:max(other_indices)+1]],
                "resultant_pairs":[[0,j] for j in other_indices],
                "resultants":[str(r.as_expr()) for r in resultants],
                "gcd":str(common.as_expr()),
                "gcd_factorization":{"constant":str(c),"factors":[[str(q),e] for q,e in factors]},
                "reduced_resultant_bezout":[str(u.as_expr()),str(v.as_expr())],
                "elapsed_seconds":time.time()-started})
    Path(__file__).with_name("extended_square_certificates.json").write_text(json.dumps(out,indent=2)+"\n")
    print(f"n={n}: gcd degree {common.degree()}, all {len(factors)} factors positive for a>0; exact Bezout identity verified ({time.time()-started:.1f}s)",flush=True)
