#!/usr/bin/env python3
"""Exact certificates for all ASC indices at primitive orders 1 through 16.

The theorem has no bound on polynomial index n or either input power.
Only primitive order ell is bounded. Finite residual degrees 2 <= r < ell
are certified by exact resultants and Bezout identities over finite fields.
"""
import json
from pathlib import Path
import sympy as sp

Y, a, x = sp.symbols('Y a x')
# ell: (p,q0, product Res(Delta,Delta'), product Res(N,N'),
#       product Res(N,Delta), product LC((N*Delta) mod (a^ell+1))).
CERTIFICATE_TABLE = {
    3: (13,3,12,8,10,10), 4: (13,8,4,11,4,4),
    5: (11,4,9,5,4,5), 6: (31,26,27,15,27,8),
    7: (43,41,27,11,18,16), 8: (97,64,79,64,23,22),
    9: (73,2,66,33,22,32), 10: (41,25,23,17,12,23),
    11: (89,64,39,29,54,57), 12: (109,101,86,56,88,64),
    13: (79,18,1,30,68,53), 14: (29,4,19,1,17,19),
    15: (61,16,11,48,53,35), 16: (113,40,100,101,87,34),
}

def coefficients(poly,p):
    """Ascending residue coefficients, including a zero polynomial."""
    if poly.is_zero:
        return [0]
    return [int(poly.nth(i))%p for i in range(poly.degree()+1)]

def bezout_certificate(F,G,p):
    u,v,gcd=sp.gcdex(F,G)
    assert gcd==sp.Poly(1,a,modulus=p)
    assert u*F+v*G==gcd
    return {'u':coefficients(u,p),'v':coefficients(v,p)}

all_rows=[]
table_rows=[]
for ell,expected in CERTIFICATE_TABLE.items():
    p,q0,*target=expected
    assert sp.isprime(p) and (p-1)%ell==0
    assert pow(q0,ell,p)==1
    assert all(pow(q0,ell//int(l),p)!=1 for l in sp.factorint(ell))
    assert int(sp.cyclotomic_poly(ell,x).subs(x,q0))%p==0
    domain=sp.GF(p).poly_ring(a)
    U=[sp.Poly(1,Y,domain=domain),sp.Poly(Y-a-1,Y,domain=domain)]
    for r in range(1,ell-1):
        U.append(sp.Poly(Y-(a+1)*pow(q0,r,p),Y,domain=domain)*U[-1]
          +sp.Poly(a*pow(q0,r-1,p)*(1-pow(q0,r,p)),Y,domain=domain)*U[-2])
    products=[1,1,1,1]
    for r in range(2,ell):
        assert U[r].LC()==1
        Delta=sp.Poly(U[r].discriminant(),a,modulus=p)
        N=sp.Poly((-1)**r*U[r].nth(0),a,modulus=p)
        assert Delta.degree()==r*(r-1) and N.degree()==r
        norm_lead=pow(q0,r*(r-1)//2,p)
        disc_lead=1
        for i in range(r):
            for j in range(i+1,r):
                disc_lead=disc_lead*(pow(q0,i,p)-pow(q0,j,p))**2%p
        assert int(N.LC())%p==norm_lead
        assert int(Delta.LC())%p==disc_lead
        resultants=[int(Delta.resultant(Delta.diff()))%p,
                    int(N.resultant(N.diff()))%p,
                    int(N.resultant(Delta))%p]
        assert all(resultants)
        bezout={'disc_squarefree':bezout_certificate(Delta,Delta.diff(),p),
                'norm_squarefree':bezout_certificate(N,N.diff(),p),
                'norm_discriminant_coprime':bezout_certificate(N,Delta,p)}
        remainder=(N*Delta).rem(sp.Poly(a**ell+1,a,modulus=p))
        assert not remainder.is_zero
        rem_lc=int(remainder.LC())%p
        products=[u*v%p for u,v in zip(products,resultants+[rem_lc])]
        all_rows.append({'ell':ell,'r':r,'p':p,'q0':q0,
          'disc_degree':Delta.degree(),'norm_degree':N.degree(),
          'resultants':resultants,'disc_coefficients':coefficients(Delta,p),
          'norm_coefficients':coefficients(N,p),'bezout':bezout,
          'private_branch_remainder':coefficients(remainder,p),
          'private_branch_remainder_degree':remainder.degree(),
          'private_branch_remainder_lead':rem_lc})
    assert products==target
    table_rows.append({'ell':ell,'p':p,'q0':q0,'products':products,
                       'residual_cases':ell-2})
assert len(all_rows)==105
result={'status':'PASS','sympy_version':sp.__version__,
  'scope':'Every index and both positive powers at primitive orders 1 through 16',
  'coefficient_order_note':'All polynomial arrays are ascending residue coefficients.',
  'certificate_table':table_rows,'residual_certificates':all_rows,
  'proof_note':'Nonzero finite-field results lift through Z[q]/Phi_ell(q); see the companion article.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','primitive_orders':16,'residual_cases':len(all_rows),
  'bezout_identities':3*len(all_rows),'private_branch_remainders':len(all_rows),
  'certificate_table':table_rows},indent=2))
