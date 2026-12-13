#!/usr/bin/env python3
"""Independent symbolic checks of the higher-perfect-power obstruction."""
import json
from pathlib import Path
import sympy as s
Y,p,a,Z=s.symbols('Y p a Z')

def Q(n):
    return s.Poly(sum(s.binomial(n,j)*s.ff(Y,j)*s.rf(a+j,n-j)*p**(n-j)
                      for j in range(n+1)),Y,p,a).as_expr().expand()

def main():
    polynomials=[Q(n) for n in range(9)]
    for n in range(1,9):
        q=polynomials[n]
        eq=p*(Y+a)*q.subs(Y,Y+1)+(p-1)*Y*q.subs(Y,Y-1)-(n+(2*p-1)*Y+a*p)*q
        assert s.Poly(eq,Y,p,a).is_zero
        assert s.Poly(q.subs(p,0)-s.ff(Y,n),Y,a).is_zero
        assert s.Poly(q.subs(p,1)-s.rf(Y+a,n),Y,a).is_zero
        assert s.expand(s.Poly(q,Y).coeff_monomial(Y**(n-1))-
                        n*(a+n-1)*p+s.Rational(n*(n-1),2))==0
    js=[s.Poly(2**n*polynomials[n].subs({Y:(Z-a)/2,p:s.Rational(1,2)}),Z,a).as_expr()
        for n in range(9)]
    for n in range(1,8):
        assert s.Poly(js[n+1]-Z*js[n]-n*(a+n-1)*js[n-1],Z,a).is_zero
    for m in range(1,6):
        cs=s.symbols('c0:'+str(m))
        S=Y**m+sum(cs[j]*Y**j for j in range(m))
        Sp,Sminus=S.subs(Y,Y+1),S.subs(Y,Y-1)
        B=s.Poly(s.diff(Sp,Y)*Sminus-Sp*s.diff(Sminus,Y),Y)
        assert B.coeff_monomial(Y**(2*m-2))==-2*m
        if m>1:
            assert B.coeff_monomial(Y**(2*m-3))==-4*(m-1)*cs[m-1]
        for e in [3,4,5]:
            R=s.Poly(-a*Sp*Sminus+e*Y*(Y+a)*B.as_expr(),Y)
            assert R.degree()==2*m
            assert R.LC()==-a-2*e*m
            assert s.expand(R.coeff_monomial(Y**(2*m-1))-
                            (-2*a*cs[m-1]-4*e*(m-1)*cs[m-1]-2*e*a*m))==0
    result={'symbolic_difference_equations':8,'split_endpoint_checks':16,
            'midpoint_recurrences':7,'generic_wronskians':5,
            'wronskian_power_degree_checks':15,'status':'passed'}
    Path(__file__).with_name('meixner_power_obstruction_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))

if __name__=='__main__':main()
