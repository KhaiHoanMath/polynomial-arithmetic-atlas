#!/usr/bin/env python3
"""Independent finite checks for the symmetric Newton-conic boundary.

The manuscript's all-parameter proof is audited separately. These exact
checks emphasize the nonsplit extension and signed arithmetic constants.
"""
import hashlib, itertools, json, math
from pathlib import Path
from datetime import datetime, timezone
import sympy as S
from sympy.polys.numberfields import primitive_element

HERE=Path(__file__).resolve().parent

def check_identities():
    y,B,c,A,kappa,T,r,s,H=S.symbols('y B c A kappa T r s H', nonzero=True)
    a=[(y-B)/A,(c/y-B)/A,(-y-B)/A,(-c/y-B)/A]
    assert S.cancel((a[0]*a[3]/(a[1]*a[2])).subs(c,B**2)+1)==0
    assert S.cancel((a[0]*a[1]/(a[2]*a[3])).subs(c,-B**2)+1)==0
    assert S.cancel((a[0]/a[1]).subs(c,B**2)+y/B)==0
    assert S.cancel((a[2]/a[3]).subs(c,B**2)-y/B)==0
    parameter=kappa*y/(y*y+c)
    assert S.cancel((a[0]*a[1]+B*kappa/(A*A*parameter)).subs(c,-B**2))==0
    assert S.cancel((a[2]*a[3]-B*kappa/(A*A*parameter)).subs(c,-B**2))==0
    G=r+c*(s-r)/(H*H+c)
    F=(T*(H*H+c))**2-c*c*(s-r)**2*H*H
    assert S.cancel((H*H+c)**2*(T*T+c*(G-r)*(G-s))-F)==0
    # Smoothness of the conic is independent of the middle coefficient.
    b=S.symbols('b')
    matrix=S.Matrix([[c,-b/2,c*(r-s)/2],[-b/2,1,0],[c*(r-s)/2,0,0]])
    assert S.factor(matrix.det())==-c*c*(r-s)**2/4
    return 8

def check_nonsplit():
    rows=[]
    sigma=(1,0,3,2)
    for d in range(1,11):
        selected={eps:[] for eps in (0,1)}
        for v in itertools.product(range(d),repeat=4):
            E=(v[0]+v[3]-v[1]-v[2])%d
            for eps in (0,1):
                if E==eps%d: selected[eps].append(v)
        assert all(len(selected[eps])==d**3 for eps in (0,1))
        involutions=[v for v in selected[1]
                     if all((v[i]+v[sigma[i]])%d==0 for i in range(4))]
        assert len(involutions)==(d if d%2 else 0)
        # Composition with three generators of the phase kernel and one lift.
        generators=[(0,(1,0,1,0)),(0,(0,1,0,1)),(0,(0,0,1,1)),(1,(1,0,0,0))]
        for eps in (0,1):
            for v in selected[eps]:
                for ep,w in generators:
                    product=tuple((v[i]+w[sigma[i] if eps else i])%d for i in range(4))
                    E=(product[0]+product[3]-product[1]-product[2])%d
                    assert E==(eps^ep)%d
        rows.append({'d':d,'group_order':2*d**3,
                     'top_involutions':len(involutions),'splits':bool(d%2)})
    return rows

def valuations(r):
    r=abs(S.Rational(r)); vals={int(p):int(e) for p,e in S.factorint(r.p).items()}
    for p,e in S.factorint(r.q).items(): vals[int(p)]=-int(e)
    return {p:e for p,e in vals.items() if e}

def check_constants():
    x=S.Symbol('x'); rows=[]
    tests=[(2,1,-1),(4,2,2),(8,4,4),(8,4,-4),(12,6,-27),
           (12,6,-3),(16,8,4),(6,3,4),(10,5,-1),(12,3,S.Rational(1,8))]
    for N,h,r in tests:
        assert N%(2*h)==0
        vals=valuations(r); a=math.gcd(h,*vals.values()); h0=h//a
        R=abs(S.Rational(r))**S.Rational(1,a); assert R.is_Rational
        squarefree=math.prod(p for p,e in vals.items() if (e//a)%2)
        DH=squarefree if squarefree%4==1 else 4*squarefree
        smaller=h0%2==0 and N%DH==0
        radical_degree=h0//2 if smaller else h0
        expected=int(S.totient(N))*radical_degree
        zeta=S.exp(2*S.pi*S.I/N); alpha=R**S.Rational(1,h0)
        poly,_=primitive_element([zeta,alpha],x)
        actual=int(S.degree(poly,x)); assert actual==expected
        tuples=[(u,z) for u in range(N) if math.gcd(u,N)==1 for z in range(h0)
                if not smaller or (-1)**z==int(S.kronecker_symbol(DH,u))]
        assert len(tuples)==expected
        rows.append({'N':N,'h':h,'r':str(r),'actual_degree':actual,
                     'formula_degree':expected,'constant_automorphisms':len(tuples)})
    return rows

def main():
    out={'status':'PASS','timestamp_utc':datetime.now(timezone.utc).isoformat(),
         'symbolic_identities':check_identities(),
         'nonsplit_extension':check_nonsplit(),
         'actual_constant_fields':check_constants()}
    for filename in ('symmetric_newton_conic_boundary.tex',Path(__file__).name):
        out.setdefault('sha256',{})[filename]=hashlib.sha256((HERE/filename).read_bytes()).hexdigest()
    (HERE/'independent_symmetric_newton_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','nonsplit_exponents':len(out['nonsplit_extension']),
                      'actual_number_fields':len(out['actual_constant_fields'])}))

if __name__=='__main__': main()
