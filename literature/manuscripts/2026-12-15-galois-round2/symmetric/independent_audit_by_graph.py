#!/usr/bin/env python3
"""Independent exact audit of the symmetric-cover and trinomial note."""
import hashlib,json,pathlib
import sympy as S
from sympy.combinatorics import SymmetricGroup,AlternatingGroup,Permutation
HERE=pathlib.Path(__file__).resolve().parent

def normals(G):
    classes=[set(c) for c in G.conjugacy_classes()]; out=[]
    for mask in range(1<<len(classes)):
        H=set().union(*(classes[i] for i in range(len(classes)) if mask>>i&1))
        if G.identity in H and all(a*b in H for a in H for b in H): out.append(H)
    return out

def main():
    result={'status':'running'}; finite=[]
    for d in (2,3,4):
        G=SymmetricGroup(d); A={Permutation(g,size=d) for g in AlternatingGroup(d).generate_schreier_sims()}; nn=normals(G)
        assert all(H<=A for H in nn if len(H)<G.order())
        finite.append({'group':'S'+str(d),'normal_subgroup_orders':sorted(map(len,nn))})
    A4=AlternatingGroup(4); nn=normals(A4)
    V4={g for g in A4.generate_schreier_sims() if g.order()<=2}
    assert len(V4)==4 and sorted(map(len,nn))==[1,4,12]
    assert all(H<=V4 for H in nn if len(H)<12)
    assert A4.derived_subgroup().order()==4
    odd=[g for g in SymmetricGroup(4).generate_schreier_sims() if g.signature()==-1]
    assert {int(g.order()) for g in odd}=={2,4}
    for g in odd:
        for e in (2,4,6,8,10,12): assert g**e in V4
    result['finite_group_checks']=finite+[{'group':'A4','normal_subgroup_orders':[1,4,12],
        'commutator_order':4,'odd_inertia_even_powers_in_V4':len(odd)*6}]
    x,z,u,v=S.symbols('x z u v'); checks=[]
    for d in range(2,11):
        for a in range(1,d):
            if S.gcd(a,d)!=1: continue
            actual=S.discriminant(x**d+u*x**a+v-z,x)
            predicted=(-1)**(d*(d-1)//2)*(v-z)**(a-1)*(d**d*(v-z)**(d-a)-
                        (-1)**d*a**a*(d-a)**(d-a)*u**d)
            assert S.expand(actual-predicted)==0,(d,a)
            checks.append([d,a])
    result['symbolic_trinomial_discriminants']=checks
    for d in (2,4,6,8,10):
        v0=S.Rational((d-1)**(d-1),d**d)*u**d
        delta=S.discriminant(x**d+u*x**(d-1)+v0-z,x)
        assert S.expand(delta-(-1)**(d//2+1)*d**d*z*(v0-z)**(d-2))==0
    result['exceptional_boundary_degrees']=[2,4,6,8,10]
    t,a,Y=S.symbols('t a Y'); S0=27+a*t*t
    f=x**4-4*x**3+S0; res=Y**3-4*S0*Y-16*S0
    df=S.factor(S.discriminant(f,x)); dr=S.factor(S.discriminant(res,Y))
    assert S.expand(df-256*a*t*t*S0*S0)==0 and S.expand(df-dr)==0
    h=S.Symbol('h'); q=Y**3-4*h*Y-16*h
    assert S.Poly(q,Y).all_coeffs()==[1,0,-4*h,-16*h]
    assert S.factor(S.discriminant(q,Y))==256*h*h*(h-27)
    result['quartic_cubic_quotient']={'quartic':str(f),'resolvent':str(res),
        'common_discriminant':str(df),'private_cubic_branch_equation':'a*t^2+27=0',
        'Eisenstein_at_h_zero':True}
    shanks=x**3-z*x*x-(z+3)*x-1
    assert S.factor(S.discriminant(shanks,x))==(z*z+3*z+9)**2
    G=(x**3-3*x-1)/(x*x+x); mob=-1/(x+1)
    assert S.cancel(G.subs(x,mob)-G)==0
    H=x**3-3*x
    assert S.factor(S.discriminant((H-2)-z*(H+2),x))==-432*z*(z-1)**2
    result['cubic_examples']={'Shanks_discriminant':True,'Shanks_invariance':True,
                              'common_sign_discriminant':True}
    result['status']='pass'
    for name in ('symmetric_scaled_covers.tex','coprime_trinomials.tex','all_rational_cubic_maps.tex'):
        result[name+'_sha256']=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    (HERE/'independent_audit_by_graph.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({'status':'pass','discriminants':len(checks),'boundary_degrees':[2,4,6,8,10]}))
if __name__=='__main__':main()
