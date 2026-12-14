"""Additional independent modular and actual quotient-inertia checks."""
from pathlib import Path
import hashlib,json,math
import sympy as S
from sympy.combinatorics import Permutation,PermutationGroup
q,u,Y,B=S.symbols('q u Y B');ss=q*q+q+1
N=S.expand(q**3-ss*q*(1-u)*B+ss*(1-u)*(1-q*u)*B*B-(1-u)*(1-q*u)*(1-q*q*u)*B**3)
H=q*(2*q+1)**3*(2*q*q+q+1)*u**3+(q-1)*(2*q+1)**2*(2*q**3+4*q*q+2*q+1)*u*u+(q-1)**2*(q+1)*(q+2)*(3*q*q+2*q+1)*u+(q-1)**3*(q+1)**2
moddata=[
 (4,13,8,0,3,1,4,-4*B**6+3*B**5+6*B**4-3*B**3+2*B*B-4,
  -6*B**3+3*B*B-6*B+6,5*B*B-6*B+5,
  B**5-6*B**4-B**3-6*B*B+6*B-3,7),
 (5,11,4,0,4,2,6,-5*B**6+2*B**5+5*B**4+3*B**3+B+5,
  -5*B*B-3*B-5,5-5*B,5*B**5+B**4-2*B**3+5*B-4,6),
 (6,7,3,1,3,6,6,B**3-3*B*B-B+3,3*B**3+2*B*B,
  -3*B*B-3*B-2,B*B+2*B,2)]
private=[]
for ell,p,q0,j,k,a0,b0,pp,qq,uu,vv,want in moddata:
    phi=S.cyclotomic_poly(ell,q)
    E=S.Poly(S.rem(S.expand(H*N),phi,q),u)
    def coeff(index):
        return S.rem(B**ell*E.coeff_monomial(u**index)+(B**ell-1)*E.coeff_monomial(u**(index+ell)),phi,q)
    rj=coeff(j);rk=coeff(k)
    assert min(e[0][0] for e in S.Poly(rj,B).terms())==a0
    assert min(e[0][0] for e in S.Poly(rk,B).terms())==b0
    P0=S.cancel(rj/B**a0);Q0=S.cancel(rk/B**b0)
    assert S.degree(P0,B)==S.degree(pp,B) and S.degree(Q0,B)==S.degree(qq,B)
    mod=lambda z:S.Poly(S.expand(z),B,modulus=p).as_expr()
    assert mod(P0.subs(q,q0)-pp)==0 and mod(Q0.subs(q,q0)-qq)==0
    assert mod(uu*pp+vv*qq)==1
    assert int(S.resultant(pp,qq,B))%p==want
    private.append({'ell':ell,'prime':p,'q_residue':q0,'exact_B_powers':[a0,b0],
      'retained_degrees':[int(S.degree(P0,B)),int(S.degree(Q0,B))],'resultant_residue':want})
generic=[]
for ell,want in [(5,-25*(3*q**3+6*q*q+5*q+1)),(6,S.Integer(144))]:
    phi=S.cyclotomic_poly(ell,q)
    aa=S.rem(N.subs(u,q),phi,q);bb=S.rem(N.subs(u,q*q),phi,q)
    rr=S.rem(S.resultant(aa,bb,B),phi,q)
    assert S.expand(rr-want)==0
    generic.append({'ell':ell,'resultant':str(rr)})
rootrows=[]
for ell,p,q0,r1,r2 in [(5,31,16,9,9),(6,19,8,2,13),(7,29,16,25,11),(8,17,9,15,5),
 (9,19,4,10,12),(10,31,27,3,1),(11,67,64,56,66),(12,37,8,4,4)]:
    for exponent,want in [(1,r1),(2,r2)]:
        poly=S.Poly(N.subs({u:q0**exponent,q:q0}),B,modulus=p).as_expr()
        rr=int(S.resultant(poly,B**ell-1,B))%p
        assert rr==want,(ell,exponent,rr,want)
        rootrows.append({'ell':ell,'prime':p,'q_residue':q0,'seed_exponent':exponent,'resultant_residue':rr})

quotients=[]
for d in (2,4,8):
    ell=4;h=math.gcd(d,ell)
    def perm(v,b=0):return Permutation([((j+b)%ell)*d+(r+v[j])%d for j in range(ell) for r in range(d)])
    gens=[]
    for j in range(1,ell):
        v=[0]*ell;v[0]=-1;v[j]=1;gens.append(perm(v))
    gens.append(perm([h,0,0,0]))
    t0=perm([1,0,0,0],1);gens.append(t0)
    G=PermutationGroup(gens);normal=G.normal_closure(PermutationGroup([t0]))
    order=int(G.order()//normal.order())
    inertia=perm([ell,0,0,0])
    inertia_order=next(j for j in range(1,order+1) if normal.contains(inertia**j))
    assert order in (2,4) and inertia_order==order//math.gcd(order,2)
    quotients.append({'d':d,'full_group_order':int(G.order()),'one_inertia_quotient_order':order,
                      'actual_zero_inertia_order':inertia_order,
                      'residual_odd_norm_inertia_order':order})
source=Path(__file__).parent.parent/'root_blocks/alternative_q_charlier_cubic_all_shifts.tex'
out={'status':'PASS','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'private_radical_certificates':private,'generic_seed_resultants':generic,
 'root_shift_private_seed_certificates':rootrows,'actual_fourth_root_quotient_inertia':quotients,
 'qualification':'Independent exact calculations supplement the full proof audit and specifically verify the repaired zero-inertia argument.'}
target=Path(__file__).with_name('alternative_q_charlier_cubic_additional_audit.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','private_radical_certificates':len(private),'root_shift_certificates':len(rootrows),
 'actual_quotients':quotients,'source_sha256':out['source_sha256']}))
