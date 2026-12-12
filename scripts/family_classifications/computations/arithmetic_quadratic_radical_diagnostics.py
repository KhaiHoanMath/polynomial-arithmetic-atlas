"""Independent diagnostics for arithmetic_quadratic_radical.py.

The classification algorithm itself does not use these direct polynomial
factorizations/Galois routines. They are deliberately separate checks.
"""
import json
import math
import time
from collections import Counter
from pathlib import Path
import sympy as sp
from arithmetic_quadratic_radical import classify

ROOT=Path(__file__).resolve().parent
X=sp.Symbol("X")

def perm_order(p):
    unseen=set(range(len(p)))
    order=1
    while unseen:
        start=min(unseen)
        j=start
        length=0
        while j in unseen:
            unseen.remove(j)
            length+=1
            j=p[j]
        assert j==start
        order=math.lcm(order,length)
    return order

def small_checks():
    rows=[]
    for c in [-20,-16,-13,-12,-10,-7,-4,-3,-2,1,2,3,4,5,6,12,20]:
        for d in [1,2,3]:
            start=time.time()
            result=classify(c,d,include_elements=True)
            polynomial=sp.Poly(X**(2*d)-X**d-c,X)
            factors=polynomial.factor_list()[1]
            degrees=sorted(f.degree() for f,mult in factors)
            assert sorted(result["factor_degrees"])==degrees
            direct_order=None
            distribution=None
            if len(factors)==1:
                group=sp.polys.numberfields.galois_group(polynomial)[0]
                direct_order=int(group.order())
                assert direct_order==result["order"]
                distribution=dict(sorted(Counter(
                    perm_order(p) for p in result["permutations"]).items()))
                direct_distribution=dict(sorted(Counter(
                    int(p.order()) for p in group.generate_schreier_sims()).items()))
                assert distribution==direct_distribution
            rows.append({
                "c":c,"d":d,"our_order":result["order"],
                "direct_order":direct_order,"factor_degrees":degrees,
                "element_order_distribution":distribution,
                "exact_coherence":True,
                "seconds":round(time.time()-start,3)})
    (ROOT/"arithmetic_quadratic_radical_checks.json").write_text(
        json.dumps(rows,indent=2)+"\n")
    return {"cases":len(rows),
            "irreducible_group_comparisons":sum(
                r["direct_order"] is not None for r in rows),
            "all_passed":True}

def extended_checks():
    rows=[]
    pairs=[(-7,6),(-19,6),(-49,6),(-2,7),(1,5),(1,6),(1,8),
           (-16,4),(-144,4),(6,4),(0,12),(-1,15)]
    for c,d in pairs:
        start=time.time()
        result=classify(c,d,include_elements=True)
        factors=sp.Poly(X**(2*d)-X**d-c,X).factor_list()[1]
        degrees=sorted(f.degree() for f,mult in factors)
        assert sorted(result["factor_degrees"])==degrees
        if "permutations" in result:
            perms={tuple(p) for p in result["permutations"]}
            assert tuple(range(2*d)) in perms
            assert all(tuple(p[q[i]] for i in range(2*d)) in perms
                       for p in perms for q in perms)
        result.pop("permutations",None)
        result.pop("elements",None)
        result["direct_factor_degrees"]=degrees
        result["seconds"]=round(time.time()-start,3)
        rows.append(result)
    (ROOT/"arithmetic_quadratic_radical_extended_checks.json").write_text(
        json.dumps(rows,indent=2)+"\n")
    return {"cases":len(rows),"all_passed":True}

if __name__=="__main__":
    print(json.dumps({"small":small_checks(),"extended":extended_checks()},
                     indent=2))
