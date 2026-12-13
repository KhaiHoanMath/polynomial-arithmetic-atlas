"""Exact finite normalization checks; not replacements for the written proofs."""
import argparse
from collections import Counter
from math import gcd
import json
from pathlib import Path


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    '--output', type=Path,
    default=Path(__file__).with_name('rational_torus_thue_audit_verification.json'),
    help='write the exact diagnostic report here (default: beside this script)',
)
args = parser.parse_args()


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(1, n + 1))


def orbit_sizes(permutations):
    degree = len(next(iter(permutations)))
    remaining = set(range(degree))
    sizes = []
    while remaining:
        a = next(iter(remaining))
        orbit = {p[a] for p in permutations}
        assert orbit <= remaining
        remaining -= orbit
        sizes.append(len(orbit))
    return sorted(sizes)


counts = Counter()
for m in range(1, 25):
    for N in range(1, 25):
        g = gcd(m, N)
        u, v = m // g, N // g
        units = [a for a in range(2*m) if gcd(a, 2*m) == 1]
        full = set()
        odd = set()
        kernel = []
        for a in units:
            for b in range(u):
                full.add(tuple((a*j - 2*g*v*b) % (2*m) for j in range(2*m)))
                perm = tuple(((a*(2*j+1) - 2*g*v*b - 1)//2) % m for j in range(m))
                odd.add(perm)
                if perm == tuple(range(m)):
                    kernel.append((b, a))
        assert len(full) == u*phi(2*m)
        assert orbit_sizes(full) == sorted(u*phi(d) for d in divisors(2*g))
        expected_kernel = [(0, 1)] if u % 2 else [(0, 1), (u//2, 1+m)]
        assert sorted(kernel) == sorted(expected_kernel)
        assert len(odd) == u*(phi(2*m) if u % 2 else phi(m))
        assert orbit_sizes(odd) == sorted(u*phi(d) for d in divisors(2*g) if g % d)
        counts['torus_parameter_pairs'] += 1
        counts['torus_action_and_orbit_checks'] += 2

for base in range(2, 8):
    for n in range(1, 6):
        for m in range(1, 7):
            exponents = [m*base**j for j in range(n)]
            N = exponents[-1]
            rational_degree = 0
            for d in divisors(N):
                r = next(j for j, e in enumerate(exponents) if e % d == 0)
                mult = sum(e % d == 0 for e in exponents)
                assert mult == n-r
                rational_degree += mult*phi(d)
            assert rational_degree == sum(exponents)
            counts['thue_rational_multiplicity_cases'] += 1
            for p in (2, 3, 5, 7):
                stripped, powers = [], []
                for e in exponents:
                    s, pp = e, 1
                    while s % p == 0:
                        s //= p
                        pp *= p
                    stripped.append(s)
                    powers.append(pp)
                assert all(stripped[-1] % s == 0 for s in stripped)
                degree = sum(phi(d)*sum(pp for s, pp in zip(stripped, powers) if s % d == 0)
                             for d in divisors(stripped[-1]))
                assert degree == sum(exponents)
                counts['thue_positive_characteristic_multiplicity_cases'] += 1

output = {'status': 'passed', 'scope': 'Exact finite checks of formulas only; general proofs audited separately.', **counts}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
print(json.dumps(output, indent=2))
