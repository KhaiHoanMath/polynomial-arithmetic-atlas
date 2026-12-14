"""Independent exact certificates for the new all-order cubic separation proof."""
from pathlib import Path
import hashlib,json
import sympy as S
q,a,Y,B,w=S.symbols('q a Y B w')
ss=q*q+q+1
f=-q**3*a**3+q*ss*(Y-1)*a*a-ss*(Y-1)*(Y-q)*a+(Y-1)*(Y-q)*(Y-q*q)
Delta=S.Poly(S.discriminant(f,Y),a)
co=Delta.all_coeffs()
assert co==list(reversed(co))
C=S.cancel((co[0]*(w**3-3*w)+co[1]*(w*w-2)+co[2]*w+co[3])/(q-1)**3)
H=9*(q**14+1)+10*(q**13+q)+123*(q**12+q*q)+613*(q**11+q**3)+1409*(q**10+q**4)+5690*(q**9+q**5)+17499*(q**8+q**6)+25470*q**7
conj=S.cancel(q**7*C.subs(q,1/q))
actual=S.resultant(C,conj,w)
assert S.expand(actual-4*(q-1)**9*(q+1)**5*ss**7*H)==0
eligible=[n for n in range(1,393) if S.totient(n)<=14]
groups=[(2,[7,9,11,13,14,15,18,21,22,26,28,30,36,42],1),
        (5,[1,3,4,5,8,10,20],1),(5,[2,12,16,24],4),(7,[6],1)]
assert sorted(n for _,ns,_ in groups for n in ns)==eligible
cyclo=[]
for p,ns,want in groups:
    for n in ns:
        r=int(S.resultant(H,S.cyclotomic_poly(n,q),q))%p
        assert r==want,(n,p,r,want)
        cyclo.append({'n':n,'prime':p,'resultant_residue':r})

data=[
 (4,5,2,-B**9+B**8+2*B**6+B**5+2*B**4+B**3+B*B-B-1,
  -2*B**6+B**5+B**4-B**3-B*B-1,
  B**5+B**4+2*B**3-B+2,
  2*B**8+B**7+B**6+2*B**5+2*B**4-2*B**3+B*B-B+2,1),
 (5,11,3,5*B**8-4*B**6+2*B**5+4*B**3+4*B*B+3*B-3,
  -B**6-2*B**5+B**3-3*B*B-3*B-4,
  5*B**5-2*B**3+5*B*B+5*B-2,
  3*B**7+5*B**6+4*B**5-3*B**4+2*B**3-5*B*B+4,5),
 (6,7,3,-3*B**9-3*B**8+2*B**7+B**6+3,
  -3*B**6-3*B**3-3*B*B+2*B-3,
  2*B**5+2*B**4-2*B**3+2,
  -2*B**8+3*B**7-B**6-B**5+3*B**4+B**3-3*B*B-2*B-3,3)]
cert=[]
for ell,p,q0,P,Q,U,V,want in data:
    phi=S.cyclotomic_poly(ell,q)
    reduced=S.rem(Delta.as_expr()*f.subs(Y,B),phi,q)
    remainder=S.Poly(S.rem(reduced,a**ell-B**ell+1,a),a)
    r0=S.rem(remainder.coeff_monomial(1),phi,q)
    r3=S.rem(remainder.coeff_monomial(a**3),phi,q)
    assert S.degree(r0,B)==S.degree(P,B) and S.degree(r3,B)==S.degree(Q,B)
    mod=lambda z:S.Poly(S.expand(z),B,modulus=p).as_expr()
    assert mod(r0.subs(q,q0)-P)==0
    assert mod(r3.subs(q,q0)-Q)==0
    assert mod(U*P+V*Q)==1
    assert int(S.resultant(P,Q,B))%p==want
    cert.append({'ell':ell,'prime':p,'q_residue':q0,'degrees':[int(S.degree(P,B)),int(S.degree(Q,B))],'resultant_residue':want})

norms=[]
for ell,wants in [(4,[1,-3,-79-16*q,477-80*q]),
 (6,[1,65,528*q-1775,20352*q-5683,75325-21696*q,-912*q-1603])]:
    phi=S.cyclotomic_poly(ell,q)
    for j,want in enumerate(wants):
        norm=S.rem(f.subs(Y,q**j),phi,q)
        rr=S.rem(S.resultant(norm,a**ell+1,a),phi,q)
        assert S.expand(rr-want)==0,(ell,j,rr,want)
        norms.append({'ell':ell,'shift_exponent':j,'resultant':str(rr)})
source=Path(__file__).parent.parent/'root_blocks/carlitz_cubic_all_orders_all_shifts.tex'
out={'status':'PASS','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'reciprocal_discriminant':True,'conjugate_resultant_identity':True,
     'complete_cyclotomic_certificate':cyclo,'private_branch_modular_certificates':cert,
     'root_shift_norm_resultants':norms,
     'qualification':'These independent exact identities supplement the complete proof audit.'}
target=Path(__file__).with_name('carlitz_cubic_all_orders_independent_audit.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','cyclotomic_cases':len(cyclo),'private_branch_certificates':len(cert),'norm_resultants':len(norms),'source_sha256':out['source_sha256']}))
