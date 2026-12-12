#!/usr/bin/env python3
"""Exact diagnostic checks for the complete integral quartic/octic theorems.
These finite checks do not replace their infinite-range proofs.
Run with Python 3 and SymPy. No network or external data is used.
"""
from math import isqrt
from pathlib import Path
import json
import sympy as sp

X,Z,A,T,W=sp.symbols("X Z A T W")

def square(n):
    n=int(n)
    return n>=0 and isqrt(n)**2==n

def resolvent_has_root(a,t):
    c=4*a-t*t
    if c==0:
        return True
    return any((r-a)*(r*r-4)==t*t
               for d in sp.divisors(abs(c)) for r in (int(d),-int(d)))

def quartic_group(a,t):
    if t==0:
        reducible=square(2-a) or square(-2-a)
        return "1" if a==-2 else ("C2" if reducible else "V4")
    if t==a+2 or t==-a-2:
        return "C3" if (a,abs(t)) in {(-3,1),(-10,8)} else "S3"
    D=16*a**4-4*a**3*t*t-128*a*a+144*a*t*t-27*t**4+256
    r=resolvent_has_root(a,t)
    return {(False,False):"S4",(False,True):"A4",(True,False):"D4",(True,True):"V4"}[(r,square(D))]

def signed_cubic_parameter(a):
    if abs(a)==3:
        return (1,1 if a==-3 else -1)
    if abs(a)<15:
        return None
    lo,hi=3,abs(a)+1
    while lo<=hi:
        mid=(lo+hi)//2
        b=mid**3-4*mid
        if b==abs(a):
            return (mid,1 if a>0 else -1)
        if b<abs(a):lo=mid+1
        else:hi=mid-1
    return None

def octic_group(a):
    if a==0:return "V4"
    if a==4:return "S3"
    if a==-4:return "S3xC2"
    if square(a):return "S4"
    q=signed_cubic_parameter(a)
    if q:
        s,eps=q
        return "D4" if eps==1 and square(s) else "D4xC2"
    return "S4xC2"

def expected_octic_factor_degrees(a):
    if a==0:return [(4,2)]
    if a==4:return [(1,1),(1,1),(3,1),(3,1)]
    if a==-4:return [(2,1),(6,1)]
    if octic_group(a) in {"S4","D4"}:return [(4,1),(4,1)]
    return [(8,1)]

def direct_group(f):
    fac=sp.factor_list(f,X)[1]
    if len(fac)==1:
        q,e=fac[0]
        d=sp.degree(q,X)
        if d==1:return "1"
        G,_=sp.polys.numberfields.galois_group(q,X)
        if d==2:return "C2"
        return {(3,3):"C3",(3,6):"S3",(4,4):("C4" if G.is_cyclic else "V4"),(4,8):"D4",(4,12):"A4",(4,24):"S4"}[(d,G.order())]
    nonlin=[q for q,e in fac if sp.degree(q,X)>1]
    if not nonlin:return "1"
    if any(sp.degree(q,X)==3 for q in nonlin):
        q=next(q for q in nonlin if sp.degree(q,X)==3)
        G,_=sp.polys.numberfields.galois_group(q,X)
        return "C3" if G.order()==3 else "S3"
    discs=[sp.discriminant(q,X) for q in nonlin]
    # In this sparse family all reducible quadratic factors must share a field.
    assert all(square(discs[0]*d) for d in discs)
    return "C2"

def curve_count(a,b,p):
    return 1+sum(1 for x in range(p) for y in range(p)
                 if (y*y-x*x*x-a*x*x-b*x)%p==0)

def main():
    symbolic={}
    q=X**4-T*X**3+A*X**2+1
    dq=16*A**4-4*A**3*T**2-128*A*A+144*A*T*T-27*T**4+256
    assert sp.expand(sp.discriminant(q,X)-dq)==0
    r=(Z-A)*(Z*Z-4)-T*T
    assert sp.expand(sp.discriminant(r,Z)-dq)==0
    f=X**4-A*X**3+2*X**2+1
    assert sp.expand(sp.discriminant(f,X)-A*A*(256-27*A*A))==0
    k=(X**4+1)**2-A*X**6
    g=X**4+W**3*X**3+2*W*W*X*X+2*W*X+1
    assert sp.expand(k.subs(A,W**6-4*W*W)-g*g.subs(X,-X))==0
    assert sp.expand(k.subs(A,W*W)-(X**4-W*X**3+1)*(X**4+W*X**3+1))==0
    symbolic["discriminants_resolvent_and_factorizations"]=True

    cases={(a,t) for a in range(-16,17) for t in range(-16,17)}
    cases.update({(-122,480),(-122,-480),(-954,6720),(-954,-6720),(-10,8),(-10,-8),(18,8),(72,16)})
    qcounts={}
    for a,t in sorted(cases):
        expected=quartic_group(a,t)
        actual=direct_group(X**4-t*X**3+a*X*X+1)
        assert actual==expected,(a,t,actual,expected)
        qcounts[actual]=qcounts.get(actual,0)+1

    oparams=set(range(-500,501))
    for s in range(1,21):
        if s!=2:oparams.update({s*(s*s-4),-s*(s*s-4)})
    for w in range(1,11):oparams.add(w**6-4*w*w)
    ocounts={}
    for a in sorted(oparams):
        poly=(X**4+1)**2-a*X**6
        actual=sorted((int(sp.degree(q,X)),e) for q,e in sp.factor_list(poly,X)[1])
        expected=expected_octic_factor_degrees(a)
        assert actual==expected,(a,actual,expected)
        if a not in {0,4,-4}:
            G,_=sp.polys.numberfields.galois_group(X**4-a*X**3+2*X**2+1,X)
            assert G.order()==(8 if signed_cubic_parameter(a) else 24),(a,G.order())
        gn=octic_group(a)
        ocounts[gn]=ocounts.get(gn,0)+1

    mod16_squares={x*x%16 for x in range(16)}
    covers=[(2,0,6),(6,0,2),(2,0,8),(-1,-26,343),(7,-26,-49)]
    cover_residues={}
    for d,a,b in covers:
        residues={(d*u**4+a*u*u*v*v+b*v**4)%16
                  for u in range(16) for v in range(16) if u%2 or v%2}
        assert not(residues & mod16_squares),(d,a,b,residues)
        cover_residues[str((d,a,b))]=sorted(residues)

    counts={"E3":{p:curve_count(0,-3,p) for p in (5,7)},
            "E27":{p:curve_count(0,-27,p) for p in (5,7)},
            "E4":{p:curve_count(0,-4,p) for p in (3,5)},
            "E13_128":{p:curve_count(13,128,p) for p in (3,5)}}
    assert counts=={"E3":{5:2,7:8},"E27":{5:10,7:8},"E4":{3:4,5:4},"E13_128":{3:6,5:6}}
    out={"sympy_version":sp.__version__,"symbolic":symbolic,
         "quartic_cases_checked":len(cases),"quartic_group_counts":qcounts,
         "octic_parameters_checked":len(oparams),"octic_factorization_and_base_group_counts":ocounts,
         "local_cover_residues_mod16":cover_residues,"elliptic_good_reduction_counts":counts,
         "status":"All exact diagnostic checks passed. The infinite theorem is proved in the accompanying notes."}
    dest=Path(__file__).with_name("verification_results.json")
    dest.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))

if __name__=="__main__":main()
