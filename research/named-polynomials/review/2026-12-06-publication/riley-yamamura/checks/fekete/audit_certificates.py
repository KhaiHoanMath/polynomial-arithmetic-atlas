"""Independent finite-scope audit of the frozen prime Fekete certificates.

The catalogue's existing replay recomputes every saved modular factorization.
This audit checks all scope/group deductions, and independently reconstructs the
trace polynomial at selected endpoints and the omitted published table index.
It never writes to the recovered archive.
"""
import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path
from flint import fmpz_poly, nmod_poly

parser = argparse.ArgumentParser()
parser.add_argument('--source-directory', type=Path, default=Path('review/source-checks'),
                    help='Directory containing the frozen Fekete certificate files and original replay modules.')
ARCHIVE = parser.parse_args().source_directory.resolve()
sys.path.insert(0, str(ARCHIVE))
from fekete_trace_replay import verify
from fekete_replay import reduced, shapes
from fekete_signs import trace_polynomial


def prime(n):
    return n >= 2 and all(n % a for a in range(2, math.isqrt(n) + 1))


def independent_f(p):
    """Residue enumeration and exact integer long division, without Euler tests."""
    squares = {a*a % p for a in range(1, p)}
    a = [0] + [1 if j in squares else -1 for j in range(1, p)]
    divisor = [0, 1, -1] if p % 4 == 3 else [0, 1, -1, -1, 1]
    degree = len(a) - len(divisor)
    quotient = [0] * (degree + 1)
    for j in range(degree, -1, -1):
        c = a[j + len(divisor) - 1] // divisor[-1]
        quotient[j] = c
        for k, d in enumerate(divisor):
            a[j+k] -= c*d
    assert not any(a)
    return quotient


def independent_g(f):
    """Solve f=X^m g(X+X^-1) by binomial expansion, not Chebyshev recurrence."""
    m = (len(f)-1)//2
    remainder = f.copy()
    g = [0]*(m+1)
    for j in range(m, -1, -1):
        g[j] = remainder[m+j]
        if g[j]:
            binomial = 1
            for k in range(j+1):
                remainder[m+j-2*k] -= g[j]*binomial
                binomial = binomial*(j-k)//(k+1)
    assert not any(remainder)
    return g


def disc_mod(a, q):
    f = nmod_poly([v % q for v in a], q)
    n = f.degree()
    return (-1)**(n*(n-1)//2) * int(f.resultant(f.derivative())) * pow(int(f[n]), -1, q) % q


def main():
    start = time.perf_counter()
    main = json.loads((ARCHIVE/'fekete-traces.json').read_text())
    supplement = json.loads((ARCHIVE/'fekete-supplement.json').read_text())
    rows = main['rows'] + supplement['rows']
    main_p = [row['p'] for row in main['rows']]
    supplement_p = [row['p'] for row in supplement['rows']]
    assert main_p == [p for p in range(53, 4001) if prime(p)]
    assert supplement_p == sorted(set(supplement_p))
    assert all(p > 4000 and prime(p) for p in supplement_p)
    assert main['bound'] == 4000 and supplement['bound'] == 5178
    assert set(p for p in range(4001, 5179) if prime(p)) <= set(supplement_p)
    assert max(supplement_p) == 5651
    abstract = []
    for row in rows:
        p = row['p']
        m = (p - (3 if p % 4 == 3 else 5))//2
        possible = set(range(m+1))
        large_cycles = []
        for q, pattern in row['shapes']:
            assert prime(q) and sum(pattern) == m
            subset = {0}
            for d in pattern:
                subset |= {s+d for s in tuple(subset)}
            possible &= subset
            large_cycles += [ell for ell in pattern if m < 2*ell and ell <= m-3 and prime(ell)]
        assert possible == {0, m} and large_cycles
        q, r, s = row['signed']
        assert prime(q) and q > 2
        assert pow(r, (q-1)//2, q) == q-1
        assert pow(s, (q-1)//2, q) == 1
        q, d = row['trace_odd']
        assert prime(q) and q > 2 and pow(d, (q-1)//2, q) == q-1
        abstract.append({'p': p, 'trace_degree': m, 'large_prime_cycle': min(large_cycles)})

    # At these strategically chosen indices, independently reconstruct both
    # polynomials and freshly recompute the saved modular factorizations.
    selected = [7, 53, 277, 3989, 4001, 5171, 5651]
    rows_by_p = {row['p']: row for row in rows}
    selected_results = []
    signs = json.loads((ARCHIVE/'fekete-signs.json').read_text())
    for p in selected:
        t0 = time.perf_counter()
        f = independent_f(p)
        assert f == reduced(p)
        g = independent_g(f)
        assert g == list(map(int, trace_polynomial(f).coeffs()))
        signed = rows_by_p[p]['signed'] if p in rows_by_p else signs[str(p)]
        q, r, s = signed
        assert r == sum(f)*sum((-1)**j*c for j,c in enumerate(f)) % q
        assert s == disc_mod(g,q)
        # Directly check the discriminant identity modulo the witness prime;
        # this computes the degree-2m resultant independently as well.
        d_full = disc_mod(f,q)
        assert d_full == s*s*r % q
        assert pow(d_full,(q-1)//2,q) == q-1
        if p in rows_by_p:
            assert verify(rows_by_p[p]) == p
        else:
            assert p == 7 and fmpz_poly(g).discriminant() == 8
        selected_results.append({'p':p,'signed_witness':q,'full_discriminant_mod_q':d_full,
                                 'trace_discriminant_mod_q':s,'elapsed_seconds':time.perf_counter()-t0})
        print('Fresh selected replay passed:',p,flush=True)

    witnesses = json.loads((ARCHIVE/'fekete-witnesses.json').read_text())
    assert witnesses['277'] == [317, 3877, 1559, 1499]
    f = independent_f(277)
    omitted_shapes = []
    for i,q in enumerate(witnesses['277']):
        assert prime(q) and shapes(f,q)[i]
        factors = nmod_poly(f,q).factor()[1]
        omitted_shapes.append({'q':q,'degrees':sorted(a.degree() for a,e in factors)})

    input_names = ['fekete-traces.json','fekete-supplement.json','fekete-signs.json','fekete-witnesses.json']
    result = {'status':'passed','review_date':'2026-12-06','main_records':len(main_p),
              'supplementary_records':len(supplement_p),'continuous_prime_index_bound':5178,
              'largest_individual_index':5651,'all_records_have_large_prime_cycle':True,
              'selected_replays':selected_results,'omitted_p277_four_shapes':omitted_shapes,
              'elapsed_seconds':time.perf_counter()-start,
              'inputs':[{'file':name,'sha256':hashlib.sha256((ARCHIVE/name).read_bytes()).hexdigest()} for name in input_names]}
    Path(__file__).with_name('audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('inputs','selected_replays','omitted_p277_four_shapes')},indent=2))


if __name__ == '__main__':
    main()
