#!/usr/bin/env python3
"""Exact certificates over Q[a,u] for complex Meixner degrees 4 and 5."""
from pathlib import Path
import json
import sympy as s
a, p, Y, u = s.symbols("a p Y u")
OUT = Path(__file__).resolve().parent

def meixner(n):
    return s.expand(sum(s.binomial(n,j)*s.ff(Y,j)*s.rf(a+j,n-j)*p**(n-j) for j in range(n+1)))

def to_u(poly):
    rem=s.Poly(poly,p); d=rem.degree()//2; answer=0
    for k in range(d,-1,-1):
        c=rem.coeff_monomial(p**(2*k)); answer+=c*u**k
        rem=s.Poly(rem.as_expr()-c*(p*(p-1))**k,p)
    assert rem.is_zero
    return s.Poly(answer,u)

def coeffs(poly):
    return [str(c) for c in s.Poly(poly,a).all_coeffs()]

def check_identities(n,Q):
    assert s.expand(Q.subs(p,0)-s.ff(Y,n))==0
    assert s.expand(Q.subs(p,1)-s.rf(Y+a,n))==0
    assert s.expand(Q-(-1)**n*Q.subs({Y:-a-Y,p:1-p},simultaneous=True))==0
    ode=p*(1-p)*s.diff(Q,p,2)+(1+Y-n+(a+2*n-2)*p)*s.diff(Q,p)-n*(n+a-1)*Q
    assert s.expand(ode)==0
    dif=p*(Y+a)*Q.subs(Y,Y+1)+(p-1)*Y*Q.subs(Y,Y-1)-(n+(2*p-1)*Y+a*p)*Q
    assert s.expand(dif)==0

def certificate(n):
    Q=meixner(n); check_identities(n,Q); D=to_u(s.discriminant(Q,Y))
    assert D.degree()==n*(n-1)//2
    chain=s.subresultants(D.as_expr(),s.diff(D.as_expr(),u),u)
    degrees=[int(s.degree(r,u)) for r in chain]
    assert degrees==list(range(D.degree(),-1,-1))
    ones=[s.Poly(r,u) for r in chain if s.degree(r,u)==1]
    assert len(ones)==1
    S1=ones[0]; content=s.gcd_list(S1.all_coeffs())
    P=s.Poly(s.cancel(S1.LC()/content),a); R=s.Poly(s.cancel(S1.TC()/content),a)
    A,B,g=s.gcdex(P,R); assert g.as_expr()==1
    den=s.ilcm(*[s.denom(c) for z in (A,B) for c in z.all_coeffs()])
    AA=s.Poly(A.as_expr()*den,a); BB=s.Poly(B.as_expr()*den,a)
    assert s.expand(AA.as_expr()*P.as_expr()+BB.as_expr()*R.as_expr())==den
    expected={4:(a+1)**2*(a+2)**6*(a+3)**17,5:a*(a+1)**3*(a+2)**8*(a+3)**20*(a+4)**39}[n]
    scalar=s.cancel(content/expected); assert scalar.is_Integer and scalar!=0
    cert={"n":n,"discriminant_u_coefficients_ascending":[str(s.factor(D.nth(k))) for k in range(D.degree()+1)],
          "subresultant_degrees_descending":degrees,
          "subresultant_one_content":str(s.factor(content)),"content_scalar":str(scalar),
          "primitive_P_coefficients_descending":coeffs(P),"primitive_R_coefficients_descending":coeffs(R),
          "bezout_A_coefficients_descending":coeffs(AA),"bezout_B_coefficients_descending":coeffs(BB),
          "bezout_nonzero_integer":str(den),"identity":"S_1=content*(P*u+R); A*P+B*R=bezout_nonzero_integer"}
    (OUT/f"degree_{n}_certificate.json").write_text(json.dumps(cert,indent=2)+"\n")
    return {"degree":n,"discriminant_degree_in_u":D.degree(),"content_factors":str(s.factor(expected)),
            "subresultant_degrees_descending":degrees,
            "primitive_coefficient_degrees":[P.degree(),R.degree()],"bezout_identity_verified":True,
            "simple_discriminant_roots_in_p_at_least":2*(D.degree()-3)}

if __name__=="__main__":
    report={"arithmetic":"exact rational polynomial arithmetic","results":[certificate(n) for n in (4,5)]}
    (OUT/"verification_result.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
