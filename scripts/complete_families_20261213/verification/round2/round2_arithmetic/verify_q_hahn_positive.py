"""Exact, reproducible checks for the fixed-positive-shape q-Hahn proof.

Finite checks supplement the all-index proof; they do not replace it.
The tail-coefficient identities are also checked as rational identities
in independent indeterminates, and hence are not merely sampled.
"""
import json
from pathlib import Path
import sympy as sp

Y = sp.Symbol("Y")
COUNTS = {}


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    COUNTS[label] = COUNTS.get(label, 0) + 1


def poch(x, q, k):
    return sp.prod(1 - x * q**i for i in range(k))


def qh(n, a, b, N, q):
    return sp.Poly(sp.expand(sum(
        poch(q**(-n), q, k) * poch(a*b*q**(n+1), q, k)
        * poch(Y, q, k) * q**k
        / (poch(a*q, q, k) * poch(q**(-N), q, k)
           * poch(q, q, k))
        for k in range(n+1))), Y)


def aa(k, a, b, N, q):
    return sp.factor((1-q**(k-N))*(1-a*q**(k+1))
        *(1-a*b*q**(k+1))
        / ((1-a*b*q**(2*k+1))*(1-a*b*q**(2*k+2))))


def cc(k, a, b, N, q):
    return sp.factor(-a*q**(k-N)*(1-q**k)*(1-b*q**k)
        *(1-a*b*q**(N+k+1))
        / ((1-a*b*q**(2*k))*(1-a*b*q**(2*k+1))))


def symbolic_tail():
    # Put R=q^h, T=q^k, V=q^N, b=1/(a q V R).
    # R,T,V are independent, so this is an all-index identity.
    q, a, R, T, V = sp.symbols("q a R T V", nonzero=True)
    b = 1/(a*q*V*R)
    ashift = ((1-R*T/V)*(1-a*q*R*T)*(1-a*b*q*R*T)
        / ((1-a*b*q*R**2*T**2)*(1-a*b*q**2*R**2*T**2)))
    anew = ((1-T/V)*(1-a*R*q*T)*(1-a*b*R**2*q*T)
        / ((1-a*b*R**2*q*T**2)*(1-a*b*R**2*q**2*T**2)))
    cshift = (-a*R*T/V*(1-R*T)*(1-b*R*T)
        *(1-a*b*q*V*R*T)
        / ((1-a*b*R**2*T**2)*(1-a*b*q*R**2*T**2)))
    cnew = (-a*R*T/V*(1-T)*(1-b*R*T)
        *(1-a*b*R**2*q*V*T)
        / ((1-a*b*R**2*T**2)*(1-a*b*R**2*q*T**2)))
    check("symbolic_tail_A_identity", sp.cancel(ashift-anew) == 0)
    check("symbolic_tail_C_identity", sp.cancel(cshift-cnew) == 0)


def finite_checks():
    shapes = [
        (sp.Rational(1, 2), sp.Rational(1, 3)),
        (sp.Rational(2, 3), sp.Rational(7, 5)),
        (sp.Rational(3, 5), sp.Rational(11, 7)),
    ]
    for q, a in shapes:
        for n in range(1, 6):
            for N in range(n, 2*n+2):
                for j in range(n):
                    M = n+j
                    b = q**(-M-1)/a
                    P = qh(n, a, b, N, q)
                    R = qh(j, a, b, N, q)
                    check("upper_parameter_collapse", P == R)
                    check("collapsed_exact_degree", R.degree() == j)
                    check("positive_collapsed_leading_coefficient", R.LC() > 0)
                    # A leading coefficient has exactly one vanishing factor.
                    check("simple_top_coefficient_zero",
                        sum(a*b*q**(n+1+i) == 1 for i in range(n)) == 1)
                    for k in range(j):
                        pk = qh(k, a, b, N, q).monic()
                        pk1 = qh(k+1, a, b, N, q).monic()
                        pkm1 = (qh(k-1, a, b, N, q).monic()
                                if k else sp.Poly(0, Y))
                        Ak = aa(k, a, b, N, q)
                        Ck = cc(k, a, b, N, q)
                        adjacent = (aa(k-1, a, b, N, q)*Ck if k else 0)
                        rhs = sp.Poly(Y-1+Ak+Ck, Y)*pk-adjacent*pkm1
                        check("monic_recurrence", pk1 == rhs)
                    if M <= N:
                        for k in range(j+1):
                            value = qh(k, a, b, N, q).eval(a*q)
                            formula = (q**(k*(k-M))
                                * poch(q**(M-N-k), q, k)
                                / poch(q**(-N), q, k))
                            check("chu_evaluation", value == formula)
                            check("positive_leading_minor", value > 0)
                        for k in range(j):
                            check("positive_A_before_degree",
                                  aa(k, a, b, N, q) > 0)
                            if k:
                                check("positive_C_before_degree",
                                      cc(k, a, b, N, q) > 0)
                    else:
                        h = M-N
                        check("zero_cut_coefficient",
                              cc(h, a, b, N, q) == 0)
                        grid = sp.Poly(sp.prod(Y-a*q**i
                            for i in range(1, h+1)), Y)
                        check("grid_factor_chu_identity",
                              qh(h, a, b, N, q)*poch(a*q, q, h) == grid)
                        tail = qh(j-h, a*q**h, b*q**h, N, q).monic()
                        check("full_grid_tail_factorization",
                              R.monic() == grid*tail)
                        check("tail_first_case_index_range",
                              (n-h)+(j-h) <= N)
                        for k in range(j-h):
                            check("tail_A_shift",
                                aa(h+k, a, b, N, q)
                                == aa(k, a*q**h, b*q**h, N, q))
                            check("tail_C_shift",
                                cc(h+k, a, b, N, q)
                                == cc(k, a*q**h, b*q**h, N, q))
                        if j == h:
                            check("degree_zero_tail", tail.as_expr() == 1)
                # The limiting positive q-Hahn measure at b=0.
                p0 = qh(n, a, 0, N, q)
                for ell in range(n):
                    moment = 0
                    for y in range(N+1):
                        qbinom = (poch(q, q, N)
                            / (poch(q, q, y)*poch(q, q, N-y)))
                        weight = qbinom*poch(a*q, q, y)/(a*q)**y
                        check("positive_b_zero_weight", weight > 0)
                        moment += weight*q**(-y*ell)*p0.eval(q**(-y))
                    check("b_zero_orthogonality", sp.factor(moment) == 0)
    # A reduced zero root is possible, so the proof must be projective.
    check("zero_root_boundary_example",
          qh(2, sp.Rational(8, 7), 14, 3, sp.Rational(1, 2)).as_expr()
          == Y)


if __name__ == "__main__":
    symbolic_tail()
    finite_checks()
    report = {
        "status": "passed",
        "arithmetic": "exact rational and symbolic rational-function identities",
        "scope": "all-index proof is in q_hahn_positive.tex; finite checks are supplementary",
        "checks": COUNTS,
        "total_checks": sum(COUNTS.values()),
    }
    out = Path(__file__).with_name("verify_q_hahn_positive.json")
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
