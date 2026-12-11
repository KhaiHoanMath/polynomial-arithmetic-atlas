"""Focused exact identity diagnostics; no irreducibility-by-sampling claim."""
from pathlib import Path
import json
import sympy as s

A, C, Y, R, t, q, B = s.symbols('A C Y R t q B')
records = []


def qp(z, qv, k):
    return s.prod(1-z*qv**j for j in range(k))


def ff(z, k):
    return s.prod(z-j for j in range(k))


def check(label, lhs, rhs, **meta):
    assert s.cancel(lhs-rhs) == 0, (label, meta, lhs, rhs)
    records.append({'check': label, **meta, 'passed': True})


# The symbolic q normalization is checked before numerical examples.
for n in range(1, 6):
    for k in range(n+1):
        d = qp(q**(-n), q, k)*q**k/(qp(B, q, k)*qp(q, q, k))
        old = (-1)**k*q**(k*(k-1)//2)*d
        new = q**(k*(k-n))*qp(q,q,n)/(qp(q,q,k)*qp(q,q,n-k)*qp(B,q,k))
        check('symbolic_q_Newton_coefficient', old, new, n=n, k=k)


for n in range(1, 5):
    for bv in [-n, -n-2, s.Rational(7,3)]:
        H = sum(s.binomial(n,k)*s.rf(C,k)*ff(Y,k)*s.rf(A+k,n-k)/s.rf(bv,k)
                for k in range(n+1))
        normalized_hypergeometric = s.rf(A,n)*sum(
            s.rf(-n,k)*s.rf(C,k)*s.rf(-Y,k)/(s.factorial(k)*s.rf(A,k)*s.rf(bv,k))
            for k in range(n+1))
        check('classical_hypergeometric_normalization', H, normalized_hypergeometric,
              n=n, B=str(bv))
        check('classical_constant_split_fiber', H.subs(C,0), s.rf(A,n), n=n, B=str(bv))
        check('classical_endcap', H.subs(A,1-n), s.rf(C,n)*ff(Y,n)/s.rf(bv,n),
              n=n, B=str(bv))
        limC = s.Poly(s.expand(t**n*H.subs({A:R/t,C:1/t})),t).coeff_monomial(1)
        limY = s.Poly(s.expand(t**n*H.subs({A:R/t,Y:1/t})),t).coeff_monomial(1)
        check('classical_C_infinity_residue',limC,
              sum(s.binomial(n,k)*ff(Y,k)*R**(n-k)/s.rf(bv,k) for k in range(n+1)),
              n=n, B=str(bv))
        check('classical_Y_infinity_residue',limY,
              sum(s.binomial(n,k)*s.rf(C,k)*R**(n-k)/s.rf(bv,k) for k in range(n+1)),
              n=n, B=str(bv))


for n in range(1, 5):
    for qv in [s.Integer(2),s.Integer(-2),s.Rational(3,5)]:
        for bv in [qv**(-n),qv**(-n-2),s.Integer(0)]:
            ell=(-1)**n*qv**(n*(n-1)//2)
            ds=[qp(qv**(-n),qv,k)*qv**k/(qp(bv,qv,k)*qp(qv,qv,k))
                for k in range(n+1)]
            H=sum(ds[k]*qp(C,qv,k)*qp(Y,qv,k)*qp(A*qv**k,qv,n-k)
                  for k in range(n+1))
            F=sum(qv**(k*(k-n))*qp(qv,qv,n)/
                  (qp(qv,qv,k)*qp(qv,qv,n-k)*qp(bv,qv,k))*
                  s.prod(C-qv**(-j) for j in range(k))*
                  s.prod(Y-qv**(-j) for j in range(k))*
                  s.prod(A-qv**(-j) for j in range(k,n))
                  for k in range(n+1))
            meta={'n':n,'q':str(qv),'B':str(bv)}
            check('q_full_Newton_normalization',H/ell,F,**meta)
            check('q_constant_split_fiber',H.subs(C,1),qp(A,qv,n),**meta)
            check('q_endcap',H.subs(A,qv**(1-n)),ds[n]*qp(C,qv,n)*qp(Y,qv,n),**meta)
            limC=s.Poly(s.expand(t**n*H.subs({A:R/t,C:1/t})/ell),t).coeff_monomial(1)
            limY=s.Poly(s.expand(t**n*H.subs({A:R/t,Y:1/t})/ell),t).coeff_monomial(1)
            check('q_C_infinity_residue',limC,
                  sum(ds[k]*qp(Y,qv,k)*R**(n-k) for k in range(n+1)),**meta)
            check('q_Y_infinity_residue',limY,
                  sum(ds[k]*qp(C,qv,k)*R**(n-k) for k in range(n+1)),**meta)


out={'scope':'Exact normalization, split-fiber, endcap and reciprocal-limit diagnostics only.',
     'total_checks':len(records),'all_passed':True,'records':records}
target=Path(__file__).with_name('fixed_cutoff_hahn_diagnostics.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'total_checks':len(records),'all_passed':True,'output':str(target)}))
