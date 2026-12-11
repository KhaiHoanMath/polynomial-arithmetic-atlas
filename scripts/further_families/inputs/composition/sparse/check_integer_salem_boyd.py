"""Bounded exact diagnostic for the all-parameter theorem.

The proof is in integer_linear_salem_boyd_complete.md. This diagnostic is not
an input to the proof: it checks the stated formulas and the full list of
low-degree exceptions against exact rational factorizations.
"""
import json
from pathlib import Path
import sympy as s

x = s.symbols('x')
phi = lambda d: s.Poly(s.cyclotomic_poly(d, x), x, domain=s.QQ)

def expected(N, t, sign):
    f = s.Poly(x**N - t*x**(N-1) + sign*(1-t*x), x, domain=s.QQ)
    if abs(t) <= 1:
        return f, None
    if sign == -1:
        if N == 2:
            return f, None
        if (N, t) in [(3, 2), (3, 3), (4, 2), (4, -2)]:
            return f, None
        C = phi(1)
        if N % 2 == 0: C *= phi(2)
        if t == 2 and N % 6 == 3: C *= phi(6)
    else:
        if (N, t) in [(3, -2), (3, -3)]:
            return f, None
        C = s.Poly(1, x, domain=s.QQ)
        if N % 2: C *= phi(2)
        if t == -2 and N % 3 == 0: C *= phi(3)
        if t == 2 and N % 6 == 0: C *= phi(6)
    R, rem = s.div(f, C)
    assert rem.is_zero, (N, t, sign, 'division')
    assert R.degree() >= 2, (N, t, sign, 'degree')
    assert s.gcd(C, R).degree() == 0, (N, t, sign, 'multiplicity')
    return f, (C, R)

def run():
    counts = {'all_parameters_checked': 0, 'noncyclotomic_cases': 0,
              'cyclotomic_cases': 0}
    for N in range(2, 41):
        for t in range(-8, 9):
            for sign in [-1, 1]:
                f, data = expected(N, t, sign)
                factors = s.factor_list(f)[1]
                noncyclo = [(g, e) for g, e in factors if not g.is_cyclotomic]
                if data is None:
                    assert not noncyclo, (N, t, sign, 'cyclotomic assertion')
                    counts['cyclotomic_cases'] += 1
                else:
                    C, R = data
                    assert noncyclo == [(R, 1)], (N, t, sign, noncyclo, R)
                    assert all(e == 1 for g, e in factors), (N, t, sign, 'simple')
                    counts['noncyclotomic_cases'] += 1
                counts['all_parameters_checked'] += 1
    out = Path(__file__).with_suffix('.json')
    out.write_text(json.dumps({'status': 'passed', 'N_range': [2, 40],
                              't_range': [-8, 8], 'signs': [-1, 1],
                              **counts}, indent=2) + '\n')
    print(out.read_text())

if __name__ == '__main__': run()
